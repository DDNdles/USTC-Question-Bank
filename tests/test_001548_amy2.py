"""Regression anchors for the printed 2024 and 2025 complex analysis B finals."""
import json
import unittest
from pathlib import Path


class ComplexBFinalSolutions(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        path = Path(__file__).resolve().parents[1] / "courses/001548/questions.jsonl"
        cls.rows = {q["id"]: q for q in map(json.loads, path.read_text(encoding="utf-8").splitlines())}

    def test_y_transform_is_not_doubled_when_inverting(self):
        sol = self.rows["001548-exam-2024f-13"]["solution"]
        # Twice the requested transform gives y'(0) = 2 instead of 1.
        for text in (sol["md"], "\n".join(sol["steps"])):
            self.assertIn(r"Y=\frac12\left(\frac{s^{2}+4}{(s^{2}-4)^{2}}+\frac{1}{s^{2}-4}\right)", text)

    def test_laurent_solution_uses_the_coordinate_at_infinity(self):
        q = self.rows["001548-exam-2025f-12"]
        # At infinity, w=1/z gives a Taylor series starting with -w^3.
        self.assertIn(r"f(1/w)=-\dfrac{w^3}{1+w^2}", q["solution"]["md"])
        self.assertNotIn("本质奇点", q["solution"]["md"])
        self.assertIn(r"k=0", q["solution"]["md"])
