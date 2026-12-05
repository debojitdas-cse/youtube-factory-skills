#!/usr/bin/env python3
"""dead_air.py — turn a raw transcript into an edit cut list.

Reads a transcript and flags the three things that slow a video down:

  * DEAD AIR  — silence gaps between cues longer than --gap seconds
  * RETAKES   — consecutive lines that say almost the same thing twice
                (the speaker restarted the sentence); keep the later take
  * FILLER    — "um", "uh", "you know", "basically"... density per 100 words

Supported input:
  * .srt subtitle files (00:00:01,000 --> 00:00:04,000 blocks)
  * plain text with [mm:ss] or [hh:mm:ss] prefixes per line

Usage:
    python3 dead_air.py transcript.srt
    python3 dead_air.py transcript.srt --gap 1.2 --similarity 0.75
    python3 dead_air.py transcript.srt --format json
"""

from __future__ import annotations

import argparse
import difflib
import json
import re
import sys
from dataclasses import dataclass, field

FILLERS = [
    "um", "uh", "erm", "hmm", "like", "you know", "basically", "actually",
    "literally", "right?", "okay so", "so yeah", "i mean",
]


@dataclass
class Cue:
    start: float
    end: float
    text: str


@dataclass
class Finding:
    kind: str
    at: float
    detail: str


def _ts_to_seconds(ts: str) -> float:
    ts = ts.strip().replace(",", ".")
    parts = [float(p) for p in ts.split(":")]
    while len(parts) < 3:
        parts.insert(0, 0.0)
    h, m, s = parts
    return h * 3600 + m * 60 + s


def _fmt(seconds: float) -> str:
    m, s = divmod(int(seconds), 60)
    h, m = divmod(m, 60)
    return f"{h:02d}:{m:02d}:{s:02d}" if h else f"{m:02d}:{s:02d}"


def parse_srt(raw: str) -> list[Cue]:
    cues: list[Cue] = []
    blocks = re.split(r"\n\s*\n", raw.strip())
    for block in blocks:
        lines = [ln.strip() for ln in block.splitlines() if ln.strip()]
        ts_line = next((ln for ln in lines if "-->" in ln), None)
        if not ts_line:
            continue
        start_s, end_s = ts_line.split("-->", 1)
        text = " ".join(ln for ln in lines if "-->" not in ln and not ln.isdigit())
        cues.append(Cue(_ts_to_seconds(start_s), _ts_to_seconds(end_s), text.strip()))
    return cues


def parse_timestamped(raw: str) -> list[Cue]:
    cues: list[Cue] = []
    pat = re.compile(r"\[(\d{1,2}:\d{2}(?::\d{2})?)\]\s*(.*)")
    for line in raw.splitlines():
        m = pat.match(line.strip())
        if m:
            cues.append(Cue(_ts_to_seconds(m.group(1)), 0.0, m.group(2).strip()))
    for i, cue in enumerate(cues):  # end = next start (or +3s for the last line)
        cue.end = cues[i + 1].start if i + 1 < len(cues) else cue.start + 3.0
    return cues


def load_transcript(path: str) -> list[Cue]:
    with open(path, encoding="utf-8") as fh:
        raw = fh.read()
    if path.lower().endswith(".srt") or "-->" in raw:
        return parse_srt(raw)
    return parse_timestamped(raw)


def _normalise(text: str) -> str:
    return re.sub(r"[^a-z0-9 ]", "", text.lower()).strip()


def analyse(cues: list[Cue], gap_threshold: float = 1.5,
            similarity: float = 0.78) -> tuple[list[Finding], dict]:
    findings: list[Finding] = []
    dead_total = 0.0

    for prev, cur in zip(cues, cues[1:]):
        gap = cur.start - prev.end
        if gap >= gap_threshold:
            dead_total += gap
            findings.append(Finding(
                "DEAD AIR", prev.end,
                f"{gap:.1f}s silence from {_fmt(prev.end)} to {_fmt(cur.start)} — trim to ~0.3s"))

    for i in range(1, len(cues)):
        a, b = _normalise(cues[i - 1].text), _normalise(cues[i].text)
        if a and b:
            ratio = difflib.SequenceMatcher(None, a, b).ratio()
            if ratio >= similarity:
                findings.append(Finding(
                    "RETAKE", cues[i - 1].start,
                    f"line at {_fmt(cues[i - 1].start)} repeats at {_fmt(cues[i].start)} "
                    f"(similarity {ratio:.0%}) — cut the first take"))

    total_words = sum(len(c.text.split()) for c in cues)
    filler_hits: dict[str, int] = {}
    for c in cues:
        low = f" {c.text.lower()} "
        for f in FILLERS:
            n = low.count(f" {f} ") + low.count(f" {f},") + low.count(f" {f}.")
            if n:
                filler_hits[f] = filler_hits.get(f, 0) + n
    filler_total = sum(filler_hits.values())
    per_100 = round(100 * filler_total / total_words, 1) if total_words else 0.0
    if per_100 >= 2.0:
        worst = ", ".join(f"{k} x{v}" for k, v in
                          sorted(filler_hits.items(), key=lambda kv: -kv[1])[:4])
        findings.append(Finding(
            "FILLER", 0.0,
            f"{per_100} fillers per 100 words ({filler_total} total; worst: {worst}) — "
            "tighten delivery or cut in edit"))

    findings.sort(key=lambda f: (f.at, f.kind))
    duration = cues[-1].end if cues else 0.0
    stats = {
        "cues": len(cues),
        "duration_s": round(duration, 1),
        "words": total_words,
        "dead_air_total_s": round(dead_total, 1),
        "dead_air_events": sum(1 for f in findings if f.kind == "DEAD AIR"),
        "retakes": sum(1 for f in findings if f.kind == "RETAKE"),
        "filler_per_100_words": per_100,
    }
    return findings, stats


def format_text(findings: list[Finding], stats: dict) -> str:
    out = ["CUT LIST", "--------"]
    if not findings:
        out.append("Clean transcript — no dead air, retakes or filler problems found.")
    for f in findings:
        out.append(f"[{f.kind:<8}] {_fmt(f.at)}  {f.detail}")
    out += ["", "SUMMARY", "-------",
            f"Cues: {stats['cues']}   Duration: {_fmt(stats['duration_s'])}   Words: {stats['words']}",
            f"Dead air: {stats['dead_air_events']} gaps, {stats['dead_air_total_s']}s total",
            f"Retakes: {stats['retakes']}   Filler: {stats['filler_per_100_words']} per 100 words"]
    return "\n".join(out)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Flag dead air, retakes and filler in a transcript; print an edit cut list.")
    ap.add_argument("transcript", help=".srt file or [mm:ss]-prefixed text transcript")
    ap.add_argument("--gap", type=float, default=1.5, help="minimum silence (seconds) counted as dead air (default 1.5)")
    ap.add_argument("--similarity", type=float, default=0.78, help="0-1 line similarity counted as a retake (default 0.78)")
    ap.add_argument("--format", choices=["text", "json"], default="text")
    args = ap.parse_args(argv)

    cues = load_transcript(args.transcript)
    if not cues:
        print("ERROR: no cues parsed — is this an .srt or [mm:ss] transcript?", file=sys.stderr)
        return 2
    findings, stats = analyse(cues, args.gap, args.similarity)

    if args.format == "json":
        print(json.dumps({"stats": stats,
                          "findings": [{"kind": f.kind, "at_s": f.at, "detail": f.detail}
                                       for f in findings]}, indent=2))
    else:
        print(format_text(findings, stats))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
