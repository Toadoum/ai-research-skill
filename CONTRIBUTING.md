# Contributing

Thanks for helping make this skill sharper. There are three kinds of
contribution, from smallest to largest.

## 1. Contribute a lesson (the most valuable thing you can do)

This skill gets better by accumulating **lessons** — real research mistakes
turned into one-line rules. A good lesson you hit once saves everyone who
installs the skill from hitting it.

The fastest path is to [open a "New lesson" issue](../../issues/new?template=new-lesson.yml)
— it's a short form. Or send a PR that adds the lesson yourself:

```bash
python scripts/log_lesson.py \
  --trigger "what you were doing when it went wrong" \
  --mistake "what you did / assumed that was wrong" \
  --fix     "the correct action" \
  --rule    "the one-line general rule to follow next time" \
  --tags    "leakage,evaluation"
```

Then commit the change to `LESSONS.md`. The script dedupes against existing
rules and bumps a `seen` count instead of adding a copy, so don't worry about
overlap — if your lesson already exists, it just gets reinforced.

**What makes a good lesson:**
- It **generalizes** — a rule that will apply in future, different projects, not
  a fact about one dataset.
- It's **honest** — the loop refuses any "lesson" that would weaken research
  integrity (fabricating, hiding, or cherry-picking results). Those PRs will be
  closed.
- It's **short** — one line for the rule. If it needs a paragraph, it probably
  belongs in a `references/` file instead.

When a rule reaches `seen ×3`, we promote it from `LESSONS.md` into `SKILL.md`'s
Operating principles. Promotions are welcome PRs too.

## 2. Improve a reference playbook

The depth lives in `references/` (literature review, experiment design, paper
writing). PRs that add a concrete, reusable technique — a better leakage check, a
cleaner ablation pattern — are welcome. Keep the prose tight: simple words, short
sentences.

## 3. Add a tool adapter

The skill targets Claude, Codex, and OpenClaw today. If you run it on another
agent and had to adapt something (a different skills directory, a different
injected-prompt file), add a short section to the "Using this skill across tools"
part of `SKILL.md` and open a PR.

## Before you open a PR

- Run the tests: `python -m unittest discover -s tests -v` (standard library
  only — nothing to install).
- Keep `LESSONS.md` under 150 lines — CI enforces this. If it's full, promote
  high-`seen` rules into `SKILL.md` and prune the oldest `seen ×1` entries.
- Scripts are stdlib-only by design. Please don't add dependencies to them.

## Reporting a bug

[Open a bug report](../../issues/new?template=bug_report.yml). Include your
Python version, the command you ran, and what happened versus what you expected.

By contributing you agree your work is licensed under this repo's
[MIT License](LICENSE).
