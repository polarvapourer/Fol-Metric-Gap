# @Author: Ibrahim Bashir
# @Date: 15 December 2026
# @Version: 1.0.0
# This script checks that each piece behaves as expected. Run with:  python -m unittest -v

import unittest

from bleu import bleu2
from equivalence import find_counterexample
from fol_parser import FormulaError, parse
from statements import STATEMENTS


class ParserTests(unittest.TestCase):
    def test_reads_a_simple_formula(self):
        tree = parse("all x (P(x) -> Q(x))")
        self.assertEqual(tree[0], "all")
        self.assertEqual(tree[2][0], "imp")

    def test_rejects_a_free_variable(self):
        with self.assertRaises(FormulaError):
            parse("P(x)")

    def test_rejects_unbalanced_brackets(self):
        with self.assertRaises(FormulaError):
            parse("all x (P(x)")

    def test_rejects_unknown_character(self):
        with self.assertRaises(FormulaError):
            parse("all x P(x) $ Q(x)")

    def test_rejects_mixed_arity(self):
        with self.assertRaises(FormulaError):
            parse("all x (P(x) & exists y P(x, y))")


class EquivalenceTests(unittest.TestCase):
    def test_implication_equals_not_or(self):
        self.assertIsNone(
            find_counterexample("all x (P(x) -> Q(x))", "all x (~P(x) | Q(x))")
        )

    def test_changing_all_to_exists_is_caught(self):
        self.assertIsNotNone(
            find_counterexample("all x (P(x) -> Q(x))", "exists x (P(x) -> Q(x))")
        )

    def test_quantifier_order_matters(self):
        self.assertIsNotNone(
            find_counterexample("all x (exists y R(x, y))", "exists y (all x R(x, y))")
        )


class BleuTests(unittest.TestCase):
    def test_identical_formulas_score_one(self):
        text = "all x (P(x) -> Q(x))"
        self.assertAlmostEqual(bleu2(text, text), 1.0)

    def test_unrelated_formulas_score_low(self):
        self.assertLess(bleu2("exists z (A(z))", "all x (P(x) -> Q(x))"), 0.3)


class MetricGapTests(unittest.TestCase):
    def test_swapping_quantifiers_keeps_a_perfect_bleu_but_changes_meaning(self):
        reference = "(all x Asleep(x)) -> (exists x Dreams(x))"
        swapped = "(exists x Asleep(x)) -> (all x Dreams(x))"
        self.assertAlmostEqual(bleu2(swapped, reference), 1.0)
        self.assertIsNotNone(find_counterexample(swapped, reference))

    def test_auc_is_one_when_scores_separate_perfectly(self):
        from run_report import auc

        self.assertEqual(auc([0.9, 0.8], [0.1, 0.2]), 1.0)

    def test_auc_is_half_when_scores_are_all_tied(self):
        from run_report import auc

        self.assertEqual(auc([0.5], [0.5]), 0.5)


class DataTests(unittest.TestCase):
    def test_every_formula_in_the_data_parses(self):
        for english, reference, candidates in STATEMENTS:
            parse(reference)
            for candidate in candidates:
                parse(candidate)

    def test_there_are_ten_statements(self):
        self.assertEqual(len(STATEMENTS), 10)


if __name__ == "__main__":
    unittest.main()