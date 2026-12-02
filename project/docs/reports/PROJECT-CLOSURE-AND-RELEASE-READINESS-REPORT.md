# Project Closure and Release-Readiness Report

**Project:** Survey Studio  
**Repository:** https://github.com/azzam-mutlaq-dev/survey-studio  
**Audit date:** 2026-12-02  
**Starting commit:** `faddaea72cf90d7599974af988bf5341eaa8d9db`  
**Merged implementation commit:** `1cac561` on `main`  
**Pull Request:** [#23](https://github.com/azzam-mutlaq-dev/survey-studio/pull/23), squashed and merged after 26 successful checks  

## Final decision

**CONDITIONAL PASS for source-level hardening; NOT READY for a stable binary release.**

The source project is testable and the fixable defects found in this audit were corrected with regression tests. The project still cannot be declared Stable or Production Ready because Qt/PySide6 redistribution and relicensing obligations remain unresolved, interactive acceptance of frozen packages on native Windows and macOS is not available in this environment, macOS signing/notarization is not configured, and runtime/build dependencies are not locked for reproducibility.

## Starting state

The checkout was clean at `faddaea`. It contained the bilingual README, the PySide6 desktop application, 53 passing tests and 9 subtests in the baseline local run, CI and CodeQL workflows, temporary package-building workflows, compliance reports, and a roadmap that already documented several release blockers. No tag or GitHub Release was present in the checkout.

The public GitHub repository showed the latest `main` Quality and CodeQL runs completed successfully for `faddaea` on 2026-12-02. Those runs prove automated CI completion for that revision; they do not prove native interactive acceptance or legal clearance.

## Findings register

| ID | Severity | Finding | Status and evidence |
|---|---|---|---|
| DATA-001 | Medium | Blank CSV headers were normalized during validation but pandas could expose `Unnamed` names in the final frame. | **Fixed.** The final DataFrame now receives the validated normalized headers. Regression test covers `,b` headers. |
| DATA-002 | High | NUL bytes in a CSV cell were silently converted by pandas instead of being rejected. | **Fixed.** Import rejects NUL bytes before decoding. Regression test asserts an actionable `ValueError`. |
| DATA-003 | Medium | Unbounded CSV input could consume excessive memory or block the local application. | **Partially fixed.** A 256 MiB file limit and 512-column limit were added. Full row/field quotas and background processing remain open. |
| CHART-001 | Medium | `Inf` values could reach histogram rendering and expose a Matplotlib range error. | **Fixed.** Non-finite values are discarded before histogram rendering; empty numeric input produces an application error. |
| CHART-002 | Medium | `Inf` values could reach pie/donut rendering and expose a low-level Matplotlib error. | **Fixed.** Aggregation excludes non-finite numeric values and reports when no usable numeric values remain. |
| CHART-003 | Medium | Scatter could create an apparently valid figure with no valid X/Y pair. | **Fixed.** Empty numeric pairs now raise a clear error. |
| CHART-004 | Medium | Mixed categorical/numeric X values could silently discard text categories. | **Fixed.** Scatter selects numeric mode only when the whole non-missing X column is numeric; otherwise it preserves categorical labels. |
| UI-001 | Medium | Main controls and the response table lacked explicit accessibility names. | **Fixed.** Import, navigation, language, theme, chart options, and table names are assigned during translation. Regression assertions cover the controls. |
| UI-002 | Medium | CSV loading, table population, aggregation, and chart rendering remain synchronous in the GUI thread. | **Open.** This is documented in the roadmap and requires a larger QThread/worker design with cancellation and state protection. |
| SEC-001 | Low | Requirements use version ranges and no reproducible lock/constraints set exists. | **Open.** `pip-audit` is clean for the currently resolved environment, but future resolution is not reproducible. |
| PKG-001 | High | CI archives previously omitted project LICENSE, third-party notices, and SBOM. | **Fixed in source workflow helper.** `archive_built_app.py` now fails closed if required legal files are missing and adds them under `LEGAL/`. A local Linux archive verified all five required files. |
| PKG-002 | High | The existing SBOM describes a QA environment rather than each frozen artifact. | **Open.** Per-platform artifact SBOM generation still requires a dedicated build/release process. |
| PKG-003 | Critical | Qt/PySide6/Shiboken licensing path, native module inventory, notices, and relink/source obligations are not resolved. | **Open external gate.** This requires a deliberate LGPL/GPL/commercial decision and legal/technical review for each distribution path. No legal compliance claim is made here. |
| PKG-004 | High | Packaged-app smoke testing checks process survival for 10 seconds but not UI workflows or exports. | **Open.** Native interactive acceptance remains required on each target OS/architecture. |
| PKG-005 | High | macOS signing and notarization are not configured. | **Open external gate.** Requires Apple Developer credentials, certificates, entitlements, and notarization service access. |
| RIGHTS-001 | Medium | The generated branding mark has provenance documentation but no independently verified copyright/trademark exclusivity. | **Open external gate.** Replace with an asset having explicit redistribution rights or obtain and record appropriate permission. |
| DOC-001 | High | Historical reports contained contradictory statements about `main` branch protection. | **Documented open issue.** GitHub settings require a fresh authenticated API check; local source cannot prove current branch-protection state. |
| DOC-002 | Medium | Several documents still contain historical test counts or historical PR status. | **Partially fixed.** The Arabic README now reports the current 56-test local run and links this report. Historical reports remain historical evidence and must be labeled carefully during the next documentation pass. |
| DOC-003 | Medium | Older release reports refer to commits that are not present in the shallow checkout. | **Documented limitation.** Claims are retained as historical references and are not treated as proof for this audit branch. |

## Changes implemented

The following files were changed on the audit branch:

- `project/src/processing.py`: added defensive CSV size/column limits, NUL rejection, stable normalized headers, and non-finite numeric filtering for aggregation and overview metrics.
- `project/src/charts.py`: filtered non-finite histogram values, validated scatter pairs, and corrected mixed categorical/numeric scatter selection.
- `project/src/gui.py`: added explicit accessibility names for primary controls and the response table.
- `project/tests/test_dashboard.py`: added regression coverage for blank headers, NUL bytes, empty/mixed scatter data, non-finite chart input, and accessibility names.
- `project/tools/archive_built_app.py`: added fail-closed inclusion of `LICENSE`, third-party notices, SBOM, Lucide license, and DejaVu font license in every archive.
- `project/README.ar.md`: updated the current local test count and linked this report.
- `project/docs/README.md`: indexed this report in English and Arabic.
- `project/docs/reports/PROJECT-CLOSURE-AND-RELEASE-READINESS-REPORT.md`: this audit record.

No source files, sample personal data, secrets, or historical Git objects were deleted.

## Tests and security evidence

The following command completed successfully from `project/` after the fixes:

```bash
QT_QPA_PLATFORM=offscreen \
MPLCONFIGDIR=/tmp/survey-studio-mpl-fix \
PYTHONPATH=. python3 -m pytest -q
```

Result: **56 passed, 88 warnings, 9 subtests passed in 19.48 seconds**. The warnings are unsuppressed Qt/Matplotlib deprecation warnings about `AA_UseHighDpiPixmaps`; they are recorded rather than hidden.

The following checks also completed successfully:

```bash
ruff check --select E4,E9,F .
bandit -r src -f txt
python tools/check_secrets.py
pip-audit -r requirements.txt
pip-audit -r requirements-dev.txt
pip-audit -r requirements-build.txt
```

Evidence from the run:

- Ruff: `All checks passed!`
- Bandit: `No issues identified`, 0 issues across 1,712 scanned source lines.
- Secret scan: zero findings across 27 plugins and 103 files.
- `pip-audit`: `No known vulnerabilities found` for runtime, development, and build requirement sets.

These results are point-in-time results for the resolved Linux environment. They are not a guarantee against future dependency resolution or native-library issues.

## Build and archive evidence

A local Linux ARM64 PyInstaller one-folder build completed with PyInstaller 6.22.3 on Python 3.12.3. The archive helper produced `project/survey-studio-package.tar.gz`. The archive listing verified:

```text
SurveyStudio/LEGAL/LICENSE
SurveyStudio/LEGAL/THIRD_PARTY_NOTICES.md
SurveyStudio/LEGAL/SBOM.cdx.json
SurveyStudio/LEGAL/LUCIDE-LICENSE.txt
SurveyStudio/LEGAL/DEJAVU-FONT-LICENSE.txt
```

The build emitted warnings for unavailable XCB libraries in this Linux environment. This is evidence of a successful local build and legal-file inclusion, not proof that a clean user machine can run the application without the required native libraries.

The build output and generated archive are local QA artifacts and are intentionally not represented as a signed release.

## Platform and GitHub status

The local environment is Linux only. No claim is made that native interactive UI acceptance was performed on Windows, macOS Apple Silicon, or macOS Intel. The repository's hosted workflow has matrix jobs for those targets, but the existing process-survival check is not a substitute for importing data, switching RTL/LTR, rendering all chart types, exporting files, opening outputs, and testing recovery from invalid input.

The public Actions page showed successful latest Quality and CodeQL runs for `faddaea` at audit time: [Quality](https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/46786969335) and [CodeQL](https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/46786969160). No new hosted run for this unpushed audit branch exists.

No GitHub Issue was closed. Pull Request [#23](https://github.com/azzam-mutlaq-dev/survey-studio/pull/23) was opened, passed 26 checks, and was squashed and merged into `main` as `1cac561`. No stable tag or Release was created. The merge is intentionally limited to source hardening and packaging metadata; it does not waive the remaining release gates.

## Remaining work before a stable release

1. Decide and document the Qt/PySide6 licensing and redistribution route with qualified legal/technical review.
2. Generate artifact-specific notices and SBOMs from each platform's actual frozen output.
3. Add reproducible dependency constraints or lock files and re-audit the exact release resolution.
4. Add a packaged-app acceptance workflow that exercises the UI, imports synthetic Arabic/English CSV files, creates all six charts, exports PNG/CSV/PDF, and verifies outputs.
5. Perform native interactive acceptance on Windows, macOS Apple Silicon, macOS Intel, and a representative clean Linux machine.
6. Configure macOS Developer ID signing and notarization before distributing a macOS binary.
7. Replace or clear the redistribution rights for the branding mark.
8. Move large-file work off the GUI thread and add progress/cancellation without losing the previous dataset on failure.
9. Reconcile historical GitHub governance claims against a fresh authenticated branch-protection API response.

## Re-audit conclusion

The source-level fixes in this branch are backed by new regression tests and a successful full local quality run. The project is materially safer and more predictable for CSV input, charting, accessibility metadata, and package notices than at the starting commit. The unresolved licensing, signing, reproducibility, and native acceptance gates are material, so this report deliberately stops at **CONDITIONAL PASS** and does not authorize a stable tag, GitHub Release, or production distribution.
