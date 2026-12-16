#!/usr/bin/env python3
"""Harvest Internet Archive items whose files include a PowerPoint format.

Uses the Scrape API (cursor pagination, no 10k cap) with query format:(PowerPoint).
One row per item; the item may hold several files (see the item page). Metadata
only; per-item rights vary and are recorded as given (licenseurl, often empty).

Run:    python scripts/import_internet_archive_powerpoint.py
Output: catalogue/manifests/internet_archive_powerpoint.csv.gz
"""
from __future__ import annotations

import argparse
import json
import time
import urllib.parse
from pathlib import Path

from manifest_common import MANIFEST_DIR, ManifestBuilder, clean, fetch_bytes, today

API = "https://archive.org/services/search/v1/scrape"
QUERY = "format:(PowerPoint)"
DATASET = "Internet Archive items with PowerPoint files"
OUTPUT = MANIFEST_DIR / "internet_archive_powerpoint.csv.gz"
FIELDS = "identifier,title,creator,date,publicdate,licenseurl,collection,language,mediatype"
GENAI_CUTOFF = "2022-11-30"


def joined(value, limit=5) -> str:
    if isinstance(value, list):
        return "; ".join(clean(v) for v in value[:limit])
    return clean(value)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--output", default=str(OUTPUT))
    args = parser.parse_args()
    builder = ManifestBuilder(DATASET, dedupe_keys=["source_record_id"])
    collected, cursor, declared = today(), "", None
    while True:
        params = {"q": QUERY, "fields": FIELDS, "count": 10000}
        if cursor:
            params["cursor"] = cursor
        data = json.loads(fetch_bytes(API + "?" + urllib.parse.urlencode(params), timeout=300))
        declared = declared if declared is not None else data.get("total")
        for it in data.get("items", []):
            ident = clean(it.get("identifier"))
            date = clean(it.get("date")) or ""
            upload = clean(it.get("publicdate"))
            ref = date or upload
            if ref and ref[:10] < GENAI_CUTOFF:
                prov, level, note = ("Human probable", "low (indirect)",
                                     f"Item date {ref[:10]} before {GENAI_CUTOFF}; uploader and "
                                     "creation method not verified.")
            else:
                prov, level, note = ("Unknown", "none", "Date after cutoff or missing.")
            licence = clean(it.get("licenseurl"))
            builder.add({
                "record_id": f"IA-{ident}",
                "dataset": DATASET,
                "source_record_id": ident,
                "title": joined(it.get("title"), 1),
                "creator": joined(it.get("creator")),
                "category": "Mixed (web archive / uploads)",
                "subcategory": joined(it.get("collection"), 3),
                "provenance_class": prov,
                "evidence_level": level,
                "evidence_note": note,
                "date_created": date,
                "source_page_url": f"https://archive.org/details/{ident}",
                "file_url": "",
                "format": "PowerPoint (item contains)",
                "language": joined(it.get("language"), 2),
                "licence": licence or "unknown",
                "licence_url": licence if licence.startswith("http") else "",
                "collected_at": collected,
                "access_status": "metadata only; file list at "
                                 f"https://archive.org/metadata/{ident}",
                "remarks": f"publicdate={upload}; mediatype={clean(it.get('mediatype'))}",
            })
        print(f"rows {builder.stats['source_rows']:,} / {declared}", flush=True)
        cursor = data.get("cursor")
        if not cursor:
            break
        time.sleep(1)
    path = builder.write(Path(args.output))
    print(f"declared total {declared}")
    print(builder.report())
    print(f"wrote {path}")


if __name__ == "__main__":
    main()
