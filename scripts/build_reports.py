#!/usr/bin/env python3
"""Regenerate catalogue/datasets_registry.csv and catalogue/QUALITY_REPORT.md.

Reads only files already in the repository (manifests + references.csv); no network.
Run: python scripts/build_reports.py
"""
from __future__ import annotations

import csv
import datetime as dt
from collections import Counter
from pathlib import Path

from manifest_common import COLUMNS, MANIFEST_DIR, ROOT, read_manifest

CATALOGUE = ROOT / "catalogue"
REGISTRY = CATALOGUE / "datasets_registry.csv"
REPORT = CATALOGUE / "QUALITY_REPORT.md"

# Declared figures come from dataset cards (checked 2026-12-16); measured figures
# are computed below. "downloaded" counts PPTX files stored/verified locally: 0.
DATASETS = [
    {"manifest": "zenodo10k.csv.gz", "dataset": "PPTAgent / Zenodo10K",
     "url": "https://huggingface.co/datasets/Forceless/Zenodo10K",
     "declared": "10,448 PPTX (~242 GB)", "licence": "per-item (Zenodo record licences)",
     "script": "scripts/import_zenodo10k_manifest.py"},
    {"manifest": "cdnpdf.csv.gz", "dataset": "cdnpdf presentations parts 1+2",
     "url": "https://huggingface.co/datasets/nyuuzyou/cdnpdf-presentations-part1",
     "declared": "101,022 (part 1) + 100,978 (part 2)",
     "licence": "dataset card: CC0; item rights unverified",
     "script": "scripts/import_cdnpdf_manifest.py"},
    {"manifest": "sinabis_synthetic.csv.gz", "dataset": "Sinabis 100K synthetic PPTX",
     "url": "https://huggingface.co/datasets/sinabis-group/sinabis-100k-synthetic-pptx",
     "declared": "101,000 PPTX (8.54 GB zip)", "licence": "cc-by-4.0",
     "script": "scripts/import_sinabis_manifest.py"},
    {"manifest": "zenodo_presentations.csv.gz",
     "dataset": "Zenodo presentations (resource_type=presentation)",
     "url": "https://zenodo.org/search?f=resource_type%3Apresentation",
     "declared": "102,121 records in API search (2026-12-16)",
     "licence": "per-record (Zenodo metadata)",
     "script": "scripts/import_zenodo_presentations.py"},
    {"manifest": "znanio.csv.gz", "dataset": "znanio.ru presentations parts 1+2",
     "url": "https://huggingface.co/datasets/nyuuzyou/znanio-presentations-part1",
     "declared": "144,280 PPTX", "licence": "dataset card: CC0; item rights unverified",
     "script": "scripts/import_znanio_manifest.py"},
    {"manifest": "ai_examples.csv.gz", "dataset": "AI-generated examples (documented origin)",
     "url": "https://github.com/scraperai/awesome-presentations",
     "declared": "30 Prezka decks (PDF+PPTX) + 7 benchmark decks",
     "licence": "cc0-1.0 / mit", "script": "scripts/import_ai_examples.py"},
    {"manifest": "hf_file_lists.csv.gz", "dataset": "Datacluster sample + SlidesBench",
     "url": "https://huggingface.co/datasets/F171636/SlidesBench",
     "declared": "23 + 976 files", "licence": "cc-by-4.0 / apache-2.0 tag",
     "script": "scripts/import_hf_file_lists.py"},
    {"manifest": "figshare_presentations.csv.gz", "dataset": "Figshare presentations",
     "url": "https://figshare.com/search?itemTypes=7", "declared": "not stated by API",
     "licence": "per item (not fetched)", "script": "scripts/import_figshare_presentations.py"},
    {"manifest": "hal_presentations.csv.gz", "dataset": "HAL lectures + conference presentations",
     "url": "https://hal.science/", "declared": "4,894 LECTURE + 844 PRESCONF with file",
     "licence": "per record", "script": "scripts/import_hal_presentations.py"},
    {"manifest": "internet_archive_powerpoint.csv.gz",
     "dataset": "Internet Archive items with PowerPoint files",
     "url": "https://archive.org/search?query=format%3A%28PowerPoint%29",
     "declared": "22,225 items (advancedsearch numFound)", "licence": "per item, mostly empty",
     "script": "scripts/import_internet_archive_powerpoint.py"},
    {"manifest": "datacite_presentations.csv.gz",
     "dataset": "DataCite presentation DOIs (excl. Zenodo, Figshare)",
     "url": "https://api.datacite.org/dois?query=types.resourceType:Presentation",
     "declared": "249,088 DOIs (532,059 incl. Zenodo/Figshare)", "licence": "per DOI",
     "script": "scripts/import_datacite_presentations.py"},
]
NOT_IMPORTED = [
    ("Visual Index of Teaching Slides", "https://zenodo.org/records/23453562",
     "15,364 slides (not decks)", "cc-by-4.0",
     "Slide-level index inside a 2.1 GB data.zip; not imported to avoid mixing slides with decks."),
    ("SlideAudit", "https://pmc.ncbi.nlm.nih.gov/articles/PMC13227769/",
     "2,400 slides (mixed human/AI)", "see paper", "No bulk metadata file located; not imported."),
    ("Slide Gestalt corpus", "https://www.yihaopeng.tw/pdf/CHI23_Slide_Gestalt.pdf",
     "121,000+ Google Slides decks", "n/a", "Described in a paper; no public bulk download."),
    ("zenodo-presentations-open (davanstrien)",
     "https://huggingface.co/datasets/davanstrien/zenodo-presentations-open",
     "663,949 page images", "per record", "Page-level images of Zenodo PDFs; records covered by "
     "the Zenodo API harvest instead."),
    ("TIB AV-Portal slides / DreamStruct / academic-conference-slides",
     "https://huggingface.co/datasets/gigant/tib_slides", "16k-56k slide images", "varies",
     "Slide images without per-deck source URLs; not presentation-file references."),
    ("Sinabis 1M synthetic PPTX",
     "https://huggingface.co/datasets/sinabis-group/sinabis-1m-synthetic-pptx",
     "1,000,000 synthetic decks", "cc-by-4.0",
     "Superset of the imported 100K edition; skipped to keep the repository light."),
]


def table(counter: Counter, header: str, top: int | None = None) -> list[str]:
    lines = [f"| {header} | Count |", "|---|---:|"]
    for key, value in counter.most_common(top):
        lines.append(f"| {key or '(empty)'} | {value:,} |")
    return lines


def main() -> None:
    registry_rows, lines = [], []
    totals_prov, totals_dataset = Counter(), Counter()
    per_dataset_sections = []
    total = 0
    for meta in DATASETS:
        path = MANIFEST_DIR / meta["manifest"]
        if not path.exists():
            print(f"missing manifest {path}; run {meta['script']}")
            continue
        rows = read_manifest(path)
        total += len(rows)
        prov = Counter(r["provenance_class"] for r in rows)
        totals_prov.update(prov)
        totals_dataset[meta["dataset"]] = len(rows)
        missing = {c: sum(1 for r in rows if not r[c]) for c in COLUMNS}
        years = Counter((r["date_created"] or "")[:4] for r in rows)
        registry_rows.append({
            "dataset": meta["dataset"], "dataset_url": meta["url"],
            "declared_count": meta["declared"],
            "manifest_rows_unique": len(rows),
            "rows_with_file_url": sum(1 for r in rows if r["file_url"]),
            "rows_with_licence": sum(1 for r in rows if r["licence"] and not r["licence"].startswith("unknown")),
            "files_downloaded_verified": 0,
            "slides_total": sum(int(r["slide_count"]) for r in rows if r["slide_count"].isdigit()) or "",
            "licence": meta["licence"], "manifest": f"catalogue/manifests/{meta['manifest']}",
            "import_script": meta["script"], "status": "imported (metadata only)",
        })
        sec = [f"### {meta['dataset']}", "",
               f"- Manifest rows (after deduplication): **{len(rows):,}**",
               f"- Declared by source: {meta['declared']}",
               f"- Rows with a file URL: {registry_rows[-1]['rows_with_file_url']:,}",
               f"- Rows with a known licence: {registry_rows[-1]['rows_with_licence']:,}",
               f"- Rows with creator: {len(rows) - missing['creator']:,}",
               f"- Slides counted (where the source gives them): {registry_rows[-1]['slides_total'] or 'n/a'}",
               "- PPTX files downloaded and verified: 0", ""]
        sec += table(prov, "Provenance class") + [""]
        if any(years):
            sec += table(Counter({k: v for k, v in years.items() if k}), "Year created", 15) + [""]
        langs = Counter(r["language"] for r in rows)
        if len(langs) > 1 or "" not in langs:
            sec += table(langs, "Language", 10) + [""]
        empty = [f"{c} ({n:,})" for c, n in missing.items() if n]
        sec += ["Empty fields: " + (", ".join(empty) or "none"), ""]
        per_dataset_sections += sec
    for name, url, declared, licence, note in NOT_IMPORTED:
        registry_rows.append({"dataset": name, "dataset_url": url, "declared_count": declared,
                              "manifest_rows_unique": 0, "rows_with_file_url": 0,
                              "rows_with_licence": 0, "files_downloaded_verified": 0,
                              "slides_total": "", "licence": licence, "manifest": "",
                              "import_script": "", "status": f"not imported: {note}"})
    with open(REGISTRY, "w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(registry_rows[0]))
        writer.writeheader()
        writer.writerows(registry_rows)

    with open(CATALOGUE / "references.csv", encoding="utf-8", newline="") as handle:
        curated = list(csv.DictReader(handle))
    curated_cat = Counter(r["Category"] for r in curated)

    lines = ["# Quality report", "",
             f"Generated {dt.date.today().isoformat()} by `python scripts/build_reports.py` "
             "from the files in `catalogue/`. Counts are file references (one row = one "
             "presentation file), not slides, unless labelled otherwise.", "",
             "## Totals", "",
             f"- Curated catalogue (`references.csv`): **{len(curated)}** rows "
             "(individual decks and index pages mixed; see Category).",
             f"- Large-dataset manifests: **{total:,}** unique file references.",
             "- PPTX/PDF files downloaded into the repository: **0** (metadata only).", ""]
    lines += table(curated_cat, "Curated category") + [""]
    lines += table(totals_dataset, "Manifest dataset") + [""]
    lines += table(totals_prov, "Provenance class (all manifests)") + [""]
    z10k, zen = MANIFEST_DIR / "zenodo10k.csv.gz", MANIFEST_DIR / "zenodo_presentations.csv.gz"
    if z10k.exists() and zen.exists():
        a = {r["source_record_id"] for r in read_manifest(z10k)}
        b = {r["source_record_id"] for r in read_manifest(zen)}
        lines += ["## Cross-dataset overlap", "",
                  f"- Zenodo records present in both Zenodo10K and the Zenodo API harvest: "
                  f"{len(a & b):,} (Zenodo10K records: {len(a):,}). Rows stay in both manifests "
                  "(file-level vs record-level); join on `source_record_id`.", ""]
    lines += ["## Per dataset", ""] + per_dataset_sections
    lines += ["## Method and limits", "",
              "- Deduplication: Zenodo10K on file URL and source checksum; cdnpdf on page URL "
              "and download URL; Sinabis on source idx. Merged duplicates are counted above "
              "in the importer output, not kept as rows.",
              "- Checksums are those published by the source (Zenodo md5); no SHA-256 was "
              "computed because no file was downloaded.",
              "- Links were not checked one by one (300k+ requests); `access_status` says "
              "\"metadata only\".",
              "- \"Human probable\" in Zenodo10K rests only on upload date before 2022-11-30: "
              "a weak indicator, never a verification.",
              "- cdnpdf rows have no author, date or per-item licence: all \"Unknown\".",
              "- Sinabis rows are synthetic and must stay out of human/AI comparisons.",
              "- AI examples are vendor or benchmark-publisher declarations, not independent "
              "verification; they are few compared with human candidates.",
              "- \"Human probable\" for Zenodo API and znanio rows uses the same date heuristic.", ""]
    REPORT.write_text("\n".join(lines), encoding="utf-8")
    print(f"wrote {REGISTRY} and {REPORT}; manifest rows {total:,}")


if __name__ == "__main__":
    main()
