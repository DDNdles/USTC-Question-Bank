import json,re,itertools,random
from pathlib import Path
rows={r['id']:r for r in map(json.loads,(Path(__file__).resolve().parents[1]/'courses/CS1002A/questions.jsonl').read_text().splitlines())}
def value(t):return int(t[1:],16 if t.startswith('x') else 10)
def code(which):
 src=rows['CS1002A-'+which]['answer']['md'].split(chr(96)*3+'asm\n')[1].split(chr(96)*3)[0]
 labels={};ops={};data={};pc=0;valid='ADD AND NOT LD LDI ST STI LDR STR JSR RET HALT'.split()
 for line in src.splitlines():
  v=line.split(';')[0].strip().replace(',',' ').split()
  if not v:continue
  op=v[0].upper()
  if not(op in valid or op.startswith('BR') or op.startswith('.')):labels[op]=pc;v=v[1:]
  if not v:continue
  op=v[0].upper()
  if op=='.ORIG':pc=value(v[1]);continue
  if op=='.END':break
  if op=='.FILL':data[pc]=value(v[1])&65535
  elif op=='.BLKW':pc+=int(v[1].lstrip('#'));continue
  elif op in valid or op.startswith('BR'):ops[pc]=(op,v[1:])
  else:raise ValueError(op)
  pc+=1
 return labels,ops,data
def run(c,inputs=None,regs=None,maxsteps=450000):
 labels,ops,d=c;m=dict(d);m.update(inputs or {});r=(regs or [0]*8)[:];pc=0x3000;cc='Z'
 for _ in range(maxsteps):
  op,v=ops[pc];pc+=1
  if op=='HALT':return m,r
  if op=='RET':pc=r[7];continue
  if op=='JSR':r[7]=pc;pc=labels[v[0].upper()];continue
  if op.startswith('BR'):
   if not op[2:] or cc in op[2:]:pc=labels[v[0].upper()]
   continue
  a=int(v[0][1:]);lr=lambda x:r[int(x[1:])];addr=lambda x:labels[x.upper()]
  if op in ['ST','STI']:ad=addr(v[1]);m[m[ad] if op=='STI' else ad]=r[a];continue
  if op=='STR':m[(lr(v[1])+value(v[2]))&65535]=r[a];continue
  if op in ['ADD','AND']:
   b=lr(v[2]) if v[2].startswith('R') else value(v[2]);n=lr(v[1])+b if op=='ADD' else lr(v[1])&b
  elif op=='NOT':n=~lr(v[1])
  elif op=='LDR':n=m[(lr(v[1])+value(v[2]))&65535]
  elif op in ['LD','LDI']:ad=addr(v[1]);n=m[m[ad]] if op=='LDI' else m[ad]
  else:raise AssertionError(op)
  r[a]=n&65535;cc='Z' if not r[a] else 'N' if r[a]>>15 else 'P'
 raise AssertionError('step limit')
def verify_lab_routines():
 a,b,c,d,mul,fib=map(code,['lab-ic-01','lab-ic-02','lab-ic-03','lab-ic-04','lab-lcs21-01','lab-lcs21-02'])
 for a0,b0 in [(13,3),(167,6),(32767,15),(1,1)]:
  assert run(a,{0x3100:a0,0x3101:b0})[0][0x3102]==(a0&((1<<b0)-1)).bit_count()
 for n,p,q in [(0,4,10),(2,4,10),(100,256,123),(200,512,456),(300,1024,789),(1024,32,11)]:
  x=y=1
  for _ in range(2,n+1):x,y=y,x%p+y%q
  assert run(b,{0x3100:p,0x3101:q,0x3102:n})[0][0x3103]==y
 for s in ['a','aabbbc','aaaAAAaa','XY'*50]:
  inputs={0x3100:len(s),**{0x3101+i:ord(t) for i,t in enumerate(s)}}
  assert run(c,inputs)[0][0x3050]==max(len(list(group)) for _,group in itertools.groupby(s))
 rng=random.Random(427);tests=[list(range(70,86)),list(range(100,84,-1))]+[rng.sample(range(101),16) for i in range(20)]
 for ss in tests:
  mem,_=run(d,{0x4000+i:v for i,v in enumerate(ss)});ss=sorted(ss);aa=sum(t>=85 for t in ss[-4:]);bb=sum(t>=75 for t in ss[-8:])-aa
  assert [mem[0x5000+i] for i in range(16)]==ss and (mem[0x5100],mem[0x5101])==(aa,bb)
 for x,y in itertools.product([0,1,2,0x7fff,0x8000,0xffff],repeat=2):assert run(mul,regs=[x,y,0,0,0,0,0,0])[1][7]==(x*y)&65535
 seq=[1,1,2]
 for n in range(3,16385):seq.append((seq[-1]+2*seq[-3])%1024)
 for n in [1,2,3,4,256,16384]:assert run(fib,regs=[n,0,0,0,0,0,0,0])[1][7]==seq[n]
import unittest
class TestICSReferencePrograms(unittest.TestCase):
 def test_six_safe_routines(self):
  verify_lab_routines()
 def test_sources_and_boundaries(self):
  self.assertEqual(len(rows),353)
  self.assertIn('作业二',rows['CS1002A-hw1-16']['source']['ref'])
  self.assertIn('2048',rows['CS1002A-hw1-17']['answer']['md'])
  self.assertIn('65504',rows['CS1002A-exam-2022f-m-04']['answer']['md'])
  self.assertIn('x3084',rows['CS1002A-exam-2020f-m-16']['answer']['md'])
  for key in ['ucd-hw2-11','ucd-hw6-05','ucd-hw7-06','exam-2020f-m-04','tb-13','lab-lcs21-03']:
   self.assertTrue(rows['CS1002A-'+key]['quality']['quarantined'])
  for r in rows.values():
   self.assertNotIn('/4886/',str(r['source']['url']))
   if r['quality']['quarantined'] and r['quality']['overlap_hint']:
    self.assertIn(r['quality']['overlap_hint'],rows)
 def test_exact_image_files(self):
  from PIL import Image
  import hashlib
  root=Path(__file__).resolve().parents[1]/'courses/CS1002A';refs={}
  for r in rows.values():
   for col in ('stem','answer','solution'):
    for f in r[col]['figures']:
     pa=root/f['path']
     if pa not in refs:
      with Image.open(pa) as im:
       im.load()
       refs[pa]=(im.width,im.height,hashlib.sha256(pa.read_bytes()).hexdigest())
     self.assertEqual(refs[pa],(f['width'],f['height'],f['sha256']))
  self.assertEqual(set(refs),set((root/'assets').glob('*.webp')))
if __name__=='__main__':unittest.main()
