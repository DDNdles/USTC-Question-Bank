import cmath
import hashlib
import json
from pathlib import Path
import unittest
from PIL import Image

C=Path(__file__).resolve().parents[1]/'courses/010159'
Q={q['id']:q for q in map(json.loads,(C/'questions.jsonl').read_text(encoding='utf-8').splitlines())}

class OriginalNyquistGroup(unittest.TestCase):
    def test_grouped_original_stems(self):
        for i,j,f in [(354,355,'four-nyquist'),(356,357,'two-nyquist')]:
            q=Q[f'010159-tb-{i}']; sub=Q[f'010159-tb-{j}']; fg,=q['solution']['figures']
            self.assertTrue(sub['quality']['quarantined'])
            self.assertEqual(sub['quality']['overlap_hint'],q['id'])
            self.assertTrue(fg['path'].endswith(f+'.webp'))
            p=C/fg['path']
            self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(),fg['sha256'])
            with Image.open(p) as image:
                image.load()
                self.assertEqual(image.size,(fg['width'],fg['height']))
        self.assertIn('20(s+8)',Q['010159-tb-354']['stem']['md'])
        self.assertIn('(2,-2,0)',Q['010159-tb-354']['answer']['md'])

    def test_independent_math(self):
        center=lambda s:1+1/(s+2)
        for s,t in [(-1,2),(-1+1j,1.5-.5j),(1+1j,1.3-.1j)]:
            self.assertAlmostEqual(abs(center(s)-t),0)
        self.assertIn('1.5-.5j',Q['010159-tb-351']['answer']['md'])
        self.assertGreater(6*28,160)
        self.assertAlmostEqual(abs(100/(10+1j*6.435942529)**2),2**-.5)
        self.assertIn('6.43594',Q['010159-tb-340']['answer']['md'])
