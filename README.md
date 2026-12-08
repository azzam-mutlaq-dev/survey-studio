<p align="center">
  <img src="project/assets/branding/survey-studio-mark.png" alt="Survey Studio logo" width="104">
</p>

<h1 align="center">Survey Studio</h1>

<p align="center"><strong>Explore survey CSVs, compare responses, and turn grouped results into charts and reports.</strong><br> A bilingual desktop workspace for practical, local survey-data exploration.</p>

<p align="center">
  <a href="https://github.com/azzam-mutlaq-dev/survey-studio/actions/workflows/quality.yml"><img alt="Quality checks" src="https://github.com/azzam-mutlaq-dev/survey-studio/actions/workflows/quality.yml/badge.svg?branch=main"></a>
  <a href="https://github.com/azzam-mutlaq-dev/survey-studio/actions/workflows/codeql.yml"><img alt="CodeQL" src="https://github.com/azzam-mutlaq-dev/survey-studio/actions/workflows/codeql.yml/badge.svg?branch=main"></a>
  <a href="LICENSE"><img alt="MIT License" src="https://img.shields.io/badge/License-MIT-6f42c1.svg"></a>
  <a href="CITATION.cff"><img alt="Citation metadata" src="https://img.shields.io/badge/Citation-CFF%201.2.0-2878b5.svg"></a>
  <img alt="Python 3.10+" src="https://img.shields.io/badge/Python-3.10%2B-3776ab.svg">
  <img alt="PySide6" src="https://img.shields.io/badge/UI-PySide6-41cd52.svg">
</p>

<p align="center">
  <a href="#features">Features</a> ·
  <a href="#screenshots">Screenshots</a> ·
  <a href="#installation">Installation</a> ·
  <a href="project/docs/README.md">Documentation</a> ·
  <a href=".github/CONTRIBUTING.md">Contributing</a> ·
  <a href="LICENSE">License</a> ·
  <a href="project/docs/README.ar.md">العربية</a>
</p>

<p align="center"><a href="project/assets/readme/demo.mp4"><img src="project/assets/readme/demo-thumbnail.png" alt="Watch the real Survey Studio walkthrough" width="900"></a></p>
<p align="center"><a href="project/assets/readme/demo.mp4">Open the recorded product demo</a> · <a href="project/assets/readme/demo-preview.gif">View the short animated preview</a></p>

> **Project status:** Survey Studio remains an unreleased source project. At the live GitHub recheck on 2026-12-09, `main` remains `4ea73cfee4ab6ab5a79730d746e1e67a8a2b90db` (the PR #27 merge commit). The latest successful [Quality run 47674224492](https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/47674224492) and [CodeQL run 47854765556](https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/47854765556) both test that exact SHA; Quality completed all 12 jobs successfully. Automated tests, PyInstaller packaging, and process-survival checks cover Ubuntu, Windows, macOS arm64, and macOS Intel, but do not establish native interactive acceptance on every desktop configuration. Survey Studio is not a stable release, installer, or signed/notarized distribution. Ten Dependabot PRs remain open: five target obsolete root-level requirements files (#1, #2, #3, #6, #9), and five target active `/project` requirements (#17, #29–#32). The active PRs each report 26 successful checks, but NumPy 2.5.5 requires Python >=3.12, Coverage 7.18.0 and pandas 3.1.2 require Python >=3.11, and the project declares Python 3.10 support. PySide6 6.12.1 and pypdf 7.2.0 meet that floor. PR #19 was closed unmerged; PRs #15, #16, #18, #20, and #21 were closed unmerged after their reviewed updates were included in PR #27. No remaining Dependabot PR was merged.

## Project overview

Survey Studio is a Python desktop application for opening CSV survey responses and exploring them through a searchable table, summary metrics, grouped charts, and exports. It is intended for descriptive exploration—not survey design, causal analysis, or statistical inference. Files are selected by the user and processed through the application’s local workflow.

The interface has two pages: **Overview** for metrics and chart construction, and **Responses** for a read-only, sortable, searchable preview. A fictional 60-row dataset is included so the app can be tried without real participant records.

## Demo video

The linked MP4 is a 90-second, 24 fps H.264 screen recording of the running application using the included synthetic survey. It is 1380 × 880 pixels and has no audio. The 8-second GIF is an excerpt from the same recording; the still above is a frame from that video. These assets document visible UI behavior and do not imply features beyond those shown.

## Screenshots

All gallery images are fresh captures from the running application on a 1920 × 1080 virtual desktop, populated with the checked-in fictional sample unless a dialog or empty state is shown. Application captures are cropped to 1380 × 880; the export-menu image is 1450 × 880 to include the open Qt menu. No personal survey records are used.

### Application overview

<a href="project/assets/readme/screenshots/04-dashboard-english.png"><img src="project/assets/readme/screenshots/04-dashboard-english.png" alt="English Survey Studio dashboard with grouped satisfaction metrics and a chart" width="900"></a>

The dashboard displays row and column counts, missing and unique values for the selected fields, the selected numeric column’s mean and range, chart controls, and a live chart preview.

### Data import and preview

<a href="project/assets/readme/screenshots/02-csv-import-dialog.png"><img src="project/assets/readme/screenshots/02-csv-import-dialog.png" alt="Survey Studio's Qt CSV file chooser" width="900"></a>

<a href="project/assets/readme/screenshots/03-data-preview-english.png"><img src="project/assets/readme/screenshots/03-data-preview-english.png" alt="Searchable English response table containing fictional English and Arabic values" width="900"></a>

<a href="project/assets/readme/screenshots/14-data-preview-arabic.png"><img src="project/assets/readme/screenshots/14-data-preview-arabic.png" alt="Arabic right-to-left response table showing synthetic survey rows" width="900"></a>

The import control opens a CSV file chooser. After loading, the Responses page shows a read-only table; its search field filters the displayed rows. The table preview is capped at 1,000 rows, while the full CSV is loaded into memory.

### Chart controls and visualization gallery

The chart settings are part of the dashboard: choose a chart type, category/X field, value/Y field, aggregation, and accent color. Settings can be hidden to give the chart more room. The dashboard image above already shows the default bar chart, so the collapsible gallery below shows the other five chart types without repeating that capture.

<details>
<summary>Pie chart</summary>
<a href="project/assets/readme/screenshots/06-chart-pie.png"><img src="project/assets/readme/screenshots/06-chart-pie.png" alt="Pie chart of grouped satisfaction values" width="900"></a>
</details>

<details>
<summary>Donut chart</summary>
<a href="project/assets/readme/screenshots/07-chart-donut.png"><img src="project/assets/readme/screenshots/07-chart-donut.png" alt="Donut chart of grouped satisfaction values" width="900"></a>
</details>

<details>
<summary>Line chart</summary>
<a href="project/assets/readme/screenshots/08-chart-line.png"><img src="project/assets/readme/screenshots/08-chart-line.png" alt="Line chart of grouped satisfaction values" width="900"></a>
</details>

<details>
<summary>Histogram</summary>
<a href="project/assets/readme/screenshots/09-chart-histogram.png"><img src="project/assets/readme/screenshots/09-chart-histogram.png" alt="Histogram of numeric satisfaction values" width="900"></a>
</details>

<details>
<summary>Scatter plot</summary>
<a href="project/assets/readme/screenshots/10-chart-scatter.png"><img src="project/assets/readme/screenshots/10-chart-scatter.png" alt="Scatter plot using the selected survey columns" width="900"></a>
</details>

### Arabic and English interface

<a href="project/assets/readme/screenshots/11-dashboard-arabic.png"><img src="project/assets/readme/screenshots/11-dashboard-arabic.png" alt="Survey Studio dashboard localized in Arabic with right-to-left layout" width="900"></a>

<a href="project/assets/readme/screenshots/12-dashboard-light-theme.png"><img src="project/assets/readme/screenshots/12-dashboard-light-theme.png" alt="English dashboard using the light appearance" width="900"></a>

The language control switches the interface between English (left-to-right) and Arabic (right-to-left). The appearance control switches between dark and light themes. Some PDF text extraction and mixed-script ordering limitations remain; see [Known limitations](#known-limitations).

### Export menu and generated report

<a href="project/assets/readme/screenshots/13-export-menu.png"><img src="project/assets/readme/screenshots/13-export-menu.png" alt="Survey Studio export menu showing PNG, CSV and PDF actions" width="900"></a>

<a href="project/assets/readme/exports/survey-analysis-page-1.png"><img src="project/assets/readme/exports/survey-analysis-page-1.png" alt="First page of a PDF report exported by Survey Studio from the fictional dataset" width="700"></a>

The export menu offers chart PNG, grouped-analysis CSV, and PDF report actions. The PDF image is rendered from the actual report file created by the app during this capture session. Example output files are provided under [`project/assets/readme/exports/`](project/assets/readme/exports/).

## Features

- Import CSV files encoded as UTF-8, UTF-8 with BOM, Windows-1256, or Windows-1252.
- Validate file extension, empty files, malformed records, and duplicate headers; show a readable error when loading fails.
- Infer basic column kinds: numeric, text/category, boolean, and date/time.
- Review six summary cards: response rows, columns, missing values for selected X/Y, unique categories, numeric mean, and numeric range.
- Preview up to 1,000 records in a sortable, read-only table and search values across the displayed rows.
- Group a selected Y field by X using **Count**, **Sum**, or **Mean**.
- Choose an accent color and hide/show the chart settings panel.
- Switch between Arabic and English and between dark and light appearance.
- Export the current chart as PNG, grouped analysis as UTF-8-with-BOM CSV, or a descriptive PDF report.
- Neutralize formula-like text in analysis CSV output as a defense-in-depth measure; spreadsheet behavior can vary.

## Supported chart types

| Chart | Current behavior |
| --- | --- |
| Bar | Displays grouped values; the chart limits categorical groups to the leading 12 values. |
| Pie | Displays grouped non-negative values; requires at least one value above zero. |
| Donut | Pie-style grouped values with a total in the center; has the same non-negative-value constraint. |
| Line | Displays grouped values and preserves category order, sorting unambiguous ISO dates chronologically. |
| Histogram | Uses numeric values from the selected Y field. |
| Scatter | Uses numeric X/Y pairs when available; also supports a categorical X field against numeric Y values. |

Pie and donut charts reject negative values. Numeric Sum/Mean operations and histograms require usable numeric values. Errors are surfaced in the chart area or a dialog rather than silently represented as valid output.

## Data import and processing

The application reads CSV files selected by the user. It attempts Unicode encodings first, then chooses between common Arabic and Western legacy encodings using character evidence. It rejects malformed rows and duplicate headers after trimming whitespace. Empty cells are treated as missing; strings such as `NA` are not automatically converted to missing values.

The file is loaded into memory after defensive checks for NUL bytes, a 256 MiB maximum file size, and a 512-column maximum. Only the table preview is limited to 1,000 rows. Import, summaries, aggregation, and chart rendering run synchronously in the GUI thread, so large files can temporarily make the interface unresponsive.

## Export capabilities

- **PNG:** saves the currently rendered Matplotlib chart.
- **CSV:** saves grouped X/Y results as UTF-8 with BOM. Formula-like text is prefixed defensively.
- **PDF:** creates a report with summary metrics, descriptive statistics, grouped results, and the current chart when available. Interface language controls report labels and page direction.

Review exported files before sharing. Exporting does not anonymize or validate the meaning of user data.

## Arabic and English support

The desktop interface localizes navigation, controls, labels, table direction, themes, and chart-related text. Arabic uses right-to-left layout; English uses left-to-right layout. The PDF report is generated with Unicode font support. Exact Arabic shaping and extraction order can still vary among PDF viewers, especially for mixed Arabic/Latin text and filenames; consult the [development guide](project/docs/guides/DEVELOPMENT.md) before relying on PDF text extraction.

## Technology stack

- Python 3.10 or newer
- PySide6 / Qt for the desktop interface and PDF writer
- pandas and NumPy for tabular data and summaries
- Matplotlib for charts
- PyInstaller for one-folder application packaging

The full runtime, development, and build dependency lists are in [`project/requirements.txt`](project/requirements.txt), [`project/requirements-dev.txt`](project/requirements-dev.txt), and [`project/requirements-build.txt`](project/requirements-build.txt).

## Architecture overview

`project/main.py` starts `src.gui`. The GUI coordinates pages, import, metrics, chart selection, and export actions. `src/processing.py` handles CSV parsing, column typing, overview metrics, and aggregation. `src/charts.py` creates chart figures. `src/file_handler.py` implements CSV, PNG, and PDF operations; `src/statistics.py` computes descriptive statistics. Reusable visual controls and themes live in `src/ui/`.

## Project structure

```text
.
├── .github/                 # GitHub workflows and community policies
├── CITATION.cff             # Citation metadata (kept at repository root)
├── LICENSE                  # MIT notice (kept at repository root)
├── README.md                # English project overview
└── project/
    ├── assets/              # App assets and README media
    │   └── readme/          # Real screenshots, demo video, GIF and exports
    ├── data/                # Fictional sample CSV
    ├── docs/                # Guides, compliance notes and reports
    ├── main.py
    ├── requirements*.txt
    ├── src/                 # Application modules
    ├── tests/               # Automated tests
    └── tools/               # Build and QA utilities
```

## System requirements

- Python 3.10 or newer for source runs; a compatible desktop environment for Qt/PySide6.
- A Qt-compatible display session for interactive use.
- Linux distributions may require system Qt/XCB libraries. The GitHub workflow installs required packages for its Linux runners; local distributions can differ.

The hosted workflow currently exercises Python 3.12 on Ubuntu, Windows, macOS arm64, and macOS Intel runners. Python 3.10 is the documented compatibility floor but is not the version exercised by the current CI matrix. This matrix documents automated runs, not a promise that every OS release, display server, package combination, or desktop configuration is supported.

## Installation

Run commands from the repository root. The application files are under `project/`.

### Linux (Bash)

```bash
cd project
python3 -m venv .venv
. .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python main.py
```

### macOS (Bash or zsh)

```bash
cd project
python3 -m venv .venv
source .venv/bin/activate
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

If PowerShell blocks activation, consult the official [Python venv documentation](https://docs.python.org/3/library/venv.html). These steps install from source; they do not download a prebuilt installer.

## Running from source

From `project/`, run `python main.py`. Choose **Import CSV**, select a CSV file, review its metrics, and open **Responses** to inspect or search the preview. The checked-in `data/sample_survey.csv` contains fictional records with English and Arabic labels and is safe for a basic software demonstration; see [`project/data/README.md`](project/data/README.md).

## Building the application

Install build requirements from `project/`:

```bash
cd project
python -m pip install -r requirements-build.txt
```

A general one-folder PyInstaller build from that directory is:

```bash
python -m PyInstaller --noconfirm --clean --windowed --onedir \
  --name SurveyStudio --exclude-module tkinter --exclude-module _tkinter \
  --add-data "data:data" --add-data "assets:assets" main.py
```

On Windows, PyInstaller uses a semicolon between each source and destination in `--add-data`, for example `--add-data "data;data"`. For a macOS build attempt, use `./build_macos.sh` from `project/`. Build and acceptance should be performed on the target OS and architecture. No installer, signed/notarized release, or stable binary release is currently published.

## Running tests

The following Bash commands apply to both Linux and macOS. From `project/`, activate the virtual environment created above, install the development requirements, and run the same core checks used in CI:

```bash
cd project
python -m pip install -r requirements-dev.txt
QT_QPA_PLATFORM=offscreen coverage run --branch -m pytest -v
coverage report --show-missing
ruff check --select E4,E9,F .
bandit -r src -f txt
python tools/check_secrets.py
pip-audit -r requirements.txt
pip-audit -r requirements-dev.txt
pip-audit -r requirements-build.txt
cd .. && cffconvert --validate
```

In Windows PowerShell, run these commands from `project/` after activating the virtual environment:

```powershell
python -m pip install -r requirements-dev.txt
$env:QT_QPA_PLATFORM = "offscreen"
coverage run --branch -m pytest -v
coverage report --show-missing
ruff check --select E4,E9,F .
bandit -r src -f txt
python tools/check_secrets.py
pip-audit -r requirements.txt
pip-audit -r requirements-dev.txt
pip-audit -r requirements-build.txt
Set-Location ..
cffconvert --validate
Remove-Item Env:QT_QPA_PLATFORM
```

GitHub Actions runs tests, PyInstaller builds, and a fresh-runner 10-second process-survival check on Ubuntu, Windows, macOS arm64, and macOS Intel using Python 3.12. The process-survival check is a startup smoke test, not an interactive UI acceptance test. Native manual installation using these README commands has not been performed on macOS or Windows.

## Example workflow

1. Start the application and select **Import CSV**.
2. Load the fictional `project/data/sample_survey.csv`.
3. Review summary metrics and open **Responses** to search or sort the preview.
4. On **Overview**, set a category for X and a numeric field for Y.
5. Choose **Count**, **Sum**, or **Mean**, then select one of six chart types and an accent color.
6. Export a PNG chart, grouped-results CSV, or descriptive PDF report.

## Documentation

- [Documentation index](project/docs/README.md)
- [Development and validation guide](project/docs/guides/DEVELOPMENT.md)
- [macOS testing notes (Arabic)](project/docs/guides/MACOS-TESTING.ar.md)
- [Roadmap](project/docs/project/ROADMAP.md)
- [Quality report](project/docs/reports/QUALITY-REPORT.md)
- [Project closure and release-readiness report](project/docs/reports/PROJECT-CLOSURE-AND-RELEASE-READINESS-REPORT.md)
- [README media and validation report](project/docs/README-QUALITY-REPORT.md)
- [Third-party notices](project/docs/compliance/THIRD_PARTY_NOTICES.md)
- [Arabic README](project/docs/README.ar.md)

## Roadmap

The [roadmap](project/docs/project/ROADMAP.md) is the source of truth for planned work and release blockers. Items listed there are plans, not available functionality. Survey Studio has no stable version or published release at this time.

## Known limitations

- Descriptive exploration only; there is no survey-design guidance or inferential-statistics workflow.
- CSV files up to 256 MiB and 512 columns are accepted and held in memory; data processing and plotting are still synchronous on the GUI thread.
- The table displays at most 1,000 rows, although all rows are loaded.
- Pie and donut charts require non-negative grouped values; several operations require numeric data.
- PDF text extraction and some mixed-script ordering can be imperfect even where a rendered page looks readable.
- OS-level file dialogs and Qt behavior may differ between desktop environments. Automated CI does not cover every native interaction or accessibility scenario.
- Dependency ranges are declared, not pinned as a reproducible release lockfile. PyInstaller artifacts are QA builds and not cleared for distribution.

## Security

Survey files should be treated as user data. Use synthetic inputs for public bug reports and never commit personal or confidential responses. The source workflow does not document a cloud upload feature; this statement is not a guarantee about every dependency or the behavior of the host operating system. See [SECURITY.md](.github/SECURITY.md) for vulnerability-reporting instructions. The project has not undergone a professional security audit.

## Contributing

Read [CONTRIBUTING.md](.github/CONTRIBUTING.md), the [development guide](project/docs/guides/DEVELOPMENT.md), and the [open roadmap items](project/docs/project/ROADMAP.md). Keep changes focused and add or update tests. For UI changes, include a real application capture made with synthetic data and document its provenance.

## License

The repository includes the user-provided [MIT license text](LICENSE). The text is present in the repository; ownership and authority to license the entire project have not been independently verified. The MIT notice does not replace licenses or notices for third-party software and assets.

## Third-party notices

Review [Third-party notices](project/docs/compliance/THIRD_PARTY_NOTICES.md), the [asset license register](project/docs/reports/ASSET-LICENSE-REGISTER.md), and `project/assets/icons/LUCIDE-LICENSE.txt`. Qt/PySide6 redistribution obligations for a future packaged distribution remain subject to review; a CI artifact is not a distribution-ready release.

## Citation

Citation metadata are in [`CITATION.cff`](CITATION.cff). If citing the project, use the values recorded there. The supplied identity and authority have not been independently verified.

```bibtex
@software{survey_studio,
  title   = {Survey Studio},
  author  = {Saeed, Azzam Mutlaq Nasser},
  year    = {2026},
  url     = {https://github.com/azzam-mutlaq-dev/survey-studio}
}
```

## Acknowledgments

Survey Studio uses Python, Qt for Python/PySide6, pandas, NumPy, Matplotlib, PyInstaller, and Lucide SVG icons. Their respective licenses and notices remain applicable; see the third-party notices in the repository.

## Author

The citation metadata names Azzam Mutlaq Nasser Saeed as the project author. That attribution reflects supplied repository metadata and is not an independent identity or rights verification.
