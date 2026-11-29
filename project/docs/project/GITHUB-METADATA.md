# GitHub repository record — Survey Studio

- **Repository:** [azzam-mutlaq-dev/survey-studio](https://github.com/azzam-mutlaq-dev/survey-studio)
- **Visibility:** Public, by explicit user direction on 2026-11-27.
- **Default branch:** `main`.
- **Description:** A bilingual Arabic/English desktop app for survey CSV analysis, descriptive statistics, and charts.
- **Topics:** `arabic`, `csv`, `data-visualization`, `desktop-application`, `matplotlib`, `pyside6`, `python`, `qt`, and `survey-analysis`.

The source-only repository is the user's existing repository. No tag, stable release, or binary distribution is being created in this task unless every release gate is met. `../../../CITATION.cff` points to the repository URL returned by GitHub.

## Actions and platform coverage

The Quality workflow runs tests, one-folder PyInstaller builds, and a fresh-runner 10-second process-survival check across Linux, Windows, Apple Silicon macOS (`macos-latest`), and Intel macOS (`macos-15-intel`). GitHub's current official runner reference lists the first macOS label on Apple Silicon arm64 and the Intel-specific label on x64 [1]. YAML parsing and the four-target matrix were checked locally. A configured matrix does not establish test or package success; use the [Actions page](https://github.com/azzam-mutlaq-dev/survey-studio/actions) for the actual commit results.

The CodeQL workflow and weekly Dependabot configurations for pip and GitHub Actions are in the source tree. In the latest read-only repository settings check, Dependabot security updates, secret scanning, and secret-scanning push protection were enabled. Current CodeQL analysis must be confirmed from Actions after the updated revision runs.

Previous Quality runs on the original base commit include failure [45903764780](https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/45903764780), failure [45903599369](https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/45903599369), and cancelled run [45903790548](https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/45903790548). They are historical results, not evidence about this repair.

At the latest settings check, branch protection was not enabled for `main`. Revisit this after the new required workflow check names are available; avoid adding rules that unintentionally strand the sole repository owner or block necessary maintenance.

## Rights and release boundaries

The applied MIT notice and citation fields were supplied by the user; identity and authority to license have not been independently verified. The 49 original visual assets and three sample/report files remain excluded because source and redistribution permission are unverified. No binary release is authorized by this record. Resolve Qt/PySide6 redistribution obligations and test all intended package targets on clean systems before publishing installers.

[1]: https://docs.github.com/en/actions/reference/runners/github-hosted-runners "GitHub-hosted runners reference"
