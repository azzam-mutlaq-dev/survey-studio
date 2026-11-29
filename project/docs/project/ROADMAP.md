# Roadmap

This roadmap is a plan, not a promise of support or release dates. A public source repository now exists at https://github.com/azzam-mutlaq-dev/survey-studio; this is not a tagged stable release or a platform-support commitment.

## P0 — Remaining gates for further distribution or a versioned/binary release

- The user supplied the copyright name and MIT grant, and those values are applied. Their identity and authority have not been independently verified; the public source publication does not establish chain of title.
- Keep the 49 unverified original visual assets and three sample/report files excluded. Do not restore them unless source, rights, and required attribution are documented. The user directed that unverified content remain excluded; replacement Lucide icons and deterministic synthetic CSV have separate provenance notes.
- Review the CycloneDX SBOM and complete Qt/PySide6 redistribution obligations for the exact planned package. Preserve required software notices and assess the selected LGPL/GPL/commercial licensing path before distributing a frozen application.
- The GitHub Actions workflow is configured to run after pushes and pull requests. Record its actual hosted result separately; local Linux checks do not establish that the hosted matrix passed.
- Complete real macOS and Windows validation using `../guides/MACOS-TESTING.ar.md` and equivalent Windows acceptance checks. Scope platform claims to OS versions and architectures actually tested.
- Resolve or explicitly scope the remaining mixed Arabic/Latin PDF filename/order behavior and incomplete Arabic text extraction. Test visible output and text selection/search separately in supported native readers.

## P1 — Release hardening after P0

- Adopt a lock/constraints strategy so a release dependency set can be recreated; the current requirement files contain ranges. Re-audit the exact release-resolved runtime, development, and build packages.
- Review PyInstaller warnings and document supported Linux system libraries; test a frozen bundle on a clean representative machine.
- Keep `../../../CITATION.cff` valid and update it only with verified contributor/repository changes. Its repository URL now points to the public project repository.
- Run accessibility checks on native displays, including keyboard navigation, focus order, screen-reader labels, and contrast.
- Move CSV reading, full-dataset metric computation, table population, and chart aggregation/rendering off the GUI thread or otherwise provide responsive progress/cancellation for large files. Current operations are synchronous and have no explicit file-size limit.
- Set up private vulnerability reporting only after a maintainer contact and response owner are verified.

## P2 — Incremental product improvements

- Add regression tests for additional malformed/extreme CSV inputs and chart/report pagination edge cases as user needs become clear.
- Improve the PDF renderer incrementally only when tests preserve the current application design and exports.
- Split the comparatively large GUI module only in small, test-backed changes; no ground-up rewrite is planned.

## Current publication boundary

The public source repository was created on 2026-11-27 following the user's explicit approval. No pull request, tag, versioned release, or binary installer is included. The initial push will trigger the configured hosted workflow; do not claim its outcome until the actual run has finished. The original input archive and its backups remain unchanged.
