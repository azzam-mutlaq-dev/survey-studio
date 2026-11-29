# Developer Notes

## Architecture and responsiveness

`main.py` launches the Qt application through `src.gui`. `src/gui.py` owns the dashboard and event wiring. `src/processing.py` loads CSV data, infers types, computes overview metrics, and aggregates; `src/statistics.py` computes descriptive summaries; `src/charts.py` creates Matplotlib figures; and `src/file_handler.py` handles CSV, PNG, text and PDF operations. `src/localization.py` stores UI text, while `src/ui/` contains reusable controls and themes. Keep changes incremental and regression-tested; the comparatively large GUI module should not be rewritten wholesale.

CSV import and follow-on summary, table, and chart operations currently run synchronously in the GUI thread. The complete CSV is loaded into memory; only the visible response-table rows are capped at 1,000. There is no explicit file-size limit, background worker, progress indicator, or cancellation. Large files may therefore make the application unresponsive even if pandas finishes processing them quickly. See P1 in `../project/ROADMAP.md` before treating the app as suitable for large datasets.

A final local performance snapshot used a deterministic 100,000-row, two-column CSV with eight groups, integer scores, and 1,091,092 bytes. On Linux x86_64 with Python 3.12.3, `load_survey_csv` took 0.0135 seconds; `overview` plus `aggregate` took 0.0122 seconds. Peak process RSS increased by 9.14 MiB in that run. CSV creation, Qt table population, chart drawing, PDF export, cold-start overhead, and slower machines are not represented by those timings. This is one measurement, not a capacity or responsiveness guarantee.

## Local validation

The isolated QA environment resolved the current ranges in `requirements.txt`, `requirements-dev.txt`, and `requirements-build.txt` on Linux/Python 3.12.3. Run application checks from `project/`; run the CFF metadata check from the repository root:

```bash
cd project
python -m pip install -r requirements-dev.txt
QT_QPA_PLATFORM=offscreen MPLCONFIGDIR=/tmp/survey-studio-matplotlib coverage run --branch -m pytest -v
coverage report --show-missing
ruff check --select E4,E9,F .
bandit -r src -f txt
python tools/check_secrets.py
pip-audit -r requirements.txt
pip-audit -r requirements-dev.txt
pip-audit -r requirements-build.txt
cd .. && cffconvert --validate
```

`tools/check_secrets.py` fails closed if detect-secrets reports any finding; the project currently has no baseline or allowlist. Review findings securely before changing scanner behavior, remove and rotate any confirmed credential, and never commit a secret to make the check pass.

**2026-11-28 clean Linux result:** the final rerun passed 52 pytest tests and 9 subtests in 16.83 seconds. Branch-aware total coverage was 90% (1,410 statements, 99 missed; 340 branches, 66 partial); `src/statistics.py` had 100% statement/branch coverage. The run emitted 88 `DeprecationWarning`s from Matplotlib's Qt backend querying Qt's deprecated `AA_UseHighDpiPixmaps` attribute; these were not suppressed. A prior `unittest` run reported three uncollectable objects at interpreter shutdown; pytest did not reproduce that `ResourceWarning`, so its cause remains unresolved. Ruff reported all selected checks passed. Bandit reported zero findings across 1,681 lines in `src/`; detect-secrets loaded 27 plugins and reported zero findings across 88 tracked/non-ignored project files; `cffconvert --validate` accepted CFF 1.2.0. `pip-audit` reported no known vulnerabilities for runtime, development, and build manifests. See `../compliance/SBOM.cdx.json` for the point-in-time Linux QA environment inventory (69 components); manifests remain ranges rather than a lockfile. These are local results and do not establish hosted CI or native Windows/macOS success. GitHub Actions is configured to test, package, and run a 10-second process-survival check on Linux, Windows, Apple Silicon macOS (`macos-latest`), and Intel macOS (`macos-15-intel`).

## PDF and localization limits

PDF regression tests exercise Arabic, English, mixed text, dates, negative and large numbers, long names, tables, pagination, text-only reports, and all six chart types. Generated mixed-script pages were opened through Qt PDF APIs and rendered with Poppler (`pdftoppm`); text extraction was checked with Qt and Poppler (`pdftotext`). The inspected Arabic page appearance was readable at the reviewed scale, but extraction does not preserve all Arabic character joining or mixed-direction order. Some Arabic characters are split or reordered. A mixed Arabic/Latin filename can also be visually non-obvious. Visual rendering, selectable/searchable text, and exact extraction fidelity are separate outcomes; no claim is made that the extraction issue is fixed. Review `../reports/QUALITY-REPORT.md` before relying on bilingual PDFs.

## Packaging and platform boundaries

The first PyInstaller attempt with an isolated spec directory failed because relative `--add-data` paths were resolved beneath the temporary spec directory. The workflow now passes absolute workspace paths. A subsequent Linux one-folder build completed, was archived, re-extracted, and its executable stayed alive for 10 seconds under Qt's offscreen platform. The QA-only archive SHA-256 is `7b98db5b191455c83b95fc1aa482cdcb41dec5e9e208049bc992e7c55ff6ad58`; it is stored outside the repository at `/home/ubuntu/surveystudio-followup/qa/artifacts/packages/SurveyStudio-linux-x86_64-py312-qa.tar.gz`. PyInstaller warned that several XCB host libraries were unavailable, including `libxcb-icccm`, `libxcb-render-util`, `libxcb-cursor`, `libxcb-keysyms`, and `libxcb-image`. The process-survival check only checks that the packaged executable remains alive for 10 seconds after extraction; it does not prove UI readiness, interaction, export behavior, or clean installation. `sh -n build_macos.sh` passed, but the Mac build script was not run on macOS; `.app`, signing, and notarization remain untested. GitHub-hosted jobs are configured for both macOS architectures: GitHub's runner reference currently maps `macos-latest` to Apple Silicon arm64 and `macos-15-intel` to Intel x64. No success should be claimed until the current revision's Actions results finish. Do not infer platform acceptance from the Linux result.

## Security and licensing

Final Ruff, Bandit, pip-audit, SBOM comparison, CFF validation, and detect-secrets outcomes are recorded in `../reports/QUALITY-REPORT.md` and `../reports/SECURITY-REVIEW.md`. They are limited tool checks, not a professional security audit. The 49 original visual assets and three supplied sample/report files remain preserved outside the project with a checksum manifest; they are excluded from the follow-up package because rights and provenance could not be verified. The new Lucide notices and deterministic sample-data provenance are documented in `../compliance/THIRD_PARTY_NOTICES.md`. The user supplied the exact MIT copyright text and citation author/license/repository values, which were applied; `../../../../CITATION.cff` points to https://github.com/azzam-mutlaq-dev/survey-studio, and the supplied authority has not been independently verified. PySide6 6.12.0 package metadata lists LGPL/GPL alternatives; the applicable Qt redistribution obligations and native libraries in a frozen build have not been cleared. Review those obligations before preparing a distributable binary.
