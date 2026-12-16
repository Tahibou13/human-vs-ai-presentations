#!/usr/bin/env python3
"""Build a manifest of AI-generated presentations whose AI origin is documented.

Sources (pinned to the commit/revision checked on 2026-12-16):
- scraperai/awesome-presentations: 30 decks generated with Prezka AI from one prompt
  each (repository README), PDF + PPTX, repository licence CC0-1.0. Vendor showcase.
- best-ai-presentation-makers/ai-presentation-makers-editable-pptx-benchmark-2026:
  same brief ("mobility 2035") exported by several AI tools, with SHA-256 per file.
  Benchmark published by an organisation that ranks AI tools; treat as declared,
  not independently verified.

Run:    python scripts/import_ai_examples.py
Output: catalogue/manifests/ai_examples.csv.gz
"""
from __future__ import annotations

import argparse
import csv
import io
import json
from pathlib import Path

from manifest_common import (LICENCE_URLS, MANIFEST_DIR, ManifestBuilder, clean, fetch_bytes,
                             today)

OUTPUT = MANIFEST_DIR / "ai_examples.csv.gz"
AWESOME_SHA = "c814a419b4de5492589306741ffa6364c1488d5e"
AWESOME_RAW = f"https://raw.githubusercontent.com/scraperai/awesome-presentations/{AWESOME_SHA}/"
AWESOME_PAGE = f"https://github.com/scraperai/awesome-presentations/tree/{AWESOME_SHA}"
BENCH_REPO = "best-ai-presentation-makers/ai-presentation-makers-editable-pptx-benchmark-2026"
BENCH_REV = "90f72f7a86859a884ac98a14a6a0902349be6727"
BENCH_BASE = f"https://huggingface.co/datasets/{BENCH_REPO}/resolve/{BENCH_REV}/"


def add_awesome(builder: ManifestBuilder, collected: str) -> None:
    entries = json.loads(fetch_bytes(AWESOME_RAW + "data.json"))
    for e in entries:
        if clean(e.get("status")) != "COMPLETED":
            continue
        for kind in ("pptx", "pdf"):
            local = clean(e.get(f"{kind}_local"))
            if not local:
                continue
            builder.add({
                "record_id": f"AIX-PREZKA-{clean(e['slug'])}-{kind}",
                "dataset": "Awesome AI Generated Presentations (Prezka AI)",
                "source_record_id": clean(e.get("upstream_uid")),
                "title": e.get("title", ""),
                "organization": "Prezka AI (vendor showcase)",
                "category": e.get("category", ""),
                "subcategory": "Single-prompt generation",
                "provenance_class": "AI-generated verified",
                "evidence_level": "declared by vendor",
                "evidence_note": "Repository README states every deck was produced end-to-end by "
                                 "Prezka AI from a single text prompt; prompt recorded. Vendor "
                                 "showcase, not an independent evaluation.",
                "ai_tool": "Prezka AI",
                "source_page_url": AWESOME_PAGE,
                "file_url": AWESOME_RAW + local,
                "format": kind.upper(),
                "language": "en",
                "licence": "cc0-1.0",
                "licence_url": LICENCE_URLS["cc0-1.0"],
                "collected_at": collected,
                "access_status": "metadata only; file URL pinned to commit",
                "remarks": f"prompt={clean(e.get('prompt'))[:400]}",
            })


def add_benchmark(builder: ManifestBuilder, collected: str) -> None:
    text = fetch_bytes(BENCH_BASE + "data/mobility_2035.csv").decode("utf-8")
    for row in csv.DictReader(io.StringIO(text)):
        fixture = clean(row.get("fixture_file"))
        tool = clean(row.get("tool"))
        baseline = "baseline" in fixture or "baseline" in tool.lower()
        builder.add({
            "record_id": f"AIX-PEI-{clean(row.get('slug')) or tool.lower()}",
            "dataset": "OOXML PowerPoint editability benchmark 2026",
            "source_record_id": clean(row.get("slug")),
            "title": f"{clean(row.get('task'))} deck — {tool}",
            "organization": "best-ai-presentation-makers (benchmark publisher)",
            "category": "Same-brief comparison",
            "subcategory": clean(row.get("task")),
            "provenance_class": "Unknown" if baseline else "AI-generated verified",
            "evidence_level": "none" if baseline else "declared by benchmark publisher",
            "evidence_note": ("Baseline template, origin not stated." if baseline else
                              f"Benchmark states the deck was exported from {clean(row.get('surface'))} "
                              f"on {clean(row.get('tested_on'))}; publisher ranks AI tools "
                              "(possible conflict of interest)."),
            "ai_tool": "" if baseline else clean(row.get("surface")) or tool,
            "date_created": clean(row.get("tested_on")),
            "source_page_url": f"https://huggingface.co/datasets/{BENCH_REPO}",
            "file_url": BENCH_BASE + fixture if fixture else "",
            "format": "PPTX",
            "slide_count": clean(row.get("slides")),
            "language": "en",
            "licence": "mit (dataset card)",
            "file_size_bytes": clean(row.get("file_size_bytes")),
            "checksum": f"sha256:{clean(row.get('public_fixture_sha256'))}"
                        if row.get("public_fixture_sha256") else "",
            "collected_at": collected,
            "access_status": "metadata only; file URL pinned to revision",
            "remarks": f"generator_application={clean(row.get('generator_application'))}; "
                       f"pei_score={clean(row.get('pei_score'))}",
        })


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--output", default=str(OUTPUT))
    args = parser.parse_args()
    builder = ManifestBuilder("AI-generated examples", dedupe_keys=["file_url", "checksum"])
    collected = today()
    add_awesome(builder, collected)
    add_benchmark(builder, collected)
    path = builder.write(Path(args.output))
    print(builder.report())
    print(f"wrote {path}")


if __name__ == "__main__":
    main()
