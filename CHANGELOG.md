# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses
[Semantic Versioning](https://semver.org/).

## [Unreleased]

## [0.2.0] - 2026-12-13

### Added

- Dataset expanded from 71 to 236 common generic OBD-II codes across 10
  systems, with original Arabic titles, causes, and safe first checks.
- Self-contained Arabic RTL web lookup (`docs/index.html`) with instant
  search, system/severity filters, and a code detail view; works offline on
  phones and is suitable for GitHub Pages. Regenerate with
  `scripts/build_web.py`.
- Arabic diagnostic workflow guides: misfire, lean/rich, cooling, and
  starting/charging (`docs/guides/`).
- `obd-arabic stats` command and `list --severity` filtering.
- Data-validation and web-page tests; GitHub issue templates and `ROADMAP.md`.

## [0.1.0] - 2026-12-13

### Added

- Initial release of the `obd-arabic` command-line tool.
- Lookup by exact code (including the bare-code shorthand, e.g. `obd-arabic P0300`).
- Keyword search across Arabic and English text.
- Listing filtered by system, by English key or Arabic name.
- `--json` output for lookup, search, and list.
- Bundled dataset of 60+ common generic OBD-II codes with Arabic explanations,
  severity, common causes, and suggested first checks.
- Unit tests and GitHub Actions CI.
