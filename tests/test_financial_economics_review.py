"""Regression tests for the financial maths exercises (no market data required)."""
import json
import unittest
from fractions import Fraction as F
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class FinancialEconomicsReview(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        questions = ROOT / "courses" / "017139" / "questions.jsonl"
        cls.rows = {x["id"]: x for x in map(json.loads, questions.read_text(encoding="utf-8").splitlines())}

    def test_equal_mean_does_not_mean_equal_expected_purchasing_power(self):
        answer = self.rows["017139-bodie-c05-q06"]["answer"]["md"]
        self.assertIn("只有通胀恒定两者才相等", answer)
        def gap(states):
            return sum(F(207, 200) / (1 + x) - 1 for x in states) / len(states)
        cutoff = F(7, 200)
        self.assertEqual(gap([cutoff]), 0)
        self.assertGreater(gap([cutoff - F(1, 10), cutoff + F(1, 10)]), 0)
        # Above the cutoff, an identical mean can give either ranking.
        self.assertLess(gap([F(1, 20)]), 0)
        self.assertGreater(gap([F(-1, 5), F(3, 10)]), 0)

    def test_separate_borrow_and_lend_examples_are_feasible(self):
        worked = self.rows["017139-bodie-c06-q23-q24"]["solution"]["md"]
        # Maximise mean - a*variance/2 on the stated side of the kink.
        w1 = (F(11, 100) - F(9, 100)) / (F(1, 2) * F(15, 100)**2)
        w2 = (F(13, 100) - F(5, 100)) / (2 * F(25, 100)**2)
        self.assertEqual(str(w1), "16/9")
        self.assertIn("y=16/9", worked)
        self.assertEqual(w2, F(64, 100))
        self.assertIn("y=0.64", worked)
        self.assertEqual(F(5, 100) + w2 * F(8, 100), F(1012, 10000))
