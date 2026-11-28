"""Run detect-secrets across the repository and fail on any finding."""
from __future__ import annotations

import json
import subprocess
import sys


def main() -> int:
    try:
        listed_files = subprocess.run(
            ["git", "ls-files", "--cached", "--others", "--exclude-standard", "-z"],
            check=True,
            capture_output=True,
            text=True,
        )
        paths = [path for path in listed_files.stdout.split("\0") if path]
        if not paths:
            print("No project files were found to scan.", file=sys.stderr)
            return 2
        result = subprocess.run(
            ["detect-secrets", "scan", "--no-verify", *paths],
            check=True,
            capture_output=True,
            text=True,
        )
    except FileNotFoundError:
        print("detect-secrets executable is missing; install requirements-dev.txt", file=sys.stderr)
        return 2
    except subprocess.CalledProcessError as exc:
        print(exc.stderr or exc.stdout, file=sys.stderr)
        return exc.returncode

    report = json.loads(result.stdout)
    findings = report.get("results", {})
    count = sum(len(entries) for entries in findings.values())
    if count:
        print(json.dumps(findings, ensure_ascii=False, indent=2), file=sys.stderr)
        print(f"detect-secrets reported {count} finding(s).", file=sys.stderr)
        return 1
    print(
        f"detect-secrets: zero findings across {len(report.get('plugins_used', []))} plugins "
        f"in {len(paths)} tracked or non-ignored untracked files."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
