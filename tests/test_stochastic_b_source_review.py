import json
import unittest
from fractions import Fraction as F
from pathlib import Path

ROWS = {q['id']: q for q in map(json.loads, (Path(__file__).resolve().parents[1] /
        'courses/017144/questions.jsonl').read_text().splitlines())}

class StochasticBSourceReview(unittest.TestCase):
    def test_2013_fourth_question_reflects_at_three(self):
        P = [[1,0,0,0],[F(1,3),F(1,3),F(1,3),0],
             [0,F(1,3),F(1,3),F(1,3)],[0,0,1,0]]
        v = [0,7,11,12]
        for i in (1,2,3):
            self.assertEqual(v[i], 1+sum(p*x for p,x in zip(P[i],v)))
        row = ROWS['017144-exam-2013-f-09']
        self.assertIn('0&0&1&0',row['stem']['md'])
        self.assertIn('(7,11,12)',row['answer']['md'])
