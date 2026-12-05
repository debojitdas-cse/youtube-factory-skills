---
name: yt-viral
description: Analyse outlier videos — the ones that massively beat a channel's average — and extract why they worked so the pattern can be repeated. Use when the user asks why a video popped, wants viral patterns, or pastes channel data.
---

# /yt-viral — Outlier Analysis

A channel's outliers are its only proven demand signals. This skill finds
them and reverse-engineers them — for the user's own channel or a
competitor's.

## Workflow

1. **Get the data.** Ask for a video list (title, views, duration) or work
   from what the user pastes. If a CSV exists, run the companion tool:
   `python3 tools/outlier_finder.py videos.csv` — it ranks videos against
   the channel **median** (never the mean; outliers poison the mean).
2. **Define the outlier line.** Outlier = ≥3x the channel median views.
   Breakout = ≥10x. List them in order.
3. **Factor audit per outlier.** For each, examine:
   - **Topic**: broad-appeal or niche? Evergreen or moment-driven?
   - **Packaging**: number in title? question? negation/curiosity word?
     title length? thumbnail concept (one idea, big emotion, or cluttered?)
   - **Format**: duration vs channel norm, series instalment, first video
     on a fresh topic?
   - **Timing**: published into a trend, an event, or a search spike?
4. **Pattern extraction.** Across all outliers, find the factors that
   repeat. A factor present in 1 outlier is luck; present in 3+, it's a
   channel-level pattern worth building on.
5. **Repeatability check.** For each pattern, ask: can this be made again
   on purpose, ethically, without copying? Discard one-off luck (a shoutout
   from a big channel is not a strategy).
6. **Next-video briefs.** Turn the top 2-3 patterns into concrete video
   briefs: working title, hook, angle, and which outlier each is modelled on.

## Output format

```
OUTLIERS (>=3x median of N views): ...
Per-outlier factor table: title | multiplier | factors
PATTERNS THAT REPEAT: ...
NOT REPEATABLE (luck): ...
NEXT BRIEFS: 1) ... 2) ... 3) ...
```

## Rules

- Never call a video "viral" for beating a tiny baseline without showing
  the multiplier and the baseline.
- Separate correlation from cause: say "shares these factors", not
  "this is why it worked", unless the evidence is strong.
- Study competitors for patterns, never to copy their scripts or thumbnails.
