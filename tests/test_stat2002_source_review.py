import hashlib
import json
import math
import unittest
from pathlib import Path


class ProbabilityStatisticsReview(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.course = Path(__file__).resolve().parents[1] / 'courses' / 'STAT2002'
        rows = map(json.loads, (cls.course / 'questions.jsonl').read_text().splitlines())
        cls.q = {r['id'].removeprefix('STAT2002-exam-'): r for r in rows}

    def test_recovered_source_items_and_quarantine(self):
        recovered = ['2019fa-f-recovered-06', '2023f-f-recovered-I06']
        for paper, nums in [('2020f-m', ['I03', 'I06', 'I08', 'I10', 'III']),
                            ('2020fb-m', ['I02', 'I04', 'II', 'III'])]:
            recovered += [f'{paper}-recovered-{n}' for n in nums]
        for k in recovered:
            q = self.q[k]
            self.assertFalse(q['quality']['quarantined'])
            self.assertIn('#page=', q['source']['url'])
            if q['type'] == 'single':
                self.assertIn(q['answer']['md'], [o['key'] for o in q['options']])
        for k in ['2012s-f-01', '2012s-f-02', '2008f-f-12']:
            self.assertTrue(self.q[k]['quality']['quarantined'])

    def test_density_sketch_matches_bytes(self):
        f = self.q['2007s-f-08']['solution']['figures'][0]
        self.assertEqual(hashlib.sha256((self.course / f['path']).read_bytes()).hexdigest(), f['sha256'])
        self.assertIn('3/2', f['alt'])

    def test_binomial_and_student_scaling(self):
        exact = sum(math.comb(400,k) for k in range(190,211))/2**400
        self.assertIn(f'{exact:.6f}', self.q['2025f-f-06']['answer']['md'])
        self.assertIn(r'\pm1', self.q['2025f-f-07']['answer']['md'])
        self.assertIn(r'y<\infty', self.q['2022s-f-11']['stem']['md'])
        self.assertIn('0.5', self.q['2023s-f-09']['answer']['md'])
        self.assertTrue(self.q['2023s-f-09']['answer']['md'].startswith('可以'))
