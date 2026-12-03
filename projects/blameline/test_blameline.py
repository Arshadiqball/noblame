import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import blameline

class BlameLineTests(unittest.TestCase):
    def test_latest_range_wins(self):
        table = {}
        blameline.record(table, "app.py", 1, 20, "hash-a", "run-1")
        blameline.record(table, "app.py", 4, 6, "hash-b", "run-2")
        found = blameline.blame(table, "app.py", 5)
        self.assertEqual(found["prompt_hash"], "hash-b")
        self.assertEqual(found["run_id"], "run-2")

    def test_unknown_line(self):
        self.assertIsNone(blameline.blame({}, "app.py", 1))

    def test_bad_range_rejected(self):
        with self.assertRaises(ValueError):
            blameline.record({}, "app.py", 0, 2, "h", "r")

    def test_other_file(self):
        table = {}
        blameline.record(table, "app.py", 1, 2, "h", "r")
        self.assertIsNone(blameline.blame(table, "lib.py", 1))

if __name__ == "__main__":
    unittest.main()
