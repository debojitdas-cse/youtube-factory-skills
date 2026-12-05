#!/usr/bin/env python3
"""retention_audit.py — audit a script's pacing before you film it.

Retention is decided on paper. This tool reads a script (plain text;
sections separated by blank lines, optional [mm:ss] markers or ALL-CAPS
section headers) and checks the mechanics that keep viewers watching:

  * HOOK WINDOW   — the first ~75 words (30 seconds at speaking pace) must
                    contain a promise: a question, a number, an open loop
  * SECTION PACE  — any section longer than ~45 spoken seconds with no
                    pattern interrupt (question, turn, reveal, list, example)
                    is a drop-off risk
  * OPEN LOOPS    — loops opened ("later I'll show you...") vs closed;
                    a script that opens loops and never pays them off
                    trains viewers to leave
  * INTERRUPT GAP — average words between pattern interrupts across the
                    whole script

Speaking pace assumption: 150 words per minute (adjustable with --wpm).

Usage:
    python3 retention_audit.py script.txt
    python3 retention_audit.py script.txt --wpm 140 --max-section 50
"""

from __future__ import annotations

import argparse
import re
import sys

INTERRUPT_PATTERNS = [
    r"\?", r"\bbut\b", r"\bhowever\b", r"\bhere's the\b", r"\bhere is the\b",
    r"\bwatch\b", r"\blook\b", r"\bfirst\b", r"\bsecond\b", r"\bthird\b",
    r"\bfinally\b", r"\bfor example\b", r"\bimagine\b", r"\bplot twist\b",
    r"\bthe catch\b", r"\bsurprise\b", r"\bmistake\b", r"\bsecret\b",
]
LOOP_OPENERS = [
    r"\blater\b", r"\bin a (moment|second|bit)\b", r"\bstick around\b",
    r"\bcoming up\b", r"\bi'll show you\b", r"\bwe'll get to\b",
    r"\bwait (for|until)\b", r"\bby the end\b", r"\bfind out\b",
]
HOOK_MARKERS = INTERRUPT_PATTERNS + LOOP_OPENERS + [r"\d"]


def split_sections(text: str) -> list[tuple[str, str]]:
    """Split into (label, body) sections on blank lines / headers / [mm:ss]."""
    raw = re.split(r"\n\s*\n", text.strip())
    sections = []
    for i, block in enumerate(raw):
        block = block.strip()
        if not block:
            continue
        first, _, rest = block.partition("\n")
        first = first.strip()
        ts = re.match(r"^\[\d{1,2}:\d{2}(?::\d{2})?\]\s*(.*)$", first)
        if ts and rest:
            label = (first.replace("[", "").replace("]", "")).strip()
            sections.append((label, rest.strip()))
        elif re.match(r"^[A-Z][A-Z0-9 :\-']{3,}$", first) and rest:
            sections.append((first, rest.strip()))
        else:
            sections.append((f"Section {i + 1}", block))
    return sections


def _count(patterns: list[str], text: str) -> int:
    return sum(len(re.findall(p, text, flags=re.IGNORECASE)) for p in patterns)


def audit(text: str, wpm: int = 150, max_section_s: float = 45.0) -> dict:
    words_total = len(text.split())
    sections = split_sections(text)
    findings: list[str] = []

    # Hook window: first 75 words.
    hook_text = " ".join(text.split()[:75])
    hook_hits = _count(HOOK_MARKERS, hook_text)
    if hook_hits == 0:
        findings.append("HOOK: the first 30 seconds contain no question, number, "
                        "open loop or turn — the promise is missing.")
    elif hook_hits < 2:
        findings.append("HOOK: only one hook marker in the first 30 seconds — "
                        "consider stacking a question + a specific number.")

    # Section pacing.
    section_rows = []
    for label, body in sections:
        n = len(body.split())
        secs = n / wpm * 60
        interrupts = _count(INTERRUPT_PATTERNS, body)
        # Risk = long section AND sparse interrupts (one stray "but" in 47s
        # of flat exposition does not save a section).
        risk = secs > max_section_s and secs / max(interrupts, 1) > max_section_s
        section_rows.append({"label": label, "words": n, "seconds": round(secs),
                             "interrupts": interrupts, "risk": risk})
        if risk:
            findings.append(f"PACE: '{label}' runs ~{secs:.0f}s with only {interrupts} "
                            "pattern interrupt(s) — add a question, turn or example.")

    # Interrupt gap.
    total_interrupts = _count(INTERRUPT_PATTERNS, text)
    gap = round(words_total / total_interrupts) if total_interrupts else words_total
    if gap > 120:
        findings.append(f"RHYTHM: pattern interrupts come every ~{gap} words "
                        "(target: every 60-100) — the middle will feel flat.")

    # Open loops.
    loops = _count(LOOP_OPENERS, text)
    if loops == 0:
        findings.append("LOOPS: no open loops at all — nothing pulls the viewer forward.")
    elif loops >= 4:
        findings.append(f"LOOPS: {loops} open loops — make sure each one is visibly "
                        "paid off, or viewers learn the promises are empty.")

    return {"words": words_total, "minutes": round(words_total / wpm, 1),
            "sections": section_rows, "interrupt_gap_words": gap,
            "open_loops": loops, "findings": findings}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Audit a script's pacing, hook window and open loops.")
    ap.add_argument("script", help="plain-text script file")
    ap.add_argument("--wpm", type=int, default=150, help="speaking pace, words per minute (default 150)")
    ap.add_argument("--max-section", type=float, default=45.0,
                    help="max seconds a section may run with no pattern interrupt (default 45)")
    args = ap.parse_args(argv)

    with open(args.script, encoding="utf-8") as fh:
        text = fh.read()
    if len(text.split()) < 40:
        print("ERROR: script too short to audit (< 40 words).", file=sys.stderr)
        return 2

    r = audit(text, args.wpm, args.max_section)
    print(f"Script: {r['words']} words  (~{r['minutes']} min at {args.wpm} wpm)   "
          f"Open loops: {r['open_loops']}   Interrupt gap: ~{r['interrupt_gap_words']} words\n")
    print(f"{'SECTION':<28}{'WORDS':>7}{'~SECS':>7}{'INTERRUPTS':>12}  RISK")
    for s in r["sections"]:
        print(f"{s['label'][:27]:<28}{s['words']:>7}{s['seconds']:>7}{s['interrupts']:>12}  "
              f"{'DROP-OFF RISK' if s['risk'] else ''}")
    print()
    if r["findings"]:
        print("FINDINGS")
        for f in r["findings"]:
            print(f"  - {f}")
    else:
        print("No structural retention risks found. Film it.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
