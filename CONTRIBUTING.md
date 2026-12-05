# Contributing

Thanks for helping make YouTube Factory Skills better. Two kinds of
contributions matter most:

## 1. New or improved skills

A skill is a folder under `skills/` with one `SKILL.md`:

- YAML frontmatter with `name` (the slash command, e.g. `yt-hooks`) and a
  one-line `description` that says when the skill should trigger.
- The body is a playbook an AI agent can execute end to end: inputs to
  gather, a numbered workflow, an explicit output format, and rules /
  quality bars. If a step needs judgement, say what good looks like.
- Skills must produce **drafts for a human to approve** — never auto-post,
  auto-upload or auto-comment anything.
- Keep it original. Don't copy text from other prompt packs or repos.

## 2. Tools

Tools live in `tools/`, are **pure Python 3.10+ standard library** (no
dependencies, no API keys), and follow the existing pattern:

- argparse CLI with `--help`, sensible exit codes (0 ok, 1 check-failed,
  2 input error)
- importable functions (the scoring/analysis logic separated from `main()`)
- a sample input in `examples/` and the tool's real output saved next to it
- tests in `tests/test_tools.py` — `python3 -m pytest tests/ -q` must pass

## Ground rules

- No secrets, tokens or personal data in any file, ever.
- Every number a tool prints must be computed from the input, never
  hard-coded.
- By contributing you agree your work is released under the MIT License.
