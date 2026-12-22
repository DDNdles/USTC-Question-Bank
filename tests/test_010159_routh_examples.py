import hashlib
import json
import unittest
from pathlib import Path
from PIL import Image
P=Path(__file__).resolve().parents[1]/'courses'/'010159'
class TestVerifiedRouthSources(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.rows={q['id']:q for q in map(json.loads,(P/'questions.jsonl').read_text(encoding='utf-8').splitlines())}
 def q(self,n):return self.rows[f'010159-tb-{n}']
 def test_original_fixture_boundaries(self):
  for n,p in [(211,'K=30'),(215,'不存在'),(217,'0<K<600'),(219,'5.62635'),(224,'66825.92'),(229,'无解'),(234,'K_p=9'),(235,'0<K_1<20')]:
   with self.subTest(n=n):self.assertIn(p,self.q(n)['answer']['md'])
  def b(k):return 2*k*k-26*k+81
  self.assertGreater(b(5),0);self.assertLess(b(6),0);self.assertGreater(b(8),0)
  self.assertIn('严格稳定',self.q(226)['answer']['md'])
 def test_source_only_and_recomputed_figures(self):
  for n in (218,225,228):
   q=self.q(n);self.assertIsNone(q['source']['url'])
   self.assertTrue(q['quality']['quarantined'])
   self.assertEqual(q['answer']['md'],'仅核来源与题界。')
   self.assertFalse(q['solution']['steps'] or q['solution']['figures'])
  for n in (227,230,231,232,235):
   fs=self.q(n)['solution']['figures'];self.assertEqual(len(fs),1)
   f=fs[0];p=P/f['path'];self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(),f['sha256'])
   with Image.open(p) as im:
    im.load();self.assertEqual(im.size,(f['width'],f['height']))
