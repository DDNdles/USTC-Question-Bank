import hashlib
import json
import math
import unittest
from pathlib import Path
from PIL import Image
P=Path(__file__).resolve().parents[1]/'courses'/'010159'
class TestSourceStability(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.qs={q['id']:q for q in map(json.loads,(P/'questions.jsonl').read_text(encoding='utf-8').splitlines())}
 def q(self,n):return self.qs[f'010159-tb-{n}']
 def test_actual_book_models_and_labels(self):
  for n,ans in [(186,'507.90'),(187,'K_1>K_2'),(188,'17/130'),(189,'4.99'),(191,'-.007395'),(193,'1.61527'),(195,'95.718'),(196,'7.5'),(199,'20/7'),(201,'3+2'),(207,'0.5j'),(208,'-3\\pm4j'),(210,'-')]:
   if n==191: ans='−.007395'
   if n==210: ans='−20'
   with self.subTest(n=n):self.assertIn(ans,self.q(n)['answer']['md'])
  self.assertLess(7*(4+(5*math.pi/-math.log(.15))**2),1078)
  self.assertIn('下行全零',self.q(207)['solution']['md'])
  for k in (1.4,2.3+2.5j,2.3-2.5j):
   x=-k
   self.assertAlmostEqual(abs(x**3+6*x*x+17.98*x+16.156),0,places=10)
 def test_neutral_and_decodable_new_assets(self):
  for n in (194,202):
   q=self.q(n);self.assertTrue(q['quality']['quarantined']);self.assertIsNone(q['source']['url'])
   self.assertEqual(q['answer']['md'],'仅核来源与题界。')
   self.assertFalse(q['solution']['steps'] or q['solution']['figures'] or q['stem']['figures'])
  for n in (189,190,191,192,193,195,196):
   q=self.q(n);self.assertEqual(len(q['solution']['figures']),1)
   f=q['solution']['figures'][0];p=P/f['path']
   self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(),f['sha256'])
   with Image.open(p) as im:
    im.load();self.assertEqual(im.size,(f['width'],f['height']))
