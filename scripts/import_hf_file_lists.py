#!/usr/bin/env python3
"""Build manifests from small Hugging Face datasets that ship presentation files directly.

Lists the files at a pinned revision via the Hub API (no file download) and writes
one row per PPTX/PDF. Provenance comes only from each dataset card's own statement.

Run:    python scripts/import_hf_file_lists.py
Output: catalogue/manifests/hf_file_lists.csv.gz
"""
from __future__ import annotations

import argparse
import json
import urllib.parse
from pathlib import Path

from manifest_common import (LICENCE_URLS, MANIFEST_DIR, ManifestBuilder, fetch_bytes,
                             short_hash, today)

OUTPUT = MANIFEST_DIR / "hf_file_lists.csv.gz"
SOURCES = [
    {"repo": "Dataclusterlabspvtltd/multi-domain-powerpoint-presentation-dataset",
     "rev": "c1c1eb600f51d6e02515c9181901c753d78e5f8d", "prefix": "DCL",
     "licence": "cc-by-4.0", "provenance": "Human probable", "level": "declared by data vendor",
     "note": "Dataset card describes the files as human-created presentations collected "
             "through the vendor's data collection network; no per-file author.",
     "category": "Multi-domain"},
    {"repo": "F171636/SlidesBench",
     "rev": "68b2335cbe69849d024f61231b490203d39ac245", "prefix": "SLB",
     "licence": "apache-2.0 (dataset tag)", "provenance": "Unknown", "level": "none",
     "note": "No dataset card describing origin; files sorted by topic folder only.",
     "category": "Topic-sorted collection"},
]
EXT = (".pptx", ".ppt", ".pdf")


def list_files(repo: str, rev: str) -> list[dict]:
    url = f"https://huggingface.co/api/datasets/{repo}/tree/{rev}?recursive=true"
    return [x for x in json.loads(fetch_bytes(url)) if x["type"] == "file"]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--output", default=str(OUTPUT))
    args = parser.parse_args()
    builder = ManifestBuilder("HF file lists", dedupe_keys=["file_url", "checksum"])
    collected = today()
    for s in SOURCES:
        files = [f for f in list_files(s["repo"], s["rev"]) if f["path"].lower().endswith(EXT)]
        print(f"{s['repo']}: {len(files)} presentation files")
        for f in files:
            path = f["path"]
            parts = path.split("/")
            lfs = f.get("lfs") or {}
            licence = s["licence"]
            builder.add({
                "record_id": f"{s['prefix']}-{short_hash(path, 10)}",
                "dataset": s["repo"],
                "source_record_id": path,
                "title": Path(path).stem.replace("_", " "),
                "category": s["category"],
                "subcategory": parts[-2] if len(parts) > 1 else "",
                "provenance_class": s["provenance"],
                "evidence_level": s["level"],
                "evidence_note": s["note"],
                "source_page_url": f"https://huggingface.co/datasets/{s['repo']}",
                "file_url": f"https://huggingface.co/datasets/{s['repo']}/resolve/{s['rev']}/"
                            + urllib.parse.quote(path),
                "format": path.rsplit(".", 1)[-1].upper(),
                "licence": licence,
                "licence_url": LICENCE_URLS.get(licence, ""),
                "file_size_bytes": lfs.get("size", f.get("size", "")),
                "checksum": f"sha256:{lfs['oid']}" if lfs.get("oid") else "",
                "collected_at": collected,
                "access_status": "metadata only; file URL pinned to revision",
                "remarks": "",
            })
    out = builder.write(Path(args.output))
    print(builder.report())
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
