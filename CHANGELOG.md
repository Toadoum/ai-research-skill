# Changelog

All notable changes to this project are documented here. Format loosely follows
[Keep a Changelog](https://keepachangelog.com/); this project uses
[Semantic Versioning](https://semver.org/).

## [1.0.0] - 2026-12-22

First tagged release. The skill is stable and tested.

### Added
- Continuous integration (GitHub Actions) running the script tests on Python
  3.9–3.13, plus a byte-compile syntax check and a `LESSONS.md` length gate.
- `tests/test_scripts.py` — standard-library test suite covering lesson logging
  (new / dedup / promotion / integrity guardrail) and experiment scaffolding.
- Contribution path: `CONTRIBUTING.md` centered on the lesson-contribution loop,
  issue templates (new lesson, bug report), a pull-request template, and a code
  of conduct.
- `CITATION.cff` so the repository is citeable from GitHub.
- `.gitignore` (ignores scaffolded `experiments/` output and Python caches).
- A worked end-to-end example in `SKILL.md`.

### Notes
- Scripts remain dependency-free (standard library only) by design.

## [0.1.0] - 2026-07-01

### Added
- Initial skill: `SKILL.md`, `AGENTS.md` pointer, seeded `LESSONS.md`,
  `scripts/log_lesson.py`, `scripts/new_experiment.py`, and the three
  `references/` playbooks (literature review, experiment design, paper writing).
- README and MIT license.
