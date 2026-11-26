import os
import shutil
import subprocess
import tempfile
import unittest
import unicodedata
from pathlib import Path

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
os.environ.setdefault("MPLCONFIGDIR", "/tmp/survey-studio-matplotlib")

import pandas as pd
from PySide6.QtPdf import QPdfDocument
from PySide6.QtWidgets import QApplication
from matplotlib import pyplot as plt

from src.charts import chart_figure
from src.file_handler import export_pdf


class PdfReportTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def load_pdf_text(self, path):
        pdf = QPdfDocument(self.app)
        pdf.load(str(path))
        self.assertEqual(pdf.status(), QPdfDocument.Status.Ready)
        self.assertGreaterEqual(pdf.pageCount(), 1)
        return "\n".join(pdf.getAllText(page).text() for page in range(pdf.pageCount())), pdf.pageCount()

    def export(self, frame, filename, **kwargs):
        path = Path(self.temp.name) / filename
        ok, message = export_pdf(frame, kwargs.pop("dataset_name", filename),
                                 kwargs.pop("figure", None), str(path), **kwargs)
        self.assertTrue(ok, message)
        self.assertGreater(path.stat().st_size, 1_000)
        self.assertTrue(path.read_bytes().startswith(b"%PDF-"))
        return path

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()

    def tearDown(self):
        self.temp.cleanup()

    def test_english_pdf_has_expected_headings_and_embedded_chart(self):
        frame = pd.DataFrame({"Region": ["North", "South", "East", "West"],
                              "Score": [8.5, 3.0, 6.5, 9.0],
                              "Date": ["2026-11-21", "2026-11-22", "2026-11-23", "2026-11-24"]})
        figure = chart_figure(frame, "Region", "Score", "Mean", "bar", language="en")
        path = self.export(frame, "english.pdf", dataset_name="Survey-November-2026.csv",
                           figure=figure, language="en", x="Region", y="Score",
                           operation="Mean", kind="bar")
        plt.close(figure)
        text, pages = self.load_pdf_text(path)
        self.assertGreaterEqual(pages, 2)
        for marker in ("Survey analysis report", "Survey summary", "Responses",
                       "Descriptive statistics", "Grouped results", "Region", "Score"):
            self.assertIn(marker, text)

    def test_arabic_pdf_with_mixed_metadata_dates_negative_and_large_numbers(self):
        frame = pd.DataFrame({"الفئة / Group": ["نعم / Yes", "لا / No", "نعم / Yes"],
                              "الدرجة 2": [-100.5, 9_999_999.0, 1.25],
                              "التاريخ": ["2026-11-25", "2026-11-24", "2026-11-23"],
                              "التعليق": ["ممتاز", "Needs review", "سريع / fast"]})
        figure = chart_figure(frame, "الفئة / Group", "الدرجة 2", "Mean", "bar", language="ar")
        path = self.export(frame, "arabic-mixed.pdf", dataset_name="Survey_تجريبي_2026.csv",
                           figure=figure, language="ar", x="الفئة / Group", y="الدرجة 2",
                           operation="Mean", kind="bar")
        plt.close(figure)
        text, pages = self.load_pdf_text(path)
        self.assertGreaterEqual(pages, 2)
        # Arabic shaping/bidi extraction differs by Qt/PDF backend; these assert visible anchors only.
        self.assertIn("تقرير", text)
        self.assertIn("ملخص", text)
        self.assertIn("القيم الناقصة", text)
        self.assertIn("2026", text)
        self.assertIn("9999999", text.replace(",", ""))
        # Poppler is a second reader. Normalize Arabic presentation glyphs before
        # checking visible anchors, but do not treat this as proof of exact bidi
        # or character-order extraction fidelity.
        pdftotext = shutil.which("pdftotext")
        if pdftotext:
            extracted = subprocess.run(
                [pdftotext, "-layout", str(path), "-"],
                check=True, capture_output=True, text=True,
            ).stdout
            extracted = unicodedata.normalize("NFKC", extracted)
            for marker in ("تقرير", "ملخص", "القيم الناقصة", "Survey_2026", "2026", "9999999"):
                self.assertIn(marker, extracted.replace(",", ""))

    def test_long_titles_column_names_and_statistics_flow_across_pages(self):
        long_stem = "Long survey title with many words and a mixed Arabic label استبيان"
        categories = [f"Group {i:02d} / مجموعة {i:02d}" for i in range(1, 21)]
        values = {f"measurement_{i:02d}_long_description": [j * (i + 1) - 50 for j in range(20)]
                  for i in range(20)}
        values["Category / الفئة"] = categories
        frame = pd.DataFrame(values)
        path = self.export(frame, "long-content.pdf", dataset_name=long_stem * 4 + ".csv",
                           language="en", x="Category / الفئة",
                           y="measurement_00_long_description", operation="Mean")
        text, pages = self.load_pdf_text(path)
        self.assertGreaterEqual(pages, 2)
        self.assertIn("Survey analysis report", text)
        self.assertIn("measurement_00_long_description", text)
        self.assertIn("Grouped results", text)
        self.assertIn("Category /", text)

    def test_report_export_supports_each_chart_type(self):
        frame = pd.DataFrame({"category": ["A", "B", "C", "D", "A", "B"],
                              "score": [2, 5, 4, 8, 6, 7]})
        for kind in ("bar", "pie", "donut", "line", "histogram", "scatter"):
            with self.subTest(chart=kind):
                figure = chart_figure(frame, "category", "score", "Mean", kind)
                path = self.export(frame, f"chart-{kind}.pdf", figure=figure,
                                   language="en", x="category", y="score",
                                   operation="Mean", kind=kind)
                plt.close(figure)
                text, pages = self.load_pdf_text(path)
                self.assertGreaterEqual(pages, 2)
                self.assertIn("Survey summary", text)

    def test_text_only_data_reports_no_numeric_values_without_crashing(self):
        frame = pd.DataFrame({"answer": ["Yes", "No", "Maybe"],
                              "date": ["2026-11-20", "2026-11-21", "2026-11-22"]})
        path = self.export(frame, "text-only.pdf", language="en")
        text, _ = self.load_pdf_text(path)
        self.assertIn("No numeric values detected", text)
        self.assertIn("Descriptive statistics", text)


if __name__ == "__main__":
    unittest.main(verbosity=2)
