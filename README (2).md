# Resume ↔ Job Description Keyword Matcher

A zero-dependency Python CLI tool that tells you which important keywords
from a job posting are **missing** from your resume — the same kind of
gap that ATS (Applicant Tracking System) filters screen for before a human
recruiter ever sees your application.

## Why this exists
Most "ATS checker" tools online are paywalled or require uploading your
resume to some third-party server. This runs entirely offline, on your own
machine, using only the Python standard library — no internet, no signup,
no data leaves your computer.

## How it works
1. Extracts the most frequent meaningful words from the job description
   (filtering out stopwords like "the", "and", "with").
2. Checks which of those words already appear in your resume.
3. Reports a match percentage + the exact missing keywords.

## Usage
```bash
python3 resume_matcher.py resume.txt job_description.txt
python3 resume_matcher.py resume.txt job_description.txt --top 30
```

(Save your resume and the job posting as plain `.txt` files first — copy-paste
works fine.)

## Example output
```
===================================================
  RESUME MATCH REPORT (top 25 job-description keywords)
===================================================

Match score: 68.0%  (17/25 keywords found)

✅ MATCHED KEYWORDS (17):
   python, java, machine, learning, api, sql, git, ...

❌ MISSING KEYWORDS (8) — consider adding these if genuinely relevant:
   kubernetes, docker, ci/cd, aws, microservices, ...

Note: Only add missing keywords if they honestly reflect your
skills/experience. Keyword-stuffing without substance can backfire
in interviews.
```

## Requirements
- Python 3.9+ (uses only `argparse`, `re`, `collections` — all built-in)

## License
MIT — use freely, extend it, share it.
