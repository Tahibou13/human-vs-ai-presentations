#!/usr/bin/env python3
"""Build a traceable manifest from the public PPTAgent / Zenodo10K metadata.

Downloads only the ~2 MB metadata Parquet file, NOT the ~242 GB of PPTX files.

Install: python -m pip install -r requirements.txt
Run:     python scripts/import_zenodo10k_manifest.py [--source FILE_OR_URL] [--limit N]
Output:  catalogue/manifests/zenodo10k.csv.gz

Source schema verified on 2026-12-16: filename, size, url, license, title,
created, updated, doi, checksum (10,448 rows). The script stops with an explicit
error if a required column disappears.
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

import pandas as pd

from manifest_common import (LICENCE_URLS, MANIFEST_DIR, ManifestBuilder, clean,
                             require_columns, short_hash, today)

SOURCE = ("https://huggingface.co/datasets/Forceless/Zenodo10K/"
          "resolve/main/data/pptx-00000-of-00001.parquet")
DATASET = "PPTAgent / Zenodo10K"
DATASET_URL = "https://huggingface.co/datasets/Forceless/Zenodo10K"
OUTPUT = MANIFEST_DIR / "zenodo10k.csv.gz"
REQUIRED = ["filename", "url"]
OPTIONAL = ["size", "license", "title", "created", "updated", "doi", "checksum"]
# Public release of ChatGPT; used only as a weak, documented date heuristic.
GENAI_CUTOFF = "2022-11-30"
RECORD_RE = re.compile(r"/records/(\d+)/")


def classify(created: str) -> tuple[str, str, str]:
    if created and created[:10] < GENAI_CUTOFF:
        return ("Human probable", "low (indirect)",
                f"Zenodo upload date {created[:10]} predates public release of mainstream "
                f"generative-AI tools ({GENAI_CUTOFF}); authorship not individually verified.")
    if created:
        return ("Unknown", "none",
                f"Uploaded {created[:10]}, after {GENAI_CUTOFF}; no provenance statement checked.")
    return ("Unknown", "none", "No upload date in source metadata.")


def build(df: pd.DataFrame) -> ManifestBuilder:
    require_columns(df.columns, REQUIRED, DATASET)
    for column in OPTIONAL:
        if column not in df.columns:
            print(f"warning: optional column {column!r} missing; left empty")
            df[column] = ""
    builder = ManifestBuilder(DATASET, dedupe_keys=["file_url", "checksum"])
    collected = today()
    for rec in df.to_dict("records"):
        url = clean(rec["url"])
        filename = clean(rec["filename"])
        match = RECORD_RE.search(url)
        record_no = match.group(1) if match else ""
        created = clean(rec["created"])
        provenance, level, note = classify(created)
        licence = clean(rec["license"]).lower()
        size = pd.to_numeric(rec["size"], errors="coerce")
        builder.add({
            "record_id": f"Z10K-{record_no or 'x'}-{short_hash(url or filename)}",
            "dataset": DATASET,
            "source_record_id": record_no,
            "title": rec["title"],
            "category": "Research / academic",
            "subcategory": "Zenodo deposit",
            "provenance_class": provenance,
            "evidence_level": level,
            "evidence_note": note,
            "date_created": created,
            "source_page_url": f"https://zenodo.org/records/{record_no}" if record_no else "",
            "file_url": url,
            "format": "PPTX" if filename.lower().endswith(".pptx") else "",
            "licence": licence,
            "licence_url": LICENCE_URLS.get(licence, ""),
            "doi": rec["doi"],
            "file_size_bytes": "" if pd.isna(size) else int(size),
            "checksum": rec["checksum"],
            "collected_at": collected,
            "access_status": "metadata only; file not downloaded",
            "remarks": f"filename={filename}; updated={clean(rec['updated'])}; "
                       f"checksum is the source's (Zenodo, usually md5)",
        })
    return builder


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--source", default=SOURCE, help="Parquet URL or local path")
    parser.add_argument("--limit", type=int, help="only the first N rows (sample test)")
    parser.add_argument("--output", default=str(OUTPUT))
    args = parser.parse_args()
    df = pd.read_parquet(args.source)
    print(f"source rows: {len(df):,}; columns: {list(df.columns)}")
    if args.limit:
        df = df.head(args.limit)
    builder = build(df)
    path = builder.write(Path(args.output))
    print(builder.report())
    print(f"wrote {path}")


if __name__ == "__main__":
    main()
