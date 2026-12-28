import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from sample.review_merge import Finding, merge, needs_work, parse


class ReviewTest(unittest.TestCase):
    def test_bad_entries_are_skipped(self):
        out = parse({"found": [{"from": "x"}, None, {"from": 2, "kind": "glitch", "notice": 9}]})
        self.assertEqual([(f.kind, f.notice) for f in out], [("glitch", 3)])

    def test_stricter_rating_wins(self):
        a, b = Finding(1, 2, "contact", "hand floats", 1), Finding(1.5, 2, "contact", "hand floats", 3)
        self.assertEqual(merge([a], [b]), [b])

    def test_different_problems_are_kept(self):
        a, b = Finding(1, 2, "text", "typo", 2), Finding(8, 9, "text", "cut off", 2)
        self.assertEqual(len(merge([a], [b])), 2)

    def test_when_another_round_is_needed(self):
        minor = Finding(1, 1, "text", "", 2)
        self.assertFalse(needs_work([minor]))
        self.assertTrue(needs_work([minor, minor]))
        self.assertTrue(needs_work([Finding(1, 1, "glitch", "", 3)]))


if __name__ == "__main__":
    unittest.main()
