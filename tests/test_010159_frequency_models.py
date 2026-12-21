"""Printed equation and diagram regressions, independent from the old translations."""
import hashlib
import json
from pathlib import Path
import unittest
from PIL import Image

C=Path(__file__).resolve().parents[1]/'courses/010159'
Q={q['id']:q for q in map(json.loads,(C/'questions.jsonl').read_text(encoding='utf-8').splitlines())}

class FrequencyModelTests(unittest.TestCase):
    def test_original_formulas_and_feedback(self):
        self.assertIn('Ks/[',Q['010159-tb-288']['stem']['md'])
        w=9.37257982286
        self.assertAlmostEqual(abs(20/(1j*w*(1+1j*w/5)*(1+1j*w/100))),1)
        self.assertIn('9.37258',Q['010159-tb-290']['answer']['md'])
        for k in (.2,.8,1.5,1.99):
            for w in (2,3,5):
                p=1j*w
                self.assertLess(abs(k/(p**3+2*p*p+p+k)),1/2**.5)
        self.assertIn('3.96',Q['010159-tb-309']['answer']['md'])
        self.assertIn('3s',Q['010159-tb-310']['answer']['md'])
        self.assertNotIn('3/s',Q['010159-tb-310']['answer']['md'])

    def test_polar_question_boundary(self):
        q=Q['010159-tb-300']
        self.assertIn('5(s^2+1.4s+1)/(s-1)^2',q['stem']['md'])
        self.assertIn('四幅图',q['answer']['md'])
        for i in (301,302,303):
            x=Q[f'010159-tb-{i}']
            self.assertTrue(x['quality']['quarantined'])
            self.assertEqual(x['quality']['overlap_hint'],q['id'])
        f,=q['solution']['figures']
        p=C/f['path']
        self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(),f['sha256'])
        with Image.open(p) as im:
            im.load()
            self.assertEqual(im.size,(f['width'],f['height']))

    def test_measured_plot_not_exact_fit(self):
        q=Q['010159-tb-294']
        self.assertIn('没有足够信息唯一',q['answer']['md'])
        self.assertIn('1.257',q['solution']['md'])
        self.assertIn('1.275',q['solution']['md'])
        self.assertNotIn('0.2s',q['answer']['md'])
