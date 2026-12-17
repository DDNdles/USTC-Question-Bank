"""Protect corrections checked against the 2021 ethics workbook."""
import json
from pathlib import Path
import unittest


class Ethics2021WorkbookTest(unittest.TestCase):
    def test_answer_and_wording_stay_paired(self):
        data = Path(__file__).resolve().parents[1] / 'courses/MARX1012/questions.jsonl'
        by_id = {q['id']: q for q in map(json.loads, data.read_text(encoding='utf-8').splitlines())}

        def item(n):
            return by_id[f'MARX1012-bank-2021-{n:03}']

        for n, answer in [(198, 'ABC'), (228, 'ABCD'), (264, 'ABCD'),
                          (306, 'ABC'), (480, 'CD'), (516, 'B')]:
            with self.subTest(n=n):
                self.assertEqual(item(n)['answer']['md'], answer)
        self.assertIn('社会责任和义务', item(228)['stem']['md'])
        for n, key, term in [(264, 'C', '不断增强'), (480, 'C', '科学决策'),
                             (516, 'B', '马克思主义')]:
            with self.subTest(n=n):
                choices = {o['key']: o['md'] for o in item(n)['options']}
                self.assertIn(term, choices[key])
