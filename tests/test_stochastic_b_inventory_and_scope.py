import json
import unittest
from fractions import Fraction as F
from pathlib import Path

ROWS = {r['id']: r for r in map(json.loads, (Path(__file__).resolve().parents[1] /
    'courses/017144/questions.jsonl').read_text().splitlines())}


class StochasticBInventoryAndScope(unittest.TestCase):
    def test_inventory_stockout_counts_strictly_unmet_demand(self):
        # Regenerate the transition law from the ordering rule instead of copying the answer.
        matrix = [[0 for j in range(5)] for i in range(5)]
        for i in range(5):
            for demand in range(3):
                nex = max(i - demand, 0) + ((4 - i) if i <= 1 else 0)
                matrix[i][nex] += F(1, 3)
        pi = [F(v, 85) for v in (7, 15, 21, 24, 18)]
        self.assertEqual([sum(pi[i] * matrix[i][j] for i in range(5)) for j in range(5)], pi)
        self.assertEqual(sum(pi[i] * F(int(d > i), 3) for i in range(5) for d in range(3)), F(29, 255))
        for i in (17, 20):
            row = ROWS[f'017144-exam-2026s-f-{i}']
            self.assertIn('29/255', row['answer']['md'])
            self.assertNotIn('12}{85', row['answer']['md'])

    def test_unverified_exam_attribution_and_zero_frequency(self):
        row = ROWS['017144-exam-2020f-f-13']
        self.assertEqual(row['source']['kind'], 'notes')
        self.assertIsNone(row['source']['exam_kind'])
        self.assertIn(r'\omega\ne0', row['answer']['md'])
        self.assertIn('2018', ROWS['017144-exam-2023s-quiz-09']['source']['ref'])
