---
name: yt-edit
description: Turn a raw transcript into an edit plan — cut list for dead air and retakes, structure notes, B-roll and pacing calls. Use when the user pastes a transcript, subtitles, or asks what to cut from a recording.
---

# /yt-edit — Edit Notes from a Transcript

The edit is where retention is won. This skill converts a transcript into
a concrete, timestamped cut list an editor (or the user) can execute.

## Step 1 — Mechanical pass (run the tool)

Save the transcript as .srt or [mm:ss] text and run:
`python3 tools/dead_air.py transcript.srt`
It flags dead air (gaps ≥1.5s), retakes (near-duplicate consecutive
lines — always keep the LATER take), and filler density. Fold its cut
list into your plan; don't re-derive it by eye.

## Step 2 — Structural pass (judgement)

Read the transcript as a viewer, not a writer. Mark:

- **The real start.** Most recordings truly begin 10-40 seconds in. Find
  the first line that carries the hook; everything before it is cut or
  becomes a 2-second cold-open teaser.
- **Redundancy.** The same point made twice in different words: keep the
  stronger version, cut the other — even mid-section.
- **Energy valleys.** Long explanations without an example, question or
  visual change: insert B-roll, a graphic, a zoom punch-in, or cut the
  weakest third.
- **Payoff placement.** Every open loop from the script must visibly pay
  off on screen. Flag any loop the recording never closed — suggest a
  pickup line to record.
- **The ending.** Cut everything after the payoff except the recap + one
  CTA + the end-screen bridge. Applause lines and "so yeah..." trail-offs
  are cut.

## Step 3 — Edit plan output

```
EDIT PLAN: <video>
COLD OPEN: use line at [mm:ss] "..."
CUTS (in order): [mm:ss-mm:ss] reason
KEEP & FEATURE: moments to punch in / caption / replay
B-ROLL & GRAPHICS: [mm:ss] what to show
MUSIC/SFX NOTES: where energy needs lifting
PICKUPS TO RECORD: lines needed to close loops or fix audio
ESTIMATED FINAL LENGTH: from X to ~Y
```

## Rules

- Cut for the viewer who is about to leave, not for the creator who
  remembers filming it.
- Jump cuts are a style, not an error — but a cut every sentence usually
  means the take selection was wrong; fix it in the plan, not the timeline.
- Never suggest removing a payoff, a proof, or a kept promise to save time.
  Save time in the valleys instead.
