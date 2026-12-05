---
name: yt-hooks
description: The hook lab — generate opening lines/titles with a 25-formula library, then score and rank them with a rubric. Use when the user needs a hook, a first line, opening sentence ideas, or wants hooks compared.
---

# /yt-hooks — Hook Lab

The first 5-30 seconds decide the video. This skill generates hooks from
proven formulas, then scores them so the choice is evidence-based.

## Step 1 — Generate with formulas

Write at least 2 candidate hooks per relevant formula. A formula is a
sentence skeleton; fill it with the video's specific material.

1. **The Loss** — "I wasted [amount/time] on [X] before I learned [Y]."
2. **The Untold Truth** — "Nobody tells [audience] the real reason [pain]."
3. **The Experiment** — "I [did X] every day for [N] days. Here's what happened."
4. **The Question Nobody Asks** — "Why does [surprising observation]?"
5. **Stop Doing This** — "Stop [common practice]. Do [alternative] instead."
6. **The Numbered Promise** — "[N] [things] that [outcome] in [timeframe]."
7. **The Mistake Autopsy** — "The [N] mistakes killing your [goal] (and the fixes)."
8. **Before You...** — "Before you [big action], watch this."
9. **The Confession** — "I was wrong about [topic]. Here's the proof."
10. **The Contrast** — "[Everyone does A]. [Top performers] do B."
11. **The Clock** — "You have [time] to [outcome]. Start with this."
12. **The Hidden Cost** — "[Common habit] is quietly costing you [specific loss]."
13. **The Myth Break** — "[Popular belief] is a lie. The data says [opposite]."
14. **The Challenge** — "Give me [short time] and I'll [bold promise]."
15. **The Story Cold-Open** — start mid-scene: "[Vivid moment]. Let me explain how I got here."
16. **The Checklist Tease** — "There are [N] signs your [X] is broken. Sign 3 is the sneaky one."
17. **The Direct Address** — "If you're [specific situation], this video will [outcome]."
18. **The Result First** — "[Impressive result]. I didn't [expected method] to get it."
19. **The Warning** — "This [mistake/trend] will [consequence] in [timeframe]."
20. **The Comparison** — "[Option A] vs [Option B]: the answer surprised me."
21. **The Secret System** — "The exact [system/process] I use to [outcome], step by step."
22. **The Regret** — "I wish I knew [insight] when I started [journey]."
23. **The Unpopular Opinion** — "[Controversial claim]. And I'll prove it."
24. **The Transformation** — "From [bad state] to [good state] in [timeframe] — the full story."
25. **The Open Loop Question** — "What happens when [extreme/unusual condition]?"
26. **The Specific Stranger** — "[Person type] told me [unexpected thing]. They were right."

## Step 2 — Score with the rubric

Score each candidate 0-100. Run the companion tool when hooks are in a file:
`python3 tools/hook_scorer.py hooks.txt`

| Factor | Max | What earns it |
|---|---|---|
| Curiosity gap | 25 | open-loop phrasing, an unanswered question the video will close |
| Specificity | 20 | numbers, money, timeframes, named things |
| Audience address | 15 | "you", or a named audience |
| Tension/contrast | 15 | negation, mistakes, before/after, stakes |
| Power words | 10 | proven, exact, never, first, only... |
| Length fit | 10 | 5-12 words for a spoken hook |
| Question form | 5 | ends with a genuine question |

## Step 3 — Deliver

Return the top 5 hooks ranked, each with its score and a one-line note on
its strongest factor, plus the single recommended pick and why. Flag any
hook whose promise the video cannot actually keep — an unkept promise is
a retention killer and a trust killer.

## Rules

- Hooks must be TRUE to the video's content. Score never excuses clickbait
  the video doesn't pay off.
- One hook = one idea. If a candidate contains "and also", split it.
