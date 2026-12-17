import json
import math
import unittest
from pathlib import Path


class StatisticsQuestionAudit(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        path = Path(__file__).resolve().parents[1] / 'courses/017063/questions.jsonl'
        cls.q = {r['id']: r for r in map(json.loads, path.read_text().splitlines())}

    def test_source_recovery_and_navigation(self):
        self.assertEqual(self.q['017063-exam-2024-f-recovered-05']['answer']['md'], 'B')
        self.assertTrue(self.q['017063-exam-2026-f-06']['quality']['quarantined'])
        for r in self.q.values():
            qual = r['quality']
            if qual['quarantine_reason'] == 'merged_shared_stem_subquestion':
                self.assertFalse(self.q[qual['overlap_hint']]['quality']['quarantined'])
                self.assertIn(qual['overlap_hint'], r['answer']['md'])

    def test_beta_score_not_gamma(self):
        answer = self.q['017063-exam-2025-f-08']['answer']['md']
        self.assertIn('log(1-X_i)', answer)
        t = -sum(math.log1p(-x) for x in (.1, .25, .4, .79)) / 4
        b = (2-t+math.sqrt(t*t+4))/(2*t)
        self.assertAlmostEqual(1/b+1/(b+1), t)

    def test_sparse_table_exact_p(self):
        self.assertIn('p=1', self.q['017063-exam-2025-f-09']['answer']['md'])
        choose = math.comb
        weights = [choose(9,a)*choose(24,16-a-c)*choose(4,c)
                   for a in range(10) for c in range(5)]
        self.assertEqual(max(weights), choose(9,4)*choose(24,10)*choose(4,2))
        self.assertEqual(sum(weights), choose(37,16))
