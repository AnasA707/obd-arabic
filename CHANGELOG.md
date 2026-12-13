# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses
[Semantic Versioning](https://semver.org/).

## [Unreleased]

## [1.2.0] - 2026-12-13

### Added

- Spaced-repetition flashcards (SM-2 lite) in the web quiz tab:
  again/hard/good/easy grading, intervals of 1 day, 6 days, then
  ease-scaled, lapse handling, a daily due queue with stats, and the
  existing flashcard know/miss buttons feeding the same schedule
  (`obd-srs`, on-device only).
- Local progress backup in the garage tab: export all whitelisted
  on-device progress (favourites, lessons, quizzes, SRS schedule,
  sessions, board, theme) to a JSON file or copyable text, import
  from file or pasted text with validation and a confirm-before-
  overwrite step, and a double-confirmed reset. Nothing is sent to
  any server.
- Teacher/classroom mode: printable multiple-choice exam (5-30
  questions, meaning/first-check/cause) generated from a system or a
  learning-path lesson, optional fixed seed for reproducible papers,
  and an answer key printed on its own separate page. Labelled
  plainly as classroom practice/self-study, not an official exam or
  accreditation from SJAHI or any body.
- Saudi workshop dialect search: 41 curated slang aliases (بواجي,
  بلف الحرارة, طرمبة بنزين, دبة التلوث, حساس القربة, نتعة القير,
  لمبة المكينة, سخانات الديزل…) mapped to standard terms, systems
  and suggested codes, ranked first with an explanatory note; example
  chips under the search box.
- Dataset expanded from 1067 to 1137 codes: fuel volume/shutoff and
  engine-position (P0001-P0009), HO2S heater bank 1 sensor 3 and
  boost control A with turbine overspeed (P0042-P0049), HO2S heater
  bank 2 sensor 3 and air-assisted injector (P0063-P0067), oxygen
  sensor 3 families for both banks plus fuel delivery/timing and
  fuel temperature/composition (P0142-P0149, P0162-P0169), timing
  reference signal B and glow-plug module low (P0375-P0379, P0383),
  glow-plug module and cylinders 1-12 with module communication
  (P0670-P0684), and transmission brake-switch, gear 6 ratio, TCM
  engine-speed output, mode switch and intermediate shaft speed
  (P0719, P0724, P0729, P0737-P0739, P0790-P0794).
  Validation/audit floor raised to 1120+; web/PWA cache bumped.
- Arabic guide `docs/guides/study-and-classroom.md` (19 guides total).

### Fixed

- P0062 corrected to HO2S heater control circuit (bank 2 sensor 3);
  it was mislabelled as heater resistance bank 2 sensor 4.
- P0384 corrected to glow plug control module control circuit high;
  it duplicated P0683's communication-circuit title. Audit is
  warning-free again.

## [1.1.0] - 2026-12-13

### Added

- Lesson-linked quizzes in the learning path: five questions per lesson
  drawn from its try-it codes and system, 70% pass mark, results stored
  on-device, passing marks the lesson done. Printable completion summary
  that states plainly it is a self-study summary, not an official
  certificate or accreditation from SJAHI or any body.
- Diagnostic sessions: save a decision-tree result locally, resume it,
  delete it, or send it to the workshop job card / diagnostic report.
- Gamified garage («كراجي»): XP and levels from lessons, quiz answers,
  flashcards, streak, saved sessions and favourites; nine badges;
  deterministic weekly challenge; leaderboard that is explicitly
  local-only on the device.
- Interactive Arabic glossary tab (42 terms) searchable by scan-tool
  abbreviation or Arabic word, plus tappable term chips in code detail
  that jump to the term's explanation.
- Search performance: tokenised AND search with debounced input and
  lazy rendering (60 cards, "show more"), and a PWA install-prompt
  helper with manual-install fallback text.
- Dataset expanded from 985 to 1067 codes: transmission clutch/gear-lever
  position, clutch-pedal switches A/B, fluid-pressure sensors B/C/D,
  park/neutral and drive switches, traction-control input, TCM
  communication/power-relay families, reverse/upsift/downshift switches.
  Validation floor 1030+; web/PWA cache bumped.
- Arabic guide `docs/guides/garage-and-glossary.md` (18 guides total).

### Fixed

- All six duplicate-English-title audit warnings: P0185-P0188 titles
  corrected to circuit/range/low/high, P0631 is the TCM VIN code,
  U0119 is the fuel-cell control module (with high-voltage caution),
  and EBCM second-circuit/malfunction records are now distinct.
  `scripts/audit_data.py` now reports no warnings.

## [1.0.0] - 2026-12-13

### Added

- Learning path for SJAHI students in the web page: ten ordered lessons
  linking Arabic guides, try-it codes and a checkpoint question each,
  with progress bar and completion stored only on the device.
- Interactive diagnostic decision trees (misfire, lean mixture, no-start,
  overheating): one question per step, back/restart, explicit safety
  stops, ending in the safest next check — guidance, never a definitive
  diagnosis.
- Printable Arabic workshop job-card generator: vehicle, complaint,
  codes with meanings and first checks, checks done, result, technician,
  odometer and signature lines. VIN is optional and masked in preview
  and print.
- Printable flashcard deck (cut-out cards) and study sheet from
  favourites, history, or a chosen system; per-system mini-quiz launched
  from the car explorer.
- Persisted dark-mode toggle (defaults to the system preference) and
  accessibility polish: skip link, visible focus, 44px touch targets,
  reduced-motion support, mobile layout fixes.
- `scripts/audit_data.py`: dataset quality audit (duplicates, ordering,
  field completeness, Arabic titles, terminology consistency, checklist
  references, safety caveats) with `--json`, wired into CI.
- Dataset expanded from 925 to 985 codes: turbo bypass valve, swapped O2
  signals, HO2S heater low/high/resistance completion, IAT sensor 2,
  barometric pressure, injector circuit/contribution for cylinders 2-12,
  and transmission brake/clutch switch, speed-sensor, shift-solenoid and
  shift-timing families. Validation floor 970+; web/PWA cache bumped.
- Arabic guide `docs/guides/learning-and-workshop.md` (17 guides total).

## [0.9.0] - 2026-12-13

### Added

- Creative offline web features: interactive SVG car/system explorer
  (click a system to filter its codes and see its guide), deterministic
  code of the day, daily quiz challenge with a localStorage study streak,
  flip flashcards with known/review tracking, side-by-side comparison of
  two codes with shared-root-cause hints, Arabic voice search via the Web
  Speech API with graceful fallback, Web Share API sharing, and a clearly
  labelled ELM327 adapter simulator with sample data (demo only, no real
  connection, never sends code-clearing commands). Arabic guide in
  `docs/guides/web-features.md`. Still one self-contained page plus PWA
  companions, no external dependencies.
- Dataset expanded from 875 to 925 codes: wastegate solenoid B,
  injection-pump fuel metering A/B, camshaft sensor B bank 2, cruise
  control input/vacuum/vent/servo families, alternative-fuel module
  memory, VIN programming and module-temperature codes, power-steering
  control, and intermittent-circuit variants. Validation floor 920+;
  web/PWA cache bumped.

## [0.8.0] - 2026-12-13

### Added

- Mode 06 on-board monitor test-result decoding in `decode`: CAN records
  (MID/TID/UASID, scaled value/min/max, pass/fail/not-run, remaining
  margin, supported-MID bitmasks) and the pre-CAN TID/CID layout with raw
  counts. Manufacturer-defined TIDs (>= 0x80) and unknown scaling are
  labelled honestly instead of guessed.
- Mode 09 calibration ID (`49 04`) and calibration verification number
  (`49 06`) decoding, with the honest note that CVNs compare against the
  manufacturer's reference, not a universal value.
- Per-code freeze-frame/live-data checklists (`data/checklists.json`) for
  P0300, P0171, P0174, P0420, P0128, P0442, P0455 and P0016: which PIDs
  to record, how to interpret them, steps and traps. Shown in CLI lookup
  and the web detail view; Arabic guide in
  `docs/guides/freeze-frame-checklists.md`.
- Arabic Mode 06 guide (`docs/guides/mode06.md`): record layout, margin
  interpretation, not-run results, pre-CAN limits, CAL ID/CVN, and honest
  inspection limits.
- Creative offline web tools in `docs/index.html`: symptom-checker wizard
  (guidance, not diagnosis), multi-code root-cause hints, client-side
  ELM327 paste decoder, student quiz/flashcards, dashboard with
  system/severity bars and code-family explorer, favourites/history,
  shareable `#P0300` links, and a printable Arabic diagnostic report.
  Still one self-contained file, no external dependencies.
- Dataset expanded from 813 to 875 codes: cooling 22 -> 36 (fan-speed
  sensor, thermostat heater, fan 3, cooling performance, ECT sensor 2),
  body 39 -> 72 (generic SRS deployment circuits, load limiters,
  restraints sensors, roll-over sensor, all with explicit safety
  caveats), plus cruise-control/brake-switch and air-temperature
  intermittent codes. Validation floor raised to 870+; web/PWA
  regenerated with a v0.8.0 cache version.

## [0.7.0] - 2026-12-13

### Added

- Mode 02 freeze-frame decoding in the ELM327 parser and `decode` command
  (`42 xx` replies, associated DTC from PID 02, snapshot PIDs decoded with
  the same SAE J1979 formulas, CAN headers supported).
- Readiness/monitor status decoding (Mode 01 PID 01): MIL state, stored
  DTC count, spark/compression ignition type, and supported/complete/
  incomplete continuous and non-continuous monitors with Arabic labels.
- Mode 09 VIN decoding (`49 02`, single or split replies). The VIN is
  masked by default in text and JSON output (`--show-vin` reveals it
  locally only) with an explicit privacy warning not to share it publicly;
  log summaries never carry the full VIN.
- Whole-log analysis: `obd-arabic decode --file log.txt` summarises an
  ELM327 session (unique DTCs by kind, per-PID sample counts and min/max
  ranges, adapter errors, readiness, freeze-frame DTC, masked VIN) in
  Arabic or `--json`.
- Arabic readiness-monitors and emissions-inspection preparation guide
  (`docs/guides/readiness-monitors.md`) with honest limits: clearing codes
  resets monitors, rules vary by jurisdiction, repair before inspection.
- Dataset expanded from 739 to 813 codes: automated-manual-transmission
  clutch/gate/shift actuators and position sensors, shift-lock solenoid,
  hydraulic pressure sensor/unit/pump relay, ASM control/mode circuits, and
  pressure-control solenoids A-E (P0900-P0979 families), all with original
  Arabic titles, causes, and safe first checks. Dataset-size validation
  raised to 800+ codes; web/PWA regenerated with a v0.7.0 cache version.

## [0.6.0] - 2026-12-13

### Added

- ELM327 raw-response parser (`obd_arabic.elm327`, pure parsing — no serial
  port, no vehicle connection, no code clearing): decodes Mode 03/07/0A
  stored/pending/permanent DTCs from SAE J2012 two-byte encoding and common
  Mode 01 PIDs with SAE J1979 formulas (RPM, speed, coolant/intake/ambient/
  oil temperatures, MAP, MAF, throttle, load, fuel trims, O2 sensor voltage
  with associated trim, fuel level, control-module voltage, and more), plus
  ATRV adapter voltage. Handles CAN headers, ISO-TP multi-frame lines,
  ELM327 indexed multi-line output, spaceless hex, command echoes, and
  adapter chatter (`NO DATA`, `?`, `SEARCHING...`, `UNABLE TO CONNECT`,
  negative responses) explained in Arabic instead of failing.
- `obd-arabic decode` command: paste adapter response lines as arguments or
  via stdin, get Arabic-labelled DTCs linked to dataset records (with
  shared-root-cause hints) and live-data values; `--json` supported.
- Arabic ELM327 guide (`docs/guides/elm327.md`): adapter safety, request/
  response structure, manual DTC and PID decoding, common adapter messages,
  and the tool's limits.
- Offline PWA for the web lookup on GitHub Pages: generated
  `docs/manifest.webmanifest`, `docs/sw.js` (cache-first, versioned by
  dataset size) and `docs/icon.svg`; the single `docs/index.html` still works
  standalone from a file with no external dependencies.
- Dataset expanded from 660 to 739 codes: injector cylinders 9-12, ignition
  coils K/L, timing-reference and CKP B families, catalyst temperature/heater
  and EGT sensors, purge-flow and EGR B/throttle families, brake-switch
  correlation, A/C evaporator and refrigerant loss, intake-air heaters,
  power-steering and brake-booster pressure sensors, and cruise-control
  input/switch codes, all with original Arabic titles, causes, and safe
  first checks. Dataset-size validation raised to 700+ codes.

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
