# Quality report

Generated 2026-12-16 by `python scripts/build_reports.py` from the files in `catalogue/`. Counts are file references (one row = one presentation file), not slides, unless labelled otherwise.

## Totals

- Curated catalogue (`references.csv`): **89** rows (individual decks and index pages mixed; see Category).
- Large-dataset manifests: **890,532** unique file references.
- PPTX/PDF files downloaded into the repository: **0** (metadata only).

| Curated category | Count |
|---|---:|
| AI | 43 |
| Human | 41 |
| Canva reference | 5 |

| Manifest dataset | Count |
|---|---:|
| DataCite presentation DOIs (excl. Zenodo, Figshare) | 249,088 |
| cdnpdf presentations parts 1+2 | 202,040 |
| znanio.ru presentations parts 1+2 | 140,628 |
| Zenodo presentations (resource_type=presentation) | 102,062 |
| Sinabis 100K synthetic PPTX | 101,000 |
| Figshare presentations | 56,295 |
| Internet Archive items with PowerPoint files | 22,225 |
| PPTAgent / Zenodo10K | 10,393 |
| HAL lectures + conference presentations | 5,738 |
| Datacluster sample + SlidesBench | 996 |
| AI-generated examples (documented origin) | 67 |

| Provenance class (all manifests) | Count |
|---|---:|
| Unknown | 422,780 |
| Human probable | 366,686 |
| Synthetic | 101,000 |
| AI-generated verified | 66 |

## Cross-dataset overlap

- Zenodo records present in both Zenodo10K and the Zenodo API harvest: 6,600 (Zenodo10K records: 8,794). Rows stay in both manifests (file-level vs record-level); join on `source_record_id`.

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

### Zenodo presentations (resource_type=presentation)

- Manifest rows (after deduplication): **102,062**
- Declared by source: 102,121 records in API search (2026-12-16)
- Rows with a file URL: 99,490
- Rows with a known licence: 100,212
- Rows with creator: 102,062
- Slides counted (where the source gives them): n/a
- PPTX files downloaded and verified: 0

| Provenance class | Count |
|---|---:|
| Unknown | 63,057 |
| Human probable | 39,005 |

| Year created | Count |
|---|---:|
| 2026 | 22,343 |
| 2025 | 17,358 |
| 2024 | 12,369 |
| 2023 | 10,347 |
| 2022 | 9,458 |
| 2021 | 7,627 |
| 2019 | 5,951 |
| 2020 | 5,264 |
| 2018 | 3,362 |
| 2017 | 2,192 |
| 2016 | 1,442 |
| 2015 | 1,001 |
| 2014 | 610 |
| 2013 | 463 |
| 2008 | 432 |

| Language | Count |
|---|---:|
| (empty) | 57,337 |
| eng | 31,101 |
| deu | 3,348 |
| spa | 3,083 |
| por | 1,664 |
| fra | 1,165 |
| ita | 897 |
| ind | 409 |
| ces | 274 |
| rus | 251 |

Empty fields: organization (23,193), ai_tool (102,062), file_url (2,572), format (2,643), slide_count (102,062), language (57,337), licence (1,850), licence_url (4,210), doi (148), file_size_bytes (2,572), checksum (2,572)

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

### Figshare presentations

- Manifest rows (after deduplication): **56,295**
- Declared by source: not stated by API
- Rows with a file URL: 0
- Rows with a known licence: 0
- Rows with creator: 0
- Slides counted (where the source gives them): n/a
- PPTX files downloaded and verified: 0

| Provenance class | Count |
|---|---:|
| Human probable | 34,230 |
| Unknown | 22,065 |

| Year created | Count |
|---|---:|
| 2023 | 7,778 |
| 2021 | 6,109 |
| 2022 | 5,716 |
| 2020 | 5,413 |
| 2026 | 4,909 |
| 2024 | 4,794 |
| 2018 | 4,405 |
| 2019 | 4,295 |
| 2025 | 4,053 |
| 2017 | 3,217 |
| 2016 | 2,481 |
| 2015 | 1,449 |
| 2014 | 895 |
| 2013 | 636 |
| 2012 | 68 |

Empty fields: creator (56,295), organization (56,295), ai_tool (56,295), file_url (56,295), format (56,295), slide_count (56,295), language (56,295), licence (56,295), licence_url (56,295), doi (3,991), file_size_bytes (56,295), checksum (56,295)

### HAL lectures + conference presentations

- Manifest rows (after deduplication): **5,738**
- Declared by source: 4,894 LECTURE + 844 PRESCONF with file
- Rows with a file URL: 5,738
- Rows with a known licence: 5,738
- Rows with creator: 5,737
- Slides counted (where the source gives them): n/a
- PPTX files downloaded and verified: 0

| Provenance class | Count |
|---|---:|
| Human probable | 4,058 |
| Unknown | 1,680 |

| Year created | Count |
|---|---:|
| 2024 | 507 |
| 2025 | 451 |
| 2023 | 443 |
| 2022 | 374 |
| 2020 | 351 |
| 2021 | 345 |
| 2018 | 311 |
| 2019 | 298 |
| 2026 | 256 |
| 2017 | 240 |
| 2016 | 238 |
| 2010 | 224 |
| 2015 | 200 |
| 2014 | 199 |
| 2013 | 198 |

| Language | Count |
|---|---:|
| fr | 3,071 |
| en | 2,572 |
| es | 29 |
| de | 21 |
| pt | 18 |
| it | 16 |
| ru | 4 |
| zh | 2 |
| ja | 2 |
| fa | 1 |

Empty fields: creator (1), organization (5), ai_tool (5,738), slide_count (5,738), doi (5,579), file_size_bytes (5,738), checksum (5,738)

### Internet Archive items with PowerPoint files

- Manifest rows (after deduplication): **22,225**
- Declared by source: 22,225 items (advancedsearch numFound)
- Rows with a file URL: 0
- Rows with a known licence: 3,786
- Rows with creator: 9,260
- Slides counted (where the source gives them): n/a
- PPTX files downloaded and verified: 0

| Provenance class | Count |
|---|---:|
| Human probable | 13,579 |
| Unknown | 8,646 |

| Year created | Count |
|---|---:|
| 2026 | 653 |
| 2025 | 487 |
| 2024 | 457 |
| 2019 | 416 |
| 2017 | 410 |
| 2023 | 398 |
| 2015 | 381 |
| 2021 | 381 |
| 2016 | 358 |
| 2018 | 358 |
| 2014 | 300 |
| 2020 | 292 |
| 2022 | 262 |
| 2013 | 258 |
| 2011 | 150 |

| Language | Count |
|---|---:|
| (empty) | 11,514 |
| eng | 4,219 |
| English | 2,007 |
| spa | 656 |
| Arabic | 551 |
| Spanish | 301 |
| ara | 212 |
| ind | 179 |
| baq | 177 |
| fre | 136 |

Empty fields: creator (12,965), organization (22,225), ai_tool (22,225), date_created (15,725), file_url (22,225), slide_count (22,225), language (11,514), licence_url (18,439), doi (22,225), file_size_bytes (22,225), checksum (22,225)

### DataCite presentation DOIs (excl. Zenodo, Figshare)

- Manifest rows (after deduplication): **249,088**
- Declared by source: 249,088 DOIs (532,059 incl. Zenodo/Figshare)
- Rows with a file URL: 0
- Rows with a known licence: 24,459
- Rows with creator: 249,025
- Slides counted (where the source gives them): n/a
- PPTX files downloaded and verified: 0

| Provenance class | Count |
|---|---:|
| Human probable | 144,638 |
| Unknown | 104,450 |

| Year created | Count |
|---|---:|
| 2024 | 23,909 |
| 2019 | 23,032 |
| 2025 | 22,501 |
| 2020 | 22,454 |
| 2021 | 21,635 |
| 2023 | 21,223 |
| 2018 | 20,761 |
| 2017 | 18,938 |
| 2026 | 18,909 |
| 2022 | 17,893 |
| 2016 | 10,859 |
| 2015 | 4,961 |
| 2014 | 3,498 |
| 2013 | 2,800 |
| 2012 | 2,255 |

| Language | Count |
|---|---:|
| en | 114,242 |
| (empty) | 86,813 |
| es | 13,168 |
| de | 9,894 |
| pt | 5,626 |
| fr | 4,658 |
| ca | 2,873 |
| id | 2,360 |
| ms | 1,980 |
| it | 1,090 |

Empty fields: creator (63), ai_tool (249,088), date_created (5), source_page_url (43), file_url (249,088), format (248,230), slide_count (249,088), language (86,813), licence (115), licence_url (224,536), file_size_bytes (249,088), checksum (249,088)

## Method and limits

- Deduplication: Zenodo10K on file URL and source checksum; cdnpdf on page URL and download URL; Sinabis on source idx. Merged duplicates are counted above in the importer output, not kept as rows.
- Checksums are those published by the source (Zenodo md5); no SHA-256 was computed because no file was downloaded.
- Links were not checked one by one (300k+ requests); `access_status` says "metadata only".
- "Human probable" in Zenodo10K rests only on upload date before 2022-11-30: a weak indicator, never a verification.
- cdnpdf rows have no author, date or per-item licence: all "Unknown".
- Sinabis rows are synthetic and must stay out of human/AI comparisons.
- AI examples are vendor or benchmark-publisher declarations, not independent verification; they are few compared with human candidates.
- "Human probable" for Zenodo API and znanio rows uses the same date heuristic.
