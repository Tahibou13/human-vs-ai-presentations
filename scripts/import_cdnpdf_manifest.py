#!/usr/bin/env python3
"""Build a manifest from the cdnpdf educational presentations metadata (parts 1 and 2).

Downloads only the JSON Lines metadata shards (~225 KB each, 50 shards), NOT the
~250 GB of PPTX archives.

Install: python -m pip install -r requirements.txt
Run:     python scripts/import_cdnpdf_manifest.py [--parts 1 2] [--limit-shards N]
Output:  catalogue/manifests/cdnpdf.csv.gz

Source schema verified on 2026-12-16: url, title, description, download_url, filepath.
"""
from __future__ import annotations

import argparse
import io
import json
import re
from pathlib import Path

import zstandard

from manifest_common import (MANIFEST_DIR, ManifestBuilder, clean, fetch_bytes,
                             require_columns, short_hash, today)

PARTS = {
    1: ("nyuuzyou/cdnpdf-presentations-part1", range(0, 25)),
    2: ("nyuuzyou/cdnpdf-presentations-part2", range(25, 50)),
}
OUTPUT = MANIFEST_DIR / "cdnpdf.csv.gz"
REQUIRED = ["url", "title", "download_url", "filepath"]
PAGE_ID = re.compile(r"/pdf-(\d+)")


def shard_url(repo: str, shard: int) -> str:
    return f"https://huggingface.co/datasets/{repo}/resolve/main/cdnpdf_{shard:02d}.jsonl.zst"


def iter_records(blob: bytes):
    reader = zstandard.ZstdDecompressor().stream_reader(io.BytesIO(blob))
    for line in io.TextIOWrapper(reader, encoding="utf-8"):
        if line.strip():
            yield json.loads(line)


def add_record(builder: ManifestBuilder, rec: dict, repo: str, shard: int, collected: str) -> None:
    require_columns(rec.keys(), REQUIRED, repo)
    page = clean(rec["url"])
    match = PAGE_ID.search(page)
    page_id = match.group(1) if match else ""
    filepath = clean(rec["filepath"])
    builder.add({
        "record_id": f"CDN-{page_id}" if page_id else f"CDN-x{short_hash(page + filepath)}",
        "dataset": f"cdnpdf presentations ({repo.split('-')[-1]})",
        "source_record_id": page_id,
        "title": rec["title"],
        "category": "Education",
        "subcategory": "School / teaching presentation",
        "provenance_class": "Unknown",
        "evidence_level": "none",
        "evidence_note": "Scraped from a file-sharing platform; no author, date or creation "
                         "method in the metadata.",
        "source_page_url": page,
        "file_url": rec["download_url"],
        "format": "PPTX (converted from PPT by dataset curator)",
        "licence": "unknown (dataset card declares CC0 for the dataset)",
        "collected_at": collected,
        "access_status": "metadata only; file not downloaded; download_url is a third-party mirror",
        "remarks": f"archive=files/cdnpdf_{shard:02d}.tar.zst; filepath={filepath}; "
                   f"language mostly Russian per dataset card; "
                   f"description={clean(rec.get('description', ''))[:200]}",
    })


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--parts", type=int, nargs="+", default=[1, 2], choices=[1, 2])
    parser.add_argument("--limit-shards", type=int, help="only the first N shards per part")
    parser.add_argument("--output", default=str(OUTPUT))
    args = parser.parse_args()
    builder = ManifestBuilder("cdnpdf presentations", dedupe_keys=["source_page_url", "file_url"])
    collected = today()
    for part in args.parts:
        repo, shards = PARTS[part]
        shards = list(shards)[: args.limit_shards] if args.limit_shards else shards
        for shard in shards:
            url = shard_url(repo, shard)
            try:
                blob = fetch_bytes(url)
            except Exception as exc:  # report and continue; never silently drop
                print(f"ERROR shard {shard:02d} ({url}): {exc}")
                continue
            count = 0
            for rec in iter_records(blob):
                add_record(builder, rec, repo, shard, collected)
                count += 1
            print(f"shard {shard:02d}: {count:,} records")
    path = builder.write(Path(args.output))
    print(builder.report())
    print(f"wrote {path}")


if __name__ == "__main__":
    main()
