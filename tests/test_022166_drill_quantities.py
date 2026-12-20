"""Guard projections and scale factors in the astronomy tutorial solutions."""
import json
import math
import re
import unittest
from pathlib import Path


class DrillQuantities(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        p = Path(__file__).resolve().parents[1] / 'courses/022166/questions.jsonl'
        cls.sol = {q['id']: q['solution'] for q in map(json.loads, p.read_text('utf8').splitlines())}

    def test_tutorial_ratios(self):
        pattern = r'\\frac\{([\d.]+)\\times10\^\{(\d+)\}\}\{([\d.]+)\\times10\^\{(\d+)\}\}'
        for suffix, reference in [('1a-04', [1.63]), ('2b-01', [8140]), ('2b-02', [992000]),
                                  ('2b-03', [4.07e11, 8]), ('2b-04', [.172])]:
            with self.subTest(suffix=suffix):
                sol = self.sol['022166-drill-tut' + suffix]
                self.assertEqual(sol['md'], '\n\n'.join(sol['steps']))
                ratios = re.findall(pattern, sol['md'])
                self.assertEqual(len(ratios), len(reference))
                for (a, e, b, f), actual in zip(ratios, reference):
                    self.assertAlmostEqual(float(a) / float(b) * 10**(int(e)-int(f)),
                                           actual, delta=actual*.005)

    def test_velocity_semiaxis_and_mass_function_are_projected(self):
        sol = self.sol['022166-drill-tut1a-03']
        self.assertIn(r'a_\star\sin i=KP/',sol['md'])
        self.assertIn(r'(M_p\sin i)^3',sol['md'])
        p = 1480 * 86400
        mproj = (p * 30**3 / (2*math.pi*6.6743e-11) * (1.9885e30)**2)**(1/3)
        self.assertAlmostEqual(mproj/(.001*1.9885e30),1.61,delta=.01)
