# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses
[Semantic Versioning](https://semver.org/).

## [Unreleased]

## [0.5.0] - 2026-12-13

### Added

- Dataset expanded from 587 to 660 codes, strengthening the thinnest areas:
  chassis (ABS solenoids, wheel-speed range/performance, yaw/lateral/longitudinal
  acceleration sensors, EBCM relay/valve, brake switch, TPMS sensors) and a new
  body system (airbag deployment stages, side/curtain airbags, seatbelt sensors
  and pretensioners) with explicit SRS safety caveats — never probe deployment
  loops with an ordinary multimeter. C/B definitions vary by manufacturer more
  than powertrain codes; the README now says so plainly.
- `obd-arabic quiz` study mode: seeded multiple-choice quiz on code meanings
  (same-system distractors), `--count`, `--seed`, `--system`, and non-interactive
  `--answers` for automated checking, with tests.
- PyPI packaging readiness: full metadata (author Anas Alabdali, classifiers,
  project URLs), sdist/wheel built and verified locally to include the dataset;
  not uploaded to PyPI.
- Dataset-size validation raised to 650+ codes; web lookup regenerated (660).
- Multi-code lookup (`obd-arabic P0300 P0171`) with shared-root-cause
  co-occurrence hints, a "why not replace the part yet" misdiagnosis guide
  (P0420, P0171/P0174, O2 sensors, module/U codes), glossary acronyms paired
  with scan-tool labels and colloquial aliases (MAF/MAP/CKP/CMP/EVAP, B1S1),
  and quiz modes for safest-first-check and root-cause questions with trap
  explanations. Family coverage checked: P0010-P0025, P02xx, P0440-P0464,
  P05xx incl. P0560-P0563, P06xx, P07xx-P08xx, U/C/B all represented.

## [0.4.0] - 2026-12-13

### Added

- Dataset expanded from 375 to 587 common generic OBD-II codes, adding
  intake/exhaust valve-control solenoids, fuel composition and oil
  temperature sensors, cylinder contribution, secondary air and catalyst
  families, more EVAP and exhaust-pressure codes, fan/idle/battery-temperature
  codes, control-module/relay/reference-voltage families, transmission shift
  and pressure solenoids, and more lost-communication U-codes, all with
  original Arabic titles, causes, and safe first checks.
- Related-code suggestions on `lookup` (same family/system first;
  `--no-related` to hide), with core and CLI tests.
- Arabic freeze-frame and live-data (PID) reference guide with typical ranges
  and manufacturer-variation caveats (`docs/guides/freeze-frame-pids.md`).
- Arabic EVAP diagnostic guide and hybrid/EV safety-awareness guide
  (high-voltage warnings, no unsafe instructions).
- Printable Arabic workshop sheet of common codes and first checks
  (`docs/workshop-sheet.md`).
- Dataset-size validation raised to 450+ codes.

## [0.3.0] - 2026-12-13

### Added

- Dataset expanded from 236 to 375 common generic OBD-II codes, adding
  crank/cam correlation, turbo boost and wastegate, fuel temperature and
  rail pressure, knock sensor bank 2, glow plugs, transmission shift and
  pressure solenoids, and more lost-communication U-codes, all with original
  Arabic titles, causes, and safe first checks.
- `obd-arabic export` command: export codes to CSV (spreadsheet-friendly,
  UTF-8 with BOM) or JSON, to a file or stdout, filtered by system/severity.
- Arabic automotive diagnostics glossary (`docs/glossary.md`): freeze frame,
  fuel trim, closed/open loop, CAN bus, and more, explained simply.
- Three more Arabic diagnostic guides: no-start (crank/no-crank), ABS and
  wheel-speed sensors, and automatic transmission shifting
  (`docs/guides/`).
- Export command tests; dataset-size validation raised to 320+ codes.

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
