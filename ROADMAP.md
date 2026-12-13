# Roadmap / خارطة الطريق

OBD Arabic is a young project. This roadmap is honest about where it is and
where it is going; items move up only when they are actually done.

## Done

- [x] CLI lookup, Arabic/English search, list by system, `--json` output (v0.1.0)
- [x] Dataset expanded to 236 common generic codes (v0.2.0), then 375 (v0.3.0), then 587 (v0.4.0), then 653 with chassis/body coverage (v0.5.0)
- [x] `export` command (CSV/JSON), Arabic glossary, no-start/ABS/transmission guides (v0.3.0)
- [x] Self-contained Arabic RTL web lookup for phones (`docs/index.html`)
- [x] `stats` command and severity filtering
- [x] Diagnostic workflow guides in Arabic (`docs/guides/`)
- [x] Freeze-frame/PID, EVAP and hybrid/EV safety guides, printable workshop sheet, related-code suggestions (v0.4.0)
- [x] Data-validation tests and CI
- [x] Study quiz mode and PyPI packaging readiness, verified locally (v0.5.0)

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
