import hashlib
import itertools
import json
import unittest
from pathlib import Path


class OperationsResearchReview(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.root = Path(__file__).resolve().parents[1] / 'courses/MATH3011'
        cls.q = {x['id'][9:]: x for x in map(json.loads, (cls.root/'questions.jsonl').read_text().splitlines())}

    def test_original_question_boundaries(self):
        parent = self.q['exam-2025f-f-01a']
        for letter in 'bcde':
            x = self.q['exam-2025f-f-01'+letter]
            self.assertTrue(x['quality']['quarantined'])
            self.assertEqual(x['quality']['overlap_hint'], parent['id'])
        self.assertFalse(self.q['notes-r2-03']['quality']['quarantined'])
        self.assertFalse(self.q['notes-hw4-04']['quality']['quarantined'])
        self.assertTrue(self.q['notes-ch1-05']['quality']['quarantined'])

    def test_feasible_region_art(self):
        f = self.q['notes-ch1-02']['solution']['figures'][0]
        self.assertEqual(hashlib.sha256((self.root/f['path']).read_bytes()).hexdigest(), f['sha256'])
        for x, y in [(0,0),(8,0),(6,2),(0,2)]:
            self.assertLessEqual(x+y,8)
            self.assertLessEqual(y,2)
            self.assertIn(f'({x},{y})', f['alt'])

    def test_replacement_strategies(self):
        q = self.q['notes-r2-06']['answer']['md']
        for sale, best in [(False,-340),(True,-335)]:
            feasible=[]
            for ops in itertools.product('KR',repeat=5):
                age, net=2,0
                residual=(0,50,25,10,5,2)
                for year,op in enumerate(ops):
                    if op=='R':
                        net+=residual[age]-(100+5*year)-30
                        age=1
                    elif age<5:
                        net-=(30,40,50,75,90)[age]
                        age+=1
                    else:
                        break
                else:
                    feasible.append((net+sale*residual[age],''.join(ops)))
            self.assertEqual([s for v,s in feasible if v==max(p[0] for p in feasible)], ['KRKKK'])
            self.assertEqual(max(feasible)[0], best)
            self.assertIn(str(best), q)
