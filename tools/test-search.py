"""Exercise the shipped search commands against the checked-in catalogs."""

import json
from pathlib import Path
import subprocess
import sys
import unittest


ROOT = Path(__file__).resolve().parents[1] / "skills"


def run_script(script, *args):
    return subprocess.check_output(
        [sys.executable, "-X", "utf8", str(ROOT / script), *args], encoding="utf-8"
    )


class SearchTests(unittest.TestCase):
    def test_workflow_comparisons(self):
        for term in ("dashboard", "settings", "inbox", "error", "empty state", "onboarding"):
            with self.subTest(term=term):
                result = run_script("ui-reference-library/scripts/search.py", *term.split(), "--compare")
                self.assertIn("Workflow:", result)
                self.assertGreaterEqual(result.count("Media:"), 2)
                self.assertIn("Related example:", result)

    def test_filter_still_applies(self):
        result = run_script("ui-reference-library/scripts/search.py", "onboarding", "github")
        self.assertIn("docs-github-com-en-get-started", result)
        self.assertNotIn("ads-spotify-com", result)

    def test_measured_values(self):
        result = run_script("ui-reference-library/scripts/media.py", "web", "github-com-pricing", "--metrics")
        metrics = json.loads(result)["metrics"]
        self.assertEqual(set(metrics), {"desktop", "mobile"})
        summary = run_script("ui-reference-library/scripts/search.py", "github-com-pricing", "--metrics")
        for view, values in metrics.items():
            self.assertIn(view, summary)
            self.assertIn(values["heading"]["size"], summary)

    def test_screen_notes(self):
        result = run_script("game-ui/scripts/search.py", "inventory", "--reviewed", "--compare")
        self.assertGreaterEqual(result.count("inventory:"), 2)
        self.assertEqual(result.count("inventory:"), result.count("Media:"))


if __name__ == "__main__":
    unittest.main()
