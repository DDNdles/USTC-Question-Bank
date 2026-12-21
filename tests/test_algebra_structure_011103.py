from hashlib import sha256
import json
from pathlib import Path
import unittest
from PIL import Image

class AlgebraStructure(unittest.TestCase):
    def test_direct_targets_and_sources(self):
        root=Path(__file__).resolve().parents[1]/'courses'/'011103'
        rows={r['id']:r for r in map(json.loads,(root/'questions.jsonl').read_text().splitlines())}
        self.assertEqual(len(rows),120)
        self.assertEqual(sum(not q['quality']['quarantined'] for q in rows.values()),63)
        self.assertEqual(sum(bool(q['quality']['overlap_hint']) for q in rows.values()),54)
        for q in rows.values():
            target=q['quality']['overlap_hint']
            if target:
                self.assertFalse(rows[target]['quality']['quarantined'])
            if '2026s-f' in q['id']:
                self.assertEqual(q['source']['kind'],'notes')
                self.assertIsNone(q['source']['year'])
        self.assertIn('x−d',rows['011103-exam-2019s-f2-14']['answer']['md'])
        missing=[k[-2:] for k,r in rows.items() if r['quality']['quarantined'] and not r['quality']['overlap_hint']]
        self.assertCountEqual(missing,['02','03','05'])

    def test_recovered_figures(self):
        root=Path(__file__).resolve().parents[1]/'courses'/'011103'
        rows={r['id']:r for r in map(json.loads,(root/'questions.jsonl').read_text().splitlines())}
        q=rows['011103-exam-2022s-f-06']
        self.assertFalse(q['quality']['quarantined'])
        self.assertIn('b',q['stem']['figures'][0]['alt'])
        self.assertIn('c→b',rows['011103-exam-2020s-quiz-05']['solution']['md'])
        paths=set()
        for r in rows.values():
            for part in ['stem','answer','solution']:
                for f in r[part]['figures']:
                    p=root/f['path'];paths.add(p)
                    self.assertEqual(sha256(p.read_bytes()).hexdigest(),f['sha256'])
                    with Image.open(p) as im:
                        im.load()
                        self.assertEqual(im.size,(f['width'],f['height']))
        self.assertEqual(paths,set((root/'assets').glob('*.png')))
        self.assertEqual(len(paths),7)
