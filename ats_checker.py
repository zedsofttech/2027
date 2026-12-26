#!/usr/bin/env python3
"""CareerZed ATS Checker — a free, open-source resume keyword checker.

Compares a plain-text resume against a job description and reports:
  * an overall keyword match score (0-100)
  * matched keywords
  * missing keywords worth adding (only if you genuinely have the skill)

No dependencies. Works offline. Your resume never leaves your machine.

Usage:
    python3 ats_checker.py resume.txt job_description.txt
    python3 ats_checker.py resume.txt job_description.txt --top 30
"""

from __future__ import annotations

import argparse
import re
import sys
from collections import Counter

STOPWORDS = {
    "the", "and", "for", "with", "you", "your", "our", "are", "will", "have",
    "has", "this", "that", "from", "they", "them", "then", "than", "into",
    "over", "under", "about", "across", "within", "using", "used", "use",
    "work", "working", "team", "teams", "role", "job", "candidate",
    "candidates", "experience", "years", "year", "skills", "skill",
    "ability", "strong", "good", "excellent", "knowledge", "including",
    "etc", "per", "all", "any", "can", "who", "what", "when", "where",
    "how", "why", "not", "but", "also", "more", "most", "other", "such",
    "should", "would", "could", "must", "may", "might", "shall",
    "responsibilities", "requirements", "qualifications", "preferred",
    "required", "looking", "seeking", "join", "help", "build", "building",
    "need", "needs", "want", "wants", "ideal", "plus", "bonus",
}

# Multi-word skills that should be matched as a phrase, not split apart.
PHRASES = [
    "machine learning", "deep learning", "data analysis", "data science",
    "project management", "customer service", "social media",
    "digital marketing", "content writing", "web development",
    "mobile development", "ui ux", "user experience", "user interface",
    "rest api", "version control", "unit testing", "test automation",
    "cloud computing", "problem solving", "communication skills",
    "time management", "team leadership", "business development",
    "search engine optimization", "pay per click", "email marketing",
    "graphic design", "video editing", "human resources",
]

TOKEN_RE = re.compile(r"[a-z][a-z0-9+#.]*[a-z0-9+#]|[a-z]")


def normalize(text: str) -> str:
    return re.sub(r"[^a-z0-9+#. ]+", " ", text.lower())


def extract_keywords(text: str, top: int = 40) -> list[str]:
    """Extract the most relevant keywords/phrases from a job description."""
    normalized = normalize(text)
    found: Counter[str] = Counter()

    for phrase in PHRASES:
        count = normalized.count(phrase)
        if count:
            found[phrase] += count * 3  # phrases are strong signals

    for token in TOKEN_RE.findall(normalized):
        token = token.strip(".")
        if len(token) < 3 or token in STOPWORDS:
            continue
        found[token] += 1

    return [word for word, _ in found.most_common(top)]


def check(resume_text: str, jd_text: str, top: int = 40) -> dict:
    keywords = extract_keywords(jd_text, top=top)
    resume_normalized = normalize(resume_text)
    resume_tokens = set(TOKEN_RE.findall(resume_normalized))

    matched, missing = [], []
    for keyword in keywords:
        if " " in keyword:
            hit = keyword in resume_normalized
        else:
            hit = keyword in resume_tokens
        (matched if hit else missing).append(keyword)

    score = round(100 * len(matched) / len(keywords)) if keywords else 0
    return {"score": score, "matched": matched, "missing": missing,
            "total_keywords": len(keywords)}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Free ATS resume keyword checker by CareerZed.")
    parser.add_argument("resume", help="Path to your resume as a .txt file")
    parser.add_argument("job_description",
                        help="Path to the job description as a .txt file")
    parser.add_argument("--top", type=int, default=40,
                        help="How many JD keywords to check (default 40)")
    args = parser.parse_args(argv)

    try:
        with open(args.resume, encoding="utf-8", errors="ignore") as fh:
            resume_text = fh.read()
        with open(args.job_description, encoding="utf-8", errors="ignore") as fh:
            jd_text = fh.read()
    except OSError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    result = check(resume_text, jd_text, top=args.top)
    print(f"\nATS keyword match score: {result['score']}/100")
    print(f"Matched {len(result['matched'])} of "
          f"{result['total_keywords']} keywords.\n")
    if result["matched"]:
        print("Matched: " + ", ".join(result["matched"]))
    if result["missing"]:
        print("\nMissing keywords (add only skills you genuinely have):")
        for keyword in result["missing"]:
            print(f"  - {keyword}")
    print("\nTip: mirror the job description's exact wording for skills "
          "you truly have, and quantify results with numbers.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
