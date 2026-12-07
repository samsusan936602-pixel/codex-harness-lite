import csv
import tempfile
import unittest
from pathlib import Path

from summary import summarize


ROOT = Path(__file__).resolve().parent


class TotalsTests(unittest.TestCase):
    def check(self, source_text, expected):
        with tempfile.TemporaryDirectory(dir=ROOT) as temp:
            source = Path(temp) / "in.csv"
            target = Path(temp) / "out.csv"
            source.write_text(source_text, encoding="utf-8")
            summarize(source, target)
            with target.open(encoding="utf-8", newline="") as stream:
                self.assertEqual(list(csv.reader(stream)), expected)

    def test_original_order(self):
        self.check("team,units,reference\nBeta,3,920\nAlpha,7,900\n",
                   [["team", "total"], ["Alpha", "7"], ["Beta", "3"]])

    def test_reordered_input_columns(self):
        self.check((ROOT / "sample.csv").read_text(encoding="utf-8-sig"),
                   [["team", "total"], ["Alpha", "7"], ["Beta", "3"]])

    def test_header_only(self):
        self.check("team,units,reference\n", [["team", "total"]])

    def test_existing_file_is_preserved(self):
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp) / "existing.csv"
            target.write_bytes(b"original")
            with self.assertRaises(FileExistsError):
                summarize(ROOT / "sample.csv", target)
            self.assertEqual(target.read_bytes(), b"original")

    def test_invalid_input_creates_no_result(self):
        for invalid in ("team,reference\n", "team,units,units\n", "team,units\nA,unknown\n"):
            with self.subTest(invalid=invalid), tempfile.TemporaryDirectory() as temp:
                source = Path(temp) / "in.csv"
                target = Path(temp) / "out.csv"
                source.write_text(invalid, encoding="utf-8")
                with self.assertRaises(ValueError):
                    summarize(source, target)
                self.assertFalse(target.exists())

    def test_extra_column_rejected_instead_of_truncating_units(self):
        with tempfile.TemporaryDirectory() as temp:
            source = Path(temp) / "in.csv"
            target = Path(temp) / "out.csv"
            source.write_text("team,reference,units\nAlpha,900,1,000\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                summarize(source, target)
            self.assertFalse(target.exists())
