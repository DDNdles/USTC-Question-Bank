import hashlib,json,unittest
from pathlib import Path
from PIL import Image
D=Path(__file__).resolve().parents[1]/'courses'/'019012'
R={x['id'].removeprefix('019012-'):x for x in map(json.loads,(D/'questions.jsonl').read_text().splitlines())}
class OrganicA2Audit(unittest.TestCase):
 def test_scope(self):
  self.assertEqual(len(R),99)
  self.assertEqual(sum(not x['quality']['quarantined'] for x in R.values()),56)
  self.assertEqual([k for k,x in R.items() if '未认证原技术答案' in (x['quality']['note'] or '')],['exam-2017s-f-13'])
  for n in range(1,11):self.assertTrue(R['exam-2019s-quiz-%02d'%n]['quality']['quarantined'])
  for x in R.values():
   if x['type']=='single':self.assertIn(x['answer']['md'],[o['key'] for o in x['options']])
 def test_all_figures(self):
  fs=[f for x in R.values() for o in [x['stem'],x['answer'],x['solution'],*x['options']] for f in o.get('figures',[])]
  self.assertEqual({f['path'] for f in fs},{p.relative_to(D).as_posix() for p in (D/'assets').glob('*.webp')});self.assertEqual(len(fs),20)
  for f in fs:
   p=D/f['path'];self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(),f['sha256'])
   with Image.open(p) as im:im.load();self.assertEqual(im.size,(f['width'],f['height']))
 def test_independent_constraints(self):
  self.assertIn('C₄H₆',R['drill-tut23-35']['answer']['md']);self.assertIn('E/Z不能',R['drill-tut23-35']['answer']['md'])
  self.assertIn('热4n顺旋',R['drill-tut23-17']['solution']['md']);self.assertTrue(R['drill-tut23-17']['quality']['quarantined'])
  self.assertIn('3-甲基戊二腈',R['exam-2017s-f2-11']['answer']['md'])
  self.assertEqual(8*12+13+14+16,139);self.assertIn('8-氧代辛腈',R['exam-2019s-quiz-14']['answer']['md'])
