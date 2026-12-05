#!/usr/bin/env python3
"""hook_scorer.py — score and rank video hooks against a transparent rubric.

A "hook" is the first line of a script, the title's promise, or the opening
sentence spoken on camera. This tool scores each hook 0-100 using published,
inspectable rules (no ML, no API key) so a creator can compare drafts
objectively before filming.

Usage:
    python3 hook_scorer.py hooks.txt
    python3 hook_scorer.py --hook "I wasted $4,000 on ads" --hook "My morning routine"
    python3 hook_scorer.py hooks.txt --min-score 60   # exit 1 if none reach it

Input file format: one hook per line; blank lines and lines starting
with '#' are ignored.

Rubric (max 100):
    Curiosity gap ...... up to 25  open-loop phrasing ("the real reason", "nobody tells you")
    Specificity ........ up to 20  concrete numbers, money, timeframes, named things
    Audience address ... up to 15  second person ("you", "your") or a named audience
    Tension / contrast . up to 15  negation, mistakes, before/after, "stop", "vs"
    Power words ........ up to 10  2 points each, capped
    Length fit ......... up to 10  5-12 words is the spoken-hook sweet spot
    Question form ...... up to  5  a genuine question earns a small bonus
"""

from __future__ import annotations

import argparse
import re
import sys

CURIOSITY_PHRASES = [
    "nobody tells you", "no one tells you", "the real reason", "the truth about",
    "what nobody", "what no one", "secret", "hidden", "nobody talks about",
    "no one talks about", "what happens when", "the mistake", "before you",
    "you won't believe", "you wont believe", "the one thing", "why nobody",
    "why no one", "nobody knows", "most people don't know", "most people dont know",
    "this one thing", "before i learned", "wish i knew", "the hard way",
    "i was wrong", "learned this",
]

POWER_WORDS = [
    "free", "proven", "exact", "exactly", "step-by-step", "step by step",
    "never", "always", "first", "last", "only", "every", "instantly",
    "finally", "new", "biggest", "worst", "best", "fastest", "easiest",
    "cheapest", "mistake", "wrong", "stop", "warning", "truth", "real",
]

TENSION_WORDS = [
    "don't", "dont", "never", "stop", "wrong", "mistake", "fail", "failed",
    "waste", "wasted", "lost", "broke", "ruined", "killed", "vs", "versus",
    "but", "instead", "almost", "nearly", "hate", "regret",
]

GENERIC_WORDS = {"video", "vlog", "episode", "part", "update", "stuff", "things"}


def _contains_any(text: str, phrases: list[str]) -> list[str]:
    return [p for p in phrases if p in text]


def score_hook(hook: str) -> dict:
    """Return {'total': int, 'parts': {factor: (points, note)}} for one hook."""
    text = hook.strip()
    low = text.lower()
    words = re.findall(r"[A-Za-z0-9'$%.,]+", text)
    n_words = len(words)
    parts: dict[str, tuple[int, str]] = {}

    # --- Curiosity gap (0-25) -------------------------------------------------
    hits = _contains_any(low, CURIOSITY_PHRASES)
    pts = min(25, 15 + 5 * (len(hits) - 1)) if hits else 0
    if not hits and ("..." in text or text.endswith("—") or text.endswith("-")):
        pts = 8
        hits = ["trailing open loop"]
    parts["curiosity_gap"] = (pts, f"open-loop phrasing: {hits}" if hits else "no open-loop phrasing")

    # --- Specificity (0-20) ---------------------------------------------------
    numbers = re.findall(r"\$?\d[\d,]*(?:\.\d+)?\s?(?:%|k|m|x|days?|weeks?|months?|years?|hours?|minutes?|seconds?)?", low)
    numbers = [n for n in numbers if any(ch.isdigit() for ch in n)]
    pts = 0
    if numbers:
        pts = 12 + min(8, 4 * (len(numbers) - 1))
        if any(("$" in n or "%" in n) for n in numbers):
            pts = min(20, pts + 4)  # a money or percentage figure is peak specificity
    parts["specificity"] = (pts, f"concrete figures: {numbers}" if numbers else "no numbers or concrete figures")

    # --- Audience address (0-15) ----------------------------------------------
    if re.search(r"\b(you|your|you're|yourself)\b", low):
        pts, note = 15, "speaks directly to the viewer ('you')"
    elif re.search(r"\b(beginners?|creators?|students?|developers?|gamers?|cooks?|parents?|freelancers?|marketers?)\b", low):
        pts, note = 10, "names a specific audience"
    else:
        pts, note = 0, "does not address the viewer or a named audience"
    parts["audience"] = (pts, note)

    # --- Tension / contrast (0-15) --------------------------------------------
    hits = _contains_any(low, TENSION_WORDS)
    pts = min(15, 5 * len(hits))
    parts["tension"] = (pts, f"tension words: {hits}" if hits else "no negation, mistake or contrast")

    # --- Power words (0-10) -----------------------------------------------------
    hits = _contains_any(low, POWER_WORDS)
    pts = min(10, 2 * len(hits))
    parts["power_words"] = (pts, f"power words: {hits}" if hits else "no power words")

    # --- Length fit (0-10) ------------------------------------------------------
    if 5 <= n_words <= 12:
        pts, note = 10, f"{n_words} words — in the 5-12 sweet spot"
    elif 3 <= n_words <= 16:
        pts, note = 6, f"{n_words} words — workable but not ideal"
    else:
        pts, note = 2, f"{n_words} words — too {'short to promise anything' if n_words < 3 else 'long to say in one breath'}"
    parts["length"] = (pts, note)

    # --- Question form (0-5) ----------------------------------------------------
    if text.rstrip().endswith("?"):
        pts, note = 5, "question form invites an answer"
    else:
        pts, note = 0, "statement form"
    parts["question"] = (pts, note)

    # --- Generic-word penalty ---------------------------------------------------
    generic = [w for w in (wd.strip(".,'").lower() for wd in words) if w in GENERIC_WORDS]
    penalty = min(10, 5 * len(generic))
    if penalty:
        parts["generic_penalty"] = (-penalty, f"generic filler words: {generic}")

    total = max(0, min(100, sum(p for p, _ in parts.values())))
    return {"hook": text, "total": total, "parts": parts}


def rank_hooks(hooks: list[str]) -> list[dict]:
    scored = [score_hook(h) for h in hooks if h.strip()]
    scored.sort(key=lambda s: s["total"], reverse=True)
    return scored


def format_report(scored: list[dict]) -> str:
    lines = []
    for i, s in enumerate(scored, 1):
        lines.append(f"#{i}  [{s['total']:3d}/100]  {s['hook']}")
        for factor, (pts, note) in s["parts"].items():
            sign = f"{pts:+d}" if factor.endswith("penalty") else f"{pts:2d}"
            lines.append(f"      {factor:<16} {sign}  {note}")
        lines.append("")
    if scored:
        lines.append(f"Top hook: \"{scored[0]['hook']}\" ({scored[0]['total']}/100)")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Score and rank video hooks against a transparent rubric.")
    ap.add_argument("file", nargs="?", help="text file with one hook per line")
    ap.add_argument("--hook", action="append", default=[], help="score a single hook (repeatable)")
    ap.add_argument("--min-score", type=int, default=None,
                    help="exit 1 if the best hook scores below this")
    args = ap.parse_args(argv)

    hooks: list[str] = list(args.hook)
    if args.file:
        with open(args.file, encoding="utf-8") as fh:
            hooks += [ln for ln in fh.read().splitlines()
                      if ln.strip() and not ln.lstrip().startswith("#")]
    if not hooks:
        ap.error("no hooks given (pass a file or --hook)")

    scored = rank_hooks(hooks)
    print(format_report(scored))

    if args.min_score is not None and scored[0]["total"] < args.min_score:
        print(f"FAIL: best hook {scored[0]['total']} < --min-score {args.min_score}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
