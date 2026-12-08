import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
MAIN = ROOT / "main.py"
FORMULA = ROOT / "FORMULA.md"


class FormulaRunnerTests(unittest.TestCase):
    def run_main(self, *args, env=None):
        merged_env = os.environ.copy()
        if env is not None:
            merged_env.update(env)
        return subprocess.run(
            [sys.executable, str(MAIN), *args],
            cwd=ROOT,
            env=merged_env,
            text=True,
            capture_output=True,
            check=False,
        )

    def test_default_prints_formula_sections(self):
        result = self.run_main()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("## 2. LOCK 1 HOOK", result.stdout)
        self.assertIn("## 3. LOCK 2 CAPTIONS", result.stdout)
        self.assertIn("## 4. LOCK 3 RETENTION", result.stdout)

    def test_check_exits_zero(self):
        result = self.run_main("--check")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("PASS:", result.stdout)
        self.assertNotIn("FAIL:", result.stdout)

    def test_beats_contains_example_timestamps(self):
        result = self.run_main("--beats")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("06:00", result.stdout)
        self.assertIn("03:30", result.stdout)
        self.assertNotIn("## 7. SERIES CARRY-OVER", result.stdout)

    def test_output_directory_copy_matches_formula(self):
        with tempfile.TemporaryDirectory() as directory:
            result = self.run_main(env={"MAKEFUN_OUTPUT_DIR": directory})
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual((Path(directory) / "entry.txt").read_bytes(), FORMULA.read_bytes())

    def test_unknown_flag_fails_with_usage(self):
        result = self.run_main("--no-such-option")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("usage:", result.stderr.lower())


if __name__ == "__main__":
    unittest.main()
