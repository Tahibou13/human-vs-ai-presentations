#!/usr/bin/env python3
"""Build a traceable CSV index from the public PPTAgent/Zenodo10K manifest.

This downloads only the small metadata Parquet file, NOT the 242 GB of PPTX files.
Install: python -m pip install pandas pyarrow
Run:     python scripts/import_zenodo10k_manifest.py
Output:  catalogue/zenodo10k_manifest.csv
"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
SOURCE = (
    "https://huggingface.co/datasets/Forceless/Zenodo10K/"
    "resolve/main/data/pptx-00000-of-00001.parquet"
)
OUTPUT = ROOT / "catalogue" / "zenodo10k_manifest.csv"

def main():
    df = pd.read_parquet(SOURCE)
    required = ["filename", "size", "url", "license", "title",
                "created", "updated", "doi", "checksum"]
    missing = [column for column in required if column not in df.columns]
    if missing:
        raise SystemExit(f"Unexpected source schema; missing columns: {missing}")

    rows = pd.DataFrame({
        "ID": [f"Z10K-{i:05d}" for i in range(1, len(df) + 1)],
        "Title": df["title"].fillna("").astype(str),
        "Filename": df["filename"].fillna("").astype(str),
        "Creator": "",
        "Category": "Human candidate — provenance not individually reviewed",
        "Format": "PPTX",
        "File URL": df["url"].fillna("").astype(str),
        "DOI": df["doi"].fillna("").astype(str),
        "Licence": df["license"].fillna("").astype(str),
        "File size (bytes)": pd.to_numeric(df["size"], errors="coerce").fillna(0).astype("int64"),
        "Created": df["created"].fillna("").astype(str),
        "Updated": df["updated"].fillna("").astype(str),
        "Checksum": df["checksum"].fillna("").astype(str),
        "Dataset": "PPTAgent / Zenodo10K",
        "Dataset URL": "https://huggingface.co/datasets/Forceless/Zenodo10K",
        "Review status": "Unreviewed — verify source record, licence and authorship before use",
    })
    rows.to_csv(OUTPUT, index=False, encoding="utf-8")
    print(f"Wrote {len(rows):,} manifest rows to {OUTPUT}")

if __name__ == "__main__":
    main()
