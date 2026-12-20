import cmath
import json
import math
import unittest
from pathlib import Path

COURSE = Path(__file__).resolve().parents[1] / 'courses/EE2006A'
Q = {q['id'].removeprefix('EE2006A-final-2017-'): q for q in
     map(json.loads, (COURSE / 'questions.jsonl').read_text().splitlines())
     if q['id'].startswith('EE2006A-final-2017-')}


class Final2017(unittest.TestCase):
    def test_lecture_errata(self):
        self.assertIn('频域系数和时域图正确', Q['03']['answer']['origin_detail'])
        self.assertIn('应为 Re(s)>−2', Q['04']['quality']['note'])
        for n in range(4):
            coeffs = (0, 1/32, 1/16, 1/32)
            value = sum(a * cmath.exp(.5j*math.pi*k*n) for k, a in enumerate(coeffs))
            self.assertAlmostEqual(value, ((-1)**n + math.cos(math.pi*n/2))/16)
        for s in (0, 1j, 4):
            yzs = (s*s-3*s+2)/((s+2)**2*(s+3))
            self.assertAlmostEqual(yzs, 20/(s+3) - 19/(s+2) + 12/(s+2)**2)

    def test_negative_base_and_generalized_transforms(self):
        r, w, z = -.8, .4, 1.5+.2j
        series = sum((r/z)**n*math.sin(w*n) for n in range(100))
        self.assertAlmostEqual(series, r*math.sin(w)/z/(1-2*r*math.cos(w)/z+(r/z)**2))
        self.assertIn('|z|>|r|', Q['01.9']['answer']['md'])
        self.assertIn('主值', Q['01.4']['answer']['md'])
        self.assertIn('普通反常积分', Q['01.5']['answer']['md'])
