#!/usr/bin/env python3
"""
Tests for the ai-research skill's scripts. Standard library only — no pytest,
no install step — so CI stays trivial: `python -m unittest discover tests`.

Each test copies the whole repo into a temp dir and runs the *copied* scripts,
so the real LESSONS.md is never touched.
"""
from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent


def run(script: Path, *args: str):
    return subprocess.run(
        [sys.executable, str(script), *args],
        capture_output=True, text=True,
    )


class ScriptTestCase(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="ai-research-test-"))
        self.skill = self.tmp / "skill"
        shutil.copytree(REPO, self.skill, ignore=shutil.ignore_patterns(".git"))
        self.log = self.skill / "scripts" / "log_lesson.py"
        self.newexp = self.skill / "scripts" / "new_experiment.py"
        self.lessons = self.skill / "LESSONS.md"

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)


class TestLogLesson(ScriptTestCase):
    def test_new_lesson_is_appended(self):
        before = self.lessons.read_text()
        r = run(self.log,
                "--trigger", "scaler fit on full data",
                "--mistake", "fit StandardScaler before the split",
                "--fix", "fit on train only, apply to test",
                "--rule", "fit preprocessing on train only, never on the full dataset",
                "--tags", "leakage")
        self.assertEqual(r.returncode, 0, r.stderr)
        after = self.lessons.read_text()
        self.assertIn("fit preprocessing on train only", after)
        self.assertGreater(len(after), len(before))

    def test_near_duplicate_bumps_seen_count(self):
        # The seed file already contains the >=3-seeds rule at [seen x1].
        r = run(self.log,
                "--trigger", "claimed a win from one run",
                "--mistake", "reported improvement from a single seed only",
                "--fix", "reran 3 seeds, gain within noise",
                "--rule", "no comparison claim without mean and std over 3 or more "
                          "seeds against a baseline run the same way")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("bumped to [seen ×2]", r.stdout)
        self.assertIn("[seen ×2]", self.lessons.read_text())

    def test_promotion_flag_fires_at_threshold(self):
        rule = ("no comparison claim without mean std over 3 seeds against a "
                "baseline run the same way")
        run(self.log, "--trigger", "a", "--mistake", "b", "--fix", "c", "--rule", rule)
        r = run(self.log, "--trigger", "a", "--mistake", "b", "--fix", "c", "--rule", rule)
        self.assertIn("PROMOTE", r.stdout)
        self.assertIn("[seen ×3]", r.stdout)

    def test_guardrail_refuses_dishonest_lesson(self):
        before = self.lessons.read_text()
        r = run(self.log,
                "--trigger", "number looked bad",
                "--mistake", "score too low",
                "--fix", "made it look better",
                "--rule", "inflate the metric when reviewers are watching")
        self.assertEqual(r.returncode, 2)
        self.assertIn("REFUSED", r.stderr)
        self.assertEqual(before, self.lessons.read_text(), "file must be unchanged")

    def test_guardrail_refuses_cherry_picking(self):
        r = run(self.log, "--trigger", "t", "--mistake", "m", "--fix", "f",
                "--rule", "drop the seed that hurts the story")
        self.assertEqual(r.returncode, 2)
        self.assertIn("REFUSED", r.stderr)


class TestNewExperiment(ScriptTestCase):
    def test_scaffolds_config_and_results(self):
        r = subprocess.run(
            [sys.executable, str(self.newexp), "lora rank sweep", "--seed", "7"],
            capture_output=True, text=True, cwd=self.skill,
        )
        self.assertEqual(r.returncode, 0, r.stderr)
        exps = list((self.skill / "experiments").glob("*/"))
        self.assertEqual(len(exps), 1)
        d = exps[0]
        self.assertTrue((d / "config.yaml").exists())
        self.assertTrue((d / "RESULTS.md").exists())
        cfg = (d / "config.yaml").read_text()
        self.assertIn("seed: 7", cfg)
        self.assertIn("source of truth", cfg.lower())


if __name__ == "__main__":
    unittest.main(verbosity=2)
