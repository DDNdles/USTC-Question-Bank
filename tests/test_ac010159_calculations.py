import hashlib
import json
import math
from pathlib import Path
import unittest
from PIL import Image

P=Path(__file__).resolve().parents[1]/'courses'/'010159'
Q={x['id']:x for x in map(json.loads,(P/'questions.jsonl').read_text(encoding='utf8').splitlines())}
def q(i):return Q[f'010159-drill-calc-{i:02}']


class ControlCalculationAudit(unittest.TestCase):
    def test_disturbance_bounds_require_internal_stability(self):
        # Independently recompute the fourth-order Hurwitz upper bound.
        a,b,c,d=.15,1+.15*21.21,21.21+.15*225,225
        stable=(b*c-a*d)/b**2
        tracking=10/math.radians(.1)
        self.assertAlmostEqual(stable,11.2133764697)
        self.assertGreater(tracking,500*stable)
        self.assertIn("没有同时稳定又达标",q(5)['answer']['md'])
        for i in [6,7]:
            self.assertEqual(q(i)['quality']['overlap_hint'],q(5)['id'])
        self.assertIn("趋负无穷",q(5)['answer']['md'])

    def test_exact_and_approximate_responses_are_labeled(self):
        self.assertAlmostEqual(100*math.exp(-math.pi/2),20.7879576351)
        self.assertIn("17.17",q(8)['solution']['md'])
        self.assertIn("0.625",q(12)['answer']['md'])
        self.assertIn("1.088",q(12)['answer']['md'])
        self.assertIn("3.89",q(13)['answer']['md'])
        for i in (8,12):
            f,=q(i)['solution']['figures']
            path=P/f['path']
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(),f['sha256'])
            with Image.open(path) as im:
                im.load()
                self.assertEqual(im.size,(f['width'],f['height']))

    def test_exact_curves_prevent_false_acceptance(self):
        self.assertIn("不达标",q(23)["answer"]["md"])
        self.assertIn("3.98%",q(23)["answer"]["md"])
        self.assertIn("8.04%",q(23)["answer"]["md"])
        self.assertIn("58.93%",q(25)["answer"]["md"])
        self.assertIn("1.40 rad/s",q(29)["answer"]["md"])
        self.assertIn("33.425",q(30)["answer"]["md"])

    def test_clinical_scope_row_is_not_a_technical_solution(self):
        x=q(31)
        self.assertTrue(x["quality"]["quarantined"])
        self.assertIsNone(x["source"]["url"])
        self.assertEqual(x["solution"]["steps"],[])
        self.assertEqual(x["stem"]["figures"],[])
        self.assertEqual(x["solution"]["md"],"该项不是可答练习；仅作资料边界登记。")

    def test_last_calc_uses_actual_models_at_frequency_limits(self):
        # DC gain is 0.04, and the two stable poles only lower this
        # already sub-unity magnitude factor below one.
        self.assertAlmostEqual(.2/5,.04)
        for w in (0, .1, 1, 7, 20, 150):
            z=1j*w
            L=(z+.2)/((z+5)*(1+.25*z)*(1+.5*z))
            self.assertLess(abs(L),1)
        self.assertIn("0.04",q(34)["solution"]["md"])
        self.assertIn("45.26",q(33)["answer"]["md"])
        self.assertIn("44.33",q(33)["solution"]["md"])
        self.assertIn("17.24%",q(37)["answer"]["md"])
        self.assertIn("40.93",q(39)["answer"]["md"])
