# Roadmap / خارطة الطريق

OBD Arabic is a young project. This roadmap is honest about where it is and
where it is going; items move up only when they are actually done.

## Done

- [x] CLI lookup, Arabic/English search, list by system, `--json` output (v0.1.0)
- [x] Dataset expanded to 236 common generic codes (v0.2.0), then 375 (v0.3.0), then 587 (v0.4.0), then 660 with chassis/body coverage (v0.5.0), then 739 (v0.6.0), then 813 (v0.7.0), then 875 (v0.8.0), then 925 (v0.9.0), then 985 (v1.0.0), then 1067 (v1.1.0), then 1137 (v1.2.0), then 1194 (v1.3.0), then 1258 (v1.4.0), then 1326 (v1.5.0), then 1396 (v1.6.0), then 1460 (v1.7.0), then 1524 (v1.8.0), then 1593 (v1.9.0), then 1676 (v2.0.0), then 1743 (v2.1.0), then 1810 (v2.2.0), then 1880 (v2.3.0), then 1954 (v2.4.0), then 2034 (v2.5.0), then 2114 (v2.6.0), then 2194 (v2.7.0), then 2270 (v2.8.0), then 2350 (v2.9.0), then 2430 (v3.0.0), then 2510 (v3.1.0)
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
