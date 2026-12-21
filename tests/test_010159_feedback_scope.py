import hashlib
import json
import math
import unittest
from pathlib import Path
from PIL import Image
P=Path(__file__).resolve().parents[1]/'courses'/'010159'

class TestFeedbackBookModels(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.q={q['id']:q for q in map(json.loads,(P/'questions.jsonl').read_text(encoding='utf-8').splitlines())}
 def record(self,n):return self.q[f'010159-tb-{n}']
 def test_original_signal_injections_and_nonunique_gain(self):
  for n,stem,answer in [
   (113,'放大器','K_2/(1+K_1K_2)'),
   (119,'K/(s+10)','(30+4K)/(30+7K)'),
   (120,'100K_1/(s+100)','K_1K_2/(5+K_1K_2)'),
   (127,'稳态','K\\ge49'),
   (129,'机器人夹爪','-A/600'),
   (132,'机床图AP4.3','-7/8'),
   (135,'y-n','-B')
  ]:
   q=self.record(n)
   with self.subTest(n=n):
    self.assertIn(stem,q['stem']['md'])
    self.assertIn(answer,q['answer']['md'])
 def test_stability_and_static_error_not_conflated(self):
  q=self.record(125)
  self.assertIn('无可行',q['answer']['md'])
  a=1+.15*21.21; b=21.21+.15*225
  stable_max=(a*b-.15*225)/a**2
  need=10/math.radians(.1)
  self.assertAlmostEqual(stable_max,11.2133764696878)
  self.assertGreater(need,500*stable_max)
  self.assertIn('1/3<p<3',self.record(116)['answer']['md'])
 def test_diagrams_and_source_only_scope(self):
  for n in (132,134):
   refs=self.record(n)['solution']['figures']
   self.assertEqual(len(refs),1)
   f=refs[0];p=P/f['path'];self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(),f['sha256'])
   with Image.open(p) as im:
    im.load(); self.assertEqual(im.size,(f['width'],f['height']))
  q=self.record(133);self.assertEqual(q['quality']['quarantine_reason'],'source_boundary_only')
  self.assertIsNone(q['source']['url']);self.assertEqual(q['answer']['md'],'仅核来源与题界。')
  self.assertEqual(q['solution']['steps'],[]);self.assertEqual(q['solution']['figures'],[])
