import cmath
import hashlib
import json
import math
from pathlib import Path
import unittest
from PIL import Image

C=Path(__file__).resolve().parents[1]/'courses/010159'
Q={q['id']:q for q in map(json.loads,(C/'questions.jsonl').read_text(encoding='utf-8').splitlines())}


class FrequencySourceAudit(unittest.TestCase):
    def test_conditionally_stable_roots(self):
        def characteristic(z,gain):
            return z*z*(z+1)*(z+10)*(z+30)+gain*(z+2.5)*(z+3.2)
        for k,w in ((559.3522662171,3.10666093), (4320.9126460636,10.22979266)):
            self.assertLess(abs(characteristic(w*1j,k)),.002)
        for c in ('559.35227','4320.91265'):
            self.assertIn(c,Q['010159-tb-261']['answer']['md'])

    def test_original_nonunity_loop_and_frequency(self):
        for s in (0,1,1j,2+3j):
            g=10/((s+2)*(s+5))
            h=15/(s+15)
            t=10*(s+15)/(s**3+22*s*s+115*s+300)
            self.assertAlmostEqual(abs(g/(1+g*h)-t),0)
        self.assertIn('300',Q['010159-tb-274']['answer']['md'])
        self.assertIn('1.378',Q['010159-tb-274']['answer']['md'])
        for w,amp,phase in ((.5,16/17,-28.07249),(2,.5,-90),(4,.2,-126.86990)):
            t=4/(2+1j*w)**2
            self.assertAlmostEqual(abs(t),amp)
            self.assertAlmostEqual(math.degrees(cmath.phase(t)),phase,places=4)

    def test_original_asset_resolution(self):
        item=Q['010159-tb-274']['solution']['figures']
        self.assertEqual(len(item),2)
        paths={'010159-tb-274-root-locus.webp','010159-tb-274-full-step.webp'}
        self.assertEqual({Path(f['path']).name for f in item},paths)
        for f in item+Q['010159-tb-285']['solution']['figures']:
            p=C/f['path']
            self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(),f['sha256'])
            with Image.open(p) as image:
                image.load()
                self.assertEqual(image.size,(f['width'],f['height']))
