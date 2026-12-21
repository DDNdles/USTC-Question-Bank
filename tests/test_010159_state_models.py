import hashlib
import json
import math
import unittest
from pathlib import Path
from PIL import Image
P=Path(__file__).resolve().parents[1]/'courses'/'010159'

class TestStateModels(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.q={q['id']:q for q in map(json.loads,(P/'questions.jsonl').read_text(encoding='utf-8').splitlines())}
 def read(self,n):return self.q[f'010159-tb-{n}']
 def test_book_parameters_and_output(self):
  self.assertIn('800',self.read(86)['stem']['md'])
  self.assertIn('6250',self.read(86)['answer']['md'])
  for n,words in {89:('[1,0]^T','[0,1]'),96:('K_1=1','K_2=2'),97:('8(s+5)',),104:('s^2+4s+3',),109:('m=1','b=9','k=20')}.items():
   for w in words:self.assertIn(w,self.read(n)['stem']['md'])
  self.assertIn('10.1s^2+s+5',self.read(95)['answer']['md'])
  self.assertIn('s^3+4s^2-11s+1',self.read(94)['answer']['md'])
  self.assertIn('s^2+6s+25',self.read(103)['answer']['md'])
  self.assertIn('原书(d)',self.read(98)['solution']['md'])
 def test_independent_flow_and_initial_state(self):
  for t in (0.,.03,.25,.75,1.):
   e2,e3,e5=(math.exp(-k*t) for k in (2,3,5))
   y=e5/6+e2/3-e3/2
   yp=-5*e5/6-2*e2/3+3*e3/2
   q2=(e2-e5)/3
   self.assertAlmostEqual(yp+3*y,q2)
   a,b=math.exp(-4*t),math.exp(-6*t)
   i=.3*b-.2*a;v=.3*(a-b)
   self.assertAlmostEqual(1.8*b-1.2*a,6*i)
   self.assertAlmostEqual(-1.8*b+.8*a,-10*i-4*v)
  self.assertIn('[1/6,1/3,-1/2]',self.read(101)['answer']['md'])
  self.assertIn('38降至5',self.read(109)['answer']['md'])
 def test_assets_and_neutral_boundaries(self):
  for n,count in ((91,1),(93,1),(101,1),(109,1)):
   f=self.read(n)['solution']['figures']; self.assertEqual(len(f),count)
   for x in f:
    p=P/x['path']; self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(),x['sha256'])
    with Image.open(p) as im:
     im.load()
     self.assertEqual(im.size,(x['width'],x['height']))
  for n in (99,108):
   q=self.read(n);self.assertTrue(q['quality']['quarantined'])
   self.assertEqual(q['quality']['quarantine_reason'],'source_boundary_only')
   self.assertIsNone(q['source']['url']);self.assertEqual(q['answer']['md'],'仅核来源与题界。')
   self.assertEqual(q['solution']['md'],'不提供技术解答、图或步骤。');self.assertEqual(q['solution']['steps'],[])
