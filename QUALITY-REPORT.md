# Quality Report — Survey Studio follow-up

- **Review date:** 2026-11-28.
- **Repository:** [azzam-mutlaq-dev/survey-studio](https://github.com/azzam-mutlaq-dev/survey-studio), public `main` branch.
- **Scope:** Local QA was completed in a separate Linux/Python 3.12.3 environment. Hosted cross-platform CI for this work must be evaluated from the new commit's Actions runs. No stable tag or release has been created.

## Local automated verification

The final clean Linux run passed **52 pytest tests and 9 subtests** in **16.83 seconds**. Branch-aware coverage was **90%**: 1,410 statements (99 missed) and 340 branches (66 partially covered). `src/statistics.py` had 100% statement and branch coverage. Coverage measures executed code; it is not a correctness guarantee.

The run emitted **88 `DeprecationWarning`s** from Matplotlib's Qt backend querying Qt's deprecated `AA_UseHighDpiPixmaps` attribute. They were not suppressed. An earlier `unittest` run also reported three uncollectable objects at shutdown; pytest did not reproduce that warning, and its cause remains unresolved.

Ruff (`ruff check --select E4,E9,F .`) passed. Bandit (`bandit -r src`) reported zero findings across 1,681 lines. `cffconvert --validate` accepted CFF 1.2.0. `pip-audit` reported no known vulnerabilities in the runtime, development, and build requirement manifests at scan time. detect-secrets loaded 27 plugins and reported zero findings across 88 tracked or non-ignored untracked project files. An earlier local `--all-files` scan flagged the high-entropy contents of two generated Git-ignored `CACHEDIR.TAG` files; the scanner was corrected to enumerate Git-tracked and non-ignored untracked files, without a baseline or finding allowlist, and then returned zero findings. `git diff --check`, Python bytecode compilation, and YAML parsing passed. The QA matrix asserts that the tests, packaging, and process-survival jobs all include `ubuntu-latest`, `windows-latest`, `macos-latest`, and `macos-15-intel`.

The point-in-time CycloneDX SBOM is version 1.6 and contains 69 components from the isolated Linux QA environment. Component names and versions were compared with the installed QA distributions. Its SHA-256 is `551e1183b074ca5b6202074761b475ca07e11dde7b67ac49fced5b7f980f07af`. It is an environment inventory, not an inventory or compliance certificate for a final frozen installer.

## Hosted systems and macOS architecture

At the time of this local review, the new commit had not yet produced GitHub Actions results. Earlier runs on the original repository commit include failed Quality runs [45903764780](https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/45903764780) and [45903599369](https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/45903599369), plus cancelled run [45903790548](https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/45903790548). They must not be represented as tests of the repaired tree.

The quality workflow now includes Linux x86_64, Windows, Apple Silicon macOS, and Intel macOS for tests, PyInstaller builds, and a fresh-runner process-survival check. GitHub's current runner reference maps `macos-latest` to Apple Silicon arm64 and provides `macos-15-intel` for Intel x64; this is the reason the workflow uses both labels [1]. The repository page and workflow YAML do not themselves prove a successful run on either architecture.

The local Linux PyInstaller one-folder package completed, was archived and extracted, then its executable remained alive for 10 seconds on the same host. The QA archive SHA-256 is `7b98db5b191455c83b95fc1aa482cdcb41dec5e9e208049bc992e7c55ff6ad58`; it is stored outside the repository at `/home/ubuntu/surveystudio-followup/qa/artifacts/packages/SurveyStudio-linux-x86_64-py312-qa.tar.gz`. The package build emitted warnings about unavailable XCB libraries on the build host. This same-host process-survival result does not test a clean user's machine, UI readiness or interaction, installation, export functions, or missing system libraries. Windows and macOS binary acceptance remain dependent on the hosted results and additional native interaction checks.

## PDF and localization

The local review generated 14 synthetic PDF cases covering Arabic, English and mixed text, right-to-left and left-to-right content, long strings, multiple pages, tables, and all six chart types. Files were opened with Qt PDF APIs and rendered with Poppler; text extraction was inspected with Qt, pypdf, and Poppler. The six chart types rendered without obvious clipping in the inspected cases. The final QA PDF archive is outside the repository at `/home/ubuntu/surveystudio-followup/qa/artifacts/pdf-review-final-v4.zip`, SHA-256 `5cfaebd871773465145243783c5e82ca8a3875e4ac728daa65fb4820fcbe81c4`.

PDF appearance and text extraction are not equivalent. Some Arabic text extraction splits or reorders characters, and the order of some mixed Arabic/Latin filenames is visually non-obvious. Large white space remains in a few low-content reports. No physical printer test or native macOS/Windows PDF-reader acceptance test was performed. Do not claim complete Arabic extraction fidelity or cross-platform print support.

## Assets, licensing, and rights

The 49 original visual assets and three original sample/report files with unverified provenance and redistribution permission remain excluded from the repository. The preserved input and independent backup were checksum-verified; manifests are outside the project copy. The included survey example is a fictional deterministic 60-row dataset, not research evidence. The new branding and screenshots are part of the reviewed source tree.

The user-provided MIT text and author/citation values have been applied to the project files. This records supplied information only; identity, authority, and chain of title were not independently verified. It does not grant rights to third-party dependencies or excluded artwork.

The QA SBOM reports PySide6 6.12.0 and related modules with LGPL/GPL license alternatives. The applicable Qt/PySide6 redistribution path for a frozen package—including the exact bundled modules and native libraries, notices, source/relink arrangements, and other obligations—has not been resolved technically or legally. No legal conclusion is made. This remains a release blocker.

## Release status and evidence files

The source repository is public by the user's explicit direction. There is no stable tag, GitHub Release, or public binary package. No release should be declared until the current commit has passing hosted checks on all configured targets, package verification is adequate for intended distribution, licensing obligations are resolved, remaining PDF limits are appropriately scoped, and all 12 user-defined gates are met.

The complete final local validation output is saved outside the repository at `/home/ubuntu/surveystudio-followup/qa/final-local-validation-2026-11-28.log`. The initial secret-scan attempt that found ignored cache sentinels is also preserved in the terminal record; it was not suppressed. See `SECURITY-REVIEW.md`, `CLOSURE-REPORT.ar.md`, and `DEVELOPMENT.md` for related boundaries.

## References

[1]: https://docs.github.com/en/actions/reference/runners/github-hosted-runners "GitHub-hosted runners reference"
