#!/usr/bin/env python3
"""Build a manifest from the znanio.ru educational presentations metadata (parts 1 and 2).

Streams the JSON Lines shards (~400 MB in total, mostly extracted slide text that is
NOT kept) and writes one row per presentation. PPTX files are NOT downloaded.

Run:    python scripts/import_znanio_manifest.py [--parts 1 2] [--limit-shards N]
Output: catalogue/manifests/znanio.csv.gz

Source schema verified on 2026-12-16: url, title, file, file_name, created, updated,
description, slug, subject, tags, ... (dataset card: 144,280 presentations, CC0).
"""
from __future__ import annotations

import argparse
import io
import json
from pathlib import Path

import zstandard

from manifest_common import (MANIFEST_DIR, ManifestBuilder, clean, fetch_bytes,
                             require_columns, short_hash, today)

PARTS = {1: "nyuuzyou/znanio-presentations-part1", 2: "nyuuzyou/znanio-presentations-part2"}
OUTPUT = MANIFEST_DIR / "znanio.csv.gz"
REQUIRED = ["url", "title", "file", "created"]
GENAI_CUTOFF = "2022-11-30"
API_TREE = "https://huggingface.co/api/datasets/{repo}/tree/main"


def shard_urls(repo: str) -> list[str]:
    tree = json.loads(fetch_bytes(API_TREE.format(repo=repo)))
    names = sorted(x["path"] for x in tree if x["path"].endswith(".jsonl.zst"))
    return [f"https://huggingface.co/datasets/{repo}/resolve/main/{n}" for n in names]


def subjects(value) -> str:
    if isinstance(value, list):
        return ", ".join(clean(v.get("name", v) if isinstance(v, dict) else v) for v in value)[:200]
    return ""


def to_row(rec: dict, repo: str, collected: str) -> dict:
    require_columns(rec.keys(), REQUIRED, repo)
    page = clean(rec["url"])
    slug = clean(rec.get("slug", ""))
    created = clean(rec["created"])
    if created and created[:10] < GENAI_CUTOFF:
        prov, level, note = ("Human probable", "low (indirect)",
                             f"Uploaded {created[:10]} by a platform user (teachers) before "
                             f"{GENAI_CUTOFF}; author not in metadata.")
    else:
        prov, level, note = ("Unknown", "none", "Uploaded after the cutoff or no date; author "
                                                "and creation method not in metadata.")
    file_url = clean(rec["file"])
    return {
        "record_id": f"ZNA-{short_hash(page or file_url, 12)}",
        "dataset": f"znanio.ru presentations ({repo.split('-')[-1]})",
        "source_record_id": slug,
        "title": rec["title"],
        "category": "Education",
        "subcategory": subjects(rec.get("subject")) or "School / teaching presentation",
        "provenance_class": prov,
        "evidence_level": level,
        "evidence_note": note,
        "date_created": created,
        "source_page_url": page,
        "file_url": file_url,
        "format": file_url.rsplit(".", 1)[-1].upper() if "." in file_url[-6:] else "",
        "language": "",
        "licence": "unknown (dataset card declares CC0 for the dataset)",
        "collected_at": collected,
        "access_status": "metadata only; file not downloaded",
        "remarks": f"file_name={clean(rec.get('file_name', ''))[:120]}; language mostly "
                   f"Russian per dataset card",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--parts", type=int, nargs="+", default=[1, 2], choices=[1, 2])
    parser.add_argument("--limit-shards", type=int)
    parser.add_argument("--output", default=str(OUTPUT))
    args = parser.parse_args()
    builder = ManifestBuilder("znanio.ru presentations",
                              dedupe_keys=["source_page_url", "file_url"])
    collected = today()
    for part in args.parts:
        repo = PARTS[part]
        urls = shard_urls(repo)
        print(f"{repo}: {len(urls)} shards")
        for url in urls[: args.limit_shards] if args.limit_shards else urls:
            try:
                blob = fetch_bytes(url, timeout=300)
            except Exception as exc:
                print(f"ERROR {url}: {exc}")
                continue
            reader = zstandard.ZstdDecompressor().stream_reader(io.BytesIO(blob))
            n = 0
            for line in io.TextIOWrapper(reader, encoding="utf-8"):
                if line.strip():
                    builder.add(to_row(json.loads(line), repo, collected))
                    n += 1
            print(f"  {url.rsplit('/', 1)[-1]}: {n:,}", flush=True)
    print(f"duplicate examples (dropped, kept): {builder.duplicates[:5]}")
    path = builder.write(Path(args.output))
    print(builder.report())
    print(f"wrote {path}")


if __name__ == "__main__":
    main()
