import hashlib,json,unittest
from pathlib import Path
from PIL import Image
D=Path(__file__).resolve().parents[1]/'courses'/'019047'
R={x['id'].removeprefix('019047-'):x for x in map(json.loads,(D/'questions.jsonl').read_text().splitlines())}
class OrganicBAudit(unittest.TestCase):
 def test_scope_and_keys(self):
  self.assertEqual(len(R),193);self.assertEqual(sum(not x['quality']['quarantined'] for x in R.values()),89)
  self.assertEqual(sum(bool(x['quality']['overlap_hint']) for x in R.values() if x['quality']['quarantined']),8)
  for x in R.values():
   keys={o['key'] for o in x['options']}
   if x['type']=='single':self.assertIn(x['answer']['md'],keys)
   elif x['type']=='multi':self.assertLessEqual(set(x['answer']['md']),keys)
 def test_checked_structure(self):
  f=R['exam-2021f-quiz1-05']['solution']['figures'][0];p=D/f['path'];self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(),f['sha256'])
  with Image.open(p) as im:im.load();self.assertEqual(im.size,(f['width'],f['height']))
  w=[6,3,2*3.7,5];self.assertEqual(w.index(max(w)),2);self.assertEqual(round(100*max(w)/sum(w),1),34.6);self.assertIn('34.6%',R['drill-1024-03']['answer']['md'])
 def test_conflicts_and_limits(self):
  self.assertIn('C₁₃H₁₂N₂O',R['exam-2021f-quiz4-14']['answer']['md'])
  self.assertTrue(R['exam-2021f-quiz4-12']['quality']['quarantined'])
  self.assertIn('双直立',R['exam-2021f-m-02']['answer']['md'])
  self.assertIn('3,6-二甲基环己-1,4-二烯',R['drill-1024-13']['answer']['md'])
  self.assertEqual(R['exam-undated-quiz1-sol-07']['quality']['overlap_hint'],'019047-exam-undated-quiz1-sol-06')
