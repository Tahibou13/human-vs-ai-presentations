#!/usr/bin/env python3
"""Harvest every Zenodo record of resource type "presentation" (metadata only).

Uses the public Zenodo REST API (no token): 25 records per page and at most
10,000 results per query, so the harvest is sliced by publication date and
slices are split until each one fits. Raw API pages are cached in --cache so
an interrupted run resumes without re-downloading. Files are NOT downloaded.

Run:    python scripts/import_zenodo_presentations.py --cache .cache/zenodo
Output: catalogue/manifests/zenodo_presentations.csv.gz (one row per record)

Expect ~4,200 requests; with the anonymous limit (30/min) a full run takes ~2-3 h.
"""
from __future__ import annotations

import argparse
import threading
from concurrent.futures import ThreadPoolExecutor
import datetime as dt
import json
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

from manifest_common import (LICENCE_URLS, MANIFEST_DIR, USER_AGENT, ManifestBuilder,
                             clean, today)

API = "https://zenodo.org/api/records"
DATASET = "Zenodo presentations (resource_type=presentation)"
OUTPUT = MANIFEST_DIR / "zenodo_presentations.csv.gz"
PAGE_SIZE = 25          # anonymous maximum
QUERY_CAP = 10_000      # Zenodo refuses deeper pagination
SLICE_TARGET = 1_500    # smaller slices: deep pages are slow on Zenodo
WORKERS = 5             # requests take 4-15 s; 5 in flight fits 30/min
_lock = threading.Lock()
_next_slot = [0.0]


def wait_slot() -> None:
    """Global pacing: at most one request start every 2.1 s (~28/min)."""
    with _lock:
        now = time.time()
        slot = max(now, _next_slot[0])
        _next_slot[0] = slot + 2.1
    time.sleep(max(0.0, slot - now))
GENAI_CUTOFF = "2022-11-30"
SLIDE_EXT = (".pptx", ".ppt", ".pdf", ".odp", ".key", ".ppsx", ".pps")


def query(start: str, end: str) -> str:
    return f"resource_type.type:presentation AND publication_date:[{start} TO {end}]"


def get(params: dict, cache: Path) -> dict:
    url = API + "?" + urllib.parse.urlencode(params)
    key = cache / (urllib.parse.quote(params["q"], safe="") + f"_p{params['page']}.json")
    if key.exists():
        return json.loads(key.read_text(encoding="utf-8"))
    for attempt in range(8):
        wait_slot()
        request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT,
                                                       "Accept": "application/json"})
        try:
            with urllib.request.urlopen(request, timeout=180) as response:
                data = json.loads(response.read())
                remaining = int(response.headers.get("X-RateLimit-Remaining", "5"))
                if remaining <= 1:
                    reset = int(response.headers.get("X-RateLimit-Reset", "0"))
                    time.sleep(max(1, reset - time.time()) + 1)
        except urllib.error.HTTPError as exc:
            if exc.code in (429, 500, 502, 503, 504):
                time.sleep(min(300, 10 * 2 ** attempt))
                continue
            raise
        except (urllib.error.URLError, OSError, ValueError):
            time.sleep(min(300, 10 * 2 ** attempt))
            continue
        tmp = key.with_suffix(".part")
        tmp.write_text(json.dumps(data), encoding="utf-8")
        tmp.replace(key)
        return data
    raise SystemExit(f"giving up on {url}")


def total(start: str, end: str, cache: Path) -> int:
    data = get({"q": query(start, end), "size": PAGE_SIZE, "page": 1, "sort": "oldest"}, cache)
    return int(data["hits"]["total"])


def slices(start: dt.date, end: dt.date, cache: Path):
    """Yield (start, end) date ranges whose hit count fits under QUERY_CAP."""
    n = total(start.isoformat(), end.isoformat(), cache)
    if n == 0:
        return
    if n <= SLICE_TARGET or start == end:
        if n > QUERY_CAP:
            print(f"warning: {start} alone has {n} hits; only {QUERY_CAP} reachable")
        yield start, end, n
        return
    mid = start + (end - start) // 2
    yield from slices(start, mid, cache)
    yield from slices(mid + dt.timedelta(days=1), end, cache)


def to_row(hit: dict, collected: str) -> dict:
    m = hit.get("metadata", {})
    recid = str(hit.get("id", ""))
    files = hit.get("files", []) or []
    slide_files = [f for f in files if f.get("key", "").lower().endswith(SLIDE_EXT)]
    main = slide_files[0] if slide_files else (files[0] if files else {})
    key = main.get("key", "")
    ext = key.rsplit(".", 1)[-1].upper() if "." in key else ""
    created = clean(m.get("publication_date", ""))
    if created and created[:10] < GENAI_CUTOFF:
        prov, level, note = ("Human probable", "low (indirect)",
                             f"Published {created[:10]}, before {GENAI_CUTOFF}; named creators "
                             "in Zenodo metadata; method of creation not stated.")
    else:
        prov, level, note = ("Unknown", "none",
                             "Published after generative-AI tools became mainstream or date "
                             "missing; creation method not stated.")
    licence = clean((m.get("license") or {}).get("id", "")).lower()
    creators = m.get("creators", []) or []
    meeting = m.get("meeting", {}) or {}
    return {
        "record_id": f"ZEN-{recid}",
        "dataset": DATASET,
        "source_record_id": recid,
        "title": m.get("title", ""),
        "creator": "; ".join(clean(c.get("name", "")) for c in creators[:10]),
        "organization": "; ".join(sorted({clean(c.get("affiliation", "")) for c in creators
                                          if c.get("affiliation")}))[:300],
        "category": "Research / academic",
        "subcategory": clean(meeting.get("title", ""))[:200] or "Zenodo presentation",
        "provenance_class": prov,
        "evidence_level": level,
        "evidence_note": note,
        "date_created": created,
        "source_page_url": f"https://zenodo.org/records/{recid}",
        "file_url": (main.get("links") or {}).get("self", ""),
        "format": ext,
        "language": clean(m.get("language", "")),
        "licence": licence,
        "licence_url": LICENCE_URLS.get(licence, ""),
        "doi": hit.get("doi", "") or m.get("doi", ""),
        "file_size_bytes": main.get("size", ""),
        "checksum": main.get("checksum", ""),
        "collected_at": collected,
        "access_status": f"metadata only; access_right={clean(m.get('access_right', ''))}",
        "remarks": f"files={len(files)}; slide-like files={len(slide_files)}; "
                   f"main file={clean(key)}",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--cache", default=".cache/zenodo")
    parser.add_argument("--start", default="1990-01-01")
    parser.add_argument("--end", default=today())
    parser.add_argument("--output", default=str(OUTPUT))
    args = parser.parse_args()
    cache = Path(args.cache)
    cache.mkdir(parents=True, exist_ok=True)
    builder = ManifestBuilder(DATASET, dedupe_keys=["source_record_id"])
    collected = today()
    plan = list(slices(dt.date.fromisoformat(args.start), dt.date.fromisoformat(args.end), cache))
    expected = sum(min(n, QUERY_CAP) for _, _, n in plan)
    jobs = [(st, en, page) for st, en, n in plan
            for page in range(1, -(-min(n, QUERY_CAP) // PAGE_SIZE) + 1)]
    print(f"{len(plan)} slices, {expected:,} hits, {len(jobs):,} pages", flush=True)

    def fetch(job):
        st, en, page = job
        return get({"q": query(st.isoformat(), en.isoformat()), "size": PAGE_SIZE,
                    "page": page, "sort": "oldest"}, cache)

    with ThreadPoolExecutor(WORKERS) as pool:
        for i, data in enumerate(pool.map(fetch, jobs), 1):
            for hit in data["hits"]["hits"]:
                builder.add(to_row(hit, collected))
            if i % 200 == 0:
                print(f"pages {i:,}/{len(jobs):,}; rows {len(builder.rows):,}", flush=True)
    path = builder.write(Path(args.output))
    print(f"expected reachable hits {expected:,}")
    print(builder.report())
    print(f"wrote {path}")


if __name__ == "__main__":
    main()
