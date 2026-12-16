#!/usr/bin/env python3
"""Harvest DataCite DOIs with resourceType "Presentation", outside Zenodo and Figshare.

Zenodo and Figshare have their own harvesters, so their clients and DOI prefixes
(10.5281, 10.6084) are excluded here. Cursor pagination (no depth cap), 1,000 DOIs
per page, sparse fieldsets. Metadata only; most records point to a landing page.

Run:    python scripts/import_datacite_presentations.py
Output: catalogue/manifests/datacite_presentations.csv.gz
"""
from __future__ import annotations

import argparse
import json
import time
import urllib.parse
from pathlib import Path

from manifest_common import LICENCE_URLS, MANIFEST_DIR, ManifestBuilder, clean, fetch_bytes, today

API = "https://api.datacite.org/dois"
QUERY = ("types.resourceType:Presentation AND NOT client_id:cern.zenodo "
         "AND NOT client_id:figshare.ars")
FIELDS = ("doi,titles,creators,publicationYear,publisher,url,rightsList,types,language,"
          "created,contentUrl,formats,sizes")
SKIP_PREFIXES = ("10.5281/", "10.6084/")
DATASET = "DataCite presentation DOIs (excl. Zenodo, Figshare)"
OUTPUT = MANIFEST_DIR / "datacite_presentations.csv.gz"


def get(url: str) -> dict:
    for attempt in range(6):
        try:
            return json.loads(fetch_bytes(url, timeout=180))
        except Exception as exc:
            print(f"retry {attempt + 1}: {exc}", flush=True)
            time.sleep(15 * (attempt + 1))
    raise SystemExit(f"DataCite request failed repeatedly: {url}")


def licence_of(rights: list) -> tuple[str, str]:
    for r in rights or []:
        ident = clean(r.get("rightsIdentifier")).lower()
        uri = clean(r.get("rightsUri"))
        if ident or uri:
            return ident or clean(r.get("rights")), uri or LICENCE_URLS.get(ident, "")
    return "unknown", ""


def to_row(item: dict, collected: str) -> dict | None:
    a = item.get("attributes", {})
    doi = clean(a.get("doi") or item.get("id")).lower()
    if doi.startswith(SKIP_PREFIXES):
        return None
    year = a.get("publicationYear")
    if isinstance(year, int) and year <= 2021:
        prov, level, note = ("Human probable", "low (indirect)",
                             f"Publication year {year}, before mainstream generative-AI tools; "
                             "creation method not stated.")
    else:
        prov, level, note = ("Unknown", "none", "Publication year 2022 or later, or missing.")
    creators = a.get("creators") or []
    affiliations = {clean(x) for c in creators for x in (c.get("affiliation") or [])
                    if isinstance(x, str)}
    licence, licence_url = licence_of(a.get("rightsList"))
    content = a.get("contentUrl") or []
    titles = a.get("titles") or [{}]
    return {
        "record_id": f"DC-{doi}",
        "dataset": DATASET,
        "source_record_id": doi,
        "title": titles[0].get("title", ""),
        "creator": "; ".join(clean(c.get("name")) for c in creators[:10]),
        "organization": "; ".join(sorted(affiliations))[:300] or clean(a.get("publisher")),
        "category": "Research / institutional",
        "subcategory": clean(a.get("publisher"))[:200],
        "provenance_class": prov,
        "evidence_level": level,
        "evidence_note": note,
        "date_created": str(year or ""),
        "source_page_url": a.get("url", ""),
        "file_url": content[0] if isinstance(content, list) and content else "",
        "format": "; ".join(clean(f) for f in (a.get("formats") or [])[:3]),
        "language": clean(a.get("language")),
        "licence": licence,
        "licence_url": licence_url,
        "doi": doi,
        "collected_at": collected,
        "access_status": "metadata only; landing page URL",
        "remarks": f"registered={clean(a.get('created'))}; "
                   f"sizes={'; '.join(clean(s) for s in (a.get('sizes') or [])[:2])}",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--max-pages", type=int)
    parser.add_argument("--output", default=str(OUTPUT))
    args = parser.parse_args()
    builder = ManifestBuilder(DATASET, dedupe_keys=["source_record_id"])
    collected, skipped = today(), 0
    url = API + "?" + urllib.parse.urlencode({"query": QUERY, "page[size]": 1000,
                                              "page[cursor]": 1, "fields[dois]": FIELDS})
    pages = 0
    while url:
        data = get(url)
        pages += 1
        if pages == 1:
            print(f"declared total {data.get('meta', {}).get('total')}", flush=True)
        for item in data.get("data", []):
            row = to_row(item, collected)
            if row is None:
                skipped += 1
            else:
                builder.add(row)
        if pages % 10 == 0:
            print(f"pages {pages}; rows {len(builder.rows):,}", flush=True)
        url = data.get("links", {}).get("next")
        if not data.get("data") or (args.max_pages and pages >= args.max_pages):
            break
        time.sleep(0.5)
    path = builder.write(Path(args.output))
    print(f"skipped Zenodo/Figshare DOIs: {skipped:,}")
    print(builder.report())
    print(f"wrote {path}")


if __name__ == "__main__":
    main()
