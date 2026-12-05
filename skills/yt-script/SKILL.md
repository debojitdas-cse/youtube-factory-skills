---
name: yt-script
description: Write a complete long-form YouTube script — hook, structure, open loops, payoff — matched to a target length. Use when the user asks for a video script, a narration script, or wants an outline turned into a full script.
---

# /yt-script — Long-Form Scriptwriting

Write scripts that are filmed, not read. Every line must sound natural
spoken aloud at ~150 words per minute.

## Before writing

Confirm (or state your assumptions): topic + angle, target length in
minutes, audience level (beginner/intermediate/advanced), tone, and the
ONE promise the video makes. If a hook isn't chosen yet, run /yt-hooks
first and use the winner as line 1.

## Structure

1. **Hook (0-30s, ~75 words).** The chosen hook, then a promise stack:
   what they'll learn, why it's credible, and one open loop for later.
   Never open with a greeting, a logo line, or "in this video we will..."
   before the hook has landed.
2. **Setup (30-60s).** Stakes and roadmap: why this matters now, what the
   video will prove, in what order. Keep it under 10% of total length.
3. **Body sections.** Each section: one idea, opened with a mini-hook or
   question, closed with a bridge into the next ("...but that only works
   if..."). A pattern interrupt (question, turn, example, reveal) at least
   every 45-60 seconds of spoken text.
4. **Open loops.** Plant 2-3 loops in the first third; pay every one off.
   Track them explicitly — an unpaid loop reads as a broken promise.
5. **Payoff.** Deliver the title's promise completely and visibly. If the
   hook promised a number, a result, or a reveal — show it, don't imply it.
6. **Close (last 20-30s).** One-line recap, then a single call to action,
   then an end-screen bridge to ONE specific next video ("if you liked
   this, the next piece is..."), never a generic "like and subscribe" stack.

## Craft rules

- Write for the ear: short sentences, contractions, spoken transitions.
  Read every paragraph aloud in your head; if you'd run out of breath,
  split it.
- Concrete beats abstract: numbers, names, examples, before/after.
- Alternate rhythm: explanation → example → implication. Never three
  explanation blocks in a row.
- Mark production notes in [brackets]: [B-ROLL: ...], [ON SCREEN: ...],
  [PAUSE]. Keep them out of the spoken text.
- Word count targets: minutes × 150. State the estimate at the top.

## Output format

```
TITLE: ...
TARGET: ~X min (~Y words) | PROMISE: ...
[00:00] HOOK
...
[mm:ss] SECTION NAME
...
OPEN LOOPS: planted -> paid off (checklist)
```

After drafting, run the companion audit:
`python3 tools/retention_audit.py script.txt` and fix what it flags
before presenting the script as final.
