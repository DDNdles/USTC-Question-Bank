import hashlib
import json
import math
import unittest
from pathlib import Path
from PIL import Image
P=Path(__file__).resolve().parents[1]/'courses'/'019165'
R={q['id']:q for q in map(json.loads,(P/'questions.jsonl').read_text().splitlines())}
class GeneralChemistryReview(unittest.TestCase):
 def test_original_scope(self):
  self.assertEqual(len(R),328)
  q=[r for r in R.values() if r['quality']['quarantined']]
  self.assertEqual(sum(bool(r['quality']['overlap_hint']) for r in q),12)
  boundary={f'019165-ex-{number}' for number in ('2.6','2.18','2.19','5.6','5.7','6.8','6.19','7.10','11.8','14.21','15.3','15.24','15.28')}
  self.assertEqual({r['id'] for r in q if r['answer']['md']=='未提供技术答案。'},boundary)
  self.assertTrue(all(R[i]['source']['url'] is None for i in boundary))
  self.assertTrue(R['019165-ex-2.3']['quality']['quarantined'])
  for r in q:
   target=r['quality']['overlap_hint']
   if target:self.assertFalse(R[target]['quality']['quarantined'])
 def test_note_units_and_integration(self):
  molar=.2307*8.314462618*273.15/(101.325*.1000)
  self.assertIn(f'{molar:.2f}',R['019165-notes-02']['answer']['md'])
  work=101.325*(13.33-10)+50.66*(20-13.33)
  self.assertIn(f'{work:.1f}',R['019165-notes-08']['answer']['md'])
  self.assertIn('不能',R['019165-notes-08']['answer']['md'])
 def test_assets_and_factual_distinctions(self):
  fs=[f for r in R.values() for part in ['stem','solution','answer'] for f in r[part]['figures']]
  self.assertEqual(len({f['path'] for f in fs}),9)
  for f in fs:
   img=P/f['path'];self.assertEqual(hashlib.sha256(img.read_bytes()).hexdigest(),f['sha256'])
   with Image.open(img) as im:
    self.assertEqual(im.size,(f['width'],f['height']));im.load()
  self.assertIn('无确定值',R['019165-ex-11.18']['answer']['md'])
  self.assertIn('晶格水',R['019165-ex-15.30']['solution']['md']+R['019165-ex-15.30']['answer']['md'])
  self.assertIn('0.031 mol不足',R['019165-ex-8.20']['answer']['md'])
