import json
import unittest
from pathlib import Path


class ComputationalPhysicsNotes(unittest.TestCase):
    def test_reviewed_notes_preserve_questions_and_uncertainty(self):
        p = Path(__file__).resolve().parents[1] / 'courses/004040/questions.jsonl'
        records = [json.loads(l) for l in p.read_text(encoding='utf-8').splitlines()]
        notes = {r['id']: r for r in records if '-drill-notes-' in r['id']}
        self.assertEqual(set(notes), {f'004040-drill-notes-{i:02}' for i in range(1, 147)})
        for i in range(46,147):
            q = notes[f'004040-drill-notes-{i:02}']
            self.assertFalse(q['quality']['quarantined'])
            self.assertEqual(q['answer']['origin'], 'ai')
            self.assertIn('未见', q['quality']['note'])
            self.assertTrue(all(len(s.strip())>1 for s in q['solution']['steps']))
        def sol(i):
            return notes[f'004040-drill-notes-{i:02}']['solution']['md']
        self.assertIn('不是先做完整轮GS', sol(56))
        self.assertIn('封套', sol(92))
        self.assertIn('无损', sol(143))
