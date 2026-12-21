import hashlib
import json
import math
import unittest
from pathlib import Path
from PIL import Image
P=Path(__file__).resolve().parents[1]/'courses'/'010159'

class TestBookPerformanceRanges(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.rows={q['id']:q for q in map(json.loads,(P/'questions.jsonl').read_text(encoding='utf-8').splitlines())}
 def q(self,n):return self.rows[f'010159-tb-{n}']
 def test_actual_inputs_and_limits(self):
  for n,text in [(161,'没有渐近稳态常数'),(162,'2.91387'),(170,'325s+1000'),(172,'.39899749'),(174,'7s/6'),(175,'(s+2)^3'),(178,'38.944'),(181,'.051'),(183,'1784'),(185,'.4599')]:
   with self.subTest(n=n):
    self.assertIn(text,self.q(n)['answer']['md'])
  k=370.416
  coeff=(1.,5.,14+k,40+k)
  self.assertGreater(coeff[1]*coeff[2],coeff[3])
  self.assertIn('85.37',self.q(171)['answer']['md'])
  self.assertIn('快速远极点',self.q(175)['solution']['md'])
 def test_source_scope_and_independent_assets(self):
  for n in (173,184):
   q=self.q(n);self.assertTrue(q['quality']['quarantined'])
   self.assertIsNone(q['source']['url']);self.assertEqual(q['answer']['md'],'仅核来源与题界。')
   self.assertFalse(q['solution']['steps'] or q['stem']['figures'] or q['solution']['figures'])
  for n in (170,175,179,180,181,183):
   q=self.q(n);fs=q['solution']['figures'];self.assertEqual(len(fs),1)
   f=fs[0];p=P/f['path'];self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(),f['sha256'])
   with Image.open(p) as im:
    im.load();self.assertEqual(im.size,(f['width'],f['height']))
