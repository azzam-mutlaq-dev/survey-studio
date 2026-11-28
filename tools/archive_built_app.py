"""Archive the freshly built PyInstaller directory for CI transfer."""
from __future__ import annotations

from pathlib import Path
import tarfile

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / ".ci-build" / "dist"
OUTPUT = ROOT / "survey-studio-package.tar.gz"


def main() -> None:
    packages = [path for path in DIST.iterdir() if path.name.startswith("SurveyStudio")]
    if not packages:
        raise FileNotFoundError(f"No SurveyStudio PyInstaller output found in {DIST}")
    with tarfile.open(OUTPUT, mode="w:gz", format=tarfile.PAX_FORMAT) as archive:
        for package in packages:
            archive.add(package, arcname=package.name, recursive=True)
    print(f"Created temporary CI package archive: {OUTPUT} ({OUTPUT.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
