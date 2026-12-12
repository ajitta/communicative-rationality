"""The Prolog clause checker: its generated files are current and it agrees with
the Lean witnesses. Skipped where SWI-Prolog or the Lean source is missing."""
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROLOG = ROOT / 'prolog'


@unittest.skipUnless((PROLOG / 'gen_catalogue.py').exists() and (ROOT / 'lean').exists(),
                     'no prolog/ or lean/ directory')
class PrologChecker(unittest.TestCase):
    def test_generated_files_are_current(self):
        done = subprocess.run([sys.executable, str(PROLOG / 'gen_catalogue.py'), '--check'],
                              cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)

    @unittest.skipUnless(shutil.which('swipl'), 'swipl is not installed')
    def test_checker_agrees_with_the_lean_witnesses(self):
        done = subprocess.run(['swipl', '-q', '-g', 'run', '-t', 'halt', str(PROLOG / 'test_checker.pl')],
                              cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertNotIn('FAIL', done.stdout)


if __name__ == '__main__':
    unittest.main()
