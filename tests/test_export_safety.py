"""Security regression tests for spreadsheet-safe analysis exports."""
import tempfile
import unittest
from pathlib import Path

import pandas as pd

from src.file_handler import export_analysis_csv


class CsvFormulaSafetyTests(unittest.TestCase):
    def test_formula_like_text_is_neutralized_but_negative_numbers_are_not(self):
        frame = pd.DataFrame({
            "group": ["=1+1", " +SUM(A1:A2)", "ordinary"],
            "amount": [-12, 5, 8],
        })
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "analysis.csv"
            ok, message = export_analysis_csv(frame, target, "group", "amount", "Sum")
            self.assertTrue(ok, message)
            exported = pd.read_csv(target, encoding="utf-8-sig", dtype=str)
        self.assertEqual(exported["group"].tolist(), ["ordinary", "' +SUM(A1:A2)", "'=1+1"])
        self.assertEqual(exported["value"].tolist(), ["8", "5", "-12"])

    def test_formula_like_headers_are_neutralized(self):
        frame = pd.DataFrame([["safe", 1]], columns=["=header", "amount"])
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "headers.csv"
            ok, message = export_analysis_csv(frame, target, "=header", "amount", "Sum")
            self.assertTrue(ok, message)
            exported = pd.read_csv(target, encoding="utf-8-sig")
        self.assertEqual(list(exported.columns), ["'=header", "value"])

    def test_compatibility_formula_prefixes_are_neutralized(self):
        frame = pd.DataFrame({
            "group": ["＝1+1", "  ＋SUM(A1:A2)", "﹫cmd", "ordinary"],
            "amount": [1, 2, 3, -12],
        })
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "compatibility.csv"
            ok, message = export_analysis_csv(frame, target, "group", "amount", "Sum")
            self.assertTrue(ok, message)
            exported = pd.read_csv(target, encoding="utf-8-sig", dtype=str)
        self.assertEqual(set(exported["group"]), {
            "'＝1+1", "'  ＋SUM(A1:A2)", "'﹫cmd", "ordinary",
        })
        self.assertIn("-12", exported["value"].tolist())

    def test_compatibility_formula_header_is_neutralized(self):
        frame = pd.DataFrame([["safe", 1]], columns=["＝header", "amount"])
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "compatibility-header.csv"
            ok, message = export_analysis_csv(frame, target, "＝header", "amount", "Sum")
            self.assertTrue(ok, message)
            exported = pd.read_csv(target, encoding="utf-8-sig")
        self.assertEqual(list(exported.columns), ["'＝header", "value"])

    def test_invalid_analysis_selection_is_rejected_without_raw_data_fallback(self):
        frame = pd.DataFrame({"group": ["A", "B"], "amount": [1, 2]})
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "invalid.csv"
            ok, message = export_analysis_csv(frame, target, "missing", "amount")
            self.assertFalse(ok)
            self.assertIn("valid X and Y", message)
            self.assertFalse(target.exists())


if __name__ == "__main__":
    unittest.main()
