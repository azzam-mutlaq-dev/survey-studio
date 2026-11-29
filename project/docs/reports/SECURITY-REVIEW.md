# Security Review — Survey Studio follow-up

**Review date:** 2026-11-28. **Scope:** Local Linux source tree, isolated QA environment, and repository settings. This is a limited tool-assisted review, not a professional audit, penetration test, or legal opinion.

## Source and dependency scans

detect-secrets 1.5.0 loaded 27 plugins and found zero results across 88 tracked or non-ignored untracked project files. The final scanner uses Git's tracked/non-ignored file list and fails closed; it has no baseline or finding allowlist. An earlier scan using `--all-files` detected high-entropy strings in two generated, Git-ignored cache sentinels. The scanner was corrected, not the findings suppressed. Text and entropy scanners still have false negatives and cannot certify binary files or runtime memory as secret-free.

`bandit -r src -f txt` scanned 1,681 lines and reported zero findings. `pip-audit` reported no known vulnerabilities in `requirements.txt`, `requirements-dev.txt`, or `requirements-build.txt` at scan time. An isolated resolved Linux QA environment was also previously audited without known findings after upgrading its bootstrap pip. These are point-in-time results; requirement files contain ranges, not a release lockfile. The audit does not certify native components bundled into a future frozen build. `../compliance/SBOM.cdx.json` is CycloneDX 1.6 with 69 components, matched by name and version to the isolated QA environment; it is not a final installer bill of materials.

Regression tests cover CSV formula-like headers and values beginning with `=`, `+`, `-`, and `@`, whitespace handling, and preservation of numeric negatives. This is defense in depth, not a universal guarantee for all spreadsheet software. Tests also cover malformed and empty CSVs, encodings, duplicate headers, short records, and unsafe export-selection fallback. Fuzzing and an exhaustive filesystem/path audit were not performed.

## Repository controls and data boundaries

GitHub currently reports secret scanning and push protection enabled, and Dependabot security updates enabled. Dependabot configuration covers pip and GitHub Actions. A CodeQL workflow is included in the source tree; current-commit results must be confirmed from Actions. At the latest settings check, `main` was not protected; this should be revisited after the new workflow check names are available.

The 49 original visual assets and three sample/report files of unknown provenance remain excluded and are preserved externally with checksum manifests. The included demo CSV is fictional and generated deterministically. Do not post real survey data, credentials, or personal information in public issues or logs. The MIT and CFF fields supplied by the user have been applied, but identity, authority to license, and chain of title were not independently verified.

## Qt/PySide6 and remaining security work

PySide6 6.12.0 package metadata and the SBOM list LGPL/GPL alternatives. The applicable path for a frozen binary, exact Qt modules and native libraries, required notices and source/relink arrangements, and other redistribution conditions have not been fully verified. This remains an open technical and legal release blocker; no legal conclusion is implied.

No penetration test, fuzzing program, formal threat model, professional security audit, or native accessibility audit was performed. Before any binary or tagged release, resolve the Qt/PySide6 path for the exact package, inspect resolved build and native components, preserve required notices, rerun dependency and secret scans against the release tree and complete history, and test the package on clean target systems. Local scans do not establish the absence of defects or legal compliance.
