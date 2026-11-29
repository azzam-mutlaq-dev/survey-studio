# Contributing

Thank you for helping improve Survey Studio. Changes should preserve existing behavior unless a change is deliberate, documented, and covered by tests.

## Set up

Run the commands from the repository root; the project files are under `project/`.

Use Python 3.10 or newer and a virtual environment:

```bash
cd project
python3 -m venv .venv
. .venv/bin/activate  # Windows PowerShell: .venv\\Scripts\\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip install -r requirements-dev.txt
```

## Validate before opening a pull request

```bash
QT_QPA_PLATFORM=offscreen coverage run --branch -m unittest discover -s tests -v
coverage report --show-missing
ruff check --select E4,E9,F .
pip-audit -r requirements-build.txt
```

Qt offscreen tests do not replace visual checks on the target desktop operating systems. Do not claim a platform build works unless it has actually been built and exercised on that platform. Avoid attaching real survey records to issues or tests; use synthetic examples.

## Pull requests

Keep changes focused, explain the user impact and any compatibility changes, add or update regression tests, and update `README.md` and `project/README.ar.md` when user-visible behavior changes. Include relevant command output and screenshots for UI changes. Never include credentials, personal data, virtual environments, build artifacts, or private user files.

## Code style

Follow PEP 8, use descriptive names and type hints where useful, and keep UI, data processing, charting, and file I/O responsibilities separate. Prefer simple designs that match the current application rather than adding unnecessary abstractions.
