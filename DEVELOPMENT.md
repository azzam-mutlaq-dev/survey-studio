# Developer Notes

## Architecture and responsiveness

`main.py` launches the Qt application through `src.gui`. `src/gui.py` owns the dashboard and event wiring. `src/processing.py` loads CSV data, infers types, computes overview metrics, and aggregates; `src/statistics.py` computes descriptive summaries; `src/charts.py` creates Matplotlib figures; and `src/file_handler.py` handles CSV, PNG, text and PDF operations. `src/localization.py` stores UI text, while `src/ui/` contains reusable controls and themes. Keep changes incremental and regression-tested; the comparatively large GUI module should not be rewritten wholesale.

CSV import and follow-on summary, table, and chart operations currently run synchronously in the GUI thread. The complete CSV is loaded into memory; only the visible response-table rows are capped at 1,000. There is no explicit file-size limit, background worker, progress indicator, or cancellation. Large files may therefore make the application unresponsive even if pandas finishes processing them quickly. See P1 in `ROADMAP.md` before treating the app as suitable for large datasets.

A final local performance snapshot used a deterministic 100,000-row, two-column CSV with eight groups, integer scores, and 1,091,092 bytes. On Linux x86_64 with Python 3.12.3, `load_survey_csv` took 0.0135 seconds; `overview` plus `aggregate` took 0.0122 seconds. Peak process RSS increased by 9.14 MiB in that run. CSV creation, Qt table population, chart drawing, PDF export, cold-start overhead, and slower machines are not represented by those timings. This is one measurement, not a capacity or responsiveness guarantee.

## Local validation

The isolated QA environment resolved the current ranges in `requirements.txt`, `requirements-dev.txt`, and `requirements-build.txt` on Linux/Python 3.12.3. Run the automated suite and static checks from the project root:

```bash
python -m pip install -r requirements-dev.txt
QT_QPA_PLATFORM=offscreen MPLCONFIGDIR=/tmp/survey-studio-matplotlib coverage run --branch -m unittest discover -s tests -v
coverage report --show-missing
ruff check --select E4,E9,F .
bandit -r src
pip-audit -r requirements.txt
pip-audit -r requirements-dev.txt
pip-audit -r requirements-build.txt
```

**2026-11-26 local result:** 45 tests passed in 5.956 seconds. Branch-aware total coverage was 91% (1,374 statements, 90 missed; 322 branches, 62 partial); `src/statistics.py` had 100% statement/branch coverage. At interpreter shutdown, Python emitted `ResourceWarning: gc: 3 uncollectable objects at shutdown`; this warning remains unresolved and is not suppressed. Ruff reported all selected checks passed. Bandit reported zero findings in `src/`. `pip-audit` reported no known vulnerabilities for all three declared requirement manifests and the exact resolved QA environment. The QA environment's bootstrap pip 24.0 had findings earlier in the review; pip was upgraded to 26.3 before the final clean environment audit. See `SBOM.cdx.json` for the environment inventory; manifests remain ranges rather than a lockfile.

## PDF and localization limits

PDF regression tests exercise Arabic, English, mixed text, dates, negative and large numbers, long names, tables, pagination, text-only reports, and all six chart types. Generated mixed-script pages were opened through Qt PDF APIs and rendered with Poppler (`pdftoppm`); text extraction was checked with Qt and Poppler (`pdftotext`). The inspected Arabic page appearance was readable at the reviewed scale, but extraction does not preserve all Arabic character joining or mixed-direction order. Some Arabic characters are split or reordered. A mixed Arabic/Latin filename can also be visually non-obvious. Visual rendering, selectable/searchable text, and exact extraction fidelity are separate outcomes; no claim is made that the extraction issue is fixed. Review `QUALITY-REPORT.md` before relying on bilingual PDFs.

## Packaging and platform boundaries

The final Linux PyInstaller one-folder build completed locally using absolute input paths and QA-only output directories. The frozen GUI remained active during a 15-second offscreen smoke launch, which ended at the expected timeout (124). PyInstaller warned that several XCB host libraries were unavailable, including `libxcb-icccm`, `libxcb-render-util`, `libxcb-cursor`, `libxcb-keysyms`, and `libxcb-image`. This was not a clean-machine install or interactive native-desktop test. `sh -n build_macos.sh` passed, but the Mac build script was not run on macOS; `.app`, signing, and notarization remain untested. No Windows or hosted Actions result is included in this local review; check the public repository's Actions page for current results. Do not infer platform success from the Linux result.

## Security and licensing

Final Ruff, Bandit, pip-audit, SBOM comparison, CFF validation, and detect-secrets outcomes are recorded in `QUALITY-REPORT.md` and `SECURITY-REVIEW.md`. They are limited tool checks, not a professional security audit. The 49 original visual assets and three supplied sample/report files remain preserved outside the project with a checksum manifest; they are excluded from the follow-up package because rights and provenance could not be verified. The new Lucide notices and deterministic sample-data provenance are documented in `THIRD_PARTY_NOTICES.md`. The user supplied the exact MIT copyright text and citation author/license/repository values, which were applied; `CITATION.cff` points to https://github.com/azzam-mutlaq-dev/survey-studio, and the supplied authority has not been independently verified. PySide6 6.12.0 package metadata lists LGPL/GPL alternatives; the applicable Qt redistribution obligations and native libraries in a frozen build have not been cleared. Review those obligations before preparing a distributable binary.
