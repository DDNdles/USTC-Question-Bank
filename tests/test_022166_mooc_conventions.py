import json
from pathlib import Path
import unittest

class QuizConventions(unittest.TestCase):
    def test_selected_answers_still_match_revised_statements(self):
        p=Path(__file__).resolve().parents[1]/'courses/022166/questions.jsonl'
        rows={q['id'].split('-')[-1]:q for q in map(json.loads,p.read_text('utf8').splitlines()) if '-mooc-' in q['id']}
        for suffix,key,phrase,field in [('031','AB','都是角量','B'),('065','BCD','太阳风把能量','B'),('139','B','所有重元素','stem')]:
            with self.subTest(suffix=suffix):
                q=rows[suffix]
                text=q['stem']['md'] if field=='stem' else next(o['md'] for o in q['options'] if o['key']==field)
                self.assertIn(phrase,text)
                self.assertEqual(q['answer']['md'],key)
                self.assertTrue(q['solution']['steps'])

    def test_cmb_and_recession_distinguish_observable_from_claim(self):
        p = Path(__file__).resolve().parents[1] / 'courses/022166/questions.jsonl'
        rows = {q['id']: q for q in map(json.loads, p.read_text('utf8').splitlines())}
        for n, phrase, explanation, verdict in [
            ('174', '运动相关的偶极', '近似各向同性', '对'),
            ('181', '固有距离', 'D>c/H', '错'),
        ]:
            with self.subTest(n=n):
                q = rows['022166-mooc-' + n]
                choices = {o['key']: o['md'] for o in q['options']}
                self.assertEqual(choices[q['answer']['md']], verdict)
                self.assertIn(phrase, q['stem']['md'])
                self.assertIn(explanation, q['solution']['md'])
