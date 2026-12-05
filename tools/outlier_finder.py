#!/usr/bin/env python3
"""outlier_finder.py — find the videos that beat your channel's own average.

Outlier research is the highest-leverage topic tool a creator has: a video
that does 5-10x your channel's typical views is a proven demand signal.
This tool reads a CSV export of a channel's videos and ranks the outliers
against the channel MEDIAN (robust to the outliers themselves), then notes
the visible factors each outlier has — numbers in the title, question form,
short-form duration, negation, and more — so you can study patterns instead
of guessing.

CSV columns (header row required):
    title        (required)
    views        (required, plain number — commas ok)
    duration_s   (optional, seconds)
    published    (optional, any text; shown if present)

Usage:
    python3 outlier_finder.py videos.csv
    python3 outlier_finder.py videos.csv --multiplier 5 --top 10
"""

from __future__ import annotations

import argparse
import csv
import re
import statistics
import sys


def load_videos(path: str) -> list[dict]:
    videos = []
    with open(path, newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            try:
                views = int(str(row.get("views", "")).replace(",", "").strip())
            except ValueError:
                continue
            title = (row.get("title") or "").strip()
            if not title:
                continue
            dur = row.get("duration_s") or ""
            try:
                dur = float(dur) if str(dur).strip() else None
            except ValueError:
                dur = None
            videos.append({"title": title, "views": views, "duration_s": dur,
                           "published": (row.get("published") or "").strip()})
    return videos


def visible_factors(v: dict) -> list[str]:
    t = v["title"]
    low = t.lower()
    factors = []
    if re.search(r"\d", t):
        factors.append("number in title")
    if t.rstrip().endswith("?"):
        factors.append("question title")
    if re.search(r"\b(don't|never|stop|mistake|wrong|fail|truth|secret|nobody|no one)\b", low):
        factors.append("negation/curiosity word")
    if re.search(r"\b(how|why)\b", low):
        factors.append("how/why framing")
    if v["duration_s"] is not None:
        if v["duration_s"] <= 60:
            factors.append("short-form (<=60s)")
        elif v["duration_s"] >= 1200:
            factors.append("long-form (20min+)")
    caps = [w for w in t.split() if len(w) > 2 and w.isupper()]
    if caps:
        factors.append(f"shouted word(s): {' '.join(caps[:2])}")
    if len(t) <= 40:
        factors.append("short title (<=40 chars)")
    return factors


def find_outliers(videos: list[dict], multiplier: float = 3.0) -> tuple[float, list[dict]]:
    if not videos:
        return 0.0, []
    median = statistics.median(v["views"] for v in videos)
    out = []
    for v in videos:
        mult = (v["views"] / median) if median else 0.0
        if mult >= multiplier:
            out.append({**v, "multiplier": mult, "factors": visible_factors(v)})
    out.sort(key=lambda v: v["views"], reverse=True)
    return median, out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Rank a channel's outlier videos against its median views.")
    ap.add_argument("csvfile", help="CSV with title,views[,duration_s,published] columns")
    ap.add_argument("--multiplier", type=float, default=3.0,
                    help="minimum views/median ratio counted as an outlier (default 3.0)")
    ap.add_argument("--top", type=int, default=20, help="max outliers to print (default 20)")
    args = ap.parse_args(argv)

    videos = load_videos(args.csvfile)
    if len(videos) < 3:
        print("ERROR: need at least 3 videos with numeric views to compute a median.", file=sys.stderr)
        return 2
    median, outliers = find_outliers(videos, args.multiplier)

    print(f"Channel size: {len(videos)} videos   Median views: {int(median):,}   "
          f"Mean views: {int(statistics.mean(v['views'] for v in videos)):,}")
    print(f"Outliers (>= {args.multiplier:g}x median): {len(outliers)}\n")
    if not outliers:
        print("No outliers at this multiplier — try a lower --multiplier.")
        return 0
    for i, v in enumerate(outliers[:args.top], 1):
        print(f"#{i}  {v['multiplier']:.1f}x median  {v['views']:,} views")
        print(f"    {v['title']}")
        if v["factors"]:
            print(f"    factors: {', '.join(v['factors'])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
