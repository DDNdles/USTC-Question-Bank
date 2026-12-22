import hashlib
import json
import math
from pathlib import Path
import unittest
from PIL import Image

class ChemistryRecall(unittest.TestCase):
    def test_2024_crystal_questions(self):
        course = Path(__file__).resolve().parents[1] / 'courses' / '019161'
        rows = {r['id']:r for r in map(json.loads,(course/'questions.jsonl').read_text().splitlines())}
        q = lambda i: rows[f'019161-exam-2024f-f-{i:02d}']
        for primary, members in ((14,range(15,19)),(19,[20]),(26,[27,28]),(32,[33,34,35])):
            self.assertFalse(q(primary)['quality']['quarantined'])
            for i in members:
                self.assertTrue(q(i)['quality']['quarantined'])
                self.assertEqual(q(i)['quality']['overlap_hint'],q(primary)['id'])
        figs = [q(14)['solution']['figures'][0],q(26)['solution']['figures'][0],q(32)['stem']['figures'][0]]
        for f in figs:
            p=course/f['path']
            self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(),f['sha256'])
            with Image.open(p) as im:
                im.load()
                self.assertEqual(im.size,(f['width'],f['height']))
        a=math.sqrt(3)*154/(2*math.sin(math.radians(18.71)))
        x=(6.47*(a*1e-10)**3*6.02214076e23/4-16)/58.70
        self.assertAlmostEqual(x,.920,places=3)
        self.assertIn('0.920',q(26)['answer']['md'])
        self.assertTrue(q(25)['quality']['quarantined'])
        self.assertEqual(q(11)['answer']['md'],'C')

    def test_full_course_semantics(self):
        course = Path(__file__).resolve().parents[1] / 'courses' / '019161'
        rows = list(map(json.loads,(course/'questions.jsonl').read_text().splitlines()))
        ids = {r['id'] for r in rows}
        self.assertEqual(len(ids),132)
        self.assertEqual(sum(not r['quality']['quarantined'] for r in rows),104)
        self.assertEqual(sum(bool(r['quality']['overlap_hint']) for r in rows),22)
        for r in rows:
            if r['type']=='single':
                self.assertIn(r['answer']['md'],[o['key'] for o in r['options']])
            hint = r['quality']['overlap_hint']
            if hint:
                self.assertIn(hint, ids)
            self.assertNotEqual(r['answer']['origin'],'official')
            self.assertTrue(r['source']['url'])
        q={r['id']:r for r in rows}
        for suf,key in [('quiz-08','D'),('quiz-11','C'),('quiz-15','C')]:
            self.assertEqual(q['019161-exam-undated-'+suf]['answer']['md'],key)
        self.assertEqual(q['019161-drill-tut3-15']['answer']['md'],'C')
        self.assertIn('6.149',q['019161-exam-undated-m-17']['answer']['md'])
        self.assertIn('4p',q['019161-exam-undated-x-08']['answer']['md'])
        meta=json.loads((course/'meta.json').read_text())
        self.assertEqual({r['source']['batch'] for r in rows},{b['id'] for b in meta['batches']})
