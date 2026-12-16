# Human vs AI Presentations

A curated research library for studying the differences between human-designed and AI-generated presentations.

The goal is to build a traceable collection of presentation examples, slide decks and design references, then compare storytelling, visual hierarchy, typography, composition and clarity.

## Current catalogue

- **Curated catalogue**: 89 rows in [catalogue/references.csv](catalogue/references.csv) (recounted 2026-12-16).
- **Large-dataset manifests**: 890,532 presentation-file references in [catalogue/manifests/](catalogue/manifests/), metadata only (see the [quality report](catalogue/QUALITY_REPORT.md) for current figures):
  - Zenodo API, resource_type=presentation: 102,062 records (6,600 also in Zenodo10K);
  - DataCite presentation DOIs outside Zenodo/Figshare: 249,088 (institutional repositories);
  - cdnpdf educational presentations, parts 1+2: 202,040 (provenance Unknown);
  - znanio.ru educational presentations, parts 1+2: 140,628 (3,653 duplicate files merged);
  - Figshare presentations: 56,295;
  - Internet Archive items with PowerPoint files: 22,225;
  - HAL lectures and conference presentation documents: 5,738;
  - PPTAgent / Zenodo10K: 10,393 (10,448 source rows, 55 duplicates merged);
  - Datacluster human sample + SlidesBench: 996;
  - AI-generated examples with documented origin: 67 files (Prezka AI showcase, same-brief benchmark of ChatGPT, Claude, Copilot, Canva AI, Manus, Slaide);
  - Sinabis 100K: 101,000 **synthetic** decks, kept separate.
- No PPTX file is stored in Git (the corpora total several hundred GB). Each row keeps the original URL, licence and checksum so files can be fetched on demand.

See the [quality report](catalogue/QUALITY_REPORT.md), [datasets registry](catalogue/datasets_registry.csv), [data dictionary](catalogue/DATA_DICTIONARY.md) and [source collections](catalogue/SOURCE_COLLECTIONS.md).

### Regenerate

```bash
python -m pip install -r requirements.txt
python scripts/import_zenodo10k_manifest.py
python scripts/import_cdnpdf_manifest.py
python scripts/import_sinabis_manifest.py
python scripts/import_zenodo_presentations.py   # ~2-3 h, rate-limited API
python scripts/import_znanio_manifest.py
python scripts/import_ai_examples.py
python scripts/import_hf_file_lists.py
python scripts/import_figshare_presentations.py
python scripts/import_hal_presentations.py
python scripts/import_internet_archive_powerpoint.py
python scripts/import_datacite_presentations.py
python scripts/build_reports.py
python -m unittest discover -s tests
```

## Repository structure

- `01_HUMAN_PRESENTATIONS/` — human-designed decks, organized by Business, Academic, Scientific, Startup_Pitch, Marketing, Corporate, Minimalist and Creative.
- `02_AI_PRESENTATIONS/` — AI-generated decks, organized by ChatGPT, Gamma, Canva_AI, Beautiful_AI and Other_Tools. The Other_Tools index links individual AI-generated PDF/PPTX examples.
- `03_CANVA_REFERENCES/` — Canva inspiration and template references. Copyrighted templates are linked, not redistributed.
- `04_COMPARATIVE_ANALYSIS/` — [analysis worksheet](04_COMPARATIVE_ANALYSIS/ANALYSIS_TEMPLATE.md) and [research methodology](04_COMPARATIVE_ANALYSIS/METHODOLOGY.md).
- `05_DESIGN_PRINCIPLES/` — reusable design principles.
- `catalogue/` — central catalogue, [source collections directory](catalogue/SOURCE_COLLECTIONS.md), and generated large-dataset manifests.
- `tests/` — unit tests for the importers and checks on committed manifests.
- `scripts/` — reproducible tools for importing external presentation metadata without mirroring large binary collections.

## Collection principles

1. Prefer original creator pages and official repositories.
2. Record source, author, date (when known), file format and licence.
3. Store only files that may legally be redistributed. Otherwise, keep a reference link and description.
4. Preserve attribution, watermarks and licence notices.
5. Distinguish verified facts from design observations.
6. Do not classify a deck as AI-generated unless its origin is stated or reliably verified.

## What to study

Narrative structure, composition, typography, colour, spacing, alignment, charts, image selection, information density, originality and audience relevance.

See [CONTRIBUTING.md](CONTRIBUTING.md) for adding references.
