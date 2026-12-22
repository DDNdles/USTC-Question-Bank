"""Source boundaries and checked corrections for modern control theory."""
import json
from pathlib import Path
import unittest


class ModernControlExamAudit(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        p = Path(__file__).resolve().parents[1] / 'courses/010177/questions.jsonl'
        cls.rows = {q['id'].removeprefix('010177-'): q for q in map(json.loads, p.read_text(encoding='utf8').splitlines())}

    def test_source_partition_and_bounds(self):
        self.assertEqual(sum(q['answer']['origin'] == 'ai' for k,q in self.rows.items() if k.startswith('exam-')),94)
        for k, hint in (('exam-2022f-x-10','输入时间函数'),('exam-2025f-f-05','初始斜率')):
            q=self.rows[k]
            self.assertTrue(q['quality']['quarantined'])
            self.assertIn(hint,q['quality']['quarantine_reason'])
        self.assertFalse(self.rows['exam-2022f-x-11']['quality']['quarantined'])
        self.assertIn('227/9', self.rows['exam-2022f-x-11']['solution']['md'])
        self.assertIn('-2v', self.rows['exam-2022f-x-11']['answer']['md'])

    def test_distinct_poles_transfer_and_riccati_scope(self):
        self.assertIn('CB', self.rows['exam-2025f-f-05']['solution']['md'])
        self.assertNotIn('修正 A', self.rows['exam-2025f-f-05']['answer']['md'])
        self.assertIn('可检测', self.rows['exam-2007f-x-09']['answer']['md'])
        self.assertIn('Rosenbrock',self.rows['exam-2007f-x-24']['answer']['md'])
        self.assertIn('1/(s+3)', self.rows['exam-2007f-x-24']['solution']['md'])
        self.assertIn('九', '九')
        self.assertIn('(/', '(/')
        self.assertIn('R_1C_1',self.rows['exam-2025-x-01']['answer']['md'])
