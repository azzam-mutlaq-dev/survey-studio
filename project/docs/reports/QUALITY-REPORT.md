# Quality Report — Survey Studio

**Review date:** 2026-11-28. **Repository:** [azzam-mutlaq-dev/survey-studio](https://github.com/azzam-mutlaq-dev/survey-studio), public `main`. **Validated product-code commit:** `2d56502b5e866ce932a7216638e650c607cf92a8`. This report records test evidence; it does not certify legal compliance, clean-user installation, or full Arabic rendering fidelity.

## Final hosted verification

The final code commit passed Quality run [46100349890](https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/46100349890) and CodeQL run [46100349911](https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/46100349911). Each test job passed on Linux x86_64 (`ubuntu-latest`), Windows (`windows-latest`), Apple Silicon macOS (`macos-latest`, arm64), and Intel macOS (`macos-15-intel`, x64): **53 tests, 9 subtests**, and **90% branch-aware coverage** per runner (1,419 statements, 100 missed; 344 branches, 67 partially covered). Each test job also passed Ruff, Bandit, the project secret scan, CFF validation, and pip-audit for runtime, development, and build requirements. CodeQL completed successfully.

The documentation-only commits `e1e9fda78811612d538b38d49e6f49dc47cad250` and `65bc6592f4683679cfcd95b9bb5526eb7602a04f` passed [Quality 46101378380](https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/46101378380), [CodeQL 46101378478](https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/46101378478), [Quality 46102523581](https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/46102523581), and [CodeQL 46102523573](https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/46102523573). Workflow commit `d734d5265025438ff3d8fdf3fbaad6547cfb6d97` upgraded CodeQL Action to v4. CodeQL [46104437040](https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/46104437040) succeeded, but Quality [46104437102](https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/46104437102) exposed a timing-sensitive failure on macOS Intel: the arrow-close animation remained at -0.2901 degrees after a fixed wait. Test-only commit `b2ea91ca816eb4ca997fec85e19c85f463f06ad4` changed the test to await Qt's `finished` signal and assert both exact endpoints without skipping or weakening it. The corrected matrix passed [Quality 46105179696](https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/46105179696) and [CodeQL 46105179686](https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/46105179686), including all four test platforms, builds, and fresh-runner process checks. The documentation-only follow-up `de4d3544784a03471722b86373ebe7958a4e0afc` also passed [Quality 46105698729](https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/46105698729) and [CodeQL 46105698418](https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/46105698418). Application source was not changed in these follow-ups.

All four PyInstaller one-folder builds completed. Each archived application was downloaded and launched on a separate fresh hosted runner; the executable survived the configured 10-second smoke check on all four platforms. The Ubuntu smoke-check runner explicitly installed `libegl1`, `libxcb-cursor0`, `libxcb-image0`, `libxcb-keysyms1`, `libxcb-icccm4`, `libxcb-render-util0`, `libxcb-xinerama0`, `libxcb-xkb1`, and `libxkbcommon-x11-0`; therefore, this check does not prove launch without these system libraries. Overall, the process test demonstrates startup and short-term survival only. It does not prove application installation, UI readiness or interaction, export behavior from the frozen app, compatibility with an arbitrary clean end-user OS, or independence from unbundled system libraries. QA artifacts are temporary Actions artifacts (retention configured to seven days), not release downloads.

The test output contained **88 Matplotlib/Qt `DeprecationWarning`s** per platform, concerning `AA_UseHighDpiPixmaps`; they were not suppressed. CodeQL Action v3 emitted a deprecation warning in run 46102523573; this was addressed by upgrading init/analyze to v4 in `d734d52`, and the successful v4 run 46104437040 no longer emitted that warning. The final Quality logs still warn that `actions/checkout@v4`, `actions/setup-python@v5`, `actions/upload-artifact@v4`, and `actions/download-artifact@v4` target Node.js 20 and are being forced to Node.js 24; final CodeQL also reports the checkout warning. These upstream maintenance warnings do not indicate a Survey Studio Python security finding.

## Local verification

The final local Linux/Python 3.12.3 run passed 53 tests and 9 subtests, with 90% branch coverage. Ruff (`ruff check --select E4,E9,F .`) passed. Bandit found zero issues in 1,691 source lines. pip-audit found no known vulnerabilities across the runtime, development, and build requirement manifests at scan time. The current hosted run also passed `cffconvert --validate` and the no-baseline project secret scan. The previous full local CFF validation accepted the project's CFF 1.2.0 metadata. Coverage measures executed code, not correctness; `src/statistics.py` has 100% statement and branch coverage, while several other units remain below 90%.

The CycloneDX 1.6 SBOM contains 69 components from the isolated Linux QA environment; its SHA-256 is `551e1183b074ca5b6202074761b475ca07e11dde7b67ac49fced5b7f980f07af`. It is an environment inventory, not a complete SBOM for each frozen platform artifact.

## Cross-platform PDF and localization review

The PDF exporter now uses `QPdfWriter` and explicitly registers the DejaVu Sans font supplied through Matplotlib. The font license is included at `licenses/DEJAVU-FONT-LICENSE.txt` and its attribution is recorded in `../compliance/THIRD_PARTY_NOTICES.md`. The platform test suite covers English, Arabic, mixed Arabic/Latin, RTL/LTR, Arabic and mixed filenames, long text, multiple pages, tables, special characters and numbers, and all six chart types. Qt opens and renders the generated pages; pypdf verifies extractable Unicode text. Poppler provides a second reader where installed.

An intermediate Windows check using `pdftotext -layout` returned blank Arabic runs even though the generated PDF embeds DejaVu Sans with a Unicode map and pypdf extracted the Arabic. The repeatable cross-platform text check now uses Poppler's raw mode with an explicit UTF-8 encoding; it verifies the same Arabic and Latin anchors without asking that tool to reconstruct page layout. All tests, including this check, passed in the final four-platform run. Layout appearance is reviewed separately through rendered PDF pages. Some Arabic extraction can still split or reorder glyphs, and mixed Arabic/Latin filename order can be visually ambiguous. A few low-content reports contain substantial whitespace. No physical-printer test or native PDF-reader interaction test on Windows/macOS was performed. **Do not claim complete Arabic shaping, reading order, extraction, or printing fidelity for every viewer.**

The local synthetic review archive is `/home/ubuntu/surveystudio-followup/qa/artifacts/pdf-review-final-v4.zip`, SHA-256 `5cfaebd871773465145243783c5e82ca8a3875e4ac728daa65fb4820fcbe81c4`. The successful Windows CI PDF-review artifact is `/home/ubuntu/surveystudio-followup/qa/artifacts/windows-ci-green/quality-46100349890-pdf-review-windows.zip`, SHA-256 `b15a8fb38c013fc2990b0aa0f3e3cfb3c5f4985070393d7fb9ac49b011c8828c`.

## Security, dependencies, assets, and authorship

The final hosted checks report no Bandit findings, no secret-scan findings, and no known pip-audit vulnerabilities in the declared requirement sets at scan time; CodeQL passed. These are point-in-time automated checks, not a security guarantee. `SECURITY-REVIEW.md` records scope and limitations.

The 49 original visual assets and three sample/data/report files with unverified redistribution rights remain excluded from the repository. Replacement Lucide icons and the generated brand mark have provenance/licensing notices; the fictional 60-row CSV is synthetic. The original archive and an independent backup were retained and their SHA-256 manifests were rechecked successfully. The user's supplied MIT text and author/citation values are present, and CFF validation passed; these facts do not independently verify identity, authority to license, or the project's chain of title.

The package SBOM identifies PySide6/Qt 6.12.0 modules with LGPL/GPL license alternatives. The exact Qt/PySide6 redistribution route for frozen packages—including bundled modules/native libraries, required notices, source and relinking arrangements, and all applicable obligations—has not been resolved technically or legally. No legal conclusion is made. This is a release blocker; the project's MIT license does not change third-party terms.

## Changed files and repository state

Compared with source commit `016cc78e5466871d94847c05b5a2dd8b28dc8b25`, 31 paths changed (1,704 insertions and 244 deletions). The main groups are: `.github/workflows/quality.yml`, CodeQL and Dependabot configuration; README and development/security/quality/release documents; `../compliance/SBOM.cdx.json`, `../compliance/THIRD_PARTY_NOTICES.md` and the DejaVu license; generated branding and real UI screenshots; CSV processing, chart ordering and PDF export code; regression, integration and PDF tests; and package archiving, smoke-test and secret-scan tools. No original archive or unverified original asset was modified or restored.

`main` is currently not protected (GitHub protection API returned “Branch not protected”). Protection was reviewed, not enabled; no mandatory pull-request review rule was added that could obstruct the user's authorized direct-to-main workflow. No force push or history rewrite occurred. No tag, GitHub Release, or public binary download was created. The GitHub Action package artifacts are QA evidence, not a stable distribution.

## Stable-release gates

| User gate | Result | Evidence or remaining work |
|---|---|---|
| 1. CI on all targets | **Met for the validated code commit** | Quality run 46100349890 passed on Linux, Windows, macOS arm64, and macOS Intel. |
| 2. Required tests | **Met for the validated code commit** | 53 tests and 9 subtests passed on each target; no skipped or xfailed tests were used to hide failures. |
| 3. Lint, security, dependency checks | **Met at scan time** | Ruff, Bandit, detect-secrets, pip-audit, CFF validation and CodeQL passed. |
| 4. Qt/PySide6 redistribution obligations | **Not met** | Exact LGPL/GPL distribution and relinking/notices/source obligations remain unresolved. |
| 5. Asset/data rights clarity | **Partial** | Unverified original assets/data remain excluded; identity and chain-of-title claims are not independently established. |
| 6. ../../../LICENSE and citation metadata | **Metadata checks met; authority unverified** | Supplied MIT/CFF values validate, but do not prove identity or licensing authority. |
| 7. Target builds | **Met** | PyInstaller builds succeeded on all four hosted targets. |
| 8. Clean-user package verification | **Partial / not met for release** | Fresh-runner extraction and 10-second process survival passed; no native installation, interaction, export acceptance, or arbitrary clean-user system test was performed. |
| 9. Documentation | **Met for listed project documentation** | English/Arabic README, contributing, conduct, security, changelog, development/build/testing and limitation documents are present and updated. |
| 10. Secrets/private data | **Met at scan time** | Hosted project secret scans passed; original excluded items remain outside the public repository. |
| 11. No critical known errors | **No critical test failure found; residual acceptance is incomplete** | Known PDF fidelity limits, warnings and lack of native print/reader acceptance are documented. |
| 12. Remaining limitations documented | **Met** | See PDF, distribution, rights and clean-environment limitations above. |

## Decision

**NOT READY FOR STABLE RELEASE.** Quality and CodeQL are green for the validated code commit, but the Qt/PySide6 redistribution route is unresolved, asset/authorship authority is not independently verified, and package acceptance is limited to a short fresh-runner process-survival check. These fail or leave incomplete multiple explicit release gates. No stable tag or release should be created until those blockers are resolved.

## Evidence files

- Latest local validation log: `/home/ubuntu/surveystudio-followup/qa/logs/local-validation-poppler-raw-2026-11-28.log`.
- Windows Poppler diagnosis and full failed-run evidence: `/home/ubuntu/surveystudio-followup/qa/logs/windows-pdf-root-cause-2026-11-28.txt` and `/home/ubuntu/surveystudio-followup/qa/logs/quality-46099699180-windows-failed.log`.
- Original-input and independent-backup manifests: `/home/ubuntu/surveystudio-followup/backups/pre-repair-016cc78/INPUT-SHA256SUMS.txt` and `BACKUP-SHA256SUMS.txt`.
- Linux QA package: `/home/ubuntu/surveystudio-followup/qa/artifacts/packages/SurveyStudio-linux-x86_64-py312-qa.tar.gz`, SHA-256 `7b98db5b191455c83b95fc1aa482cdcb41dec5e9e208049bc992e7c55ff6ad58`. It was extracted and its process survived 10 seconds on the same host; this is not clean-machine acceptance.

[1]: https://docs.github.com/en/actions/reference/runners/github-hosted-runners "GitHub-hosted runners reference"
