# Roadmap / خارطة الطريق

OBD Arabic is a young project. This roadmap is honest about where it is and
where it is going; items move up only when they are actually done.

## Done

- [x] CLI lookup, Arabic/English search, list by system, `--json` output (v0.1.0)
- [x] Dataset expanded to 236 common generic codes (v0.2.0)
- [x] Self-contained Arabic RTL web lookup for phones (`docs/index.html`)
- [x] `stats` command and severity filtering
- [x] Diagnostic workflow guides in Arabic (`docs/guides/`)
- [x] Data-validation tests and CI

## Next

- [ ] Recruit automotive students (starting with SJAHI trainees) as testers:
      real workshop cases, filed as GitHub issues
- [ ] Publish the web lookup on GitHub Pages
- [ ] Expand dataset in reviewed batches toward fuller generic P/B/C/U coverage,
      each batch with validation tests
- [ ] More diagnostic guides (EVAP leaks, transmission shifting, ABS/wheel speed)
- [ ] Package releases (PyPI) so `pip install obd-arabic` works

## Later

- [ ] Manufacturer-specific codes, clearly labelled, only with original wording
- [ ] Freeze-frame / live-data explanations for common parameters
- [ ] Printable Arabic quick-reference sheets for workshops

Contributions and corrections are welcome — see [CONTRIBUTING.md](CONTRIBUTING.md).
