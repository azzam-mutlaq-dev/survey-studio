"""Launch a PyInstaller bundle briefly to verify its entry point starts."""
from __future__ import annotations

import os
from pathlib import Path
import subprocess
import sys
import tarfile
import tempfile
import time


ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / ".ci-build" / "dist"
ARCHIVE = Path(os.environ.get("SURVEY_STUDIO_PACKAGE_ARCHIVE", ROOT / "survey-studio-package.tar.gz"))


def extract_downloaded_package() -> None:
    if not ARCHIVE.is_file():
        return
    if sys.version_info < (3, 12):
        raise RuntimeError("Safe package extraction requires Python 3.12 or newer.")
    DIST.mkdir(parents=True, exist_ok=True)
    root = DIST.resolve()
    with tarfile.open(ARCHIVE, mode="r:gz") as package:
        for member in package.getmembers():
            destination = (DIST / member.name).resolve()
            if destination != root and root not in destination.parents:
                raise ValueError(f"Unsafe path in CI package archive: {member.name}")
        package.extractall(DIST, filter="data")


def executable_path() -> Path:
    if sys.platform == "darwin":
        return DIST / "SurveyStudio.app" / "Contents" / "MacOS" / "SurveyStudio"
    if os.name == "nt":
        return DIST / "SurveyStudio" / "SurveyStudio.exe"
    return DIST / "SurveyStudio" / "SurveyStudio"


def main() -> None:
    extract_downloaded_package()
    executable = executable_path()
    if not executable.is_file():
        raise FileNotFoundError(f"Expected packaged executable not found: {executable}")

    env = os.environ.copy()
    env["QT_QPA_PLATFORM"] = "offscreen"
    env["MPLCONFIGDIR"] = str(Path(tempfile.gettempdir()) / "survey-studio-smoke-mpl")
    log_path = Path(tempfile.gettempdir()) / "survey-studio-package-smoke.log"
    with log_path.open("wb") as log:
        process = subprocess.Popen(
            [str(executable)],
            cwd=str(DIST),
            env=env,
            stdout=log,
            stderr=subprocess.STDOUT,
        )
        try:
            time.sleep(10)
            if process.poll() is not None:
                log.flush()
                output = log_path.read_text(encoding="utf-8", errors="replace")
                raise RuntimeError(
                    f"Packaged application exited early with {process.returncode}.\n{output[-4000:]}"
                )
            print(f"Packaged application stayed alive for 10 seconds: {executable}")
        finally:
            if process.poll() is None:
                process.terminate()
                try:
                    process.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    process.kill()
                    process.wait(timeout=5)
        log.flush()
    output = log_path.read_text(encoding="utf-8", errors="replace")
    if output.strip():
        print("Packaged application log (last 4000 characters):")
        print(output[-4000:])


if __name__ == "__main__":
    main()
