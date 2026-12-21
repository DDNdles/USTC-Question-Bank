import hashlib
import json
import math
import unittest
from pathlib import Path
from PIL import Image
P=Path(__file__).resolve().parents[1]/'courses'/'010159'

class TestResponseSource(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.q={q['id']:q for q in map(json.loads,(P/'questions.jsonl').read_text(encoding='utf-8').splitlines())}
 def qn(self,n):return self.q[f'010159-tb-{n}']
 def test_settling_and_original_models(self):
  x=math.sqrt(35.55241556026916/2)
  self.assertAlmostEqual(math.exp(-x)*(math.cos(x)+math.sin(x)),-.02)
  self.assertIn('K>35.5524',self.qn(149)['answer']['md'])
  self.assertIn('3.175',self.qn(157)['stem']['md'])
  self.assertIn('2.2463',self.qn(157)['answer']['md'])
  self.assertIn('s+50',self.qn(155)['stem']['md'])
  self.assertIn('固定4',self.qn(145)['stem']['md'])
  self.assertIn('.07472',self.qn(152)['answer']['md'])
  self.assertIn('3/K_a^2',self.qn(158)['answer']['md'])
  self.assertIn('AK',self.qn(146)['answer']['md'])
 def test_source_only_and_figures(self):
  for n in (140,147):
   q=self.qn(n);self.assertTrue(q['quality']['quarantined'])
   self.assertIsNone(q['source']['url']);self.assertEqual(q['answer']['md'],'仅核来源与题界。')
   self.assertFalse(q['options'] or q['solution']['steps'] or q['stem']['figures'] or q['solution']['figures'])
  for n in (137,148,152,155):
   fs=self.qn(n)['solution']['figures'];self.assertEqual(len(fs),1)
   f=fs[0];p=P/f['path'];self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(),f['sha256'])
   with Image.open(p) as im:
    im.load();self.assertEqual(im.size,(f['width'],f['height']))
