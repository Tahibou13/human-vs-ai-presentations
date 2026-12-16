# Quality report

Generated 2026-12-16 by `python scripts/build_reports.py` from the files in `catalogue/`. Counts are file references (one row = one presentation file), not slides, unless labelled otherwise.

## Totals

- Curated catalogue (`references.csv`): **89** rows (individual decks and index pages mixed; see Category).
- Large-dataset manifests: **455,124** unique file references.
- PPTX/PDF files downloaded into the repository: **0** (metadata only).

| Curated category | Count |
|---|---:|
| AI | 43 |
| Human | 41 |
| Canva reference | 5 |

| Manifest dataset | Count |
|---|---:|
| cdnpdf presentations parts 1+2 | 202,040 |
| znanio.ru presentations parts 1+2 | 140,628 |
| Sinabis 100K synthetic PPTX | 101,000 |
| PPTAgent / Zenodo10K | 10,393 |
| Datacluster sample + SlidesBench | 996 |
| AI-generated examples (documented origin) | 67 |

| Provenance class (all manifests) | Count |
|---|---:|
| Unknown | 222,882 |
| Human probable | 131,176 |
| Synthetic | 101,000 |
| AI-generated verified | 66 |

## Per dataset

### PPTAgent / Zenodo10K

- Manifest rows (after deduplication): **10,393**
- Declared by source: 10,448 PPTX (~242 GB)
- Rows with a file URL: 10,393
- Rows with a known licence: 10,393
- Rows with creator: 0
- Slides counted (where the source gives them): n/a
- PPTX files downloaded and verified: 0

| Provenance class | Count |
|---|---:|
| Human probable | 5,905 |
| Unknown | 4,488 |

| Year created | Count |
|---|---:|
| 2023 | 2,461 |
| 2024 | 1,851 |
| 2022 | 1,808 |
| 2020 | 1,561 |
| 2021 | 1,464 |
| 2019 | 866 |
| 2018 | 382 |

Empty fields: creator (10,393), organization (10,393), ai_tool (10,393), slide_count (10,393), language (10,393), licence_url (334)

### cdnpdf presentations parts 1+2

- Manifest rows (after deduplication): **202,040**
- Declared by source: 101,022 (part 1) + 100,978 (part 2)
- Rows with a file URL: 202,040
- Rows with a known licence: 0
- Rows with creator: 0
- Slides counted (where the source gives them): n/a
- PPTX files downloaded and verified: 0

| Provenance class | Count |
|---|---:|
| Unknown | 202,040 |

Empty fields: creator (202,040), organization (202,040), ai_tool (202,040), date_created (202,040), slide_count (202,040), language (202,040), licence_url (202,040), doi (202,040), file_size_bytes (202,040), checksum (202,040)

### Sinabis 100K synthetic PPTX

- Manifest rows (after deduplication): **101,000**
- Declared by source: 101,000 PPTX (8.54 GB zip)
- Rows with a file URL: 0
- Rows with a known licence: 101,000
- Rows with creator: 0
- Slides counted (where the source gives them): 1847284
- PPTX files downloaded and verified: 0

| Provenance class | Count |
|---|---:|
| Synthetic | 101,000 |

| Language | Count |
|---|---:|
| en | 82,133 |
| ja | 4,915 |
| zh | 4,755 |
| de | 1,732 |
| pt | 854 |
| es | 807 |
| it | 634 |
| fr | 598 |
| sv | 514 |
| pl | 424 |

Empty fields: creator (101,000), date_created (101,000), file_url (101,000), doi (101,000), checksum (101,000)

### znanio.ru presentations parts 1+2

- Manifest rows (after deduplication): **140,628**
- Declared by source: 144,280 PPTX
- Rows with a file URL: 140,628
- Rows with a known licence: 0
- Rows with creator: 0
- Slides counted (where the source gives them): n/a
- PPTX files downloaded and verified: 0

| Provenance class | Count |
|---|---:|
| Human probable | 125,248 |
| Unknown | 15,380 |

| Year created | Count |
|---|---:|
| 2017 | 36,091 |
| 2018 | 33,115 |
| 2020 | 24,077 |
| 2019 | 12,118 |
| 2021 | 11,787 |
| 2022 | 9,617 |
| 2023 | 7,687 |
| 2024 | 6,136 |

Empty fields: creator (140,628), organization (140,628), ai_tool (140,628), slide_count (140,628), language (140,628), licence_url (140,628), doi (140,628), file_size_bytes (140,628), checksum (140,628)

### AI-generated examples (documented origin)

- Manifest rows (after deduplication): **67**
- Declared by source: 30 Prezka decks (PDF+PPTX) + 7 benchmark decks
- Rows with a file URL: 67
- Rows with a known licence: 67
- Rows with creator: 0
- Slides counted (where the source gives them): 66
- PPTX files downloaded and verified: 0

| Provenance class | Count |
|---|---:|
| AI-generated verified | 66 |
| Unknown | 1 |

| Year created | Count |
|---|---:|
| 2026 | 7 |

| Language | Count |
|---|---:|
| en | 67 |

Empty fields: creator (67), ai_tool (1), date_created (60), slide_count (60), licence_url (7), doi (67), file_size_bytes (60), checksum (60)

### Datacluster sample + SlidesBench

- Manifest rows (after deduplication): **996**
- Declared by source: 23 + 976 files
- Rows with a file URL: 996
- Rows with a known licence: 996
- Rows with creator: 0
- Slides counted (where the source gives them): n/a
- PPTX files downloaded and verified: 0

| Provenance class | Count |
|---|---:|
| Unknown | 973 |
| Human probable | 23 |

Empty fields: creator (996), organization (996), ai_tool (996), date_created (996), slide_count (996), language (996), licence_url (973), doi (996), checksum (41), remarks (996)

## Method and limits

- Deduplication: Zenodo10K on file URL and source checksum; cdnpdf on page URL and download URL; Sinabis on source idx. Merged duplicates are counted above in the importer output, not kept as rows.
- Checksums are those published by the source (Zenodo md5); no SHA-256 was computed because no file was downloaded.
- Links were not checked one by one (300k+ requests); `access_status` says "metadata only".
- "Human probable" in Zenodo10K rests only on upload date before 2022-11-30: a weak indicator, never a verification.
- cdnpdf rows have no author, date or per-item licence: all "Unknown".
- Sinabis rows are synthetic and must stay out of human/AI comparisons.
- AI examples are vendor or benchmark-publisher declarations, not independent verification; they are few compared with human candidates.
- "Human probable" for Zenodo API and znanio rows uses the same date heuristic.
