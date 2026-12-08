# Project Closure and Release-Readiness Report

**Project:** Survey Studio  
**Repository:** [azzam-mutlaq-dev/survey-studio][1]
**Audit date:** 2026-12-09
**Starting `main` SHA for the source-fix audit:**
`b8b768cdfb7002c44ce73e1f48d5bc42348e4d25`.
**Source-fix commit:** `be7f11878e826a216495174cd75605d36e5afbba`.
**PR #25 merge commit:** `5263c85959f89d04be8f91080d1bfc15b84fc0c9` (merged).
**PR #26 report head / merge commit:**
`d4b3807dcb6f84bfdbb6574c4d8cd18a1257f958` /
`40aa4ca04e2bd4380b637267360ca4dd165b2c6a` (merged).
**PR #27 audited dependency-refresh head / merge commit:**
`566ce049bf00c6cf80b0c5917a8f12647119d100` /
`4ea73cfee4ab6ab5a79730d746e1e67a8a2b90db` (merged on 2026-12-06).
**Current `main` at the live GitHub recheck on 2026-12-09:**
`4ea73cfee4ab6ab5a79730d746e1e67a8a2b90db`.
**Latest successful checks on that exact `main` SHA at the 2026-12-09 recheck:**
[Quality run 47674224492][12] and [CodeQL run 47854765556][15].
**Release/tag:** None created.

## Decision

**CONDITIONAL PASS — source-level fixes and QA evidence are positive, but a
stable release is not cleared.** This is not a Stable or Production Ready
certification. Qt/PySide6/Shiboken redistribution duties, rights for some
assets, per-artifact notices/SBOM completeness, native interactive acceptance,
reproducible dependency resolution, and macOS signing/notarization remain
material release gates.

## Current GitHub verification — 2026-12-09

The live GitHub recheck on 2026-12-09 confirms `main` remains at
`4ea73cfee4ab6ab5a79730d746e1e67a8a2b90db`, created by the PR #27 merge.
PR [#27][14] is **merged**; its audited source head was
`566ce049bf00c6cf80b0c5917a8f12647119d100`, and the merge commit is the current
`main` SHA above. Before merging, GitHub displayed all 26 PR checks as
successful and no base conflict; no required check was bypassed. After the
merge, [Quality run 47674224492][12] completed successfully with all 12 jobs
successful. The latest successful CodeQL run, [47854765556][15], completed its
single analysis job on the same exact `main` SHA. Earlier CodeQL run 47674224500
also succeeded on that SHA, but is no longer the latest run.

Ten Dependabot PRs were open: #1, #2, #3, #6, #9, #17, and #29–#32. PRs #15, #16, #18, #20, and #21 remain closed unmerged; PR #27 included their
reviewed updates. PR #19 was closed unmerged on 2026-12-07 and superseded by
the newer pandas PR #32. No remaining Dependabot PR was merged.

The five open PRs #1, #2, #3, #6, and #9 still edit obsolete root-level
requirements files. Their latest recorded heads, based on `63749dc…`, have 3,
5, 2, 4, and 2 failed check entries, respectively. PRs #17 and #29–#32 target
the active `/project` manifests, are based on current `main`, and each reports
26 successful checks on its current head. Their Python metadata still blocks
three updates: NumPy 2.5.5 requires Python >=3.12 [22], Coverage 7.18.0
requires Python >=3.11 [25], and pandas 3.1.2 requires Python >=3.11 [21].
Those versions exceed the project's declared Python 3.10 floor. PySide6 6.12.1
and pypdf 7.2.0 support Python >=3.10 [23] [24]. Keep all ten PRs open pending
individual review; the successful checks do not resolve compatibility or
licensing questions.

The 2026-12-09 recheck found zero open Issues, zero GitHub Releases, and zero tags.
No Release or tag was created.

## Starting state and audit scope

The source-fix audit began from a clean worktree at `origin/main` SHA
`b8b768cdfb7002c44ce73e1f48d5bc42348e4d25`, not the older `faddaea` revision
mentioned in previous reports. This is the historical starting commit, not
today's `main`. `b8b768c` already contained the fixes merged by
PR [#23][4] for CSV validation, chart handling, accessibility, and legal files
in QA archives. Its Quality [2] and CodeQL [3] workflows succeeded. Older CI
results for `faddaea` and the previous local audit worktree are historical;
they are not used as current evidence.

The repository is public. The 2026-12-04 check recorded no open Issues, no
tags, and no GitHub Releases, with `main` at
`40aa4ca04e2bd4380b637267360ca4dd165b2c6a`; those checks [9] and [10] are
historical. The later live state on 2026-12-06 is recorded above. Quality
exercised automated tests, PyInstaller packaging, and process-survival jobs on
Ubuntu, Windows, macOS arm64, and macOS Intel. These checks do not establish
native interactive acceptance on every desktop target.

The fix commit `be7f11878e826a216495174cd75605d36e5afbba` replaces raw CSV
parser details in the import error dialog with a generic translated message.
Its regression test checks English and Arabic, verifies that exception text is
not displayed, and verifies that a failed import preserves the prior DataFrame.
It also bound the English and Arabic README CI statements to exact workflow
runs and the then-tested `main` SHA `b8b768c`; those are historical results.
PR [#25][5] ended at head `efd044a4482095757a76a899233379e3d645ace8` and
merged at `5263c85959f89d04be8f91080d1bfc15b84fc0c9`. PR #26 later
merged the post-merge report at
`40aa4ca04e2bd4380b637267360ca4dd165b2c6a`. That was the `main` SHA before
PR #27 merged on 2026-12-06. The current `main` and latest successful checks
are at the start of this report. `5263c85…` is the PR #25 merge commit, not the
current `main` head.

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

### Fixed in source-fix commit merged by PR #25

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
  `main` SHA tested at that time. Local link validation passed for all three
  README files in that earlier audit; these results are historical.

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
- **GH-001 — Medium — open Dependabot PRs.** At the live GitHub recheck on
  2026-12-04, twelve remained open: #1, #2, #3, #6, #9, #15, #16, #17, #18,
  #19, #20, and #21. The latest check rollups on PR heads showed failures for
  #1, #2, #3, #6, #9, and #17; #15, #16, #18, #19, #20, and #21 showed
  successful checks. The PR branches have not been refreshed against the
  recorded `main` snapshot. At that dated snapshot, no Dependabot PR had been
  merged or closed. Five updates were later incorporated in PR #27, which closed
  on 2026-12-06 as described above. Failed checks and compatibility review are
  itemized below; successful old-head checks are not treated as proof of
  current-main readiness. The 2026-12-09 open-PR inventory and current check
  states are recorded in the live verification section above.
- **DOC-001 — Low — historical reports.** Older reports retain historical
  counts and commit references. They are not current test evidence and must
  remain clearly marked historical when edited.
- **QA-001 — Low — deprecation warnings.** Full GUI tests emit 88 unsuppressed
  Qt/Matplotlib `AA_UseHighDpiPixmaps` deprecation warnings. They are recorded,
  not hidden.

### Historical Dependabot PR review

The following is the 2026-12-04 snapshot; it is superseded by the live state
above. All twelve Dependabot PRs were open then. Each head was one commit ahead
of its recorded base and behind the live `main`: #1, #2, #3, #6, and #9
were 41 commits behind; #15–#21 were 20 commits behind. Checks below ran
on those stale heads,
not on current `main`. Five PRs (#1, #2, #3, #6, #9) change root-level
`requirements*.txt` files, whereas the active manifests now live under
`project/`; these updates do not change the active dependency set. No old
Dependabot PR was merged or closed.

- [PR #1](https://github.com/azzam-mutlaq-dev/survey-studio/pull/1) changes root
  `requirements-dev.txt` to Ruff `>=0.17.6,<1`. Ruff lint passed; the check
  rollup had 3 failures and 23 successes. Windows PDF tests showed assertions
  and repeated `PermissionError [WinError 32]` when a temporary PDF was in
  use; macOS Intel had a dashboard assertion (`0.0` not greater than `0`). The
  logs do not establish a Ruff root cause. It remains open because the
  manifest is obsolete and its test failures need fresh-head
  reproduction/diagnosis.
- [PR #2](https://github.com/azzam-mutlaq-dev/survey-studio/pull/2) changes root
  `requirements.txt` to Matplotlib `>=3.11.2,<4`. That file is no longer
  active, and Matplotlib 3.11.2 requires Python >=3.11, conflicting with the
  published Python 3.10 floor. Its latest Windows, macOS-latest, and macOS
  Intel test jobs failed (5 failing checks, 21 successful); the available logs
  returned HTTP 403, so exact failure causes remain unknown. It remains open
  pending compatibility correction and fresh test evidence.
- [PR #3](https://github.com/azzam-mutlaq-dev/survey-studio/pull/3) changes root
  `requirements.txt` to PySide6 `>=6.12.0,<7`; the active
  `project/requirements.txt` still declares `>=6.7,<7`. Two Windows test
  checks failed and 24 checks succeeded, but logs returned HTTP 403. PySide6
  package metadata supports Python >=3.10 and published CI-platform wheels;
  however, this PR is not targeting the active manifest and its Windows
  failures are unresolved.
- [PR #6](https://github.com/azzam-mutlaq-dev/survey-studio/pull/6) changes root
  `requirements-dev.txt` to Coverage `>=7.17.5,<8`, also inactive. Coverage
  installation and reporting succeeded; the 4 failed checks (22 successful)
  include Windows PDF text/content assertions and repeated temporary-file
  `WinError 32`, plus a macOS Intel dashboard assertion (`0.0` not greater
  than `0`). There is no evidence that Coverage caused these failures. Its old
  base is 41 commits behind, so it remains open for proper rebase/retest and
  diagnosis.
- [PR #9](https://github.com/azzam-mutlaq-dev/survey-studio/pull/9) changes root
  `requirements-dev.txt` to pypdf `>=7.1.1,<8`, inactive after the manifest
  move. The existing tests use `PdfReader`, and no direct incompatibility was
  established. Two Windows test checks failed and 24 succeeded; logs returned
  HTTP 403, preventing diagnosis. It remains open pending a fresh-head test
  and active-manifest review.
- [PR #15](https://github.com/azzam-mutlaq-dev/survey-studio/pull/15) updates
  the CodeQL analyze action pin to `915412ff23e8b7659517e607487dbeae018f2934`;
  only `.github/workflows/codeql.yml` is changed. All 26 reported checks
  succeeded on the stale head. It is left open because its checks do not
  attest to the current base; the reviewed pin is included in fresh-main PR
  #27.
- [PR #16](https://github.com/azzam-mutlaq-dev/survey-studio/pull/16) updates
  the CodeQL init action pin to the same reviewed SHA in
  `.github/workflows/codeql.yml`. All 26 reported checks succeeded on its
  stale head. It remains open for the same stale-base reason; the pin is
  included in PR #27.
- [PR #17][16] raises
  NumPy in active `project/requirements.txt` to `>=2.5.5,<3`. One Ubuntu test
  check failed at `pip-audit -r requirements.txt` with exit 1; 25 other checks
  succeeded, and later test steps were skipped. The logs returned HTTP 403, so
  the exact audit finding is unknown. On 2026-12-09, its current head reported
  26 successful checks. PyPI lists Python >=3.12 for NumPy 2.5.5, above the
  project's Python 3.10 floor; the PR remains open pending a compatible range.
- [PR #18](https://github.com/azzam-mutlaq-dev/survey-studio/pull/18) raises
  Ruff in active `project/requirements-dev.txt` to `>=0.17.6,<1`. Lint and all
  26 reported checks succeeded on its stale head. It remains open rather than
  merging stale history; the update is included in fresh-main PR #27.
- [PR #19](https://github.com/azzam-mutlaq-dev/survey-studio/pull/19) raises
  pandas in active `project/requirements.txt` to `>=3.1.1,<4`. Its 26 reported
  checks succeeded, but pandas 3 requires Python >=3.11, conflicting with the
  advertised Python >=3.10 support. It was closed unmerged on 2026-12-07 and
  replaced by PR #32. The current PR #32 proposes pandas 3.1.2 and has the same
  Python-floor conflict; see the live status above.
- [PR #20](https://github.com/azzam-mutlaq-dev/survey-studio/pull/20) raises
  Bandit in active `project/requirements-dev.txt` to `>=1.9.4,<2`; its
  metadata supports Python >=3.10. All 26 reported checks succeeded on the
  stale head. It remains open for the stale-base reason; the update is
  included in fresh-main PR #27.
- [PR #21](https://github.com/azzam-mutlaq-dev/survey-studio/pull/21) raises
  pip-audit in active `project/requirements-dev.txt` to `>=2.10.1,<3`; its
  metadata supports Python >=3.10. All 26 workflow checks succeeded on its
  stale head, although the legacy status endpoint separately showed `pending`
  with zero status contexts. It remains open for current-base verification;
  the update is included in PR #27.

The following active-manifest PRs were open on 2026-12-09. Each reported 26
successful checks on its current head, but those checks use Python 3.12 and do
not override package metadata that conflicts with the declared Python 3.10
floor.

- [PR #29][17] updates active PySide6 to `>=6.12.1,<7`. PyPI lists Python
  `>=3.10`; its 26 checks passed. Review the update alongside the outstanding
  PySide6/Shiboken distribution obligations before any merge.
- [PR #30][18] updates active pypdf to `>=7.2.0,<8`. PyPI lists Python
  `>=3.10`, and its 26 checks passed. No direct API incompatibility was
  established in this recheck; keep the PR open for a separate review.
- [PR #31][19] updates active Coverage to `>=7.18.0,<8`. PyPI lists Python
  `>=3.11`, so it conflicts with the project's Python 3.10 floor despite 26
  successful checks.
- [PR #32][20] updates active pandas to `>=3.1.2,<4`. PyPI lists Python
  `>=3.11`, so it conflicts with the project's Python 3.10 floor despite 26
  successful checks.

PR [#27][14] was opened from `main` SHA
`40aa4ca04e2bd4380b637267360ca4dd165b2c6a` with reviewed updates from
Dependabot PRs #15, #16, #18, #20, and #21. Its head was
`566ce049bf00c6cf80b0c5917a8f12647119d100`. All 13 distinct required
contexts passed before merge; the duplicate macOS test rerun succeeded (see
[11]). GitHub displayed 26 successful checks and no base conflict. The final
required-check rollup had no failures, cancellations, or pending entries. PR #27
was merged on 2026-12-06 at `4ea73cfee4ab6ab5a79730d746e1e67a8a2b90db`.
Post-merge Quality and CodeQL runs [12] and [13] succeeded on that exact SHA.
The five corresponding Dependabot PRs are now closed without separate merges;
their reviewed updates were included in PR #27. No functional application code
changed in PR #27.

## Files and commits

Commit `be7f11878e826a216495174cd75605d36e5afbba` changes only:

- `project/src/gui.py`
- `project/src/localization.py`
- `project/tests/test_dashboard.py`
- `README.md`
- `project/README.ar.md`
- `project/docs/README.ar.md`

PR [#25][5] merged the source fix and the pre-merge report snapshot.
Documentation-only PR [#26][8] later merged the post-merge report at
`40aa4ca04e2bd4380b637267360ca4dd165b2c6a`. This documentation audit branch
was updated from the new main `4ea73cfee4ab6ab5a79730d746e1e67a8a2b90db`
using a normal merge, with no force push. Its report and README edits remain
confined to the PR branch. No source
files, sample data, secrets, or historical Git objects were removed. No Release
or tag was created.

## Historical local tests and security results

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

The following checks passed on the earlier source-fix follow-up worktree; they
are historical evidence and are not represented as checks on the current main
SHA:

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

The hosted Quality run for starting commit `b8b768c` completed test,
PyInstaller package, and process-survival jobs on Ubuntu, Windows, macOS arm64,
and macOS Intel. This is historical CI evidence, superseded for current-main
status by runs [9] and [10]. This workstation is Ubuntu x86_64 only. Native
interactive acceptance and clean installation were not performed on Windows
or macOS. Python 3.10 is the published compatibility floor; the hosted matrix
exercises Python 3.12, and Python 3.10 was not run in this audit.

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
- The 2026-12-04 snapshot had no open GitHub Issues. PR #23, source-fix PR
  [#25][5], and report PR [#26][8] were already merged then. `5263c85…` remains
  the PR #25 merge SHA, not current `main`. PR #27 merged on 2026-12-06 and
  advanced `main` to `4ea73cfee4ab6ab5a79730d746e1e67a8a2b90db`. The latest
  successful checks on that SHA are [12] and [15].
- At the 2026-12-09 recheck there were zero open Issues, ten open Dependabot
  PRs (#1, #2, #3, #6, #9, #17, #29, #30, #31, and #32), zero Releases, and
  zero tags. PR #19 was closed unmerged on 2026-12-07. PRs #15, #16, #18, #20,
  and #21 were closed unmerged after their reviewed changes were represented in
  PR #27. The alert APIs remain inaccessible as noted below.
- Dependabot and code-scanning alert API calls both returned HTTP 403. Do not
  infer that there are no alerts.
- No tag or GitHub Release exists. None was created during this task.

## Post-merge verification snapshots

Source-fix PR [#25][5] was merged after its final head
`efd044a4482095757a76a899233379e3d645ace8` completed 26 successful checks.
This historical pre-merge result included CodeQL, tests, PyInstaller package
jobs, and fresh-runner process-survival checks for Ubuntu, Windows, macOS
arm64, and macOS Intel. The PR is closed as merged; its head is not its merge
commit.

PR #25's merge commit was
`5263c85959f89d04be8f91080d1bfc15b84fc0c9`. Both workflows triggered by the
push to that exact SHA completed successfully:

- [Quality run 47005877042][6] — success. Test/security/dependency checks,
  PyInstaller packaging, and packaged-process survival jobs completed across
  the configured operating systems and architectures.
- [CodeQL run 47005876841][7] — success.

PR #26 merged the report update at
`40aa4ca04e2bd4380b637267360ca4dd165b2c6a`, advancing `main` beyond the PR #25
merge SHA. At the live GitHub recheck on 2026-12-04, that remained the current
`main` HEAD. The latest completed successful checks retrieved for that exact
SHA were:

- [Quality run 47008657266][9] — success.
- [CodeQL run 47008657293][10] — success.

At the 2026-12-04 audit recheck, main branch protection had strict status
checks enabled, 13 required contexts were configured, force pushes and branch
deletion were disabled, and the required approval count was zero. That snapshot
listed 12 open Dependabot PRs; current states are recorded above. Dependabot-alert
and code-scanning-alert API requests returned HTTP 403
`Resource not accessible by integration`; alert contents remain unverified.
At the 2026-12-09 live recheck there were zero open Issues, zero tags, and zero
Releases. Passing CI does not resolve the legal, asset-rights, SBOM, native
interactive-acceptance, dependency-reproducibility, or signing gates described
in this report.

## Markdown and link checks

Default `markdownlint-cli2` reports 304 existing findings across the three
README files: MD013=164, MD033=135, MD041=2, and MD036=3. These are baseline
style issues (long lines, intentional HTML, missing first-level headings, and
emphasis used as headings); the audit added no new finding under the default
rules. The closure report passes default lint. With the repository’s existing
violations exempted using `/tmp/audit.markdownlint-cli2.jsonc` (MD013, MD033,
MD041, MD036, MD022, MD034, and MD060 disabled), the three READMEs and this
report pass with zero findings. Local link/image validation covered 180 file
and directory references; 24 internal Markdown anchors were also checked. No
target or anchor was missing. `git diff --check` passed.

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

The successful hosted evidence for starting `main` is [Quality run
46801136895][2]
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
7. Resolve the Python-floor conflicts in Dependabot PRs #17, #31, and #32.
   Review PRs #29 and #30 individually before merging. Keep PRs #1, #2, #3, #6,
   and #9 open only while their obsolete root-manifest scope and failed checks
   are being assessed. Do not merge updates without compatibility and test
   evidence. PRs #15, #16, #18, #20, and #21 are closed unmerged because PR #27
   includes their reviewed updates. Obtain authorized visibility into
   Dependabot and code-scanning alerts.
8. Consider moving large-file work off the GUI thread with progress and
   cancellation while preserving existing data on failure.

## References

[1]: https://github.com/azzam-mutlaq-dev/survey-studio "Survey Studio
repository"
[2]: https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/46801136895
"Quality run for main commit b8b768c"
[3]: https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/46801136942
"CodeQL run for main commit b8b768c"
[4]: https://github.com/azzam-mutlaq-dev/survey-studio/pull/23 "Merged
source-hardening pull request"
[5]: https://github.com/azzam-mutlaq-dev/survey-studio/pull/25 "Localized CSV
import error follow-up"
[6]: https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/47005877042
"Quality on merge commit 5263c85"
[7]: https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/47005876841
"CodeQL on merge commit 5263c85"
[8]: https://github.com/azzam-mutlaq-dev/survey-studio/pull/26 "Post-merge
report update"
[9]: https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/47008657266
"Quality on main commit 40aa4ca"
[10]: https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/47008657293
"CodeQL on main commit 40aa4ca"
[11]: https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/47385383120/job/145237448441
"Successful retry of the duplicate macOS-latest test on PR #27"
[12]: https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/47674224492
"Quality on the PR #27 merge commit / current main SHA 4ea73cfee4ab6ab5a79730d746e1e67a8a2b90db"
[13]: https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/47674224500
"Earlier CodeQL success on main SHA 4ea73cfee4ab6ab5a79730d746e1e67a8a2b90db"
[14]: https://github.com/azzam-mutlaq-dev/survey-studio/pull/27
"Merged audited dependency-refresh pull request"
[15]: https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/47854765556
"Latest CodeQL success on main SHA 4ea73cfee4ab6ab5a79730d746e1e67a8a2b90db"
[16]: https://github.com/azzam-mutlaq-dev/survey-studio/pull/17 "Dependabot NumPy update"
[17]: https://github.com/azzam-mutlaq-dev/survey-studio/pull/29 "Dependabot PySide6 update"
[18]: https://github.com/azzam-mutlaq-dev/survey-studio/pull/30 "Dependabot pypdf update"
[19]: https://github.com/azzam-mutlaq-dev/survey-studio/pull/31 "Dependabot Coverage update"
[20]: https://github.com/azzam-mutlaq-dev/survey-studio/pull/32 "Dependabot pandas update"
[21]: https://pypi.org/project/pandas/3.1.2/ "pandas 3.1.2 Python requirement"
[22]: https://pypi.org/project/numpy/2.5.5/ "NumPy 2.5.5 Python requirement"
[23]: https://pypi.org/project/PySide6/6.12.1/ "PySide6 6.12.1 Python requirement"
[24]: https://pypi.org/project/pypdf/7.2.0/ "pypdf 7.2.0 Python requirement"
[25]: https://pypi.org/project/coverage/7.18.0/ "Coverage 7.18.0 Python requirement"
