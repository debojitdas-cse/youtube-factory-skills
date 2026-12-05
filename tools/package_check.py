#!/usr/bin/env python3
"""package_check.py — check a title + thumbnail text pair before you publish.

"Packaging" is the title and thumbnail working as ONE unit. The classic
mistake is duplication: the thumbnail repeats the title, wasting the only
two chances you get to make a promise. This tool checks:

  * DUPLICATION  — content-word overlap between title and thumbnail text
  * LENGTH       — title <= 60 chars (truncation-safe), thumbnail <= 4 words
  * FRONT-LOAD   — the shared topic keyword should sit in the title's first
                   three words, where eyes land first
  * READABILITY  — thumbnail text must be legible at phone size: short words,
                   no sentence-case paragraphs

Usage:
    python3 package_check.py --title "I Built a Startup in 24 Hours" --thumb "IT WORKED?!"
    python3 package_check.py pairs.csv     # columns: title,thumb_text

Exit code: 0 = pass, 1 = at least one FAIL, 2 = usage/input error.
"""

from __future__ import annotations

import argparse
import csv
import re
import sys

STOPWORDS = {
    "the", "a", "an", "and", "or", "of", "to", "in", "on", "for", "with",
    "my", "i", "me", "this", "that", "it", "is", "was", "how", "why", "what",
    "when", "you", "your", "we", "our", "vs", "at", "by", "from", "into",
}

TITLE_MAX_CHARS = 60
THUMB_MAX_WORDS = 4
OVERLAP_FAIL = 0.50   # >=50% of thumbnail content words already in the title
OVERLAP_WARN = 0.25


def content_words(text: str) -> list[str]:
    words = re.findall(r"[a-z0-9']+", text.lower())
    return [w for w in words if w not in STOPWORDS and len(w) > 1]


def check_pair(title: str, thumb: str) -> dict:
    """Return {'title', 'thumb', 'checks': [(status, name, detail)], 'verdict'}."""
    checks: list[tuple[str, str, str]] = []
    t_words = content_words(title)
    h_words = content_words(thumb)

    # Duplication: share of thumbnail content words already present in the title.
    if h_words:
        shared = [w for w in h_words if w in t_words]
        overlap = len(shared) / len(h_words)
        if overlap >= OVERLAP_FAIL:
            checks.append(("FAIL", "duplication",
                           f"{overlap:.0%} of thumbnail words repeat the title ({', '.join(shared)}) — "
                           "the thumbnail should add a NEW idea, not echo"))
        elif overlap >= OVERLAP_WARN:
            checks.append(("WARN", "duplication",
                           f"{overlap:.0%} of thumbnail words repeat the title ({', '.join(shared)})"))
        else:
            checks.append(("PASS", "duplication",
                           f"only {overlap:.0%} word overlap — title and thumbnail carry different ideas"))
    else:
        checks.append(("WARN", "duplication", "thumbnail text has no content words to compare"))

    # Length.
    if len(title) <= TITLE_MAX_CHARS:
        checks.append(("PASS", "title length", f"{len(title)} chars (limit {TITLE_MAX_CHARS})"))
    else:
        checks.append(("FAIL", "title length",
                       f"{len(title)} chars > {TITLE_MAX_CHARS} — it will truncate on mobile"))
    n_thumb = len(thumb.split())
    if n_thumb <= THUMB_MAX_WORDS:
        checks.append(("PASS", "thumbnail length", f"{n_thumb} words (limit {THUMB_MAX_WORDS})"))
    else:
        checks.append(("FAIL", "thumbnail length",
                       f"{n_thumb} words > {THUMB_MAX_WORDS} — unreadable at phone size"))

    # Front-load: does a topic keyword appear in the title's first three words?
    first3 = re.findall(r"[a-z0-9']+", title.lower())[:3]
    front = [w for w in first3 if w in t_words]
    if front:
        checks.append(("PASS", "front-load", f"topic keyword '{front[0]}' inside the first 3 title words"))
    else:
        checks.append(("WARN", "front-load", "no topic keyword in the first 3 title words — consider moving it earlier"))

    # Thumbnail readability: long words shrink badly.
    long_words = [w for w in thumb.split() if len(w.strip("!?.,'")) > 9]
    if long_words:
        checks.append(("WARN", "thumbnail readability",
                       f"long words shrink badly at small size: {', '.join(long_words)}"))
    else:
        checks.append(("PASS", "thumbnail readability", "all thumbnail words are short"))

    verdict = "FAIL" if any(s == "FAIL" for s, _, _ in checks) else \
              "WARN" if any(s == "WARN" for s, _, _ in checks) else "PASS"
    return {"title": title, "thumb": thumb, "checks": checks, "verdict": verdict}


def format_result(r: dict) -> str:
    lines = [f"TITLE : {r['title']}", f"THUMB : {r['thumb']}"]
    for status, name, detail in r["checks"]:
        lines.append(f"  [{status}] {name}: {detail}")
    lines.append(f"VERDICT: {r['verdict']}")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Check a title + thumbnail text pair for duplication and packaging rules.")
    ap.add_argument("--title", help="video title")
    ap.add_argument("--thumb", help="thumbnail text")
    ap.add_argument("csvfile", nargs="?", help="optional CSV with title,thumb_text columns (batch mode)")
    args = ap.parse_args(argv)

    pairs: list[tuple[str, str]] = []
    if args.csvfile:
        with open(args.csvfile, newline="", encoding="utf-8") as fh:
            for row in csv.DictReader(fh):
                pairs.append((row.get("title", ""), row.get("thumb_text", "")))
    elif args.title is not None and args.thumb is not None:
        pairs.append((args.title, args.thumb))
    else:
        ap.error("give --title and --thumb, or a CSV file")

    worst = 0
    for title, thumb in pairs:
        if not title.strip():
            continue
        r = check_pair(title, thumb)
        print(format_result(r))
        print()
        worst = max(worst, 1 if r["verdict"] == "FAIL" else 0)
    return worst


if __name__ == "__main__":
    raise SystemExit(main())
