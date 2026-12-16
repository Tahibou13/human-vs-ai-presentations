# Source collections and discovery portals

This file lists large collections that can be searched for additional presentation examples. An index entry is not the same as an individually reviewed slide deck; add each useful deck as its own catalogue row after checking the source.

## Human-designed and institutional sources

- [SlideDeck Co library](https://slidedeck.co/library/) — public decks from real companies, conference talks, education, investor, reporting, sales and strategy.
- [SlideScience consulting presentations](https://slidescience.co/consulting-presentations/) — 500+ consulting presentations from major firms.
- [SlideScience McKinsey collection](https://slidescience.co/mckinsey-presentations/) — 200+ public McKinsey presentations.
- [Slideworks consulting deck library](https://slideworks.io/resources/750-real-consulting-presentations-from-mckinsey-deloitte-ey-and-more) — 750+ consulting decks.
- [OCOR McKinsey presentation list](https://ocor.ai/blog/mckinsey-slides-download) — public McKinsey decks and source links.
- [Slidebrary](https://slidebrary.cc/) — visual archive of selected corporate and investor decks.
- [Deck.Gallery](https://deck.gallery/) — presentation decks, brand guidelines, reports, talks and portfolios.
- [MIT OpenCourseWare](https://ocw.mit.edu/) — lecture notes and slide materials across disciplines.
- [NASA Technical Reports Server](https://ntrs.nasa.gov/) — public scientific and technical materials; search for meeting and conference presentations.
- [NASA GISS seminar archive](https://www.giss.nasa.gov/events/lunch/) — year-by-year seminar presentation archive.
- [United Nations conference media guide](https://research.un.org/conferences/media) — speaker presentations; the page states CC BY-NC-ND 4.0 for the listed conference presentations.
- [World Bank Documents & Reports](https://documents.worldbank.org/en/publication/documents-reports) — official public repository; search for presentations and training material.
- [World Bank Public Documents](https://thedocs.worldbank.org/content/publication/pubdocs/en.html) — includes public conference and training materials.
- [World Bank Open Knowledge Repository](https://openknowledge.worldbank.org/) — official open-access knowledge repository.
- [Library of Congress: 1,000 government PowerPoints](https://blogs.loc.gov/thesignal/2019/11/in-the-librarys-web-archives-1000-u-s-government-powerpoint-slide-decks/) — sampled government slide deck dataset.
- [OSF dataset record](https://osf.io/y3azm) — research dataset describing archived US government PowerPoints.
- [GLAM Workbench PowerPoint exploration](https://glam-workbench.github.io/web-archives/exploring-powerpoints/) — reproducible workflow for finding presentations in web archives.
- [University of Münster OER IT Systems](https://oer.gitlab.io/oer-courses/it-systems/) — open educational slide resources.

## AI-generated examples and research

- [Awesome AI Generated Presentations](https://github.com/scraperai/awesome-presentations) — individual AI-generated decks with prompts, previews, PDF and PPTX; source states CC BY 4.0 for the initial decks.
- [SlideAudit research dataset](https://pmc.ncbi.nlm.nih.gov/articles/PMC13227769/) — research on slide-design flaw evaluation and a dataset of 2,400 slides from public and AI-generated sources.
- [Gamma presentation examples](https://gamma.app/products/presentations) — official product examples; use as vendor-origin evidence, not independent evaluation.

## Licence and attribution rules

- A public link does not automatically grant permission to copy or redistribute a deck.
- Store a local PDF/PPTX only when its licence or the owner's permission clearly allows it.
- Keep creator, source URL, publication date and licence with every item.
- Treat company decks, commercial templates and conference slides as copyrighted unless an explicit licence says otherwise.
- For CC BY material, retain attribution, licence reference and indicate modifications.
- For CC BY-NC-ND material, do not make derivatives or use commercially.
- Never remove logos, author credits, watermarks or notices.

## Large downloadable and research-scale datasets

These datasets make a collection of thousands possible, but they are not interchangeable. Keep human-created, AI-generated, synthetic and mixed-provenance material in separate groups.

- [PPTAgent / Zenodo10K on Hugging Face](https://huggingface.co/datasets/Forceless/Zenodo10K) — 10,448 PPTX files (about 242 GB). The dataset card describes the files as distributed under compliant licences; validate the manifest and individual licence metadata.
- [Visual Index of Teaching Slides — Zenodo](https://zenodo.org/records/23453562) — 15,364 slides from 77 Zenodo communities and 410 authors. The record says it includes only PPTX source decks shared under permissive licences and preserves DOI, filename, authors and licence metadata.
- [CDNPDF educational presentations, Part 1](https://huggingface.co/datasets/nyuuzyou/cdnpdf-presentations-part1) — 101,025 presentations with PPTX files and metadata, primarily Russian-language. Dataset card declares CC0; validate underlying source provenance and item rights before redistribution.
- [Slide Gestalt research paper](https://www.yihaopeng.tw/pdf/CHI23_Slide_Gestalt.pdf) — research describes a corpus of 121,000+ publicly shared Google Slides decks. Treat this as a research-scale corpus description, not as a direct bulk-download link.
- [Datacluster multi-domain human PPTX sample](https://huggingface.co/datasets/Dataclusterlabspvtltd/multi-domain-powerpoint-presentation-dataset) — 23 explicitly human-created sample decks across business, academic and marketing topics.
- [Internet Archive PowerPoint metadata index](https://www.pandorlabs.com/datasets/internet-archive-powerpoint-files) — a commercial index listing 4,173 items; only a 100-row sample is free. Not a free deck download collection; each item has its own rights and provenance.
- [Sinabis 100K synthetic PPTX](https://huggingface.co/datasets/sinabis-group/sinabis-100k-synthetic-pptx) — 101,000 synthetic decks. This belongs in the AI/synthetic category, not the human-designed collection.
- [SlideAudit](https://pmc.ncbi.nlm.nih.gov/articles/PMC13227769/) — 2,400-slide mixed benchmark combining public government and Google Slides material with Gemini-generated/augmented slides. Keep the provenance distinctions when using it.

## Scaling policy

Do not blindly import every file into this Git repository. Large corpora can be tens or hundreds of gigabytes and may have item-specific licences. Keep source manifests, metadata, checksums and provenance in this repository; link to original dataset hosting for large binary files. Download selected examples only when the licence permits it. Never mix synthetic AI decks with human-created decks in the same category.

## Reproducible bulk metadata import

Importers (metadata only, no PPTX download), verified against the real source schemas on 2026-12-16:

| Script | Output | Rows |
|---|---|---:|
| `scripts/import_zenodo10k_manifest.py` | `manifests/zenodo10k.csv.gz` | 10,393 |
| `scripts/import_cdnpdf_manifest.py` | `manifests/cdnpdf.csv.gz` | 202,040 |
| `scripts/import_sinabis_manifest.py` | `manifests/sinabis_synthetic.csv.gz` | 101,000 |

Then `scripts/build_reports.py` regenerates `datasets_registry.csv` and `QUALITY_REPORT.md`. Columns and provenance rules: `DATA_DICTIONARY.md`.

The Zenodo10K source schema matched the original script's assumptions (filename, size, url, license, title, created, updated, doi, checksum). Its 10,448 rows contain 55 duplicate files (same URL or checksum), merged in the manifest.

The 15,364-slide Zenodo Visual Index is slide-level and remains unimported, to avoid mixing slides with decks.
