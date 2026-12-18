import json
import unittest
from fractions import Fraction as F
from itertools import product
from math import comb
from pathlib import Path

ROWS = {r['id'].removeprefix('MATH3007-exam-'):r for r in map(json.loads,
    (Path(__file__).resolve().parents[1] / 'courses/MATH3007/questions.jsonl').read_text(encoding="utf-8").splitlines())}

class ProbabilityExamScope(unittest.TestCase):
    def test_wrong_course_is_not_relabelled_as_original_final(self):
        recovered=[ROWS[f'2024f-final-{i:02d}'] for i in range(1,8)]
        self.assertTrue(all(not r['quality']['quarantined'] and
            '/2024Fprobfinal.pdf#page=' in r['source']['url'] for r in recovered))
        for i in range(1,10):
            old=ROWS[f'2024-f-{i:02d}']
            self.assertTrue(old['quality']['quarantined'])
            self.assertIn('概率论进阶',old['source']['ref'])
        self.assertEqual(ROWS['2021-f-08']['quality']['overlap_hint'], ROWS['2021s-f-07']['id'])

    def test_endpoint_is_not_first_hitting_time(self):
        for n in range(1,5):
            good=0
            for steps in product((-1,1),repeat=2*n-1):
                sk=0;lo=0
                for step in steps: sk+=step;lo=min(lo,sk)
                good+=int(lo>=-1 and sk==-1)
            self.assertEqual(good,comb(2*n,n)//(n+1))
        self.assertIn(r'\binom{2n}{n}',ROWS['2019s-m-10']['answer']['md'])

    def test_unconditioned_walk_probability(self):
        for n in range(1,5):
            good=0
            for steps in product((-1,1),repeat=2*n):
                sk=0;lo=0
                for step in steps:sk+=step;lo=min(lo,sk)
                good+=int(lo>=0 and sk==0)
            self.assertEqual(F(good,2**(2*n)),F(comb(2*n,n), (n+1)*4**n))
        self.assertIn(r'2^{-2n}',ROWS['2020f-m-08']['answer']['md'])
