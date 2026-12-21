import json
from math import pi, sqrt, log10
from pathlib import Path
import unittest

C=Path(__file__).resolve().parents[1]/'courses/010159'
Q={q['id']:q for q in map(json.loads,(C/'questions.jsonl').read_text(encoding='utf-8').splitlines())}

class SourceIdentificationAndNyquist(unittest.TestCase):
    def test_original_parameter_location(self):
        a,b=1000,1e7
        g=lambda s:1e9*s/((s+a)*(s+b))
        wh=(a+b+sqrt((a+b)**2+4*a*b))/2
        self.assertAlmostEqual(abs(g(1j*wh))/abs(g(1j*sqrt(a*b))),1/sqrt(2))
        self.assertIn('C_1=100$ pF',Q['010159-tb-312']['stem']['md'])
        self.assertIn('Hz',Q['010159-tb-317']['solution']['md'])
        S=lambda s:(s+1)/(s+5)
        fun=lambda b:5*b/(1+.2*5*b)
        self.assertAlmostEqual((fun(4+.0001)-fun(4-.0001))/.0002*4/fun(4),S(0))
        self.assertIn('(s+1)/(s+5)',Q['010159-tb-323']['answer']['md'])

    def test_nyquist_direction_and_gate(self):
        self.assertIn('K>5',Q['010159-tb-333']['answer']['md'])
        self.assertIn('逆时针',Q['010159-tb-333']['solution']['md'])
        self.assertAlmostEqual(20*log10(6/4),3.52182518)
        self.assertIn('.950936',Q['010159-tb-334']['answer']['md'])
        for i in (315,318,328,335,435,437,442):
            q=Q[f'010159-tb-{i}']
            self.assertTrue(q['quality']['quarantined'])
            self.assertIsNone(q['source']['url'])
            self.assertEqual(q['solution']['steps'],[])
