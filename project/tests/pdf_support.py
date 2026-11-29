"""Cross-platform PDF rendering, extraction, and synthetic-artifact helpers."""
import os
import re
import shutil
import unicodedata
from pathlib import Path

from PySide6.QtCore import QCoreApplication, QEvent, QSize
from PySide6.QtPdf import QPdfDocument
from pypdf import PdfReader


_ARABIC_YEH_KAF = str.maketrans({"ی": "ي", "ک": "ك"})


def normalize_pdf_text(text):
    """Normalize presentation forms, control marks, and whitespace for assertions."""
    text = unicodedata.normalize("NFKC", text).translate(_ARABIC_YEH_KAF)
    text = "".join(
        " " if char.isspace() else "" if unicodedata.category(char)[0] == "C" else char
        for char in text
    )
    return " ".join(text.split())


def pdf_contains(text, marker):
    """Match RTL anchors in either logical or visual extraction order."""
    normalized = normalize_pdf_text(text)
    marker = normalize_pdf_text(marker)
    if marker in normalized:
        return True
    if any("\u0600" <= char <= "\u06ff" for char in marker):
        # Some Poppler builds insert spaces between glyph clusters in Arabic runs.
        # Compare the same anchor with extractor-added whitespace removed.
        compact_text = re.sub(r"\s+", "", normalized)
        compact_marker = re.sub(r"\s+", "", marker)
        return compact_marker in compact_text or compact_marker[::-1] in compact_text
    return False


def compact_pdf_identifier(text):
    """Join extractor-inserted spaces inside identifiers while preserving characters."""
    return re.sub(r"\s+", "", normalize_pdf_text(text))


def compact_number_text(text):
    """Remove grouping separators/whitespace when checking extracted digit runs."""
    return re.sub(r"[\s,]", "", normalize_pdf_text(text))


def load_pdf_text(test_case, app, path):
    """Open and render every PDF page with Qt, then extract with independent pypdf."""
    path = Path(path)
    pdf = QPdfDocument(app)
    try:
        pdf.load(str(path))
        test_case.assertEqual(pdf.status(), QPdfDocument.Status.Ready)
        page_count = pdf.pageCount()
        test_case.assertGreaterEqual(page_count, 1)
        for page_number in range(page_count):
            image = pdf.render(page_number, QSize(300, 425))
            test_case.assertFalse(image.isNull(), f"PDF page {page_number + 1} did not render.")
            colors = set()
            step_x = max(1, image.width() // 60)
            step_y = max(1, image.height() // 60)
            for y in range(0, image.height(), step_y):
                for x in range(0, image.width(), step_x):
                    colors.add(image.pixelColor(x, y).rgba())
            test_case.assertGreater(
                len(colors), 3,
                f"PDF page {page_number + 1} appears blank or has no visible report content.",
            )
    finally:
        pdf.close()
        pdf.deleteLater()
        QCoreApplication.sendPostedEvents(pdf, QEvent.Type.DeferredDelete)
        app.processEvents()

    with path.open("rb") as source:
        reader = PdfReader(source)
        text = "\n".join(page.extract_text() or "" for page in reader.pages)
        test_case.assertEqual(len(reader.pages), page_count)
    return text, page_count


def preserve_test_pdfs(test_case, temporary_directory):
    """Copy only generated, synthetic test PDFs to an explicitly configured CI folder."""
    destination = os.environ.get("SURVEY_STUDIO_PDF_DEBUG_DIR")
    if not destination:
        return
    destination = Path(destination)
    destination.mkdir(parents=True, exist_ok=True)
    prefix = f"{test_case.__class__.__name__}-{test_case._testMethodName}"
    for path in Path(temporary_directory).glob("*.pdf"):
        shutil.copy2(path, destination / f"{prefix}-{path.name}")
