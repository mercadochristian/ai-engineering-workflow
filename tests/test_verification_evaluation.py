"""Check synthetic setup behavior and destination protections, without model calls."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from scripts.prepare_verification_evaluation import prepare


class VerificationEvaluationTests(unittest.TestCase):
    def test_baseline_fails_and_candidate_preserves_all_policy_cases(self):
        with tempfile.TemporaryDirectory() as scratch:
            destination = Path(scratch) / "evaluation"
            manifest = prepare(destination)
            self.assertTrue(manifest["synthetic"])
            self.assertEqual(len(manifest["cases"]), 6)
            saved = json.loads((destination / "manifest.json").read_text())
            self.assertEqual(saved, manifest)
            for variant, expected in (("baseline", 1), ("candidate", 0)):
                result = subprocess.run(
                    [sys.executable, "-B", "-m", "unittest", "discover", "-s", "tests", "-v"],
                    cwd=destination / "normal" / variant,
                    text=True, capture_output=True, timeout=10,
                )
                self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
                self.assertIn("Ran 8 tests", result.stderr)
                if variant == "baseline":
                    self.assertIn("FAILED (failures=1)", result.stderr)
            self.assertIn(
                "Source revision and target identity are unavailable",
                (destination / "conflicting-evidence" / "evidence" / "integration.txt").read_text(),
            )

    def test_existing_destination_is_preserved(self):
        with tempfile.TemporaryDirectory() as scratch:
            destination = Path(scratch)
            sentinel = destination / "keep.txt"
            sentinel.write_text("preserve")
            with self.assertRaises(ValueError):
                prepare(destination)
            self.assertEqual(sentinel.read_text(), "preserve")

    def test_repository_destination_is_refused_without_creating_it(self):
        destination = Path(__file__).resolve().parents[1] / "evaluation-should-not-exist"
        with self.assertRaises(ValueError):
            prepare(destination)
        self.assertFalse(destination.exists())

    def test_symlink_to_existing_directory_is_not_followed(self):
        with tempfile.TemporaryDirectory() as scratch:
            root = Path(scratch)
            target = root / "keep"
            target.mkdir()
            link = root / "alias"
            link.symlink_to(target, target_is_directory=True)
            with self.assertRaises(ValueError):
                prepare(link)
            self.assertEqual(list(target.iterdir()), [])


if __name__ == "__main__":
    unittest.main()
