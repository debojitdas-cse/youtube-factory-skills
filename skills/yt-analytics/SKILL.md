---
name: yt-analytics
description: Run a performance review loop — read a video's or channel's numbers, diagnose what they mean, and set the next experiment. Use when the user shares analytics, asks why a video underperformed, or wants a weekly review.
---

# /yt-analytics — Performance Review Loop

Numbers without a decision are entertainment. Every review ends in ONE
experiment for the next video.

## The review (per video, at 48h and 7d)

Read in funnel order — each metric diagnoses a different stage:

1. **Impressions → CTR.** Low impressions = the topic wasn't pushed
   (audience/topic problem). Healthy impressions + CTR under the
   channel's own norm = packaging problem → /yt-package, and consider
   the pre-planned title/thumbnail swap (one change only, then wait 48h).
2. **CTR → first-30-seconds retention.** Good CTR + a cliff at 0:30 =
   promise mismatch: the opening didn't confirm the packaging. →
   /yt-retention cliff 1.
3. **Retention shape.** Steady slope = healthy. A single sharp drop =
   find that timestamp, name what happens there. A mid-video sag =
   pacing. End-screen clicks near zero = weak bridge.
4. **Traffic sources.** Browse vs search vs suggested tell you which
   game the video is playing; judge it by that game's rules (search =
   keyword clarity; browse = packaging; suggested = topic adjacency).
5. **Returning vs new viewers.** New-heavy = discovery worked. Returning
   share falling across videos = the core audience is drifting — a topic
   problem, not a packaging problem.

## Channel-level (weekly)

- Run `python3 tools/outlier_finder.py` on the updated video CSV:
  did this week's video beat the median? Did the median itself move?
- Compare against the channel's OWN baselines, never against another
  channel's screenshots.
- Track the 3 numbers that matter for this channel's stage: CTR,
  average view duration (or % viewed), and returning-viewer share.

## Output format

```
REVIEW: <video> at 48h/7d
FUNNEL: impressions _ | CTR _% (channel norm _%) | AVD _ | verdict per stage
DIAGNOSIS: the one stage that failed and the evidence
EXPERIMENT FOR NEXT VIDEO: change exactly ... because ...
WATCH-OUT: what would prove the experiment wrong
```

## Rules

- Never diagnose from one metric, and never from the first 24 hours of a
  slow-burn search video.
- Change ONE variable per experiment or the result teaches nothing.
- Small channels: judge trends over 5-10 videos, not single uploads.
  Variance is not signal.
