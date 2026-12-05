---
name: yt-research
description: Research a niche or topic before committing to a video — demand signals, competition gaps, audience questions and a go/no-go verdict. Use when the user has a topic idea, wants video ideas, or asks "is this worth making?"
---

# /yt-research — Topic & Niche Research

Decide with evidence, not vibes. This skill turns a vague idea into a
researched, scored topic brief.

## Inputs to gather (ask only for what's missing)

- The topic or niche, in the user's own words
- Channel context if known: niche, typical views, upload language, audience
- Time budget for the video (short vs long-form)

## Workflow

1. **Demand signals.** Look for proof people already want this:
   - Search volume / autocomplete expansions of the core keyword
   - Recent videos on the topic from channels of similar size (views vs
     their channel average — a small channel with a big video is the
     strongest signal there is)
   - Recurring questions in comments, forums, Reddit, Quora on the topic
2. **Competition scan.** List the top 5 existing videos. For each: title,
   views, age, channel size. Note what they all cover — and what none of
   them covers. The gap is your angle.
3. **Audience questions.** Collect 10 real questions people ask about the
   topic (from comments/forums/autocomplete "how/why/what" expansions).
   These become the video's sections and its search surface.
4. **Angle generation.** Produce 3 distinct angles, each framed as
   *promise + for whom + proof*: e.g. a test/experiment angle, a mistakes
   angle, a story angle. Reject any angle the top-5 already executed well.
5. **Score and verdict.** Score the topic 1-5 on: demand, gap, fit with the
   channel, production cost, evergreen life. Give a clear verdict:
   **Make it / Make it only with angle X / Skip**, with the reason in one line.

## Output format

```
TOPIC BRIEF: <topic>
Demand evidence: ...
Top competition: (5 rows)
The gap: ...
Audience questions: (10)
Angles: 1) ... 2) ... 3) ...
Scores: demand _/5, gap _/5, fit _/5, cost _/5, evergreen _/5
VERDICT: ...
```

## Quality bar

- Every claim about demand must cite a concrete signal (a video, a number,
  a thread) — never "this is trending" without evidence.
- If evidence is thin, say so and downgrade the verdict. A honest "skip"
  is worth more than a hopeful "make".
