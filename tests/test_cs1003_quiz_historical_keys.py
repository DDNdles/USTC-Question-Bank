import json
import unittest
from pathlib import Path
class TestCSHistoricalChoices(unittest.TestCase):
 def test_ambiguity_is_not_scored_by_the_archived_printed_key(self):
  p=Path(__file__).resolve().parents[1]/'courses'/'CS1003'/'questions.jsonl'
  rows={q['id']:q for q in map(json.loads,p.read_text(encoding='utf-8').splitlines())}
  for n,key in ((8,'C'),(13,'B')):
   q=rows[f'CS1003-exam-2021f-quiz-{n:02}']
   self.assertTrue(q['quality']['quarantined'])
   self.assertEqual(q['answer']['md'],key)
   self.assertIn('仅存档，不用于评分',q['quality']['note'])
