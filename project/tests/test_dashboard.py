import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
os.environ.setdefault("MPLCONFIGDIR", "/tmp/survey-studio-matplotlib")

import pandas as pd
import numpy as np
from PySide6.QtCore import QCoreApplication, QEvent, Qt
from PySide6.QtGui import QPalette
from PySide6.QtWidgets import QApplication, QSizePolicy, QToolButton
from PySide6.QtTest import QSignalSpy
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg

from pdf_support import load_pdf_text, pdf_contains, preserve_test_pdfs
from src.charts import chart_figure, _visual_text
from src.file_handler import export_analysis_csv, export_pdf, load_csv, save_chart
from src.gui import DashboardApp
from src.processing import aggregate, column_types, load_survey_csv, overview
from src.ui.components import (AmbientBackground, GlassButton, GlassColorPicker, GlassComboBox,
                               GlassMenu, GlassMenuButton, GlassPanel)


class SurveyProcessingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)

    def tearDown(self):
        preserve_test_pdfs(self, self.temp.name)
        self.temp.cleanup()

    def csv(self, name, content, encoding="utf-8"):
        path = self.root / name; path.write_bytes(content.encode(encoding)); return path

    def test_english_and_arabic_csv_encodings(self):
        english = self.csv("en.csv", "category,value\nA,1\nB,2\n")
        utf8 = self.csv("ar.csv", "الفئة,القيمة\nنعم,3\nلا,4\n")
        bom = self.csv("bom.csv", "الفئة,القيمة\nنعم,3\n".encode("utf-8-sig").decode("utf-8"))
        cp = self.csv("cp.csv", "الفئة,القيمة\nنعم,3\n".encode("cp1256").decode("latin1"), encoding="latin1")
        self.assertEqual(list(load_survey_csv(english).columns), ["category", "value"])
        self.assertEqual(load_survey_csv(utf8).iloc[0, 0], "نعم")
        self.assertEqual(load_survey_csv(bom).columns[0], "الفئة")
        self.assertEqual(load_survey_csv(cp).iloc[0, 0], "نعم")

    def test_windows_1252_csv_import_preserves_accents(self):
        path = self.csv("western.csv", "name,comment\nJosé,café\n", encoding="cp1252")
        loaded = load_survey_csv(path)
        self.assertEqual(loaded.iloc[0].to_dict(), {"name": "José", "comment": "café"})

    def test_blank_headers_are_normalized_and_nul_bytes_are_rejected(self):
        blank_headers = self.csv("blank-headers.csv", ",b\n1,2\n")
        self.assertEqual(list(load_survey_csv(blank_headers).columns), ["Column 1", "b"])
        nul = self.root / "nul.csv"
        nul.write_bytes(b"answer,score\nvalue,\x00\n")
        with self.assertRaisesRegex(ValueError, "NUL"):
            load_survey_csv(nul)

    def test_na_like_answers_remain_text_and_empty_cells_remain_missing(self):
        path = self.csv("na-tokens.csv", "answer,score\nNA,1\nN/A,2\nNULL,3\n,4\n")
        loaded = load_survey_csv(path)
        self.assertEqual(loaded["answer"].iloc[:3].tolist(), ["NA", "N/A", "NULL"])
        self.assertTrue(pd.isna(loaded.loc[3, "answer"]))

    def test_short_csv_records_are_rejected_and_multiline_fields_remain_valid(self):
        short = self.csv("short-record.csv", "answer,score\nonly-one-field\n")
        with self.assertRaisesRegex(ValueError, "expected 2 fields, got 1"):
            load_survey_csv(short)
        multiline = self.csv("multiline.csv", 'answer,score\n"first line\nsecond line",7\n')
        loaded = load_survey_csv(multiline)
        self.assertEqual(loaded.loc[0, "answer"], "first line\nsecond line")

    def test_documented_synthetic_sample_data_is_importable(self):
        sample = Path(__file__).resolve().parents[1] / "data" / "sample_survey.csv"
        frame = load_survey_csv(sample)
        self.assertEqual(frame.shape, (60, 6))
        self.assertEqual(frame.iloc[0]["Synthetic response ID"], "SYN-001")
        self.assertIn("الوسط", frame["Region"].tolist())
        self.assertIn("North", frame["Region"].tolist())

    def test_empty_malformed_and_missing_data(self):
        empty = self.root / "empty.csv"; empty.write_bytes(b"")
        malformed = self.csv("bad.csv", 'a,b\n1,"broken\n')
        self.assertIn("empty", load_csv(str(empty))[1].lower())
        self.assertIsNotNone(load_csv(str(malformed))[1])
        frame = pd.DataFrame({"category": ["A", None, "B"], "score": [1.0, None, 5.0], "text": ["x", "y", "z"]})
        self.assertEqual(overview(frame)["missing"], 2)
        self.assertEqual(aggregate(frame, "category", "text", "Count")["(Missing)"], 1)
        self.assertEqual(column_types(frame)["score"], "numeric")
        self.assertEqual(column_types(frame)["text"], "text/category")

    def test_duplicate_csv_headers_are_rejected_before_pandas_mangles_them(self):
        for name, text in (("exact.csv", "answer,answer\nyes,no\n"),
                           ("trimmed.csv", "answer, answer \nyes,no\n"),
                           ("leading-blank.csv", "\nanswer,answer\nyes,no\n")):
            with self.subTest(name=name):
                path = self.csv(name, text)
                with self.assertRaisesRegex(ValueError, "duplicate column names"):
                    load_survey_csv(path)

    def test_aggregations_and_invalid_selection(self):
        frame = pd.DataFrame({"group": ["a", "a", "b", None], "value": [2, 4, 8, 6]})
        self.assertEqual(aggregate(frame, "group", "value", "Count").to_dict(), {"a": 2, "b": 1, "(Missing)": 1})
        self.assertEqual(aggregate(frame, "group", "value", "Sum").to_dict(), {"a": 6, "(Missing)": 6, "b": 8})
        self.assertEqual(aggregate(frame, "group", "value", "Mean")["a"], 3)
        with self.assertRaises(ValueError): aggregate(frame, "unknown", "value")
        with self.assertRaises(ValueError): aggregate(frame, "group", "value", "Median")

    def test_real_missing_label_is_kept_separate_from_missing_cells(self):
        frame = pd.DataFrame({"group": ["(Missing)", None], "value": [2, 5]})
        result = aggregate(frame, "group", "value", "Sum")
        self.assertEqual(len(result), 2)
        self.assertEqual(result["(Missing)"], 2)
        self.assertEqual(result["(Missing) #2"], 5)

    def test_bar_pie_donut_and_png_export(self):
        frame = pd.DataFrame({"الفئة": ["أ", "أ", "ب"], "القيمة": [1, 2, 3]})
        for kind in ("bar", "pie", "donut"):
            fig = chart_figure(frame, "الفئة", "القيمة", "Count", kind, language="ar")
            self.assertGreater(len(fig.axes), 0)
            ok, msg = save_chart(fig, str(self.root / f"{kind}.png"))
            self.assertTrue(ok, msg); self.assertGreater((self.root / f"{kind}.png").stat().st_size, 1000)

    def test_arabic_chart_text_is_shaped_for_matplotlib(self):
        self.assertEqual(_visual_text("الاستبيانات العربية"), "الاستبيانات العربية")
        mixed = "عدد الإجابات حسب الفئة · score"
        self.assertEqual(_visual_text(mixed), mixed)
        frame = pd.DataFrame({"الفئة": ["نعم", "لا"], "القيمة": [2, 3]})
        fig = chart_figure(frame, "الفئة", "القيمة", "Count", "bar", language="ar")
        self.assertEqual(fig.axes[0].get_xlabel(), "الفئة")
        self.assertEqual(fig.axes[0].get_ylabel(), "")
        self.assertEqual(fig.axes[0].get_title(loc="right"), "القيمة حسب الفئة · عدد الإجابات")

    def test_previous_line_histogram_and_scatter_charts_remain_available(self):
        frame = pd.DataFrame({"x": [1, 2, 3, 4], "y": [5, 6, 4, 9]})
        for kind in ("line", "histogram", "scatter"):
            fig = chart_figure(frame, "x", "y", "Mean", kind)
            self.assertGreater(len(fig.axes), 0)

    def test_line_chart_keeps_numeric_non_date_categories_in_input_order(self):
        frame = pd.DataFrame({"period": [2024, 2022, 2023], "score": [4, 2, 3]})
        fig = chart_figure(frame, "period", "score", "Mean", "line")
        self.assertEqual(list(fig.axes[0].lines[0].get_ydata()), [4, 2, 3])
        self.assertEqual(
            [tick.get_text() for tick in fig.axes[0].get_xticklabels()],
            ["2024", "2022", "2023"],
        )

    def test_line_chart_sorts_iso_dates_and_keeps_all_points(self):
        dates = pd.date_range("2026-01-01", periods=15).strftime("%Y-%m-%d").tolist()
        input_order = [7, 0, 14, 4, 2, 11, 5, 9, 1, 13, 3, 12, 8, 10, 6]
        frame = pd.DataFrame({
            "date": [dates[index] for index in input_order],
            "score": input_order,
        })
        fig = chart_figure(frame, "date", "score", "Mean", "line")
        line = fig.axes[0].lines[0]
        self.assertEqual(list(line.get_ydata()), list(range(15)))
        self.assertLessEqual(len(fig.axes[0].get_xticklabels()), 12)

    def test_scatter_supports_category_x_and_clearly_rejects_non_numeric_y(self):
        frame = pd.DataFrame({"الفئة": ["نعم", "لا", "ربما", "نعم"], "الدرجة": [4, 2, 3, 5]})
        fig = chart_figure(frame, "الفئة", "الدرجة", "Count", "scatter", language="ar")
        self.assertEqual([tick.get_text() for tick in fig.axes[0].get_xticklabels()], ["نعم", "لا", "ربما"])
        invalid = pd.DataFrame({"الفئة": ["أ", "ب"], "الإجابة": ["نعم", "لا"]})
        with self.assertRaisesRegex(ValueError, "عمود Y رقمياً"):
            chart_figure(invalid, "الفئة", "الإجابة", "Count", "scatter", language="ar")

    def test_scatter_rejects_empty_numeric_pairs_and_keeps_mixed_categories(self):
        empty_pairs = pd.DataFrame({"x": [1, np.nan], "y": [np.nan, 2]})
        with self.assertRaisesRegex(ValueError, "valid numeric X/Y pair"):
            chart_figure(empty_pairs, "x", "y", "Count", "scatter")
        mixed = pd.DataFrame({"x": ["A", 1, "B"], "y": [10, 20, 30]})
        figure = chart_figure(mixed, "x", "y", "Count", "scatter")
        self.assertEqual([tick.get_text() for tick in figure.axes[0].get_xticklabels()], ["A", "1", "B"])

    def test_histogram_and_pie_reject_non_finite_values_with_actionable_errors(self):
        frame = pd.DataFrame({"group": ["A", "B"], "value": [np.inf, -np.inf]})
        with self.assertRaisesRegex(ValueError, "no numeric values"):
            chart_figure(frame, "group", "value", "Count", "histogram")
        with self.assertRaisesRegex(ValueError, "no numeric values"):
            chart_figure(frame, "group", "value", "Sum", "pie")

    def test_pie_charts_reject_negative_values_with_actionable_message(self):
        frame = pd.DataFrame({"الفئة": ["أ", "ب"], "القيمة": [-2, 3]})
        for kind in ("pie", "donut"):
            with self.assertRaisesRegex(ValueError, "غير سالبة"):
                chart_figure(frame, "الفئة", "القيمة", "Sum", kind, language="ar")

    def test_analysis_csv_export_preserves_arabic_headers_and_bom(self):
        frame = pd.DataFrame({"الفئة": ["نعم", "لا", "نعم"], "القيمة": [1, 2, 3]})
        path = self.root / "analysis.csv"
        ok, msg = export_analysis_csv(frame, path, "الفئة", "القيمة", "Count")
        self.assertTrue(ok, msg)
        self.assertTrue(path.read_bytes().startswith(b"\xef\xbb\xbf"))
        saved = pd.read_csv(path, encoding="utf-8-sig")
        self.assertEqual(list(saved.columns), ["الفئة", "value"])
        self.assertEqual(saved.iloc[0].to_dict(), {"الفئة": "نعم", "value": 2})

    def test_pdf_contains_both_scripts_and_chart(self):
        frame = pd.DataFrame({"الفئة": ["نعم", "لا"], "القيمة": [2, 3]})
        fig = chart_figure(frame, "الفئة", "القيمة", "Count", "donut", language="ar")
        path = self.root / "report.pdf"
        ok, msg = export_pdf(frame, "استبيان.csv", fig, str(path), language="ar", x="الفئة", y="القيمة", operation="Count")
        self.assertTrue(ok, msg); self.assertGreater(path.stat().st_size, 3000)
        contents = path.read_bytes()
        self.assertIn(b"%PDF", contents)
        without_chart = self.root / "report-without-chart.pdf"
        ok, msg = export_pdf(frame, "استبيان.csv", None, str(without_chart), language="ar", x="الفئة", y="القيمة", operation="Count")
        self.assertTrue(ok, msg)
        self.assertGreater(path.stat().st_size - without_chart.stat().st_size, 10000,
                           "The PDF should contain the generated chart image resource.")
        for lang, report_title, summary_title in (("ar", "تقرير تحليل الاستبيان", "ملخص الاستبيان"), ("en", "Survey analysis report", "Survey summary")):
            target = path if lang == "ar" else self.root / "report-en.pdf"
            ok, msg = export_pdf(frame, "survey.csv", fig, str(target), language=lang, x="الفئة", y="القيمة", operation="Count")
            self.assertTrue(ok, msg)
            extracted, _ = load_pdf_text(self, self.app, target)
            if lang == "en":
                self.assertTrue(pdf_contains(extracted, report_title))
                self.assertTrue(pdf_contains(extracted, summary_title))
                self.assertTrue(pdf_contains(extracted, "Responses"))
            else:
                for marker in ("تقرير", "ملخص", "القيم الناقصة", "نعم"):
                    self.assertTrue(pdf_contains(extracted, marker), marker)


class QtDashboardTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.app = QApplication.instance() or QApplication([])

    def test_table_alignment_and_accessible_control_names_follow_language(self):
        window = DashboardApp()
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "survey.csv"
            path.write_text("group,value\nA,1\nB,2\n", encoding="utf-8")
            with patch("src.gui.QFileDialog.getOpenFileName", return_value=(str(path), "CSV files (*.csv)")):
                window.import_button.click()
        window.nav_buttons["data"].click()
        cell = window.table.item(0, 0)
        self.assertGreaterEqual(window.table.columnWidth(0), window.table.fontMetrics().horizontalAdvance("group") + 28)
        self.assertIn("group", window.table.horizontalHeaderItem(0).toolTip())
        self.assertTrue(cell.textAlignment() & Qt.AlignmentFlag.AlignLeft)
        self.assertEqual(window.chart_label.buddy(), window.chart_combo)
        self.assertEqual(window.chart_combo.accessibleName(), "Chart type")
        self.assertTrue(window.import_button.accessibleName())
        self.assertTrue(window.language_button.accessibleName())
        self.assertTrue(window.theme_button.accessibleName())
        self.assertTrue(window.table.accessibleName())
        window.toggle_language()
        cell = window.table.item(0, 0)
        self.assertTrue(cell.textAlignment() & Qt.AlignmentFlag.AlignRight)
        self.assertEqual(window.table.layoutDirection(), Qt.LayoutDirection.RightToLeft)
        self.assertEqual(window.chart_combo.accessibleName(), "نوع المخطط")
        self.assertEqual(window.search_input.accessibleName(), window.search_input.placeholderText())
        window.close()
        window.deleteLater()
        QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
        self.app.processEvents()

    def test_chart_error_state_clears_after_successful_refresh(self):
        window = DashboardApp()
        self.assertIn("UNRELEASED", window.version.text())
        self.assertNotIn("1.0", window.version.text())
        window.df = pd.DataFrame({"group": ["A", "B"], "value": [1, 2]})
        window.x_combo.addItem("group", "group")
        window.y_combo.addItem("value", "value")
        with patch("src.gui.chart_figure", side_effect=ValueError("forced chart failure")):
            window.refresh_chart()
        self.assertIsNone(window.figure)
        self.assertIn("forced chart failure", window.status.text())
        self.assertFalse(window.chart_placeholder.isHidden())
        window.refresh_chart()
        self.assertIsNotNone(window.figure)
        self.assertTrue(window.chart_placeholder.isHidden())
        self.assertEqual(window.status.text(), window.tr("loaded"))
        window.close()
        window.deleteLater()
        QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
        self.app.processEvents()

    def test_language_theme_navigation_resize_and_chart_update(self):
        window = DashboardApp()
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "survey.csv"; path.write_text("الفئة,القيمة\nنعم,1\nلا,2\nنعم,4\n", encoding="utf-8-sig")
            with patch("src.gui.QFileDialog.getOpenFileName", return_value=(str(path), "CSV files (*.csv)")):
                window.import_button.click()
        self.assertEqual(list(window.df.columns), ["الفئة", "القيمة"])
        self.assertIsNotNone(window.figure)
        window.show(); self.app.processEvents()
        window.language_button.click(); self.app.processEvents(); self.assertEqual(window.layoutDirection().value, 1)
        self.assertTrue(window.metric_labels[0].alignment() & Qt.AlignmentFlag.AlignRight)
        self.assertTrue(window.metric_labels[0].alignment() & Qt.AlignmentFlag.AlignAbsolute)
        self.assertIn("text-align:right", window.styleSheet())
        window.language_button.click(); self.app.processEvents(); self.assertEqual(window.layoutDirection().value, 0)
        self.assertTrue(window.metric_labels[0].alignment() & Qt.AlignmentFlag.AlignLeft)
        window.nav_buttons["data"].click(); self.assertEqual(window.pages.currentIndex(), 1)
        window.nav_buttons["dashboard"].click(); self.assertEqual(window.pages.currentIndex(), 0)
        window.resize(1120, 760); self.app.processEvents(); self.assertGreaterEqual(window.width(), 980)
        dark_icon = window.theme_button.icon().cacheKey()
        window.theme_button.click(); self.app.processEvents(); self.assertEqual(window.theme, "light"); self.assertIsNotNone(window.figure)
        self.assertNotEqual(window.theme_button.icon().cacheKey(), dark_icon)
        self.assertIsInstance(window.centralWidget(), AmbientBackground)
        self.assertTrue(window.findChildren(GlassPanel))
        self.assertTrue(window.chart_canvas.grab().toImage().isNull() is False)
        window.close()

    def test_import_error_uses_localized_generic_message_without_exception_details(self):
        messages = {
            "en": "The selected CSV file could not be imported. Check that it is valid, then try again.",
            "ar": "تعذّر استيراد ملف CSV المحدد. تحقق من صحة الملف ثم حاول مرة أخرى.",
        }
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "broken.csv"
            path.write_text("not used because the loader is mocked", encoding="utf-8")
            for language, expected in messages.items():
                with self.subTest(language=language):
                    window = DashboardApp()
                    window.lang = language
                    window.retranslate()
                    window.df = pd.DataFrame({"Existing": [1]})
                    with (
                        patch("src.gui.QFileDialog.getOpenFileName", return_value=(str(path), "CSV files (*.csv)")),
                        patch("src.gui.file_handler.load_csv", side_effect=ValueError("raw parser details and private path")),
                        patch("src.gui.QMessageBox.critical") as dialog,
                    ):
                        window.import_button.click()
                    dialog.assert_called_once_with(window, window.tr("file_error"), expected)
                    self.assertNotIn("raw parser details", dialog.call_args.args[2])
                    self.assertEqual(window.df.to_dict(), {"Existing": {0: 1}})
                    self.assertTrue(window.isEnabled())
                    window.close()

    def test_dashboard_controls_search_dynamic_metrics_and_collapse(self):
        window = DashboardApp()
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "survey.csv"
            path.write_text("الإجابة,الدرجة\nنعم,1\nلا,2\nنعم,3\n", encoding="utf-8-sig")
            with patch("src.gui.QFileDialog.getOpenFileName", return_value=(str(path), "CSV files (*.csv)")):
                window.import_button.click()
        self.assertEqual(window.metric_values[4].text(), "2.00")
        self.assertEqual(window.metric_values[3].text(), "2")
        self.assertEqual(window.y_combo.itemData(1, 3), "Numeric")
        window.toggle_language()
        self.assertEqual(window.y_combo.itemData(1, 3), "رقمي")
        window.toggle_language()
        self.assertEqual(len(window.export_menu.actions()), 3)
        window.chart_options_button.click()
        self.assertTrue(window.settings_card.isHidden())
        self.assertEqual(window.chart_options_button.text(), "Show options")
        window.chart_options_button.click()
        self.assertFalse(window.settings_card.isHidden())
        self.assertEqual(window.chart_options_button.text(), "Hide options")
        window.nav_buttons["data"].click(); self.app.processEvents()
        window.search_input.setText("نعم"); self.app.processEvents()
        visible = sum(not window.table.isRowHidden(row) for row in range(window.table.rowCount()))
        self.assertEqual(visible, 2)
        self.assertEqual(window.data_info.text(), "Showing 2 of 3 rows")
        window.search_input.clear()
        window.resize(1380, 880); self.app.processEvents()
        self.assertEqual(window.metric_grid_columns, 6)
        window.close()

    def test_histogram_switches_to_numeric_y_column_automatically(self):
        window = DashboardApp()
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "survey.csv"
            path.write_text("category,score,other\nA,1,10\nB,2,20\nA,3,30\n", encoding="utf-8")
            with patch("src.gui.QFileDialog.getOpenFileName", return_value=(str(path), "CSV files (*.csv)")):
                window.import_button.click()
        old_icon = window.theme_button.icon().cacheKey()
        window.y_combo.setCurrentIndex(window.y_combo.findData("category"))
        window.chart_combo.setCurrentIndex(window.chart_combo.findData("histogram"))
        self.assertEqual(window.y_combo.currentData(), "score")
        self.assertIn(window.df[window.y_combo.currentData()].dtype.kind, "if")
        self.assertIsNotNone(window.chart_canvas)
        window.toggle_theme()
        self.assertNotEqual(window.theme_button.icon().cacheKey(), old_icon)
        window.close()

    def test_chart_refresh_never_detaches_chart_as_a_popup_window(self):
        window = DashboardApp()
        window.show(); self.app.processEvents()
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "survey.csv"
            path.write_text("category,value\nA,1\nB,2\nA,3\n", encoding="utf-8-sig")
            with patch("src.gui.QFileDialog.getOpenFileName", return_value=(str(path), "CSV files (*.csv)")):
                window.import_button.click()
        self.app.processEvents()
        for action in (window.toggle_theme, window.toggle_language,
                       window.toggle_theme, window.toggle_language):
            action(); self.app.processEvents()
            self.assertIs(window.chart_canvas.parentWidget(), window.chart_card)
            self.assertFalse(window.chart_canvas.isWindow())
            self.assertIs(window.chart_toolbar.parentWidget(), window.chart_card)
            self.assertFalse(window.chart_toolbar.isWindow())
        QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
        self.app.processEvents()
        canvases = [widget for widget in QApplication.allWidgets()
                    if isinstance(widget, FigureCanvasQTAgg)]
        self.assertEqual(len(canvases), 1)
        self.assertFalse(any(isinstance(widget, FigureCanvasQTAgg)
                             for widget in QApplication.topLevelWidgets()))
        window.close()

    def test_export_menu_actions_write_files_and_add_extensions(self):
        window = DashboardApp()
        window.df = pd.DataFrame({"الفئة": ["نعم", "لا", "نعم"], "القيمة": [1, 2, 3]})
        window.dataset_path = "استبيان.csv"
        for column in window.df.columns:
            window.x_combo.addItem(column, column)
            window.y_combo.addItem(column, column)
        window.x_combo.setCurrentIndex(0)
        window.y_combo.setCurrentIndex(1)
        window.retranslate()
        window.refresh_chart()
        formats = (("png", "png"), ("csv", "csv"), ("pdf", "pdf"))
        with tempfile.TemporaryDirectory() as directory, patch("src.gui.QMessageBox.information") as saved_notice:
            for index, (kind, suffix) in enumerate(formats):
                # Simulate a user entering a filename without the suggested extension.
                target = Path(directory) / f"report-{index}"
                with patch("src.gui.QFileDialog.getSaveFileName", return_value=(str(target), f"{suffix.upper()} (*.{suffix})")):
                    window.export_menu.actions()[index].trigger()
                output = target.with_suffix(f".{suffix}")
                self.assertTrue(output.is_file(), f"{kind} export did not create {output}")
                minimum_size = 20 if kind == "csv" else 1000
                self.assertGreater(output.stat().st_size, minimum_size)
            self.assertEqual(saved_notice.call_count, 3)
        window.close()

    def test_export_button_is_glass_and_translates_in_both_languages(self):
        window = DashboardApp()
        self.assertEqual(window.export_button.text(), "Export")
        self.assertIsInstance(window.export_button, GlassMenuButton)
        self.assertIsInstance(window.export_menu, GlassMenu)
        self.assertFalse(window.export_button.icon().isNull())
        self.assertTrue(window.export_menu.testAttribute(Qt.WidgetAttribute.WA_TranslucentBackground))
        self.assertEqual(len(window.export_menu.actions()), 3)
        self.assertEqual(window.export_button.arrowAngle, 0)
        window.export_button.resize(180, 44)
        ltr_arrow = window.export_button.arrow_geometry()
        self.assertLessEqual(window.export_button.width() - ltr_arrow.right(), 16)
        show_finished = QSignalSpy(window.export_button._arrow_animation.finished)
        window.export_menu.aboutToShow.emit()
        self.assertTrue(show_finished.wait(1000), "Arrow-open animation did not finish")
        self.assertEqual(window.export_button.arrowAngle, 180)
        hide_finished = QSignalSpy(window.export_button._arrow_animation.finished)
        window.export_menu.aboutToHide.emit()
        self.assertTrue(hide_finished.wait(1000), "Arrow-close animation did not finish")
        self.assertEqual(window.export_button.arrowAngle, 0)
        window.toggle_language()
        self.assertIn("تصدير", window.export_button.text())
        rtl_arrow = window.export_button.arrow_geometry()
        self.assertLessEqual(rtl_arrow.left(), 15)
        self.assertGreater(window.export_button.width() - rtl_arrow.right(), 145)
        self.assertEqual(len(window.export_menu.actions()), 3)
        window.close()

    def test_custom_icons_and_refined_combo_theme(self):
        window = DashboardApp()
        self.assertIsInstance(window.chart_combo, GlassComboBox)
        self.assertIsInstance(window.import_button, GlassButton)
        self.assertEqual(window.import_button.layoutDirection(), Qt.LayoutDirection.LeftToRight)
        self.assertFalse(window.import_button.grab().toImage().isNull())
        self.assertFalse(window.windowIcon().isNull())
        self.assertFalse(window.nav_buttons["dashboard"].icon().isNull())
        self.assertTrue(all(not window.chart_combo.itemIcon(i).isNull() for i in range(window.chart_combo.count())))
        self.assertEqual(window.chart_combo.count(), 6)
        self.assertEqual(type(window.chart_combo.itemDelegate()).__name__, "GlassComboDelegate")
        self.assertIsInstance(window.color_combo, GlassColorPicker)
        self.assertEqual(window.color_combo.sizePolicy().horizontalPolicy(),
                         QSizePolicy.Policy.Expanding)
        self.assertEqual(window.color_combo.currentData(), window.color_combo.toolTip())
        swatches = window.color_combo.menu.findChildren(QToolButton, "colorSwatch")
        self.assertEqual(len(swatches), len(window.color_combo._colors))
        swatches[-1].click()
        self.assertEqual(window.color_combo.currentData(), window.color_combo._colors[-1])
        self.assertIn("QComboBox::down-arrow", window.styleSheet())
        window.chart_combo.showPopup(); self.app.processEvents()
        self.assertTrue(window.chart_combo.view().isVisible())
        self.assertFalse(window.chart_combo.view().verticalScrollBar().isVisible(),
                         "All six chart types should fit in the chart popup")
        popup = window.chart_combo.view().window()
        self.assertIsNone(popup.graphicsEffect(), "Native chart popup must not have a clipping graphics effect")
        self.assertFalse(popup.testAttribute(Qt.WidgetAttribute.WA_TranslucentBackground))
        window.chart_combo.hidePopup()
        window.chart_combo.setCurrentIndex(window.chart_combo.findData("scatter"))
        self.assertEqual(window.chart_combo.currentData(), "scatter")
        window.toggle_theme()
        self.assertIn("background:#FFFEFF", window.styleSheet())
        popup_base = window.chart_combo.view().palette().color(QPalette.ColorRole.Base)
        self.assertEqual(popup_base.name(), "#fffeff")
        window.toggle_language()
        self.assertEqual(window.import_button.layoutDirection(), Qt.LayoutDirection.RightToLeft)
        for combo in (window.chart_combo, window.x_combo, window.y_combo,
                      window.aggregation_combo):
            self.assertEqual(combo.layoutDirection(), Qt.LayoutDirection.RightToLeft)
            self.assertEqual(combo.view().layoutDirection(), Qt.LayoutDirection.RightToLeft)
        self.assertEqual(window.color_combo.layoutDirection(), Qt.LayoutDirection.RightToLeft)
        self.assertEqual(window.export_menu.layoutDirection(), Qt.LayoutDirection.RightToLeft)
        icon_rect, text_rect = window.import_button.label_geometry()
        self.assertGreater(icon_rect.left(), text_rect.right())
        self.assertIn("subcontrol-position:left center", window.styleSheet())
        self.assertIn("padding:9px 12px 9px 38px", window.styleSheet())
        window.toggle_language()
        self.assertTrue(all(combo.view().layoutDirection() == Qt.LayoutDirection.LeftToRight
                            for combo in (window.chart_combo, window.x_combo, window.y_combo,
                                          window.aggregation_combo)))
        self.assertEqual(window.color_combo.layoutDirection(), Qt.LayoutDirection.LeftToRight)
        icon_rect, text_rect = window.import_button.label_geometry()
        self.assertLess(icon_rect.right(), text_rect.left())
        window.close()


if __name__ == "__main__": unittest.main(verbosity=2)
