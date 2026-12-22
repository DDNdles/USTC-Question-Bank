import json
import math
import unittest
from pathlib import Path


class AstrometryLimits(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        p = Path(__file__).resolve().parents[1] / 'courses/022169/questions.jsonl'
        cls.q = {q['id'].rsplit('-',1)[1]:q for q in map(json.loads, p.read_text('utf8').splitlines())}

    def test_clock_approximation_needs_a_small_speed(self):
        row = self.q['03']
        self.assertIn(r'v^2/c^2\ll1',row['answer']['md'])
        self.assertIn(r'(r_0\omega)^2',row['solution']['md'])
        self.assertAlmostEqual(math.sqrt(1-.8**2),.60)
        self.assertAlmostEqual(1-.8**2/2,.68)

    def test_unobservable_sine_coefficient_is_not_a_constraint(self):
        sol = self.q['11']['solution']['md']
        self.assertIn(r'\sin(0\lambda)=0',sol)
        self.assertIn('不能从势反推',sol)
        self.assertIn(r'C_{10}=C_{11}=S_{11}=0',sol)
