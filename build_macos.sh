#!/bin/sh
set -eu
PROJECT_DIR="$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)"
cd "$PROJECT_DIR"
PYTHON="${PROJECT_DIR}/.venv/bin/python"
if [ ! -x "$PYTHON" ] || ! "$PYTHON" -c 'import PySide6, PyInstaller' >/dev/null 2>&1; then
  PYTHON="${PROJECT_DIR}/venv/bin/python"
fi
if [ ! -x "$PYTHON" ] || ! "$PYTHON" -c 'import PySide6, PyInstaller' >/dev/null 2>&1; then
  PYTHON="$(command -v python3)"
fi
if ! "$PYTHON" -c 'import PySide6, PyInstaller' >/dev/null 2>&1; then
  echo "PySide6 and PyInstaller are required. Install requirements-build.txt first."
  exit 1
fi
export PYINSTALLER_CONFIG_DIR="${PROJECT_DIR}/.pyinstaller"
export MPLCONFIGDIR="${PROJECT_DIR}/.matplotlib-cache"
mkdir -p "$MPLCONFIGDIR"
"$PYTHON" -m PyInstaller --noconfirm --clean --windowed --name SurveyStudio \
  --exclude-module tkinter --exclude-module _tkinter \
  --add-data "${PROJECT_DIR}/data:data" \
  --add-data "${PROJECT_DIR}/assets:assets" \
  "${PROJECT_DIR}/main.py"
printf '\nBuilt app: %s\n' "${PROJECT_DIR}/dist/SurveyStudio.app"
