#!/usr/bin/env python3


import argparse
import re
from collections import Counter

# Common English stopwords that add no signal for keyword matching.
STOPWORDS = {
    "a", "an", "the", "and", "or", "but", "if", "then", "so", "of", "to",
    "in", "on", "at", "for", "with", "as", "by", "is", "are", "was", "were",
    "be", "been", "being", "this", "that", "these", "those", "it", "its",
    "we", "you", "your", "our", "will", "shall", "can", "may", "should",
    "would", "could", "have", "has", "had", "do", "does", "did", "from",
    "into", "about", "than", "such", "not", "no", "nor", "also", "who",
    "which", "what", "when", "where", "how", "all", "any", "some", "more",
    "most", "other", "each", "etc", "including", "must", "per", "via",
}


def tokenize(text: str) -> list[str]:
    """Lowercase, strip punctuation, split into word tokens."""
    text = text.lower()
    words = re.findall(r"[a-z][a-z0-9+#.\-]*[a-z0-9]|[a-z]", text)
    return [w for w in words if w not in STOPWORDS and len(w) > 1]


def extract_keywords(text: str, top_n: int) -> list[tuple[str, int]]:
    """Return the top_n most frequent meaningful words with their counts."""
    tokens = tokenize(text)
    return Counter(tokens).most_common(top_n)


def compare(resume_text: str, jd_text: str, top_n: int):
    jd_keywords = extract_keywords(jd_text, top_n)
    resume_tokens = set(tokenize(resume_text))

    matched, missing = [], []
    for word, count in jd_keywords:
        (matched if word in resume_tokens else missing).append((word, count))

    return matched, missing


def print_report(matched, missing, top_n):
    total = len(matched) + len(missing)
    score = round((len(matched) / total) * 100, 1) if total else 0.0

    print("=" * 55)
    print(f"  RESUME MATCH REPORT (top {top_n} job-description keywords)")
    print("=" * 55)
    print(f"\nMatch score: {score}%  ({len(matched)}/{total} keywords found)\n")

    print(f"✅ MATCHED KEYWORDS ({len(matched)}):")
    if matched:
        print("   " + ", ".join(w for w, _ in matched))
    else:
        print("   (none)")

    print(f"\n❌ MISSING KEYWORDS ({len(missing)}) — consider adding these if genuinely relevant:")
    if missing:
        print("   " + ", ".join(w for w, _ in missing))
    else:
        print("   (none — great coverage!)")

    print("\nNote: Only add missing keywords if they honestly reflect your")
    print("skills/experience. Keyword-stuffing without substance can backfire")
    print("in interviews.\n")


def main():
    parser = argparse.ArgumentParser(
        description="Compare a resume against a job description for keyword overlap."
    )
    parser.add_argument("resume", help="Path to resume text file")
    parser.add_argument("job_description", help="Path to job description text file")
    parser.add_argument(
        "--top", type=int, default=25, help="Number of top JD keywords to check (default: 25)"
    )
    args = parser.parse_args()

    with open(args.resume, encoding="utf-8") as f:
        resume_text = f.read()
    with open(args.job_description, encoding="utf-8") as f:
        jd_text = f.read()

    matched, missing = compare(resume_text, jd_text, args.top)
    print_report(matched, missing, args.top)


if __name__ == "__main__":
    main()
