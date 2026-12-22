import json
import math
import unittest
from pathlib import Path


class ObservationalAstronomy(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        p = Path(__file__).resolve().parents[1] / 'courses/022007/questions.jsonl'
        cls.q = {q['id'].rsplit('-',1)[1]:q for q in map(json.loads, p.read_text('utf8').splitlines())}

    def test_hard_xray_energy_and_imaging_are_distinct(self):
        sol = self.q['06']['solution']
        self.assertIn('CdZnTe', sol['md'])
        self.assertIn('不是硬 X 射线取谱的必要条件', sol['md'])
        self.assertEqual(sol['md'], '\n\n'.join(sol['steps']))

    def test_rj_temperature_is_an_intensity_scale(self):
        item = self.q['07']
        self.assertIn('远小于主瓣',item['answer']['md'])
        self.assertIn(r'(h\nu/k)/[\exp(h\nu/kT)-1]',item['solution']['md'])
        # For h nu = kT, the RJ brightness temperature is only 0.582 T.
        self.assertAlmostEqual(1 / math.expm1(1), .582, places=3)

    def test_gravitational_constant_units_and_printed_number(self):
        item = self.q['18']
        self.assertIn(r'\mathrm{N\,m^{2}\,kg^{-2}}',item['stem']['md'])
        self.assertIn('原卷第15题',item['quality']['note'])
        self.assertIn('第15题',item['source']['ref'])
        rs_km = 2 * 6.67e-11 * 2e30 / (3e8)**2 / 1000
        self.assertAlmostEqual(rs_km,2.96,delta=.005)
