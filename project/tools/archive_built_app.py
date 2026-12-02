"""Archive the freshly built PyInstaller directory for CI transfer."""
from __future__ import annotations

from pathlib import Path
import tarfile

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / ".ci-build" / "dist"
OUTPUT = ROOT / "survey-studio-package.tar.gz"
LEGAL_FILES = (
    (ROOT.parent / "LICENSE", "LICENSE"),
    (ROOT / "docs" / "compliance" / "THIRD_PARTY_NOTICES.md", "THIRD_PARTY_NOTICES.md"),
    (ROOT / "docs" / "compliance" / "SBOM.cdx.json", "SBOM.cdx.json"),
    (ROOT / "assets" / "icons" / "LUCIDE-LICENSE.txt", "LUCIDE-LICENSE.txt"),
    (ROOT / "licenses" / "DEJAVU-FONT-LICENSE.txt", "DEJAVU-FONT-LICENSE.txt"),
)


def main() -> None:
    packages = [path for path in DIST.iterdir() if path.name.startswith("SurveyStudio")]
    if not packages:
        raise FileNotFoundError(f"No SurveyStudio PyInstaller output found in {DIST}")
    with tarfile.open(OUTPUT, mode="w:gz", format=tarfile.PAX_FORMAT) as archive:
        for package in packages:
            archive.add(package, arcname=package.name, recursive=True)
            for source, name in LEGAL_FILES:
                if not source.is_file():
                    raise FileNotFoundError(f"Required distribution notice is missing: {source}")
                archive.add(source, arcname=f"{package.name}/LEGAL/{name}")
    print(f"Created temporary CI package archive: {OUTPUT} ({OUTPUT.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
