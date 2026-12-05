import unittest
from fractions import Fraction
from lab import compare


class PairedTests(unittest.TestCase):
    def test_balanced_changes_and_exclusion(self):
        r = compare([("a", True, "match", "no_match"),
                     ("b", True, "error", "match"),
                     ("c", True, "no_match", "match")])
        self.assertEqual((r["gains"], r["losses"], r["delta"]), (1, 1, Fraction(0)))
        self.assertEqual(r["old_recall"], Fraction(1, 2))
        self.assertEqual(r["new_recall"], Fraction(1, 2))
        self.assertEqual(r["coverage"], Fraction(2, 3))
        self.assertEqual(r["excluded_positive"], ["b"])

    def test_new_error_is_not_miss(self):
        r = compare([("a", True, "match", "error")])
        self.assertIsNone(r["delta"])
        self.assertEqual(r["coverage"], 0)

    def test_no_positives(self):
        r = compare([("a", False, "match", "match")])
        self.assertIsNone(r["coverage"])
        self.assertIsNone(r["old_recall"])

    def test_gain(self):
        self.assertEqual(compare([("a", True, "no_match", "match")])["delta"], 1)

    def test_duplicate(self):
        with self.assertRaises(ValueError):
            compare([("a", True, "match", "match")] * 2)

    def test_invalid_status(self):
        with self.assertRaises(ValueError):
            compare([("a", True, "unknown", "match")])


if __name__ == "__main__":
    unittest.main()
