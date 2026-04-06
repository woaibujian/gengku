from __future__ import annotations

import subprocess
import sys
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "validate_entries.py"
FIXTURES = ROOT / "tests" / "fixtures"


class ValidateEntriesCliTests(unittest.TestCase):
    def run_validator(self, fixture_name: str) -> subprocess.CompletedProcess[str]:
        repo_path = FIXTURES / fixture_name
        return subprocess.run(
            [sys.executable, str(SCRIPT), "--repo", str(repo_path)],
            capture_output=True,
            text=True,
            cwd=ROOT,
        )

    def test_valid_repo_exits_zero(self) -> None:
        result = self.run_validator("valid-repo")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("OK data/candidates/2026/2026-04/valid-candidate.yaml", result.stdout)
        self.assertIn("OK data/memes/2026/2026-04/valid-entry.yaml", result.stdout)

    def test_invalid_repo_exits_nonzero(self) -> None:
        result = self.run_validator("invalid-repo")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("summary", result.stdout + result.stderr)

    def test_invalid_candidate_repo_exits_nonzero(self) -> None:
        result = self.run_validator("invalid-candidate-repo")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("source_urls", result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
