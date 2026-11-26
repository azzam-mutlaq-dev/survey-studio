# Security Policy

## Scope

Survey Studio is a local desktop application for survey data. The project has not undergone a professional security audit. This policy describes how maintainers intend to receive vulnerability reports; it is not a claim of certification or a guarantee of support.

## Reporting a vulnerability

Please do not publish details of an unpatched vulnerability in a public issue. Use GitHub's **Report a vulnerability** / private vulnerability reporting feature for this repository if enabled. If private reporting is unavailable, contact the repository owner through a verified channel listed on the repository profile and include **Survey Studio security report** in the subject. Do not attach real survey responses, personal data, credentials, or other sensitive datasets. A minimal synthetic reproduction is preferred.

Please include the affected version or commit, operating system, Python version, steps to reproduce, expected and observed behavior, and any known impact. The maintainers will acknowledge reports as reasonably possible, assess and prioritize them, and coordinate disclosure after a fix is available. No response-time SLA is currently offered.

## User data and safe handling

Survey Studio processes imported data locally. Do not include survey contents in bug reports. Review exported files before sharing them. CSV exports prefix formula-like text cells with an apostrophe to reduce spreadsheet formula execution risks; this mitigation cannot guarantee safe behavior in every spreadsheet product. Keep backups of source data and use trusted datasets.

## Supported versions

Until formal releases are published, security fixes are best effort for the latest development revision. No stable release or security-support window is claimed.
