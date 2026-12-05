---
name: yt-package
description: Package a video — title and thumbnail designed as one unit, with duplication checks. Use when the user has a video idea or script and needs a title, a thumbnail concept, or wants an existing title/thumbnail pair reviewed.
---

# /yt-package — Title + Thumbnail as One Unit

The title and thumbnail are a single two-part promise. Together they must
answer "what do I get if I click?" in under two seconds — without saying
the same thing twice.

## The core rules

1. **No duplication.** If the title says it, the thumbnail must not repeat
   it. The thumbnail adds a second idea: the emotion, the stakes, the
   result, the mystery. Verify mechanically with the companion tool:
   `python3 tools/package_check.py --title "..." --thumb "..."`
2. **One idea each.** Title = the topic + the angle. Thumbnail = one
   visual concept + at most 3-4 words of text.
3. **Front-load the title.** The topic keyword belongs in the first three
   words; mobile truncates the rest. Keep titles ≤ 60 characters where
   possible.
4. **Curiosity with a kept promise.** The pair may open a question; the
   video must close it. If the pair promises a result, the video shows it.
5. **Design for the smallest size.** The thumbnail must read at phone
   size, in a feed, at a glance: one subject, one emotion, huge text.

## Workflow

1. Extract the video's single promise (from the script/hook — if there is
   no clear promise, send the user back to /yt-hooks first).
2. Generate 5 title options across different angles: direct, curiosity,
   number-led, question, contrast.
3. For the top 2 titles, design a thumbnail concept each: subject,
   expression/scene, background treatment, exact thumbnail text (≤4 words,
   different words from the title).
4. Run package_check on each pair. Fix every FAIL; explain every WARN you
   keep.
5. Recommend ONE final pair, with the runner-up kept as the A/B swap
   candidate after 48 hours if CTR disappoints (see /yt-analytics).

## Output format

```
PROMISE: ...
FINAL PAIR
  Title: ...
  Thumbnail: [concept description] + text "..."
  package_check: PASS/WARN/FAIL + notes
RUNNER-UP PAIR: ...
WHY THIS PAIR: one line
```

## Anti-patterns to reject on sight

- Thumbnail text = the title, shortened
- Faces with no emotion, or three faces competing
- A title that needs the thumbnail to make sense (or vice versa)
- ALL CAPS titles, clickbait the video doesn't pay off, "Part 1" in a title
