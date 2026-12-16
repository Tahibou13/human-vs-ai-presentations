"""Shared schema and helpers for large-dataset manifests.

Every importer writes the same columns (see catalogue/DATA_DICTIONARY.md) to a
gzip-compressed CSV under catalogue/manifests/. Missing values stay empty:
nothing is inferred or invented.
"""
from __future__ import annotations

import csv
import datetime as _dt
import gzip
import hashlib
import io
import urllib.request
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
MANIFEST_DIR = ROOT / "catalogue" / "manifests"

COLUMNS = [
    "record_id", "dataset", "source_record_id", "title", "creator", "organization",
    "category", "subcategory", "provenance_class", "evidence_level", "evidence_note",
    "ai_tool", "date_created", "source_page_url", "file_url", "format", "slide_count",
    "language", "licence", "licence_url", "doi", "file_size_bytes", "checksum",
    "collected_at", "access_status", "remarks",
]

PROVENANCE_CLASSES = {
    "Human verified", "Human probable", "AI-generated verified",
    "AI-assisted / mixed", "Synthetic", "Unknown",
}

LICENCE_URLS = {
    "cc0-1.0": "https://creativecommons.org/publicdomain/zero/1.0/",
    "cc-by-4.0": "https://creativecommons.org/licenses/by/4.0/",
    "cc-by-sa-4.0": "https://creativecommons.org/licenses/by-sa/4.0/",
    "cc-by-nc-4.0": "https://creativecommons.org/licenses/by-nc/4.0/",
    "cc-by-nc-sa-4.0": "https://creativecommons.org/licenses/by-nc-sa/4.0/",
    "cc-by-nd-4.0": "https://creativecommons.org/licenses/by-nd/4.0/",
    "cc-by-nc-nd-4.0": "https://creativecommons.org/licenses/by-nc-nd/4.0/",
    "cc-by-3.0": "https://creativecommons.org/licenses/by/3.0/",
}

USER_AGENT = "human-vs-ai-presentations-manifest-importer"


def today() -> str:
    return _dt.date.today().isoformat()


def clean(value) -> str:
    """Normalise a scalar to a stripped string; None/NaN become ''."""
    if value is None or (isinstance(value, float) and value != value):  # None / NaN
        return ""
    return " ".join(str(value).split())


def is_valid_url(url: str) -> bool:
    try:
        parsed = urlparse(url)
    except ValueError:
        return False
    return parsed.scheme in {"http", "https"} and bool(parsed.netloc)


def short_hash(text: str, n: int = 8) -> str:
    return hashlib.sha1(text.encode("utf-8")).hexdigest()[:n]


def fetch_bytes(url: str, timeout: int = 120) -> bytes:
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return response.read()


def require_columns(available, required, source: str) -> None:
    missing = [c for c in required if c not in available]
    if missing:
        raise SystemExit(f"{source}: unexpected schema, missing required columns {missing}; "
                         f"available: {sorted(available)}")


class ManifestBuilder:
    """Collects rows, validates them, deduplicates on given keys, keeps stats."""

    def __init__(self, dataset: str, dedupe_keys):
        self.dataset = dataset
        self.dedupe_keys = list(dedupe_keys)
        self.rows: list[dict] = []
        self.seen: dict[tuple, str] = {}
        self.stats = {"source_rows": 0, "empty_rows": 0, "invalid_file_url": 0,
                      "duplicates_merged": 0, "written": 0}
        self.duplicates: list[tuple[str, str]] = []

    def add(self, row: dict) -> None:
        self.stats["source_rows"] += 1
        unknown = set(row) - set(COLUMNS)
        if unknown:
            raise ValueError(f"unknown columns {sorted(unknown)}")
        full = {c: clean(row.get(c, "")) for c in COLUMNS}
        if not (full["title"] or full["file_url"]):
            self.stats["empty_rows"] += 1
            return
        if full["provenance_class"] not in PROVENANCE_CLASSES:
            raise ValueError(f"bad provenance_class {full['provenance_class']!r}")
        if full["file_url"] and not is_valid_url(full["file_url"]):
            self.stats["invalid_file_url"] += 1
            full["access_status"] = "invalid file URL in source"
        for key in self.dedupe_keys:
            value = full[key].lower()
            if not value:
                continue
            if (key, value) in self.seen:
                self.stats["duplicates_merged"] += 1
                self.duplicates.append((full["record_id"], self.seen[(key, value)]))
                return
        for key in self.dedupe_keys:
            value = full[key].lower()
            if value:
                self.seen[(key, value)] = full["record_id"]
        self.rows.append(full)

    def write(self, path: Path) -> Path:
        ids = [r["record_id"] for r in self.rows]
        if len(ids) != len(set(ids)):
            raise SystemExit(f"{self.dataset}: record_id values are not unique")
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = path.with_suffix(path.suffix + ".tmp")
        # mtime=0 keeps the gzip byte-identical between runs with identical data.
        with open(tmp, "wb") as raw, gzip.GzipFile(filename="", fileobj=raw, mode="wb", mtime=0) as gz:
            with io.TextIOWrapper(gz, encoding="utf-8", newline="") as text:
                writer = csv.DictWriter(text, fieldnames=COLUMNS)
                writer.writeheader()
                writer.writerows(self.rows)
        tmp.replace(path)
        self.stats["written"] = len(self.rows)
        return path

    def report(self) -> str:
        s = self.stats
        return (f"{self.dataset}: source rows {s['source_rows']:,}; empty {s['empty_rows']:,}; "
                f"invalid file URLs {s['invalid_file_url']:,}; duplicates merged "
                f"{s['duplicates_merged']:,}; written {s['written']:,}")


def read_manifest(path: Path) -> list[dict]:
    with gzip.open(path, "rt", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))
