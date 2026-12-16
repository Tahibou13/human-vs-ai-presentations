#!/usr/bin/env python3
"""Harvest HAL (French open archive) lectures and conference presentation documents.

docType LECTURE ("cours") and PRESCONF ("document associé à des manifestations
scientifiques"), restricted to deposits with a file. Metadata only via the HAL
search API (Solr, cursorMark pagination).

Run:    python scripts/import_hal_presentations.py
Output: catalogue/manifests/hal_presentations.csv.gz
"""
from __future__ import annotations

import argparse
import json
import time
import urllib.parse
from pathlib import Path

from manifest_common import MANIFEST_DIR, ManifestBuilder, clean, fetch_bytes, today

API = "https://api.archives-ouvertes.fr/search/"
DATASET = "HAL lectures and conference presentation documents"
OUTPUT = MANIFEST_DIR / "hal_presentations.csv.gz"
DOC_TYPES = {"LECTURE": "Lecture / course", "PRESCONF": "Conference presentation document"}
FIELDS = ("halId_s,docType_s,title_s,authFullName_s,structName_s,producedDate_s,"
          "submittedDate_s,uri_s,fileMain_s,licence_s,language_s,doiId_s")
GENAI_CUTOFF = "2022-11-30"


def first(value) -> str:
    return clean(value[0]) if isinstance(value, list) and value else clean(value)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--output", default=str(OUTPUT))
    args = parser.parse_args()
    builder = ManifestBuilder(DATASET, dedupe_keys=["source_record_id"])
    collected = today()
    for doc_type, label in DOC_TYPES.items():
        cursor, n = "*", 0
        while True:
            params = {"q": "*:*", "fq": [f"docType_s:{doc_type}", "submitType_s:file"],
                      "fl": FIELDS, "rows": 1000, "sort": "docid asc",
                      "cursorMark": cursor, "wt": "json"}
            data = json.loads(fetch_bytes(API + "?" + urllib.parse.urlencode(params, doseq=True)))
            for d in data["response"]["docs"]:
                n += 1
                produced = clean(d.get("producedDate_s"))
                submitted = clean(d.get("submittedDate_s"))
                ref = produced or submitted
                if ref and ref[:10] < GENAI_CUTOFF:
                    prov, level, note = ("Human probable", "low (indirect)",
                                         f"Produced/deposited {ref[:10]}, before {GENAI_CUTOFF}; "
                                         "named authors in HAL; creation method not stated.")
                else:
                    prov, level, note = ("Unknown", "none", "Date after cutoff or missing.")
                licence = clean(d.get("licence_s"))
                file_url = clean(d.get("fileMain_s"))
                builder.add({
                    "record_id": f"HAL-{clean(d['halId_s'])}",
                    "dataset": DATASET,
                    "source_record_id": d["halId_s"],
                    "title": first(d.get("title_s")),
                    "creator": "; ".join(clean(a) for a in (d.get("authFullName_s") or [])[:10]),
                    "organization": "; ".join(clean(a) for a in (d.get("structName_s") or [])[:3])[:300],
                    "category": "Research / academic",
                    "subcategory": label,
                    "provenance_class": prov,
                    "evidence_level": level,
                    "evidence_note": note,
                    "date_created": produced,
                    "source_page_url": d.get("uri_s", ""),
                    "file_url": file_url,
                    "format": file_url.rsplit(".", 1)[-1].upper() if file_url.count(".") else "",
                    "language": first(d.get("language_s")),
                    "licence": licence or "unknown",
                    "licence_url": licence if licence.startswith("http") else "",
                    "doi": d.get("doiId_s", ""),
                    "collected_at": collected,
                    "access_status": "metadata only; file not downloaded",
                    "remarks": f"docType={doc_type}; submitted={submitted}",
                })
            nxt = data.get("nextCursorMark")
            if not nxt or nxt == cursor:
                break
            cursor = nxt
            time.sleep(0.5)
        print(f"{doc_type}: {n:,} records", flush=True)
    path = builder.write(Path(args.output))
    print(builder.report())
    print(f"wrote {path}")


if __name__ == "__main__":
    main()
