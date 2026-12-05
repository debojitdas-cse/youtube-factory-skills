# 🎬 YouTube Factory Skills

**An AI creator team for your channel — 15 agent skills + 5 real tools that do the maths.**

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](tools/)
[![Tests](https://img.shields.io/badge/tests-12%20passing-brightgreen.svg)](tests/)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-orange.svg)](CONTRIBUTING.md)

Most "AI for YouTubers" packs are prompts and vibes. This one is a working
team: **15 Claude agent skills** that cover the whole life of a video —
research, hooks, scripting, packaging, editing, retention, SEO, planning,
repurposing, analytics, community and safety — backed by **5 dependency-free
Python tools** that actually compute the numbers the skills talk about.
No API keys. No auto-posting. Everything is a draft *you* approve.

> Works with Claude Code and any agent that reads `SKILL.md` files.
> The tools run anywhere Python 3.10+ runs — no pip installs, pure stdlib.

---

## ⚡ Install (3 steps)

```bash
# 1. Clone
git clone https://github.com/debojitdas-cse/youtube-factory-skills.git

# 2. Copy the skills into your agent's skill folder
cp -r youtube-factory-skills/skills/* ~/.claude/skills/     # global
# …or per-project:  cp -r youtube-factory-skills/skills/* .claude/skills/

# 3. Use them
# In Claude:  /yt-hooks "my video about quitting social media"
```

The tools need no install at all:

```bash
python3 tools/hook_scorer.py examples/hooks.txt
```

## 🧑‍🤝‍🧑 The team — 15 skills

| Command | What it does |
|---|---|
| `/yt-research` | Topic & niche research: demand signals, competition gaps, a go/no-go verdict |
| `/yt-viral` | Outlier analysis — why your (or a rival's) biggest videos beat the channel average |
| `/yt-hooks` | Hook lab: a 26-formula library + a 100-point scoring rubric |
| `/yt-script` | Full long-form scripts: hook, open loops, payoff, production notes |
| `/yt-shorts` | Sub-60s scripts engineered for completion and looping |
| `/yt-package` | Title + thumbnail as ONE unit — with a duplication check |
| `/yt-thumbnail` | Executable thumbnail briefs: subject, emotion, text, colour, the 10% test |
| `/yt-edit` | Transcript → timestamped edit plan: cuts, B-roll, pickups |
| `/yt-retention` | Script pacing audit: hook window, drop-off cliffs, loop ledger |
| `/yt-seo` | The full metadata pack: title, description, tags, chapters, pinned comment |
| `/yt-plan` | A weekly plan built from your *actual* available hours, with a buffer rule |
| `/yt-repurpose` | One long video → shorts, posts and a sequel brief |
| `/yt-analytics` | Performance review loop: funnel diagnosis → one experiment per video |
| `/yt-community` | Community posts, polls and reply strategy between uploads |
| `/yt-safety` | Pre-publish checklist: copyright, reused content, AI disclosure, policy |

## 🛠️ The tools — real output, not mock-ups

Every output below is pasted from an actual run on the sample data in
[`examples/`](examples/).

### 1. Hook scorer — rank hooks against a transparent rubric

```bash
$ python3 tools/hook_scorer.py examples/hooks.txt
#1  [ 59/100]  What happens when you upload every day for 30 days?
      curiosity_gap    15  open-loop phrasing: ['what happens when']
      specificity      12  concrete figures: ['30 days']
      audience         15  speaks directly to the viewer ('you')
      ...
#10 [  1/100]  Welcome back to the channel, in this video we will talk about editing
```

### 2. Dead-air finder — transcript in, cut list out

```bash
$ python3 tools/dead_air.py examples/transcript.srt
CUT LIST
--------
[FILLER  ] 00:00  4.1 fillers per 100 words (6 total; worst: like x2, um x1, ...)
[DEAD AIR] 00:07  2.6s silence from 00:07 to 00:09 — trim to ~0.3s
[RETAKE  ] 00:17  line at 00:17 repeats at 00:20 (similarity 95%) — cut the first take
[DEAD AIR] 00:28  4.5s silence from 00:28 to 00:32 — trim to ~0.3s

SUMMARY
-------
Dead air: 2 gaps, 7.1s total   Retakes: 1   Filler: 4.1 per 100 words
```

### 3. Package checker — catch title/thumbnail duplication before publishing

```bash
$ python3 tools/package_check.py --title "I Built a Startup in 24 Hours" --thumb "I BUILT A STARTUP"
  [FAIL] duplication: 100% of thumbnail words repeat the title (built, startup) —
         the thumbnail should add a NEW idea, not echo
VERDICT: FAIL
```

### 4. Outlier finder — your proven demand signals, ranked vs your median

```bash
$ python3 tools/outlier_finder.py examples/videos.csv
Channel size: 14 videos   Median views: 15,075   Mean views: 20,132
Outliers (>= 3x median): 2

#1  4.1x median  61,500 views
    Why nobody watches your videos (the real reason)
    factors: negation/curiosity word, how/why framing
#2  3.2x median  48,200 views
    I tried uploading every day for 30 days
    factors: number in title, short title (<=40 chars)
```

### 5. Retention audit — find the drop-off before your viewers do

```bash
$ python3 tools/retention_audit.py examples/script.txt
SECTION                       WORDS  ~SECS  INTERRUPTS  RISK
00:00 HOOK                       45     18           1
03:20 THE LONG MIDDLE           114     46           1  DROP-OFF RISK

FINDINGS
  - PACE: '03:20 THE LONG MIDDLE' runs ~46s with only 1 pattern interrupt(s) —
    add a question, turn or example.
```

## 🗂️ Repo structure

```
skills/     15 agent skills (SKILL.md each) — the playbooks
tools/      5 pure-stdlib Python CLIs — the calculators
examples/   sample inputs + the real outputs they produce
tests/      pytest suite for the tools (12 tests)
```

## ✅ Tests

```bash
python3 -m pytest tests/ -q     # 12 passed
```

## 🗺️ Roadmap

- [ ] `yt-sponsor` — sponsorship read scripts + rate sanity checks
- [ ] `yt-live` — live stream run-of-show planner
- [ ] CTR/AVD CSV importer for `outlier_finder.py` (Studio exports)
- [ ] Hook scorer: per-niche rubric profiles

## 🤝 Contributing

New hook formulas, sharper rubrics, extra tools — see
[CONTRIBUTING.md](CONTRIBUTING.md). Tools must stay dependency-free;
skills must stay original and draft-only (nothing auto-posts, ever).

## 📄 License

[MIT](LICENSE) — use it, fork it, ship your channel with it.

---

*Built by a creator, for creators. If this saved you one bad upload,
a ⭐ helps the next creator find it.*
