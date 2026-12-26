# Contributing to 2027 — CareerZed ATS Checker

Thank you for helping job seekers get a fair, free ATS check. Every
contribution keeps this tool free for freshers who cannot afford paid
resume tools.

## Ways to contribute

- **Skill phrases for your industry** — add phrases to `PHRASES` in
  `ats_checker.py` and `index.html` (IT, digital marketing, healthcare,
  Gulf jobs, sales, and more).
- **Translations** — a Malayalam README is especially welcome; other
  languages too.
- **Features** — PDF/DOCX resume parsing, better scoring, accessibility.
- **Tests** — add cases in `tests/test_ats_checker.py`.
- **Bug reports** — open an issue with the resume/JD text pattern that
  scored wrong (please remove personal details first).

## Ground rules

- No tracking, no uploads, no accounts. The tool must keep working fully
  offline — privacy is the point.
- Zero dependencies for the CLI and the web UI.
- Run the tests before opening a pull request:

  ```bash
  python3 -m unittest discover tests
  ```

- Keep changes small and explain the job-seeker problem they solve.

## Code of conduct

Be kind. Many contributors and users here are freshers applying to their
first job. Reviews should teach, not discourage.
