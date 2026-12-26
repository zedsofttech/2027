# 2027 — CareerZed ATS Checker

**2027: New year, new CV.** A free, open-source resume keyword checker
built for job seekers who cannot
afford paid ATS tools — especially freshers and early-career candidates in
Kerala and the GCC job market.

Paste your resume and a job description as plain text, and the checker tells
you:

- your keyword match score (0–100)
- which keywords from the job description your resume already covers
- which keywords are missing, so you can add the ones that genuinely apply
  to you before you apply

It runs fully offline with zero dependencies. Your resume never leaves your
machine — no uploads, no tracking, no account.

## Try it now

**Live demo:** https://zedsofttech.github.io/2027/ — paste your resume and
a job description, get your score instantly. It runs entirely in your
browser; nothing is uploaded.

## Quick start (CLI)

```bash
python3 ats_checker.py resume.txt job_description.txt
```

Example output:

```
ATS keyword match score: 68/100
Matched 27 of 40 keywords.

Missing keywords (add only skills you genuinely have):
  - docker
  - rest api
  - unit testing
```

## Why this exists

Most ATS checkers lock the useful part behind a paywall, and the free ones
upload your resume to a server. Freshers applying to their first jobs —
the people who most need feedback on their resume — are the least able to
pay. This tool is free forever, works offline, and respects your privacy.

It is maintained by [CareerZed](https://www.instagram.com/careerzed), a
career-guidance initiative by ZedSoftTech that helps Kerala and GCC job
seekers become interview-ready with ATS resumes, LinkedIn profiles, and
interview preparation.

## Contributing

Issues and pull requests are welcome. Good first contributions:

- add skill phrases for your industry to `PHRASES` in `ats_checker.py`
- improve keyword extraction or scoring
- translate the README (Malayalam translation especially welcome)
- add tests in `tests/`

Run the tests with:

```bash
python3 -m unittest discover tests
```

## License

MIT — see [LICENSE](LICENSE).
