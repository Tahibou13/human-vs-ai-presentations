"""Run: python -m unittest discover -s tests"""
import gzip
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from manifest_common import COLUMNS, ManifestBuilder, clean, is_valid_url, read_manifest  # noqa: E402
from import_zenodo10k_manifest import classify  # noqa: E402


def row(**kw):
    base = {"record_id": "R1", "dataset": "t", "title": "T", "provenance_class": "Unknown",
            "file_url": "https://example.org/a.pptx"}
    base.update(kw)
    return base


class CommonTests(unittest.TestCase):
    def test_clean_keeps_literal_none_text(self):
        self.assertEqual(clean(None), "")
        self.assertEqual(clean(float("nan")), "")
        self.assertEqual(clean("None"), "None")
        self.assertEqual(clean("  a \n b "), "a b")

    def test_url_validation(self):
        self.assertTrue(is_valid_url("https://zenodo.org/x"))
        self.assertFalse(is_valid_url("zenodo.org/x"))
        self.assertFalse(is_valid_url("ftp://x"))

    def test_dedupe_and_stats(self):
        b = ManifestBuilder("t", ["file_url"])
        b.add(row())
        b.add(row(record_id="R2"))                      # same URL -> merged
        b.add(row(record_id="R3", title="", file_url=""))  # empty -> dropped
        b.add(row(record_id="R4", file_url="not a url"))   # kept, flagged
        self.assertEqual(len(b.rows), 2)
        self.assertEqual(b.stats["duplicates_merged"], 1)
        self.assertEqual(b.stats["empty_rows"], 1)
        self.assertEqual(b.stats["invalid_file_url"], 1)
        self.assertEqual(b.duplicates, [("R2", "R1")])

    def test_rejects_bad_provenance_and_columns(self):
        b = ManifestBuilder("t", [])
        with self.assertRaises(ValueError):
            b.add(row(provenance_class="Human"))
        with self.assertRaises(ValueError):
            b.add(row(extra="x"))

    def test_write_roundtrip_is_deterministic(self):
        b = ManifestBuilder("t", [])
        b.add(row())
        with tempfile.TemporaryDirectory() as d:
            p1, p2 = Path(d, "a.csv.gz"), Path(d, "b.csv.gz")
            b.write(p1)
            b.write(p2)
            self.assertEqual(p1.read_bytes(), p2.read_bytes())
            rows = read_manifest(p1)
            self.assertEqual(list(rows[0]), COLUMNS)
            self.assertEqual(rows[0]["title"], "T")

    def test_duplicate_record_id_fails(self):
        b = ManifestBuilder("t", [])
        b.add(row())
        b.add(row(file_url="https://example.org/b.pptx"))
        with tempfile.TemporaryDirectory() as d, self.assertRaises(SystemExit):
            b.write(Path(d, "x.csv.gz"))

    def test_zenodo_date_heuristic(self):
        self.assertEqual(classify("2021-05-01T00:00:00")[0], "Human probable")
        self.assertEqual(classify("2023-01-01T00:00:00")[0], "Unknown")
        self.assertEqual(classify("")[0], "Unknown")


class ZenodoApiTests(unittest.TestCase):
    def test_to_row_prefers_slide_file(self):
        from import_zenodo_presentations import to_row
        hit = {"id": 42, "doi": "10.5281/zenodo.42",
               "metadata": {"title": "Talk", "publication_date": "2019-05-01",
                            "creators": [{"name": "Doe, Jane", "affiliation": "Uni"}],
                            "license": {"id": "cc-by-4.0"}, "access_right": "open"},
               "files": [{"key": "data.zip", "size": 1, "links": {"self": "https://z/a"}},
                         {"key": "talk.pptx", "size": 2, "checksum": "md5:x",
                          "links": {"self": "https://z/b"}}]}
        row = to_row(hit, "2026-12-16")
        self.assertEqual(row["record_id"], "ZEN-42")
        self.assertEqual(row["file_url"], "https://z/b")
        self.assertEqual(row["format"], "PPTX")
        self.assertEqual(row["provenance_class"], "Human probable")
        self.assertEqual(row["creator"], "Doe, Jane")

    def test_to_row_without_files_or_date(self):
        from import_zenodo_presentations import to_row
        row = to_row({"id": 7, "metadata": {"title": "X"}}, "2026-12-16")
        self.assertEqual(row["file_url"], "")
        self.assertEqual(row["provenance_class"], "Unknown")


class ManifestFileTests(unittest.TestCase):
    """Checks on the committed manifests, when present."""

    def test_committed_manifests(self):
        folder = Path(__file__).resolve().parents[1] / "catalogue" / "manifests"
        for path in folder.glob("*.csv.gz"):
            rows = read_manifest(path)
            ids = [r["record_id"] for r in rows]
            self.assertEqual(len(ids), len(set(ids)), path.name)
            if path.name == "ai_examples.csv.gz":
                self.assertTrue({r["provenance_class"] for r in rows}
                                <= {"AI-generated verified", "Unknown"})
            if "sinabis" in path.name:
                self.assertEqual({r["provenance_class"] for r in rows}, {"Synthetic"})
            else:
                self.assertNotIn("Synthetic", {r["provenance_class"] for r in rows})


if __name__ == "__main__":
    unittest.main()
