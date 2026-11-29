# Survey Studio


[العربية](project/README.ar.md) · **English**

<img src="project/assets/branding/survey-studio-mark.png" alt="Survey Studio logo mark" width="112">

A bilingual Python desktop application for exploring survey data from CSV files, viewing descriptive summaries, creating charts, and exporting analysis. The interface supports English (left-to-right) and Arabic (right-to-left), with light and dark themes.

> **Status:** Public source repository: [github.com/azzam-mutlaq-dev/survey-studio](https://github.com/azzam-mutlaq-dev/survey-studio). This is not a stable release or platform-support commitment. Local Linux validation is documented in [docs/guides/DEVELOPMENT.md](project/docs/guides/DEVELOPMENT.md); this local review does not claim hosted CI or macOS/Windows acceptance results. The user-supplied MIT and citation metadata have been applied, but identity and authority have not been independently verified. Unverified original assets and sample files remain excluded. See [docs/project/ROADMAP.md](project/docs/project/ROADMAP.md), [docs/reports/QUALITY-REPORT.md](project/docs/reports/QUALITY-REPORT.md), and [docs/compliance/THIRD_PARTY_NOTICES.md](project/docs/compliance/THIRD_PARTY_NOTICES.md).

## Contents

- [Screenshots](#screenshots)
- [Features](#features)
- [Requirements](#requirements)
- [Installation](#installation)
- [Quick start](#quick-start)
- [Usage notes](#usage-notes)
- [Architecture and technology](#architecture-and-technology)
- [Localization](#localization)
- [Examples and sample data](#examples-and-sample-data)
- [Testing and development](#testing-and-development)
- [Roadmap](#roadmap)
- [Contributing](#contributing)
- [Security and privacy](#security-and-privacy)
- [License and acknowledgments](#license-and-acknowledgments)
- [Support and documentation](#support-and-documentation)

## Screenshots

The mark above was created for this project without reusing the excluded input artwork. The screenshots are captures of the actual application from this source tree, using the fictional [`data/sample_survey.csv`](project/data/sample_survey.csv) fixture. They were captured on Linux with Qt's offscreen platform on 2026-11-28; they illustrate the checked-in UI but are not native macOS/Windows acceptance evidence.

**English dashboard**

![Survey Studio English dashboard](project/screenshots/dashboard-en.png)

**Arabic dashboard (right-to-left)**

![Survey Studio Arabic dashboard](project/screenshots/dashboard-ar.png)

**English response table**

![Survey Studio response table](project/screenshots/responses-en.png)

The generated mark's provenance and the exclusion of the original unverified artwork are documented in [docs/compliance/THIRD_PARTY_NOTICES.md](project/docs/compliance/THIRD_PARTY_NOTICES.md).

## Features
- Import CSV files using UTF-8, UTF-8 with BOM, Windows-1256, or Windows-1252 decoding.
- Inspect a preview limited to the first 1,000 rows, inferred column types, missing-value counts, unique-value counts, and numeric summaries.
- Group data and calculate **Count**, **Sum**, or **Mean**.
- Create six chart types: **bar**, **pie**, **donut**, **line**, **histogram**, and **scatter**.
- Export chart images as PNG, analysis data as CSV, and reports as PDF.
- Search response rows and switch between dashboard and responses views.
- Switch between English/Arabic and light/dark appearance.
- CSV export prefixes formula-like text values with an apostrophe as a defense-in-depth mitigation; this is not a universal spreadsheet-safety guarantee.

## Requirements

- Python 3.10 or newer.
- A supported desktop environment for Qt/PySide6. The project has not established a tested OS support matrix; see [platform status](#testing-and-development).
- Runtime dependencies listed in [`requirements.txt`](project/requirements.txt): pandas, NumPy, Matplotlib, and PySide6.

## Installation

Run the following commands from the repository root; each setup/build block first enters `project/`. Use a Python virtual environment to keep dependencies isolated.

### Linux and macOS

```bash
cd project
python3 -m venv .venv
. .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python main.py
```

### Windows PowerShell

```powershell
Set-Location project
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python main.py
```

If PowerShell blocks activation, consult the official [Python venv documentation](https://docs.python.org/3/library/venv.html) for options appropriate to your system. These are documented setup commands, not a claim that the application has been acceptance-tested on every listed operating system.

## Quick start

1. Start the app with `python main.py`.
2. Choose **Import CSV** and select a CSV file you are authorized to use.
3. Review the response preview and the available column/summary information.
4. Choose chart columns and an aggregation (Count, Sum, or Mean), then select one of the six chart types.
5. Use the export menu to save a PNG chart, CSV analysis, or PDF report. Review exports before sharing.

For a safe software demonstration, import [`data/sample_survey.csv`](project/data/sample_survey.csv). It contains 60 fictional rows generated deterministically for this project; it is not representative survey evidence. Read [`data/README.md`](project/data/README.md) before using it. The older supplied sample files were excluded because their provenance was not established.

## Usage notes

CSV import attempts the supported encodings listed above; this does not guarantee correct interpretation of every delimiter, malformed file, or ambiguous character encoding. The data table preview is limited to 1,000 rows, but the full CSV is loaded into memory. Import, summary, aggregation, and chart work currently run synchronously on the GUI thread, so very large files may make the interface unresponsive. A 100,000-row, two-column test completed locally in about 0.03 seconds for load plus summary/aggregation, with an approximately 9 MiB incremental peak-RSS increase in the test process; this is a single Linux benchmark, not a capacity guarantee. The project provides descriptive exploration and charting, not survey-design advice or statistical inference. Numeric aggregations require usable numeric values. Keep source data backed up, and do not treat generated output as reviewed or anonymized automatically.

## Architecture and technology

`main.py` starts the Qt application through `src.gui`. `src/gui.py` implements the interface and event wiring; `src/processing.py` loads CSV data, infers types, computes overview metrics, and aggregates; `src/statistics.py` calculates descriptive summaries; `src/charts.py` builds Matplotlib figures; and `src/file_handler.py` handles CSV import and CSV, PNG, text, and PDF operations. `src/localization.py` contains UI translations, while `src/ui/` holds reusable controls and themes. Automated tests are in `tests/`.

Core stack: [Python](https://www.python.org/), [PySide6 / Qt for Python](https://doc.qt.io/qtforpython-6/), [pandas](https://pandas.pydata.org/), [NumPy](https://numpy.org/), and [Matplotlib](https://matplotlib.org/). See the requirements files for declared dependency ranges and [docs/compliance/THIRD_PARTY_NOTICES.md](project/docs/compliance/THIRD_PARTY_NOTICES.md) for the project's licensing/provenance review.

## Localization

The UI provides English in left-to-right layout and Arabic in right-to-left layout, with translated interface labels and Arabic chart text handling. This is not a claim of complete localization of every dependency, operating-system dialog, or generated document. PDF pages have been visually inspected on Linux, but text extraction and some mixed Arabic/Latin filename ordering remain imperfect. Consult [docs/guides/DEVELOPMENT.md](project/docs/guides/DEVELOPMENT.md) before relying on PDF output in a particular reader.

## Examples and sample data

The repository includes one deterministic fictional fixture, [`data/sample_survey.csv`](project/data/sample_survey.csv), with 60 rows and six columns. Its generator uses fixed cyclic rules and does not import real data or personal attributes. It is intended for software demonstrations and tests, not population-level conclusions. The prior sample CSVs and report from the input archive were removed from the project copy because their source and redistribution rights were unknown; their original bytes remain outside the project package. Do not include personal or confidential survey records in public issue reports.

## Testing and development

Install the development dependencies with:

```bash
cd project
python -m pip install -r requirements-dev.txt
```

`requirements-dev.txt` includes `requirements.txt` plus developer tools such as Ruff, Bandit, coverage, pip-audit, detect-secrets, and cffconvert. In contrast, `requirements-build.txt` includes runtime requirements plus PyInstaller; it does **not** install the development tools. Run the local checks as follows:

```bash
# Linux/macOS (start at repository root; the first command enters project/)
cd project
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

For Windows PowerShell, set the environment variables before running tests:

```powershell
Set-Location project
$env:QT_QPA_PLATFORM = "offscreen"
$env:MPLCONFIGDIR = "$env:TEMP\survey-studio-matplotlib"
coverage run --branch -m pytest -v
coverage report --show-missing
ruff check --select E4,E9,F .
bandit -r src -f txt
python tools/check_secrets.py
pip-audit -r requirements.txt
pip-audit -r requirements-dev.txt
pip-audit -r requirements-build.txt
Set-Location ..; cffconvert --validate
```

The clean Linux/Python 3.12.3 run on 2026-11-28 passed 52 pytest tests plus 9 subtests and measured 90% branch-aware total coverage; `src/statistics.py` measured 100% statement and branch coverage. The final rerun took 16.83 seconds and emitted 88 `DeprecationWarning`s from Matplotlib's Qt backend when it queried Qt's deprecated `AA_UseHighDpiPixmaps` attribute; the warning was not suppressed. An earlier `unittest` run reported three uncollectable objects at shutdown, but pytest did not reproduce that `ResourceWarning`, so its cause remains unresolved. These are local Linux results, not cross-platform acceptance results. The repository workflow now defines tests, PyInstaller builds, and a fresh-runner process-survival check on Linux, Windows, Apple Silicon macOS (`macos-latest`), and Intel macOS (`macos-15-intel`); current-revision outcomes must be checked on the [Actions page](https://github.com/azzam-mutlaq-dev/survey-studio/actions). The package check only verifies that the expected executable remains alive for 10 seconds after extraction; it does not test UI readiness, interaction, exports, installation, or missing system libraries. Offscreen tests and this check do not replace native desktop, accessibility, printing, or broad clean-machine acceptance. See [docs/guides/DEVELOPMENT.md](project/docs/guides/DEVELOPMENT.md), [docs/guides/MACOS-TESTING.ar.md](project/docs/guides/MACOS-TESTING.ar.md), and [docs/reports/QUALITY-REPORT.md](project/docs/reports/QUALITY-REPORT.md).

For a macOS packaging attempt, the repository provides `build_macos.sh`; install the build requirements and run it on the target Mac:

```bash
cd project
python -m pip install -r requirements-build.txt
./build_macos.sh
```

No signed/notarized macOS release, Windows installer, or tested Linux release artifact is provided. Build artifacts must be built and validated on the target OS and architecture.

## Roadmap

The roadmap is a plan, not a promise of support or release dates. The project remains unreleased. **Open release blockers (P0)** include confirming copyright ownership, reviewing Qt/PySide6 redistribution obligations, running hosted CI, validating macOS and Windows, and resolving or scoping PDF extraction and mixed-script behavior. The original unverified assets and samples have been excluded from the follow-up package; the new Lucide notices and synthetic-data provenance are documented. **Planned hardening (P1)** includes a dependency lock/constraints strategy, packaging review, verified citation metadata, accessibility checks, private vulnerability reporting, and moving large-file work off the GUI thread. **Incremental improvements (P2)** include additional input/chart/report edge-case tests, incremental PDF improvements, and small test-backed GUI refactoring. None of these planned items should be read as complete; see [docs/project/ROADMAP.md](project/docs/project/ROADMAP.md) for the source of truth.

## Contributing

Before proposing changes, read [.github/CONTRIBUTING.md](.github/CONTRIBUTING.md), [docs/guides/DEVELOPMENT.md](project/docs/guides/DEVELOPMENT.md), and the open items in [docs/project/ROADMAP.md](project/docs/project/ROADMAP.md). Keep changes incremental and add or update tests where appropriate. Do not add screenshots, logos, sample datasets, or other third-party material without documented provenance and redistribution permission. The public source repository is not a tagged release or a binary distribution.

## Security and privacy

The application processes imported files locally in its documented data workflow. A local static scan found no explicit Python HTTP/socket API use in the reviewed code, but this is not proof about all dependencies, runtime behavior, or network activity. Do not use this wording as a guarantee that the software never communicates over a network. Review [.github/SECURITY.md](.github/SECURITY.md) for vulnerability reporting and [docs/reports/SECURITY-REVIEW.md](project/docs/reports/SECURITY-REVIEW.md) for review scope. Do not post real survey data, personal information, credentials, or confidential files in an issue. No professional security audit has been performed.

## License and acknowledgments

See [`LICENSE`](LICENSE) and [`docs/compliance/THIRD_PARTY_NOTICES.md`](project/docs/compliance/THIRD_PARTY_NOTICES.md). `LICENSE` contains the complete MIT notice supplied by the user. `CITATION.cff` includes the supplied author and license values, points to the public repository, and validates under CFF 1.2.0. These files record user-supplied information, not independent verification of identity or authority to license the project. The MIT notice does not license third-party artwork, data, fonts, or libraries. The technology links above acknowledge the upstream projects used; they do not imply endorsement.

## Support and documentation

See [.github/SUPPORT.md](.github/SUPPORT.md) for self-help and bug-report guidance. If repository Issues are enabled, use them for non-sensitive questions and reproducible bugs; no email, community channel, or response-time SLA is configured. For security-sensitive reports, follow [.github/SECURITY.md](.github/SECURITY.md) and use private vulnerability reporting if available.

Project documentation: [Full documentation index](project/docs/README.md) · [Development guide](project/docs/guides/DEVELOPMENT.md) · [Final release-readiness report](project/docs/reports/FINAL-RELEASE-READINESS-REPORT.md) · [Qt/PySide6 licensing review](project/docs/reports/QT-LICENSING-COMPLIANCE.md) · [Third-party notices](project/docs/compliance/THIRD_PARTY_NOTICES.md)
