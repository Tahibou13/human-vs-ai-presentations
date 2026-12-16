#!/usr/bin/env python3
"""Build a manifest from the Sinabis 100K synthetic PPTX manifest (synthetic decks only).

Downloads only Sinabis_100k_pptx_manifest.zip (~34 MB of JSON Lines), NOT the
8.5 GB PPTX archive. All rows are classified "Synthetic" and must never be
mixed with human or real AI-generated examples.

Install: python -m pip install -r requirements.txt
Run:     python scripts/import_sinabis_manifest.py [--source ZIP_FILE_OR_URL] [--limit N]
Output:  catalogue/manifests/sinabis_synthetic.csv.gz

Source schema verified on 2026-12-16 (JSON Lines, one object per deck): idx, file,
format, theme, issuer, lang, date, title, bytes, slides, layout_*, ... (202 files).
"""
from __future__ import annotations

import argparse
import io
import json
import zipfile
from pathlib import Path

from manifest_common import (LICENCE_URLS, MANIFEST_DIR, ManifestBuilder, clean,
                             fetch_bytes, require_columns, today)

SOURCE = ("https://huggingface.co/datasets/sinabis-group/sinabis-100k-synthetic-pptx/"
          "resolve/main/Sinabis_100k_pptx_manifest.zip")
DATASET = "Sinabis 100K synthetic PPTX"
DATASET_URL = "https://huggingface.co/datasets/sinabis-group/sinabis-100k-synthetic-pptx"
OUTPUT = MANIFEST_DIR / "sinabis_synthetic.csv.gz"
REQUIRED = ["idx", "file", "title"]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--source", default=SOURCE)
    parser.add_argument("--limit", type=int)
    parser.add_argument("--output", default=str(OUTPUT))
    args = parser.parse_args()
    blob = (fetch_bytes(args.source, timeout=600) if args.source.startswith("http")
            else Path(args.source).read_bytes())
    builder = ManifestBuilder(DATASET, dedupe_keys=["source_record_id"])
    collected = today()
    with zipfile.ZipFile(io.BytesIO(blob)) as archive:
        names = sorted(n for n in archive.namelist() if n.endswith(".jsonl"))
        print(f"manifest files: {len(names)}")
        for name in names:
            for line in archive.read(name).decode("utf-8").splitlines():
                if not line.strip():
                    continue
                rec = json.loads(line)
                require_columns(rec.keys(), REQUIRED, DATASET)
                builder.add({
                    "record_id": f"SIN-{clean(rec['idx'])}",
                    "dataset": DATASET,
                    "source_record_id": rec["idx"],
                    "title": rec["title"],
                    "organization": rec.get("issuer", ""),
                    "category": "Synthetic business deck",
                    "subcategory": rec.get("theme", ""),
                    "provenance_class": "Synthetic",
                    "evidence_level": "verified (dataset card)",
                    "evidence_note": "Dataset card states decks are programmatically generated "
                                     "with python-pptx; issuers and figures are fictitious.",
                    "ai_tool": "python-pptx generator (Sinabis)",
                    "source_page_url": DATASET_URL,
                    "format": clean(rec.get("format", "")).upper(),
                    "slide_count": rec.get("slides", ""),
                    "language": rec.get("lang", ""),
                    "licence": "cc-by-4.0",
                    "licence_url": LICENCE_URLS["cc-by-4.0"],
                    "file_size_bytes": rec.get("bytes", ""),
                    "collected_at": collected,
                    "access_status": "metadata only; file inside Sinabis_100k_pptx.zip",
                    "remarks": f"archive_path={clean(rec['file'])}; fictional document date="
                               f"{clean(rec.get('date', ''))}; layout_font="
                               f"{clean(rec.get('layout_font', ''))}",
                })
                if args.limit and builder.stats["source_rows"] >= args.limit:
                    break
            if args.limit and builder.stats["source_rows"] >= args.limit:
                break
    path = builder.write(Path(args.output))
    print(builder.report())
    print(f"wrote {path}")


if __name__ == "__main__":
    main()
