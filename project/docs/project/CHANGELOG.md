# Changelog

All notable changes to Survey Studio are documented here. The project has not yet published a tagged release.

## Unreleased — QA follow-up (2026-11-28)

- Preserve literal CSV text values such as `NA`, `N/A`, and `NULL` while retaining empty fields as missing; reject short/malformed records and validate row field counts.
- Harden CSV export against full-width spreadsheet formula prefixes and sort line-chart dates chronologically without dropping points.
- Add a new project logo mark and real English/Arabic UI screenshots captured from the running application with the deterministic fictional sample. The excluded original assets remain untouched and outside the project tree.
- Add `pytest` and `pypdf` development/test dependencies plus a numeric-category line-chart regression check; the clean Linux run passed 52 tests and 9 subtests with 90% branch-aware total coverage. The run emitted 88 unsuppressed Qt-backend deprecation warnings; see `docs/guides/DEVELOPMENT.md`.
- Extend PDF tests and preserve synthetic review PDFs for CI; 14 local PDFs were opened, rendered, text-checked, and inspected with Poppler on Linux. PDF extraction and mixed-direction filename behavior remain imperfect, and some multi-page reports contain substantial unused space.
- Fix PyInstaller resource paths after the first isolated-spec build attempt could not resolve relative data; the Linux one-folder package then built, survived a 10-second post-archive launch check, and was retained as a QA artifact only. Native dependency warnings remain, and other OS builds await hosted CI.
- Add Bandit, detect-secrets, and CFF validation to development requirements and the cross-platform workflow; add explicit workflow checks and a fresh-runner process-survival check. Add CodeQL workflow, weekly Dependabot version updates, and a reproducible package archival helper.
- Regenerate the CycloneDX SBOM from the expanded clean QA environment and update third-party notices after final dependency checks. No hosted result or stable-release claim is made until the current revision's jobs complete.
- Run tests, PyInstaller builds, and fresh-runner process-survival checks on both Apple Silicon (`macos-latest`) and Intel (`macos-15-intel`) macOS runners, in addition to Linux and Windows; hosted results remain pending for the revision that adds this matrix.
- Change the fail-closed secret scanner to enumerate tracked and non-ignored untracked Git files, avoiding generated Git-ignored cache sentinels without adding a baseline or allowlist.

## Unreleased — follow-up review (2026-11-26)

- Detect duplicate CSV headers before pandas can rename them, including duplicate headings after a leading blank row. Reject malformed header quoting with an actionable error.
- Prevent analysis CSV export when no valid X/Y selection exists; keep the real category `(Missing)` distinct from missing cells.
- Improve table direction, header width/tooltip, control accessibility labels, and chart error-state recovery. Replace the hard-coded `1.0` footer with an explicit unreleased label.
- Add a deterministic 60-row fictional sample and generator. Repeated generation produced the same SHA-256; the sample contains no imported real-person data.
- Replace 25 undocumented legacy icon files with Lucide Static 1.80.0 SVGs, add its ISC/MIT notice, and use a chart mark instead of the unverified original logo. Exclude the other original visual files and old sample/report files from the project copy; preserve originals outside the project tree with a checksum manifest.
- Expand regressions for large CSVs, export safety, missing-value categories, RTL/LTR layout, accessibility labels, chart recovery, six chart types, and PDF output. The current clean Linux environment passed 45 tests with 91% branch-aware total coverage; a shutdown `ResourceWarning` about three uncollectable objects remains unresolved.
- Re-audit runtime/dev/build requirements, scan the exact resolved QA environment after upgrading vulnerable bootstrap pip 24.0 to 26.3, generate `../compliance/SBOM.cdx.json`, and document a 100,000-row processing benchmark.
- Record that Arabic PDF pages were visually readable in the tested Linux rendering, while text extraction still splits/reorders some Arabic text and mixed Arabic/Latin filename order remains imperfect.
- A local Linux PyInstaller smoke build completed with missing-XCB-library warnings; macOS, Windows, and hosted GitHub Actions were untested at the 2026-11-26 audit cutoff. No push or public repository existed at that cutoff; a separate source-only public repository was created by explicit user direction on 2026-11-27. No tag, release, or binary publication is part of this follow-up.
- Apply the user-supplied MIT copyright notice and citation author/license/repository values. Normalize the CFF fields to schema-valid CFF 1.2.0 and validate with `cffconvert`; `repository-code` now points to https://github.com/azzam-mutlaq-dev/survey-studio. Identity and authority remain unverified independently.

## Previous local review — historical results, not the current baseline

- Expanded statistical edge-case tests; `src/statistics.py` reached 100% statement/branch coverage in the local run.
- Added PDF regression coverage for Arabic, English, mixed scripts, negative/large numbers, dates, long names, tables, six chart types, and multi-page reports.
- Improved RTL PDF number isolation, date/name direction marks, and Arabic statistics/aggregation labels; a mixed-script filename-ordering limitation remains documented.
- Generated and visually reviewed synthetic PDF samples. Arabic extraction and some mixed-script names remain imperfect; see `docs/reports/QUALITY-REPORT.md`.
- Added filename-by-filename `../compliance/THIRD_PARTY_NOTICES.md`; unknown asset and sample-data source/license claims remain blocked pending owner confirmation.
- Ran detect-secrets on all source/config/report/CSV files (zero findings), Bandit on application source (zero findings), and pip-audit for runtime/dev/build manifests (no known vulnerabilities at review time).
- Ran the Linux unit/coverage/Ruff/dependency and PyInstaller checks locally. Hosted GitHub Actions, macOS, and Windows were not tested.
- Added macOS manual verification instructions, a gated `docs/project/ROADMAP.md`, and `docs/project/GITHUB-METADATA.md`; no GitHub repository, push, tag, or release was created.

## Earlier unreleased work

- Added spreadsheet-formula neutralization for text cells and headers written to CSV exports, with synthetic security regression tests.
- Improved fallback selection between Arabic Windows-1256 and Western Windows-1252 CSV files.
- Fixed PDF chart embedding using Qt document resources; chart-plus-grouped-results reports use a continuation page to keep result tables together.
- Added branch coverage reporting, focused Ruff checks, dependency auditing, GitHub Actions quality jobs, issue forms, and pull-request guidance.
- Replaced machine-specific absolute paths in the PyInstaller spec with paths resolved from the spec directory.
- Added bilingual setup documentation, architecture notes, contribution and security policies, a code of conduct, citation metadata, and audit reports.
- Recorded limitations: Linux-only local build validation, mixed-direction PDF text presentation, unverified third-party asset provenance, and no public release.

## Initial project snapshot

- Bilingual PySide6 desktop interface, CSV import, descriptive statistics, aggregation, six chart types, and PNG/CSV/PDF export.
