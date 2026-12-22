import hashlib,itertools,json,unittest
from pathlib import Path
from PIL import Image
D=Path(__file__).resolve().parents[1]/'courses'/'019166'
rows=[json.loads(l) for l in (D/'questions.jsonl').read_text().splitlines()]
R={r['id'][7:]:r for r in rows}
class InorganicOneAudit(unittest.TestCase):
 def test_scope_and_sources(self):
  self.assertEqual(len(rows),252);q=[r for r in rows if r['quality']['quarantined']];self.assertEqual(len(q),72)
  only=[r for r in q if r['answer']['md']=='未提供技术答案。'];self.assertEqual(len(only),30)
  self.assertTrue(all(r['source']['url'] is None and '仅核资料范围' in r['answer']['origin_detail'] for r in only))
  self.assertEqual(sum(bool(r['quality']['overlap_hint']) for r in q),21)
  for r in rows:
   if r['type']=='single':self.assertIn(r['answer']['md'],{a['key'] for a in r['options']})
   if r['source']['batch']=='ino_exams':self.assertEqual(r['source']['kind'],'notes')
  for k in range(31,41):self.assertTrue(R['bank-past-%02d'%k]['quality']['quarantined'])
 def test_structure_figure(self):
  r=R['drill-tut1-08'];f=r['stem']['figures'][0];p=D/f['path'];self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(),f['sha256'])
  with Image.open(p) as im:self.assertEqual(im.size,(f['width'],f['height']));im.load()
  self.assertIn('ONO₂',f['alt']);self.assertIn('不能证明',r['answer']['md'])
 def test_counting_and_key_mismatches(self):
  ks=set()
  for pos in itertools.combinations(range(8),4):
   ks.add(min(tuple(sorted((a+t*i)%8 for i in pos)) for a in range(8) for t in [-1,1]))
  self.assertEqual(len(ks),8);self.assertEqual(R['bank-past-54']['answer']['md'],'D')
  for j,key in [(1,'B'),(4,'C'),(11,'C'),(16,'C'),(18,'C'),(19,'B')]:self.assertEqual(R['exam-mock-sim-%02d'%j]['answer']['md'],key)
  self.assertEqual(R['bank-past-17']['answer']['md'],'A');self.assertTrue(R['bank-past-53']['quality']['quarantined'])
