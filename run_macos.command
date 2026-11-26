#!/bin/sh
set -eu
PROJECT_DIR="$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)"
if [ -x "${PROJECT_DIR}/.venv/bin/python" ] && "${PROJECT_DIR}/.venv/bin/python" -c 'import PySide6' >/dev/null 2>&1; then
  PYTHON="${PROJECT_DIR}/.venv/bin/python"
elif [ -x "${PROJECT_DIR}/venv/bin/python" ] && "${PROJECT_DIR}/venv/bin/python" -c 'import PySide6' >/dev/null 2>&1; then
  PYTHON="${PROJECT_DIR}/venv/bin/python"
else
  PYTHON="$(command -v python3 || true)"
fi
if [ -z "${PYTHON}" ]; then
  echo "Python 3 was not found. Install Python 3.10 or newer first."
  exit 1
fi
exec "${PYTHON}" "${PROJECT_DIR}/main.py"
