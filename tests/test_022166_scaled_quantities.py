"""Check the actual scaled divisors in the worked astronomy-homework steps."""
import json
import math
import re
import unittest
from pathlib import Path


class ScaledQuantities(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        path = Path(__file__).resolve().parents[1] / "courses/022166/questions.jsonl"
        cls.rows = {q["id"]: q for q in map(json.loads, path.read_text("utf8").splitlines())}

    def test_scaled_divisors(self):
        # The braces make the whole scientific-notation value the divisor.
        # Check its numerical value, not just the final answer key.
        for item, index, numerator, expected, tol in (
            ("hw1-20", 1, 1.22 * .06, 277000, 1000),
            ("hw1-30", 2, 22, .0039, .00005),
            ("hw2-06", 3, .25 * 1368 * 18.46 * 300, .526, .0005),
            ("hw2-09", 0, .002898, 9503, 1),
            ("hw2-11", 0, .002898, 3864, 1),
        ):
            with self.subTest(item=item):
                sol = self.rows["022166-" + item]["solution"]
                step = sol["steps"][index]
                self.assertIn(step, sol["md"])
                divisor = re.search(r"\}\{([.\d]+)\\times10\^\{(-?\d+)\}\}", step)
                self.assertIsNotNone(divisor)
                base, power = divisor.groups()
                self.assertAlmostEqual(numerator / (float(base) * 10**int(power)), expected, delta=tol)

    def test_galactic_distance_uses_parsecs_before_au(self):
        sol = self.rows["022166-hw2-20"]["solution"]
        step = sol["steps"][0]
        self.assertIn(step, sol["md"])
        factors = re.search(r"(\d+)\\times(\d+)\\ \\mathrm\{AU\}", step)
        self.assertIsNotNone(factors)
        r_au = math.prod(map(int, factors.groups()))
        self.assertAlmostEqual(r_au, 8300 * 180 * 3600 / math.pi, delta=3000)
        self.assertAlmostEqual(r_au * (220 / 30)**2, 9.2e10, delta=.05e10)
