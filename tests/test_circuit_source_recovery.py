import cmath
import hashlib
import json
import math
from pathlib import Path
import unittest

class CircuitSourceRecovery(unittest.TestCase):
    def test_circuit_reference_and_port_sensitivity(self):
        root=Path('courses/210045')
        q={r['id']:r for r in map(json.loads,(root/'questions.jsonl').read_text(encoding='utf8').splitlines())}
        base='210045-exam-2016s-f-'
        for n,head in [('09','08'),('11','10'),('14','13')]:
            self.assertTrue(q[base+n]['quality']['quarantined'])
            self.assertEqual(q[base+n]['quality']['overlap_hint'],base+head)
        for n in ('05','06','08','10'):
            obj=q[base+n]
            f=obj['solution']['figures'][0] if n=='10' else obj['stem']['figures'][0]
            self.assertEqual(f['sha256'],hashlib.sha256((root/f['path']).read_bytes()).hexdigest())
        f=lambda x: abs(1/(3+1j*(x-1/x)))
        for x in ((math.sqrt(13)-3)/2,(math.sqrt(13)+3)/2):
            self.assertAlmostEqual(f(x),f(1)/math.sqrt(2))
        u=8*36/(36+4)
        self.assertAlmostEqual(1+u/8,1.9)
        self.assertAlmostEqual(abs(3/((1.5+3j)*(3+3j))),math.sqrt(10)/15)

    def test_2017_phasor_and_both_power_factor_signs(self):
        q=220*(10*math.sqrt(3)-6)
        p=3960
        target=p*math.tan(math.acos(.92))
        c = [(q-s*target)/(2*math.pi*50*220**2) for s in (1,-1)]
        self.assertAlmostEqual(c[0]*1e6,52.85,places=2)
        self.assertAlmostEqual(c[1]*1e6,274.74,places=2)
        for cap in c:
            q2=q-2*math.pi*50*220**2*cap
            self.assertAlmostEqual(p/math.hypot(p,q2),.92)
        i1,i2,i3=1.9+.3j,.1-.3j,1.8+.6j
        self.assertAlmostEqual(abs((24-4*i1)-(16+4*i2)),0)
        self.assertAlmostEqual(abs((24-4*i1)-(8*i1-2j*i3)),0)
        self.assertAlmostEqual(abs(i1-i2-i3),0)
        root=Path('courses/210045')
        m={r['id']:r for r in map(json.loads,(root/'questions.jsonl').read_text(encoding='utf8').splitlines())}
        self.assertIn('274.74',m['210045-exam-2017s-f-10']['answer']['md'])
        for n,k in [('05','stem'),('06','stem'),('08','solution'),('10','stem'),('13','solution')]:
            f=m['210045-exam-2017s-f-'+n][k]['figures'][0]
            self.assertEqual(f['sha256'], hashlib.sha256((root/f['path']).read_bytes()).hexdigest())

    def test_2018_restored_circuits_and_initial_value_transforms(self):
        root=Path('courses/210045')
        m={r['id']:r for r in map(json.loads,(root/'questions.jsonl').read_text(encoding='utf8').splitlines())}
        base='210045-exam-2018s-f-'
        for n,k in (('08','07'),('11','10'),('12','10'),('15','14')):
            self.assertTrue(m[base+n]['quality']['quarantined'])
            self.assertEqual(m[base+n]['quality']['overlap_hint'],base+k)
        for s in (1.,2.,5.,10.):
            u=1/s-15/(4*(s+2))+15/(4*(s+3))
            self.assertAlmostEqual((u-1/s-5/24)/(5*s/6)+(u-1/s)/2+u/4+(s*u-1)/5+(u+2/s)/4,0.)
        self.assertAlmostEqual((12**-1+4**-1+3**-1+6**-1)**-1,1.2)
        for n in ('01','02','03','04','05','06','07','09','13'):
            f=m[base+n]['stem']['figures'][0]
            self.assertEqual(f['sha256'],hashlib.sha256((root/f['path']).read_bytes()).hexdigest())


    def test_2019_first_semester_complete_figures_and_transients(self):
        import hashlib, json
        from fractions import Fraction as F
        root=Path(__file__).resolve().parents[1]/'courses'/'210045'
        p='210045-exam-2019s-f-'
        q={r['id'][len(p):]:r for r in map(json.loads,(root/'questions.jsonl').read_text(encoding='utf8').splitlines()) if r['id'].startswith(p)}
        self.assertEqual(set(q),{f'{i:02}' for i in range(1,15)})
        parents={'09':'08','12':'11','14':'13'}
        for k,r in q.items():
            self.assertEqual(r['source']['term'],'2018-2019-1')
            if k in parents:
                self.assertTrue(r['quality']['quarantined'])
                self.assertEqual(r['quality']['overlap_hint'],p+parents[k])
                self.assertFalse(r['stem']['figures'])
                continue
            self.assertFalse(r['quality']['quarantined'])
            self.assertEqual(len(r['stem']['figures']),1)
            self.assertNotIn('steps',r)
            self.assertTrue(r['solution']['steps'])
            self.assertFalse(r['answer']['figures'])
            self.assertEqual(len(r['solution']['figures']),int(k in ('08','11')))
            for f in r['stem']['figures']+r['solution']['figures']:
                self.assertEqual(hashlib.sha256((root/f['path']).read_bytes()).hexdigest(),f['sha256'])
        b=(-16-8j)/5;c=(-12+4j)/5;d=(-4-12j)/5
        ic=b/(-2j)
        for t in [d-c-2*ic,(d-8)/2+(c-b)/2+4,(b-8)/(4j)+(b-c)/2+ic]:
            self.assertAlmostEqual(abs(t),0)
        for s in map(F,(1,2,5,10)):
            I=-2/s+12/(s+2)-8/(s+3)
            V=(s+4)*I-2+12/s
            self.assertEqual(V/2+(s*V-20)/2+I,0)
        self.assertIn(r'-2+12e^{-2t}-8e^{-3t}',q['11']['answer']['md'])
