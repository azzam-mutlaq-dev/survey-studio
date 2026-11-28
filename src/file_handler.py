"""File import and export services."""
from datetime import datetime
from html import escape
from pathlib import Path
from io import BytesIO
import re
from src.processing import load_survey_csv, overview, aggregate
from src import statistics as stats_module


_SPREADSHEET_FORMULA = re.compile(r"^\s*[=+@＝＋＠－﹦﹢﹣﹫-]")
_PDF_FONT_FAMILY = None
_PDF_FONT_ID = None


def _safe_csv_text(value):
    """Prefix formula-like text cells so spreadsheet software treats them as text."""
    if isinstance(value, str) and _SPREADSHEET_FORMULA.match(value):
        return "'" + value
    return value


def load_csv(path):
    if not path: return None, "No file path provided."
    if Path(path).suffix.lower() != ".csv": return None, "Please select a valid .csv file."
    try:
        frame = load_survey_csv(path)
        if frame.empty: return None, "The CSV contains column headers but no response rows."
        return frame, None
    except Exception as exc:
        return None, str(exc)


def save_chart(fig, output_path):
    if fig is None: return False, "No chart is currently displayed to save."
    try:
        Path(output_path).parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(output_path, dpi=180, bbox_inches="tight", facecolor=fig.get_facecolor())
        return True, f"Chart saved to {output_path}"
    except Exception as exc:
        return False, f"Failed to save chart: {exc}"


def export_analysis_csv(df, output_path, x=None, y=None, operation="Count"):
    """Write grouped results as UTF-8 BOM CSV with spreadsheet formula neutralization."""
    if df is None:
        return False, "No dataset is loaded, nothing to export."
    if x not in df.columns or y not in df.columns:
        return False, "Select valid X and Y columns before exporting analysis."
    try:
        Path(output_path).parent.mkdir(parents=True, exist_ok=True)
        result = aggregate(df, x, y, operation).rename("value").reset_index()
        result = result.apply(lambda column: column.map(_safe_csv_text))
        result.columns = [_safe_csv_text(str(column)) for column in result.columns]
        result.to_csv(output_path, index=False, encoding="utf-8-sig")
        return True, f"Analysis exported to {output_path}"
    except Exception as exc:
        return False, f"Failed to export analysis CSV: {exc}"


def generate_report(df, dataset_name, output_path):
    """Backward-compatible UTF-8 text summary exporter."""
    if df is None: return False, "No dataset is loaded, nothing to report."
    try:
        Path(output_path).parent.mkdir(parents=True, exist_ok=True)
        body = ["SURVEY STUDIO — SUMMARY REPORT", f"Generated: {datetime.now():%Y-%m-%d %H:%M}", f"Dataset: {dataset_name}", f"Rows: {len(df)}", f"Columns: {len(df.columns)}", "", stats_module.format_summary_text(df)]
        Path(output_path).write_text("\n".join(body), encoding="utf-8")
        return True, f"Report generated at {output_path}"
    except Exception as exc:
        return False, f"Failed to generate report: {exc}"


def export_pdf(df, dataset_name, figure, output_path, *, language="en", theme="light", operation=None, x=None, y=None, kind=None):
    """Export a searchable PDF report with Qt's direct PDF writer and text layout."""
    global _PDF_FONT_FAMILY, _PDF_FONT_ID
    if df is None: return False, "No dataset is loaded, nothing to report."
    try:
        import matplotlib
        from PySide6.QtGui import QTextDocument, QPageLayout, QPageSize, QImage, QPdfWriter, QFontDatabase
        from PySide6.QtCore import QMarginsF, QUrl
        if _PDF_FONT_FAMILY is None:
            font_path = Path(matplotlib.get_data_path()) / "fonts" / "ttf" / "DejaVuSans.ttf"
            _PDF_FONT_ID = QFontDatabase.addApplicationFont(str(font_path))
            families = QFontDatabase.applicationFontFamilies(_PDF_FONT_ID)
            if _PDF_FONT_ID < 0 or not families:
                raise OSError(f"Could not register the bundled report font at {font_path}.")
            _PDF_FONT_FAMILY = families[0]
        Path(output_path).parent.mkdir(parents=True, exist_ok=True)
        ar = language == "ar"
        direction = "rtl" if ar else "ltr"
        labels = ({"report":"تقرير تحليل الاستبيان", "generated":"تاريخ الإنشاء", "summary":"ملخص الاستبيان", "responses":"الاستجابات", "columns":"الأعمدة", "missing":"القيم الناقصة", "unique":"الإجابات الفريدة", "mean":"المتوسط الرقمي", "range":"النطاق الرقمي", "analysis":"نتائج التحليل", "grouped":"النتائج المجمّعة", "column":"العمود", "mean_stat":"المتوسط", "median":"الوسيط", "min":"الأدنى", "max":"الأعلى", "std":"الانحراف المعياري", "count":"العدد", "sum":"المجموع", "op_mean":"المتوسط", "no_numeric":"لا توجد بيانات رقمية."} if ar else {"report":"Survey analysis report", "generated":"Generated", "summary":"Survey summary", "responses":"Responses", "columns":"Columns", "missing":"Missing values", "unique":"Unique answers", "mean":"Numeric mean", "range":"Numeric range", "analysis":"Analysis results", "grouped":"Grouped results", "column":"Column", "mean_stat":"Mean", "median":"Median", "min":"Min", "max":"Max", "std":"Std", "count":"Count", "sum":"Sum", "op_mean":"Mean", "no_numeric":"No numeric values detected."})
        summary = overview(df)
        stats_rows = []
        for col, values in stats_module.compute_summary(df).items():
            stats_rows.append(f"<tr><td>{escape(str(col))}</td><td dir='ltr'>{values['mean']}</td><td dir='ltr'>{values['median']}</td><td dir='ltr'>{values['min']}</td><td dir='ltr'>{values['max']}</td><td dir='ltr'>{values['std']}</td></tr>")
        stats_table = "".join(stats_rows) or f"<tr><td colspan='6'>{labels['no_numeric']}</td></tr>"
        analysis_rows = ""
        if x in df.columns and y in df.columns and operation in {"Count", "Sum", "Mean"}:
            try:
                grouped = aggregate(df, x, y, operation).head(15)
                analysis_rows = "".join(f"<tr><td>{escape(str(key))}</td><td dir='ltr'>{value:,.4g}</td></tr>" for key, value in grouped.items())
            except Exception:
                analysis_rows = ""
        chart_html = ""
        chart_image = QImage()
        if figure is not None:
            report_figure = figure
            if x in df.columns and y in df.columns and operation in {"Count", "Sum", "Mean"} and kind in {"bar", "pie", "donut", "line", "histogram", "scatter"}:
                try:
                    from src.charts import chart_figure
                    report_figure = chart_figure(df, x, y, operation, kind, theme="light", language=language)
                except Exception:
                    report_figure = figure
            buffer = BytesIO(); report_figure.savefig(buffer, format="png", dpi=150, bbox_inches="tight")
            chart_image = QImage.fromData(buffer.getvalue())
            if chart_image.isNull():
                raise OSError("Could not encode the report chart as an image.")
            if report_figure is not figure:
                from matplotlib import pyplot as plt
                plt.close(report_figure)
            chart_html = f"<h2>{labels['analysis']}</h2><p align='center'><img width='520' src='survey-chart.png'/></p><br/>"
        stats_html = f"<table><thead><tr><th>{labels['column']}</th><th dir='ltr'>{labels['mean_stat']}</th><th dir='ltr'>{labels['median']}</th><th dir='ltr'>{labels['min']}</th><th dir='ltr'>{labels['max']}</th><th dir='ltr'>{labels['std']}</th></tr></thead><tbody>{stats_table}</tbody></table>"
        operation_key = {"mean": "op_mean", "sum": "sum", "count": "count"}.get(str(operation).lower())
        operation_label = labels.get(operation_key, str(operation or 'Value'))
        analysis_html = f"<div style='page-break-before:{'always' if chart_html else 'auto'}'><h2>{labels['grouped']}</h2><h3>{escape(str(x or ''))} · {escape(str(y or ''))} · {escape(operation_label)}</h3><table><thead><tr><th>{escape(str(x or 'Category'))}</th><th>{escape(operation_label)}</th></tr></thead><tbody>{analysis_rows}</tbody></table></div>" if analysis_rows else ""
        html = f"""<!doctype html><html dir='{direction}'><head><meta charset='utf-8'><style>
        body {{ font-family:'{escape(_PDF_FONT_FAMILY)}'; color:#202a40; font-size:10pt; }}
        h1 {{ color:#4d5fca; font-size:23pt; }} h2 {{ color:#4d5fca; margin-top:22px; }}
        .meta {{ color:#68748a; }} .cards {{ background:#f0f3ff; padding:12px; border-radius:10px; }}
        table {{ width:100%; border-collapse:collapse; margin:12px 0; }} th {{ background:#edf0fb; }} td,th {{ border:1px solid #dce2ef; padding:7px; text-align:{'right' if ar else 'left'}; }}
        img {{ max-width:100%; }}
        </style></head><body><h1>{labels['report']}</h1>
        <p class='meta'>{labels['generated']}: &#x2066;{datetime.now():%Y-%m-%d %H:%M}&#x2069; &nbsp; · &nbsp; &#x2066;{escape(str(dataset_name))}&#x2069;</p>
        <h2>{labels['summary']}</h2><div class='cards'>
        {labels['responses']}: <span dir='ltr' style='direction:ltr;unicode-bidi:embed;display:inline-block;'>{summary['rows']:,}</span> &nbsp; · &nbsp; {labels['columns']}: <span dir='ltr' style='direction:ltr;unicode-bidi:embed;display:inline-block;'>{summary['columns']}</span><br/>
        {labels['missing']}: <span dir='ltr' style='direction:ltr;unicode-bidi:embed;display:inline-block;'>{summary['missing']:,}</span> &nbsp; · &nbsp; {labels['unique']}: <span dir='ltr' style='direction:ltr;unicode-bidi:embed;display:inline-block;'>{summary['unique']:,}</span><br/>
        {labels['mean']}: &#x2066;{summary['mean'] if summary['mean'] is not None else '—'}&#x2069; &nbsp; · &nbsp; {labels['range']}: &#x2066;{summary['min'] if summary['min'] is not None else '—'} — {summary['max'] if summary['max'] is not None else '—'}&#x2069;
        </div><h2>{'الإحصاءات الوصفية' if ar else 'Descriptive statistics'}</h2>{stats_html}{chart_html}{analysis_html}</body></html>"""
        doc = QTextDocument(); doc.addResource(QTextDocument.ResourceType.ImageResource, QUrl("survey-chart.png"), chart_image); doc.setHtml(html); doc.setDocumentMargin(32)
        writer = QPdfWriter(str(output_path)); writer.setResolution(300); writer.setPageSize(QPageSize(QPageSize.PageSizeId.A4)); writer.setPageMargins(QMarginsF(10, 10, 10, 10), QPageLayout.Unit.Millimeter)
        doc.print_(writer)
        if not Path(output_path).is_file() or Path(output_path).stat().st_size < 1000:
            raise OSError("Qt did not produce a valid PDF file.")
        return True, f"Report exported to {output_path}"
    except Exception as exc:
        return False, f"Failed to export PDF: {exc}"
