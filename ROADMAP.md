# Roadmap / خارطة الطريق

OBD Arabic is a young project. This roadmap is honest about where it is and
where it is going; items move up only when they are actually done.

## Done

- [x] CLI lookup, Arabic/English search, list by system, `--json` output (v0.1.0)
- [x] Dataset expanded to 236 common generic codes (v0.2.0), then 375 (v0.3.0), then 587 (v0.4.0), then 660 with chassis/body coverage (v0.5.0), then 739 (v0.6.0), then 813 (v0.7.0), then 875 (v0.8.0), then 925 (v0.9.0), then 985 (v1.0.0), then 1067 (v1.1.0), then 1137 (v1.2.0), then 1194 (v1.3.0), then 1258 (v1.4.0), then 1326 (v1.5.0), then 1396 (v1.6.0), then 1460 (v1.7.0), then 1524 (v1.8.0), then 1593 (v1.9.0), then 1676 (v2.0.0), then 1743 (v2.1.0), then 1810 (v2.2.0), then 1880 (v2.3.0), then 1954 (v2.4.0), then 2034 (v2.5.0), then 2114 (v2.6.0), then 2194 (v2.7.0), then 2270 (v2.8.0), then 2350 (v2.9.0), then 2430 (v3.0.0), then 2510 (v3.1.0), then 2590 (v3.2.0), then 2670 (v3.3.0), then 2750 (v3.4.0), then 2830 (v3.5.0), then 2910 (v3.6.0), then 2990 (v3.7.0), then 3070 (v3.8.0), then 3150 (v3.9.0), then 3230 (v4.0.0), then 3310 (v4.1.0), then 3390 (v4.2.0), then 3470 (v4.3.0), then 3550 (v4.4.0), then 3630 (v4.5.0), then 3710 (v4.6.0), then 3790 (v4.7.0), then 3870 (v4.8.0), then 3950 (v4.9.0)
- [x] `export` command (CSV/JSON), Arabic glossary, no-start/ABS/transmission guides (v0.3.0)
- [x] Self-contained Arabic RTL web lookup for phones (`docs/index.html`)
- [x] `stats` command and severity filtering
- [x] Diagnostic workflow guides in Arabic (`docs/guides/`)
- [x] Freeze-frame/PID, EVAP and hybrid/EV safety guides, printable workshop sheet, related-code suggestions (v0.4.0)
- [x] Data-validation tests and CI
- [x] Study quiz mode and PyPI packaging readiness, verified locally (v0.5.0)
- [x] ELM327 raw-response decoding (Mode 03/07/0A DTCs + Mode 01 PIDs, parsing only) and Arabic ELM327 guide (v0.6.0)
- [x] Offline PWA manifest/service worker for the web lookup on GitHub Pages (v0.6.0)
- [x] Freeze-frame (Mode 02), readiness monitors (PID 01), masked VIN (Mode 09), whole-log analysis, readiness guide (v0.7.0)
- [x] Mode 06 monitor test results with margin, CAL ID/CVN (Mode 09), per-code freeze-frame checklists, Mode 06 guide (v0.9.0)
- [x] Creative web tools: symptom wizard, multi-code analyser, in-browser ELM327 decoder, quiz, dashboard, favourites/history, shareable links, printable report (v0.9.0)
- [x] Interactive SVG car explorer, code/daily challenge + streak, flashcards, code comparison, Arabic voice search, ELM327 demo simulator (v0.9.0)
- [x] SJAHI learning path, diagnostic decision trees, workshop job-card generator, printable flashcard deck/study sheet, per-system mini-quizzes, dark mode + accessibility polish (v1.0.0)
- [x] Dataset quality audit script in CI (v1.0.0)
- [x] Lesson quizzes with 70% pass mark + honest self-study completion summary, saved/resumable diagnostic sessions with job-card/report export, gamified local garage (XP/badges/weekly challenge/local-only board), interactive glossary with term chips in code detail, lazy-render search + PWA install prompt (v1.1.0)
- [x] Duplicate English titles from audit fixed (P0185-P0188 shift, P0631 TCM, U0119 fuel-cell module, EBCM second circuits) — audit now warning-free (v1.1.0)
- [x] Spaced-repetition flashcards (SM-2 lite due queue), local progress export/import/reset JSON backup, teacher mode printable exam with separate answer-key page, Saudi dialect search aliases (v1.2.0)
- [x] Exam distractor quality pass (near-duplicate options rejected) + printable explanation sheet, 12 illustrative diagnostic case studies with step-by-step reveal, animated live-data simulator with fault-injection scenarios (v1.3.0)
- [x] Case-linked quizzes (70% pass), simulator freeze-frame snapshot export to job card/report, "guess the fault" game with local score/streak, Arabic text-to-speech for code explanations (v1.4.0)
- [x] Guess-game difficulty levels (easy/medium/hard) + optional timed mode with speed bonus, Arabic TTS for lesson/guide summaries, Arabic typo-tolerant fuzzy search incl. dialect slang (v1.5.0)
- [x] Daily seeded guess round (same for everyone that day, one scored attempt), "did you mean" suggestion chips, 2-player pass-and-play quiz on one device (v1.6.0)
- [x] Duel system picker + rematch with series record, daily-round streak history with spoiler-free share text, printable poster/share card with decorative non-QR pattern (v1.7.0)
- [x] Duel best-of first-to-3 series, poster code-of-the-day variant, weekly 4-player local tournament bracket (v1.8.0)
- [x] Weekly tournament 8-player option (quarterfinals), week codes archive poster (Mon-Sun daily codes in one printable sheet + share text) (v1.9.0)
- [x] Champion history across weeks (archived weekly winners + most-titles, local-only), month codes calendar poster (every day's date-seeded code in one printable calendar + share text) (v2.0.0)
- [x] Season standings from champion history (10 points per title + 1 per appearance, local-only, with personal daily-round days), year codes calendar poster (all 12 months of date-seeded daily codes in one printable sheet + share text) (v2.1.0)
- [x] Season standings share text (ranked points/titles/appearances + personal daily days, local-only, Web Share/clipboard), invalid-data U0400 family dataset batch (U0400-U0454) (v2.2.0)
- [x] Season standings printable poster (one-sheet local season table + personal daily days, decorative non-QR pattern), invalid-data family continued (U0455-U0517) (v2.3.0)
- [x] Hall of fame page combining badges/level, champion history/season leader, daily-round and study streaks with share text (local-only), lost-communication smart-sensor family U0600-U064F, dataset breaks 2000 codes (v2.5.0)
- [x] Hall of fame printable poster (one-sheet local hall board, decorative non-QR pattern), lost-communication smart-sensor family continued U0650-U069F (v2.6.0)
- [x] Achievement wall (badge/title/streak tiles, completion percent, next goal, share text, local-only), control-module/power/ignition U3000-U3035 + restraints B00xx completion (v2.7.0)
- [x] Achievement wall printable poster (completion percent, earned tiles, next goal, decorative non-QR pattern), remaining generic body B00B7-B00E8 + chassis C0001-C0053 codes with SRS/brake safety caveats (v2.8.0)
- [x] Achievement wall progress export (local JSON download of tiles/percent/rank, no server), chassis stability/indicator completion C0054-C008A + hybrid P0A10-P0A50/P0A98/P0AA4-P0AA5 with HV safety caveats (v2.9.0)
- [x] Achievement wall progress import (validated JSON snapshot display, never overwrites local progress), hybrid current-sensor/phase/inverter/battery P0A51-P0AB3 with HV safety caveats (v3.0.0)
- [x] Achievement wall comparison (your wall vs imported wall side by side: percent/score diff, only-mine/only-theirs/shared tiles, read-only), hybrid completion P0AB4-P0AFF + aux transmission pump P0B00-P0B03 with HV contactor/precharge caveats (v3.1.0)
- [x] Wall comparison share text + printable comparison poster (verdict, percent/score diff, only-mine/only-theirs/shared tiles, decorative non-QR pattern; buttons appear after importing a classmate wall), aux pump completion + hybrid current/voltage-sense P0B04-P0B53 with HV service-disconnect caveats (v3.2.0)
- [x] Wall comparison history (last 20 comparisons saved locally with win/tie/loss summary, included in progress export/import), hybrid battery voltage-sense channels F-U P0B54-P0BA3 with HV caveats (v3.3.0)
- [x] Wall comparison history share text + confirmed clear (share summary with site URL, clear only the history key after confirmation, progress untouched), hybrid voltage-sense V-Z + pack variation/cooling-fan/temp-E/inverter-temp/phase-current-sensor P0BA4-P0BF3 with HV caveats (v3.4.0)
- [x] Wall comparison history printable poster (ahead/tied/behind summary + latest comparisons, empty history explains how to start, local-only), hybrid phase-current completion/correlation, motor current, inverter supply/phase over-temperature, torque/position-learn, aux transmission pump, SOC/cooling, battery temp F, DC/DC temp sensors and pack coolant temp P0BF4-P0C43 with HV caveats (v3.5.0)
- [x] Wall comparison history best streak (longest/current consecutive wins highlighted in history text, share text and poster, plus a dedicated button, local-only), pack coolant temperature/pump, drive motor position learning limit and position sensor circuits A/B for motors A/B and generator, battery temperature correlations and sensors G-K, motor electronics coolant pump performance, discharge/precharge time and inverter voltage too high P0C44-P0C93 with HV caveats (v3.6.0)
- [x] Wall streak share text + printable streak poster (best/current streak, wins of total, empty history explains how to start, local-only), hybrid temperature sensors K-P, 14V current sensor B/correlation, DC/DC step voltage, charging/discharging voltage/current high, drive motor coolant temp/pump, charge port door A, pack coolant temp B/valve A and position sensor C P0C94-P0CE3 with HV caveats (v3.7.0)
- [x] Wall streak milestones 3/5/10 consecutive comparison wins (earned/locked with remaining wins, in streak share text and poster, local-only), coolant valve position/electronics pump and temp sensor, control pilot/charging and ventilation switches, charging contactors/interlock, coolant valve B, date/time sync, battery charger output/precharge/input, charge indicators, inverter voltage sensor and DC/DC over-temperature/current P0CE4-P0D33 with HV caveats (v3.8.0)
- [x] Wall streak milestones share text + printable milestones poster (earned/locked 3/5/10 with remaining wins, empty history explains how to start, local-only), hybrid system current, charger input/output and 14V sensors, proximity detection, charger power/discharge time, cooling fan 2 sense/enable, charger control module, electric A/C compressor voltage/current/temperature/phase currents and charger input circuit P0D34-P0D83 with HV caveats (v3.9.0)
- [x] Wall milestone countdown (consecutive wins remaining from the current run to the next unearned 3/5/10 milestone, in milestones text/share/poster, all-earned and empty states, local-only), charger input intermittent/output-voltage-high/cooling/frequency, coupler status indicators A-C, coupler lock control/temperature/lock-position, motor B inverter voltage + pack correlation, isolation fault, cell balancing performance and circuits A-K P0D84-P0DD7 (P0D95-P0D98 skipped, no documented generic definition) with HV caveats (v4.0.0)
- [x] Wall milestone countdown share text + printable poster (needed wins to next 3/5/10 milestone, earned count, best/current streak, all-earned and empty states, local-only, decorative non-QR pattern), cell balancing circuits L-N, aux transmission pump A motor over-temperature, charge status indicator B, pack cell voltage low/high (critical), pack coolant valve C, pedestrian alert module, generator inverter temperature sensors B/C, generator phase correlation/position learn, charger coolant valve, generator phase U/V/W current sensors and phase circuits, generator inverter power supply A, pack coolant heaters A/B, pack coolant pump B and driver current/temperature, drive motor inverter temperature sensor G P0DD8-P0E27 with HV caveats (v4.1.0)
- [x] Milestone earning dates (date each 3/5/10 streak milestone was first earned, in milestones text/share/poster plus dedicated dates button, local-only), drive motor inverter temperature sensor H, battery monitor performance, charger/HV fuses (critical, never bypass), DC/DC voltage sensors A/B, pack coolant pump speed, control-pilot/charge-status lights, pack voltage sense E-H, DC/DC temperature sensor C and enable, charger processor, charge connector temperature (critical), charge mode, charger enable/control, precharge contactor (critical), generator torque delivered, control pilot frequency, internal isolation fault (critical), coolant bypass valve A P0E28-P0E78 (P0E43 skipped, undocumented) with HV caveats (v4.2.0)
- [x] Milestone dates share text and printable poster (first-earning dates of 3/5/10 streak milestones, local-only), coolant bypass valves A/B, auxiliary cooling temperature sensor A and performance, battery charger B (temperature critical), drive motor A/B inverter voltage sensor B, DC/DC voltage sensor C and current sensors B/C, converter B performance/over-temperature (critical), A/C compressor voltage/current/phase current sensors (high current critical), refrigerant temperature sensors A/B, compressor speed sensor and A/C power supply relay P0E79-P0EC8 with HV caveats (v4.3.0)
- [x] Milestone dates JSON export (downloadable first-earning dates of 3/5/10 streak milestones with earned/locked, remaining wins, best/current streak, missing dates never invented, local-only), refrigerant distribution valves A/B, battery temperature/voltage multiple-sensor correlation, hybrid battery E/F voltage, generator phase X/Y/Z current, battery pack B-F deterioration, charger coupler temperature sensor B and coupler temperature too high (critical), battery energy control module B, discharge performance, drive motor A control module and motor C over-temperature (critical), coupler unlock disabled with HV present (critical), drive motor C temperature sensor, charger input voltage sensors B/C, serial data gateway MIL request and battery modules 1-25 performance P0EC9-P0F18 with HV caveats (v4.4.0)
- [x] Milestone dates import/compare (validated classmate milestone-dates JSON, side-by-side first-earning dates for 3/5/10 milestones, earlier date wins, missing dates never invented, read-only local-only), battery modules 26-105 performance P0F19-P0F68 with HV caveats (v4.5.0)
- [x] Milestone dates compare share text + printable poster (side-by-side first-earning dates for 3/5/10 milestones after importing a classmate file, guard message before import, local-only), battery modules 106-185 performance P0F69-P0FB8 with HV caveats (v4.6.0)
- [x] Milestone dates compare history (last 20 dates comparisons saved locally on import, overall ahead/behind/tied summary, share text, confirmed clear, in progress export/import/reset, local-only), battery modules 186-256 performance P0FB9-P0FFF completing the sequential allocation plus generic NOx/DPF efficiency and intake runner P2000-P2008 with safety caveats (v4.7.0)
- [x] Milestone dates compare history poster (one-sheet printable poster of the last-20 dates-comparison history, latest 8 shown, overall ahead/behind/tied totals, local-only), generic intake runner/EVAP/heater/EGT/reductant/fuel-level/IMT/cam-actuator codes P2009-P2091 skipping P2072-P2074 (conflicting generic definitions) with safety caveats (v4.8.0)
- [x] Milestone dates history best streak (longest/current run of consecutive dates comparisons ahead in more milestones, highlighted in history text/share/poster plus a dedicated button, local-only), generic cam-actuator bank 2, throttle actuator/pedal sensors D-F and correlations, EGR throttle/vent, injector group supply, vehicle speed sensor B, exhaust pressure regulator and airflow codes P2092-P2095/P2100-P2175 (P2096-P2099 already existed) with stuck-throttle safety caveats (v4.9.0)
- [x] Champion poster variant (one-sheet poster honouring the local season leader + runner-up, decorative non-QR pattern), invalid-data family continued (U0518-U059F) (v2.4.0)

## Next

- [ ] Recruit automotive students (starting with SJAHI trainees) as testers:
      real workshop cases, filed as GitHub issues
- [ ] Publish the web lookup on GitHub Pages
- [ ] Expand dataset in reviewed batches toward fuller generic P/B/C/U coverage,
      each batch with validation tests
- [ ] Upload to PyPI so `pip install obd-arabic` works (packaging verified locally in v0.5.0)

## Later

- [ ] Manufacturer-specific codes, clearly labelled, only with original wording

## Good first issues

Small, well-scoped starter tasks for new contributors:

- [ ] Review Arabic wording of one system batch (e.g. cooling codes) for clarity
- [ ] Add 5 generic codes from a missing family, with tests passing
- [ ] Add a glossary term you had to look up, explained in one or two lines
- [ ] Improve one diagnostic guide with a real workshop case (anonymised)
- [ ] Check the web lookup on your phone and report layout/search issues
- [ ] Translate one guide heading/summary into English

Contributions and corrections are welcome — see [CONTRIBUTING.md](CONTRIBUTING.md).
