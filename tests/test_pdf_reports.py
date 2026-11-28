import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
os.environ.setdefault("MPLCONFIGDIR", "/tmp/survey-studio-matplotlib")

import pandas as pd
from PySide6.QtWidgets import QApplication
from matplotlib import pyplot as plt

from pdf_support import (compact_number_text, load_pdf_text as load_rendered_pdf_text,
                         compact_pdf_identifier, pdf_contains, preserve_test_pdfs)
from src.charts import chart_figure
from src.file_handler import export_pdf


class PdfReportTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def test_pdf_text_match_tolerates_poppler_arabic_glyph_spacing(self):
        extracted = "\u202bت ق ر ي ر تح ل يل االستبيان\u202c"
        self.assertTrue(pdf_contains(extracted, "تقرير"))
        self.assertTrue(pdf_contains(extracted, "تحليل"))

    def load_pdf_text(self, path):
        return load_rendered_pdf_text(self, self.app, path)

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
        preserve_test_pdfs(self, self.temp.name)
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
            self.assertTrue(pdf_contains(text, marker), marker)

    def test_arabic_pdf_with_mixed_metadata_dates_negative_and_large_numbers(self):
        frame = pd.DataFrame({"الفئة / Group": ["نعم / Yes", "لا / No", "نعم / Yes"],
                              "الدرجة 2": [-100.5, 9_999_999.0, 1.25],
                              "التاريخ": ["2026-11-25", "2026-11-24", "2026-11-23"],
                              "التعليق": ["ممتاز", "Needs review", "سريع / fast"]})
        figure = chart_figure(frame, "الفئة / Group", "الدرجة 2", "Mean", "bar", language="ar")
        path = self.export(frame, "تقرير-Survey-2026.pdf", dataset_name="Survey_تجريبي_2026.csv",
                           figure=figure, language="ar", x="الفئة / Group", y="الدرجة 2",
                           operation="Mean", kind="bar")
        plt.close(figure)
        text, pages = self.load_pdf_text(path)
        self.assertGreaterEqual(pages, 2)
        for marker in ("تقرير", "ملخص", "القيم الناقصة", "Survey", "2026"):
            self.assertTrue(pdf_contains(text, marker), marker)
        self.assertIn("9999999", compact_number_text(text))
        # Poppler is a second independent reader where installed. Raw extraction
        # preserves text runs; layout extraction can omit Arabic on Windows builds.
        pdftotext = shutil.which("pdftotext")
        if pdftotext:
            extracted = subprocess.run(
                [pdftotext, "-raw", "-enc", "UTF-8", str(path), "-"],
                check=True, capture_output=True, text=True, encoding="utf-8",
            ).stdout
            for marker in ("تقرير", "ملخص", "القيم الناقصة", "Survey", "2026"):
                self.assertTrue(
                    pdf_contains(extracted, marker),
                    f"Poppler could not find {marker!r}; extracted text: {extracted[:1200]!r}",
                )
            self.assertIn("9999999", compact_number_text(extracted))

    def test_pdf_accepts_a_pure_arabic_output_filename(self):
        frame = pd.DataFrame({"الفئة": ["نعم", "لا"], "القيمة": [2, 3]})
        path = self.export(frame, "تقرير-عربي.pdf", language="ar")
        self.assertTrue(path.is_file())
        text, pages = self.load_pdf_text(path)
        self.assertGreaterEqual(pages, 1)
        self.assertTrue(pdf_contains(text, "تقرير"))
        self.assertTrue(pdf_contains(text, "القيمة"))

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
        for marker in ("Survey analysis report", "Grouped results", "Category /"):
            self.assertTrue(pdf_contains(text, marker), marker)
        self.assertIn("measurement_00_long_description", compact_pdf_identifier(text))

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
                self.assertTrue(pdf_contains(text, "Survey summary"))

    def test_text_only_data_reports_no_numeric_values_without_crashing(self):
        frame = pd.DataFrame({"answer": ["Yes", "No", "Maybe"],
                              "date": ["2026-11-20", "2026-11-21", "2026-11-22"]})
        path = self.export(frame, "text-only.pdf", language="en")
        text, _ = self.load_pdf_text(path)
        self.assertTrue(pdf_contains(text, "No numeric values detected"))
        self.assertTrue(pdf_contains(text, "Descriptive statistics"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
