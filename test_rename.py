# @Author: Ibrahim Bashir
# @Date: 23 December 2026
# @Version: 1.0.0
# Checks for the rename experiment. Run with:  python -m unittest -v
import unittest

from rename_experiment import make_edits, measure, rename, swap_first_quantifier
from statements import STATEMENTS


class RenameExperimentTests(unittest.TestCase):
    # Renaming must change whole words only.
    def test_rename_leaves_longer_words_alone(self):
        self.assertEqual(rename("Cat(x) & Category(x)", {"Cat": "A"}), "A(x) & Category(x)")

    # Only the first quantifier is swapped.
    def test_only_first_quantifier_is_swapped(self):
        self.assertEqual(swap_first_quantifier("all x all y R(x, y)"), "exists x all y R(x, y)")

    # Every statement gets exactly three edits.
    def test_three_edits_each(self):
        for _, reference, _ in STATEMENTS:
            self.assertEqual(len(make_edits(reference)), 3)

    # Renames keep the meaning and the quantifier swap changes it.
    def test_meaning_verdicts(self):
        for _, reference, _ in STATEMENTS:
            self.assertEqual([row["same"] for row in measure(reference)], [True, True, False])


if __name__ == "__main__":
    unittest.main()
