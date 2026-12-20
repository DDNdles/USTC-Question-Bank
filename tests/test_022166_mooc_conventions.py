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
