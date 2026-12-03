# Project Closure and Release-Readiness Report

**Project:** Survey Studio  
**Repository:** [azzam-mutlaq-dev/survey-studio][1]
**Audit date:** 2026-12-03
**Starting `main` SHA:** `b8b768cdfb7002c44ce73e1f48d5bc42348e4d25`
**Audited fix commit:** `be7f11878e826a216495174cd75605d36e5afbba`
**Source-fix PR:** [#25][5] — merged at `5263c85959f89d04be8f91080d1bfc15b84fc0c9`.
**Final source-fix PR head:** `efd044a4482095757a76a899233379e3d645ace8`.
**Post-merge report branch:** `docs/post-merge-release-audit`, based on the
merge SHA; submitted as documentation-only [PR #26][8].
**Release/tag:** None created.

## Decision

**CONDITIONAL PASS — source-level fixes and QA evidence are positive, but a
stable release is not cleared.** This is not a Stable or Production Ready
certification. Qt/PySide6/Shiboken redistribution duties, rights for some
assets, per-artifact notices/SBOM completeness, native interactive acceptance,
reproducible dependency resolution, and macOS signing/notarization remain
material release gates.

## Starting state and audit scope

Work began from a clean worktree at current `origin/main` SHA
`b8b768cdfb7002c44ce73e1f48d5bc42348e4d25`, not the older `faddaea` revision
mentioned in previous reports. `b8b768c` already contains the fixes merged by
PR [#23][4] for CSV validation, chart handling, accessibility, and legal files
in QA archives. Its Quality [2] and CodeQL [3] workflows succeeded. Older CI
results for `faddaea` and the previous local audit worktree are historical;
they are not used as current evidence.

The repository was public. At inspection, there were no open Issues, no tags,
and no GitHub Releases. The latest `main` Quality run completed tests,
PyInstaller package, and process-survival jobs for Ubuntu, Windows, macOS
arm64, and macOS Intel. CodeQL succeeded as well. These automated checks do
not establish native interactive acceptance on every desktop target.

The fix commit `be7f11878e826a216495174cd75605d36e5afbba` replaces raw CSV
parser details in the import error dialog with a generic translated message.
Its regression test checks English and Arabic, verifies that exception text is
not displayed, and verifies that a failed import preserves the prior DataFrame.
It also binds the English and Arabic README CI statements to exact workflow
runs and the tested `main` SHA `b8b768c`. PR [#25][5] ended at head
`efd044a4482095757a76a899233379e3d645ace8`; all 26 reported checks succeeded
with none pending or failing before merge. It was merged on 2026-12-03 at
`5263c85959f89d04be8f91080d1bfc15b84fc0c9`. The Quality and CodeQL push runs
on that exact merge SHA also succeeded; details are recorded below.

## Findings register

### Fixed in merged source history

- **DATA-001 — Medium — CSV header normalization.** Blank headers could be
  normalized for validation but not consistently reflected in the final
  DataFrame. Fixed in PR [#23][4] by using validated normalized headers; a
  regression test covers blank headers.
- **DATA-002 — High — NUL bytes in CSV.** NUL bytes could be silently altered
  during parsing. Import now rejects them before decoding; a regression test
  asserts rejection.
- **DATA-003 — Medium — input resource bounds.** Large CSV input could consume
  excessive memory. A 256 MiB file cap and 512-column cap were added. This is
  partial mitigation: row/field quotas and background processing remain open.
- **CHART-001/002 — Medium — non-finite values.** `Inf` could reach histogram
  and pie/donut rendering. Invalid values are filtered and actionable errors
  are raised; regression tests cover all-invalid input.
- **CHART-003 — Medium — empty scatter pairs.** Scatter could produce an
  empty-looking plot without a valid numeric X/Y pair. Fixed with validation
  and a regression test.
- **CHART-004 — Medium — mixed scatter categories.** Mixed categorical and
  numeric X values could lose text labels. Fixed by preserving categories and
  tested with mixed input.
- **UI-001 — Medium — accessibility names.** Primary controls and the response
  table lacked explicit names. Names were added and regression assertions
  cover both UI languages.
- **PKG-001 — High — required files in QA archives.** Earlier archives omitted
  project and third-party notices. The archive helper now fails closed if
  required files are missing. A new local archive was inspected in this audit.

### Fixed in the current follow-up commit

- **UI-003 — Medium — raw CSV error disclosure.** Reproduce by making
  `file_handler.load_csv` raise an exception containing parser details and a
  path, then invoke Import CSV. The old UI displayed `str(exc)`. In commit
  `be7f118`, `project/src/gui.py` instead shows a fixed translated message;
  `project/src/localization.py` supplies Arabic and English strings and
  `project/tests/test_dashboard.py` verifies non-disclosure and preservation
  of prior data. The full local suite passed after the test was strengthened.
- **DOC-004 — Medium — stale or unlinked CI statements.** README statements
  were vague or contradictory. The root English README and both Arabic
  variants now link Quality and CodeQL runs and identify the exact tested
  `main` SHA. Local link validation passed for all three README files.

### Open release and governance findings

- **UI-002 — Medium — synchronous GUI work.** CSV loading, table population,
  aggregation, and chart rendering remain on the GUI thread. Large files may
  block interaction. A worker, progress, and cancellation design needs separate
  implementation and concurrency tests.
- **SEC-001 — Medium — unpinned dependency resolution.** Requirements use
  version ranges rather than a reproducible lock/constraints set. `pip-audit`
  found no known vulnerabilities in the three current requirement sets; that
  is a point-in-time result, not a guarantee about future resolutions.
- **PKG-002 — High — artifact-specific SBOM.** The checked-in SBOM is not
  verified as an inventory generated from each platform's frozen package.
  Generate and compare an SBOM for each exact target artifact before release.
- **PKG-003 — Critical — Qt/PySide6/Shiboken distribution path.** Applicable
  LGPL/GPL/commercial choices, native-module inventory, notices, and
  source/relink obligations are not conclusively settled. This report is not a
  legal opinion or compliance certification.
- **PKG-004 — High — limited packaged-app acceptance.** CI and local smoke
  checks demonstrate build completion and process survival only. They do not
  exercise import, RTL/LTR switching, charts, exports, cancellation, or
  invalid-input recovery through the packaged GUI on clean target machines.
- **PKG-005 — High — macOS signing and notarization.** No signing or
  notarization process is configured for macOS distribution.
- **RIGHTS-001 — Medium — asset rights.** The branding mark's provenance does
  not independently establish ownership or redistribution rights. Supplied
  authorship/license statements and repository presence do not prove rights
  for a particular file. Do not include an unverified asset in an official
  distribution.
- **GOV-001 — Medium — independent review gate.** `main` protection requires
  strict status checks and disallows force pushes and branch deletion, but
  requires zero approving reviews. The setting was observed, not changed.
- **GOV-002 — Medium — Actions policy.** Actions are enabled for all actions;
  workflow token defaults are read-only and SHA pinning is not required.
  Assess tighter action allowlisting and pinning without breaking workflows.
- **GOV-003 — Medium — security-alert visibility.** Both the Dependabot-alert
  and code-scanning alert API calls returned `403 Resource not accessible by
  integration`. Alert contents remain unverified. The 403 is not evidence of
  an empty alert set.
- **GH-001 — Medium — open Dependabot PRs.** Twelve remain open: #1, #2, #3,
  #6, #9, #15, #16, #17, #18, #19, #20, and #21. Six have failed checks
  (#1, #2, #3, #6, #9, #17); six currently show successful checks (#15, #16,
  #18, #19, #20, #21). None was merged by this audit. Failed PRs need
  diagnosis; passing PRs still need compatibility review.
- **QA-001 — Low — deprecation warnings.** Full GUI tests emit 88 unsuppressed
  Qt/Matplotlib `AA_UseHighDpiPixmaps` deprecation warnings. They are recorded,
  not hidden.
- **DOC-001 — Low — historical reports.** Older reports retain historical
  counts and commit references. They are not current test evidence and must
  remain clearly marked historical when edited.

## Files and commits

Commit `be7f11878e826a216495174cd75605d36e5afbba` changes only:

- `project/src/gui.py`
- `project/src/localization.py`
- `project/tests/test_dashboard.py`
- `README.md`
- `project/README.ar.md`
- `project/docs/README.ar.md`

PR [#25][5] merged the source fix and the pre-merge report snapshot. This
post-merge report revision records the merge SHA and re-audit evidence and is
being submitted separately through documentation-only PR [#26][8]. No
source files, sample data, secrets, or historical Git objects were removed.
No Release or tag was created.

## Local tests and security results

From `project/`, the full command

```bash
QT_QPA_PLATFORM=offscreen \
MPLCONFIGDIR=/tmp/survey-studio-followup-evidence/mpl-final \
PYTHONPATH=. coverage run --branch -m pytest -q
coverage report --skip-covered
```

completed with **56 passed, 11 subtests passed, and 88 warnings** in 16.68
seconds. Branch coverage was **90%** (1,437 statements and 356 branches).
No tests or warnings were suppressed. The warning class and uncovered lines
remain visible in the coverage output.

The following checks passed on the follow-up worktree:

```bash
cd project && ruff check --select E4,E9,F .
cd project && bandit -r src -f txt
cd project && python tools/check_secrets.py
pip-audit -r project/requirements.txt
pip-audit -r project/requirements-dev.txt
pip-audit -r project/requirements-build.txt
cffconvert --validate
```

Ruff reported no selected issues. Bandit found zero issues across 1,712
source lines. The secret scan found zero findings across 27 plugins and 104
files. `pip-audit` found no known vulnerabilities in runtime, development, or
build requirement sets. CFF metadata validated against schema 1.2.0. These
are point-in-time checks on this Linux/Python environment, not independent
legal review or a guarantee about future dependency resolution.

## Build and platform evidence

A PyInstaller one-folder build was produced on Ubuntu Linux x86_64 using
Python 3.12.3 and PyInstaller 6.22.3. The archive listing confirmed these five
paths:

```text
SurveyStudio/LEGAL/LICENSE
SurveyStudio/LEGAL/THIRD_PARTY_NOTICES.md
SurveyStudio/LEGAL/SBOM.cdx.json
SurveyStudio/LEGAL/LUCIDE-LICENSE.txt
SurveyStudio/LEGAL/DEJAVU-FONT-LICENSE.txt
```

The packaged executable survived the 10-second smoke check. The temporary QA
archive was 146,791,249 bytes and its SHA-256 was
`76b20807ad924e7ef2cb9ed004abcecea348ae3b21f9840ec17464f9a519e6cd`. The
build emitted unsuppressed warnings that Windows libraries `user32`, `msvcrt`,
`shell32`, and `ole32` were unavailable when inspected on Linux. The archive
was removed after inspection. It is not a signed or distribution-cleared
binary.

The hosted Quality run for `b8b768c` completed test, PyInstaller package, and
process-survival jobs on Ubuntu, Windows, macOS arm64, and macOS Intel. This
workstation is Ubuntu x86_64 only. Native interactive acceptance and clean
installation were not performed on Windows or macOS. Python 3.10 is the
published compatibility floor; the hosted matrix exercises Python 3.12, and
Python 3.10 was not run in this audit.

## GitHub state

- `main` protection uses strict status checks. Thirteen checks are required:
  four OS test jobs, four PyInstaller package jobs, four process-survival
  jobs, and Python CodeQL analysis. Force pushes and branch deletion are
  disabled; the required approval count is zero.
- Actions are enabled for all actions. Workflow default token permissions are
  read-only; SHA pinning is not required.
- Dependabot security updates, secret scanning, and push protection are
  enabled. Secret-scanning validity checks and non-provider-pattern scanning
  are disabled.
- There are no open GitHub Issues. Twelve Dependabot PRs remain as listed
  above. PR #23 and source-fix PR [#25][5] are merged. The post-merge main
  SHA is `5263c85959f89d04be8f91080d1bfc15b84fc0c9`; its Quality and CodeQL
  push runs both succeeded. The alert APIs remain inaccessible as noted below.
- Dependabot and code-scanning alert API calls both returned HTTP 403. Do not
  infer that there are no alerts.
- No tag or GitHub Release exists. None was created during this task.

## Post-merge verification

Source-fix PR [#25][5] was merged after its final head
`efd044a4482095757a76a899233379e3d645ace8` had **26 successful checks, zero
failures, and zero pending checks**. This included CodeQL, tests, PyInstaller
package jobs, and fresh-runner process-survival checks for Ubuntu, Windows,
macOS arm64, and macOS Intel. The PR is closed as merged; its head is not the
merge commit.

The resulting `main` merge commit is
`5263c85959f89d04be8f91080d1bfc15b84fc0c9`. Both workflows triggered by the
push to that exact SHA completed successfully:

- [Quality run 47005877042][6] — success. Test/security/dependency checks,
  PyInstaller packaging, and packaged-process survival jobs completed across
  the configured operating systems and architectures.
- [CodeQL run 47005876841][7] — success.

The main branch protection was rechecked: strict status checks remain enabled,
13 required contexts are configured, force pushes and branch deletion remain
disabled, and the required approval count remains zero. There are no open
Issues; the 12 Dependabot PRs listed above remain open. Dependabot-alert and
code-scanning-alert API requests again returned HTTP 403
`Resource not accessible by integration`; alert contents are still unverified.
No tag or Release exists. Passing CI does not resolve the legal, asset-rights,
SBOM, native interactive-acceptance, dependency-reproducibility, or signing
gates described in this report.

## Markdown and link checks

Default `markdownlint-cli2` reported 306 findings across the three baseline
README files and 304 across the updated files. The current counts are MD013:
164, MD033: 135, MD041: 2, and MD036: 3; all are pre-existing long-line,
intentional-HTML, missing-heading, or emphasis-style findings. The baseline
also had one MD022 and one MD032 finding; the updated files fix both. No new
default README lint finding appeared. The report itself also passes default
lint after its single long line was wrapped. With existing rules MD013, MD033,
MD041, MD036, MD022, MD034, and MD060 disabled, all four updated documents
pass. Local link and asset checks passed for all three README files, and
`git diff --check` passed.

## Evidence fingerprints and hosted runs

- Full test/coverage log SHA-256:
  `b7dddda5e70f288a305e709c7d65d93aa5a616efc924eba12de1ed445ffdee7b`.
- Coverage JSON SHA-256:
  `7de95676092bff4457d3e87a35807d8b25e63710dae0883b6fc22a08d7ec7705`.
- Static/security/CFF log SHA-256:
  `a46e482b8b871281d4bd22f7691cb92aa3987f4ddad432ef63c6e955184d781d`.
- Dependency audit log SHA-256:
  `c727a6e96078d2b4c0942282389d12ea021f2c997f73d62f85d1d0c7b6d91186`.
- Local QA archive SHA-256:
  `76b20807ad924e7ef2cb9ed004abcecea348ae3b21f9840ec17464f9a519e6cd`.
- PyInstaller build log SHA-256:
  `2f953247b16f679a40b793a94b72eb4ee9b9cec6fb66ccd465564ce1f978bbf6`.

The successful hosted evidence for starting `main` is [Quality run 46801136895][2]
and [CodeQL run 46801136942][3]. Both are for
`b8b768cdfb7002c44ce73e1f48d5bc42348e4d25`; they predate `be7f118` and do not
show that the follow-up commit itself passed hosted checks. Post-merge checks
on `5263c85` are linked above.

## Conditions before a stable release

1. Resolve Qt/PySide6/Shiboken distribution obligations with qualified legal
   and technical review; verify native components and source/relink duties.
2. Establish rights or replace assets whose redistribution rights are not
   evidenced for the specific files.
3. Generate, include, and inspect per-platform notices and SBOMs from each
   exact frozen artifact.
4. Add clean-machine interactive packaged-app acceptance for every supported
   OS/architecture and verify imports, language direction, charts, exports,
   invalid input, and recovery.
5. Configure macOS signing/notarization before distributing a macOS binary.
6. Add reproducible dependency constraints and audit that exact resolution.
7. Diagnose the six failing Dependabot PRs and review all twelve before any
   merge; obtain authorized visibility into Dependabot and code-scanning alerts.
8. Consider moving large-file work off the GUI thread with progress and
   cancellation while preserving existing data on failure.

## References

[1]: https://github.com/azzam-mutlaq-dev/survey-studio "Survey Studio repository"
[2]: https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/46801136895 "Quality run for main commit b8b768c"
[3]: https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/46801136942 "CodeQL run for main commit b8b768c"
[4]: https://github.com/azzam-mutlaq-dev/survey-studio/pull/23 "Merged source-hardening pull request"
[5]: https://github.com/azzam-mutlaq-dev/survey-studio/pull/25 "Localized CSV import error follow-up"
[6]: https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/47005877042 "Quality on merge commit 5263c85"
[7]: https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/47005876841 "CodeQL on merge commit 5263c85"
[8]: https://github.com/azzam-mutlaq-dev/survey-studio/pull/26 "Post-merge report update"
