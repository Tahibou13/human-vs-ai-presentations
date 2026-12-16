#!/usr/bin/env python3
"""Harvest every Figshare item of type "presentation" (item_type=7), metadata only.

The public list endpoint caps offsets at 10,000, so the harvest walks forward by
published date (published_since = last date seen) and deduplicates on the item id.
The list endpoint gives id, title, DOI, date and page URL; authors, licence and files
need one extra call per item and are NOT fetched (left empty, never guessed).

Run:    python scripts/import_figshare_presentations.py
Output: catalogue/manifests/figshare_presentations.csv.gz
"""
from __future__ import annotations

import argparse
import json
import time
import urllib.parse
from pathlib import Path

from manifest_common import MANIFEST_DIR, ManifestBuilder, clean, fetch_bytes, today

API = "https://api.figshare.com/v2/articles"
DATASET = "Figshare presentations (item_type=7)"
OUTPUT = MANIFEST_DIR / "figshare_presentations.csv.gz"
PAGE_SIZE = 1000
MAX_PAGE = 10           # offset cap 10,000
GENAI_CUTOFF = "2022-11-30"


def page(since: str, number: int) -> list[dict]:
    params = {"item_type": 7, "page_size": PAGE_SIZE, "page": number,
              "order": "published_date", "order_direction": "asc"}
    if since:
        params["published_since"] = since
    for attempt in range(6):
        try:
            data = json.loads(fetch_bytes(API + "?" + urllib.parse.urlencode(params), timeout=120))
            time.sleep(1.0)
            return data
        except Exception as exc:  # retry transient errors, then fail loudly
            print(f"retry {attempt + 1} ({exc})", flush=True)
            time.sleep(10 * (attempt + 1))
    raise SystemExit(f"Figshare request failed repeatedly: {params}")


def to_row(item: dict, collected: str) -> dict:
    published = clean(item.get("published_date"))
    if published and published[:10] < GENAI_CUTOFF:
        prov, level, note = ("Human probable", "low (indirect)",
                             f"Published {published[:10]}, before {GENAI_CUTOFF}; creation "
                             "method not stated; authors not fetched.")
    else:
        prov, level, note = ("Unknown", "none", "Published after the cutoff or no date.")
    return {
        "record_id": f"FIG-{item['id']}",
        "dataset": DATASET,
        "source_record_id": item["id"],
        "title": clean(item.get("title")).replace("<b>", "").replace("</b>", ""),
        "category": "Research / academic",
        "subcategory": "Figshare presentation",
        "provenance_class": prov,
        "evidence_level": level,
        "evidence_note": note,
        "date_created": published,
        "source_page_url": item.get("url_public_html", ""),
        "doi": item.get("doi", ""),
        "collected_at": collected,
        "access_status": "metadata only; files, authors and licence not fetched "
                         "(see url_public_api)",
        "remarks": f"url_public_api={clean(item.get('url_public_api'))}",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--max-rounds", type=int, default=1000)
    parser.add_argument("--output", default=str(OUTPUT))
    args = parser.parse_args()
    builder = ManifestBuilder(DATASET, dedupe_keys=["source_record_id"])
    collected, since = today(), ""
    for _ in range(args.max_rounds):
        last_date, got = "", 0
        for number in range(1, MAX_PAGE + 1):
            items = page(since, number)
            for item in items:
                builder.add(to_row(item, collected))
                last_date = clean(item.get("published_date"))[:10] or last_date
            got += len(items)
            if len(items) < PAGE_SIZE:
                break
        print(f"since={since or 'start'}: {got:,} items; unique {len(builder.rows):,}", flush=True)
        if got < PAGE_SIZE * MAX_PAGE:
            break
        if last_date == since:
            print(f"warning: more than {PAGE_SIZE * MAX_PAGE} items on {since}; some unreachable")
            break
        since = last_date
    path = builder.write(Path(args.output))
    print(builder.report())
    print(f"wrote {path}")


if __name__ == "__main__":
    main()
