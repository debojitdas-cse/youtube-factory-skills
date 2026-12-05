---
name: yt-retention
description: Audit a script or video outline for retention risks — hook window, pacing, open loops, drop-off points — and prescribe fixes. Use when the user shares a script/outline for review, or a published video's retention dropped and they want to know why.
---

# /yt-retention — Retention Audit

Average view duration is the metric the algorithm feels. This skill audits
the mechanics of staying vs leaving.

## Step 1 — Mechanical audit (run the tool)

`python3 tools/retention_audit.py script.txt`
It checks the hook window (first ~75 words), section pacing (any section
running >45 spoken seconds with sparse pattern interrupts), open-loop
count, and the average gap between pattern interrupts.

## Step 2 — The five drop-off cliffs (check each by hand)

1. **0:00-0:30 — the promise cliff.** Does the opening confirm the
   title/thumbnail promise within seconds? A mismatch here is the single
   biggest cause of sub-30% retention. Fix: move proof of the promise into
   the first 15 seconds, even if the full payoff comes later.
2. **The intro cliff.** Greetings, channel history, sponsor reads and
   "before we start" segments before value starts. Fix: value first,
   housekeeping after the first payoff.
3. **The middle sag.** The longest explanation block sits mid-video with
   no question, example or turn. Fix: split it, add a mini-payoff halfway,
   or plant a loop just before it ("...and this is exactly why the third
   method fails — hold that thought").
4. **The loop graveyard.** Loops opened and never closed. Viewers feel
   cheated even if they can't name why. Fix: a loop ledger — every loop
   listed, planted at X, paid at Y.
5. **The dead ending.** Retention that survives the payoff dies in a long
   outro. Fix: payoff → one-line recap → one CTA → end-screen bridge.
   Target: under 30 seconds after the payoff.

## Step 3 — Prescription format

```
RETENTION AUDIT: <script/video>
SCOREBOARD: hook window _/2 | pacing flags: N | loops: opened N, closed N
CLIFF CHECKS: 1) ... 2) ... (pass / risk + evidence)
TOP 3 FIXES (in impact order): fix -> where -> expected effect
LOOP LEDGER: loop | planted | paid off?
```

## For published videos

If the user shares a retention curve description (e.g. "drops at 2:10"),
map timestamps to script sections and diagnose which cliff it is; the fix
applies to the NEXT video — say so plainly instead of pretending the
published one can be re-edited into different numbers.

## Rules

- Retention advice must be specific to THIS script's lines, never generic
  tips. Quote the weak line; propose the replacement.
- A video can be short because it's tight, not because it's padded — never
  prescribe length, prescribe density.
