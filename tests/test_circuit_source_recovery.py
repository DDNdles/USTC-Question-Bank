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

    def test_2020_restored_original_context_and_port_equivalence(self):
        from fractions import Fraction as F
        from math import pi, log, exp
        root=Path(__file__).resolve().parents[1]/'courses'/'210045'
        prefix='210045-exam-2020s-f-'
        q={r['id'][-2:]:r for r in map(json.loads,(root/'questions.jsonl').read_bytes().splitlines()) if r['id'].startswith(prefix)}
        self.assertEqual(len(q),15)
        aliases={'09':'08','11':'10','12':'10','14':'13'}
        for n,r in q.items():
            self.assertEqual(r['source']['term'],'2019-2020-1')
            self.assertEqual(len(r['stem']['figures']),int(n not in aliases))
            self.assertEqual(len(r['solution']['figures']),int(n in ('08','10','15')))
            if n in aliases:
                self.assertTrue(r['quality']['quarantined'])
                self.assertEqual(r['quality']['overlap_hint'],prefix+aliases[n])
            for f in r['stem']['figures']+r['solution']['figures']:
                self.assertEqual(f['sha256'],hashlib.sha256((root/f['path']).read_bytes()).hexdigest())
        self.assertIn('（1）画出闭合后的复频域模型',q['15']['stem']['md'])
        for J in (0,0.25,1j,2-1j):
            i=(6+6*J)/(12+10j)
            x=6-(6+10j)*i
            self.assertAlmostEqual(abs((x+5j*i+5j*J)-(3-(3-5j)*J)),0)
        self.assertAlmostEqual((10-15*exp(-8*log(1.5)/8)),0)
        self.assertAlmostEqual((100*pi)**2*0.5/(5000*pi**2),1.)
        for s in map(F,(1,2,5,10)):
            I=F(9,16)/s+F(3,40)/(s+2)-F(3,80)/(s+4)
            V=F(2,3)*(1+s)*I-F(2,5)
            self.assertEqual(V-1/s+I+V/(6+2*s),0)

    def test_2021_coupled_coil_and_phasor_models(self):
        from fractions import Fraction as F
        root=Path(__file__).resolve().parents[1]/'courses'/'210045'
        prefix='210045-exam-2021s-f-'
        q={r['id'][-2:]:r for r in map(json.loads,(root/'questions.jsonl').read_bytes().splitlines()) if r['id'].startswith(prefix)}
        self.assertEqual(len(q),15)
        aliases={'09':'08','11':'10','13':'12','15':'14'}
        for n,r in q.items():
            self.assertEqual(r['source']['term'],'2020-2021-1')
            self.assertEqual(len(r['stem']['figures']),int(n not in aliases))
            self.assertEqual(len(r['solution']['figures']),int(n in ('08','12')))
            if n in aliases:
                self.assertTrue(r['quality']['quarantined'])
                self.assertEqual(r['quality']['overlap_hint'],prefix+aliases[n])
            for f in r['stem']['figures']+r['solution']['figures']:
                self.assertEqual(f['sha256'],hashlib.sha256((root/f['path']).read_bytes()).hexdigest())
        self.assertEqual(F(1,2)*F(1,10)*36+F(1,2)*F(2,5)*16+F(3,20)*24,F(43,5))
        v=10-20j
        I=(v-0.4*(25-v))/(4j)
        self.assertAlmostEqual(abs(I-(-7-1j)),0)
        self.assertAlmostEqual(abs((25-v)/5-0.5j*v-I),0)
        s=2j
        H=(1-s)/(4*s*s+4*s+2.5)
        c=(1+2*s)*H/(1-s)
        self.assertAlmostEqual(abs((1.5+2*s)*c+H-1),0)
        self.assertAlmostEqual(abs((c-H)/(2*s)-H-0.5*c),0)

    def test_2022_restored_whole_question_and_unfixed_transfer_orientation(self):
        from fractions import Fraction as F
        root=Path(__file__).resolve().parents[1]/'courses'/'210045'
        prefix='210045-exam-2022s-f-'
        q={r['id'][len(prefix):]:r for r in map(json.loads,(root/'questions.jsonl').read_bytes().splitlines()) if r['id'].startswith(prefix)}
        self.assertEqual(set(q),{f'{i:02}' for i in range(1,15)}|{'restored-ii1'})
        aliases={'10':'09','12':'11','14':'13'}
        for n,r in q.items():
            self.assertEqual(len(r['stem']['figures']),int(n not in aliases))
            self.assertEqual(len(r['solution']['figures']),int(n in ('08','09','11')))
            if n in aliases:self.assertEqual(r['quality']['overlap_hint'],prefix+aliases[n])
            for f in r['stem']['figures']+r['solution']['figures']:
                self.assertEqual(f['sha256'],hashlib.sha256((root/f['path']).read_bytes()).hexdigest())
        self.assertIn('14 W',q['restored-ii1']['answer']['md'])
        self.assertIn('3.2',q['09']['answer']['md'])
        self.assertIn(r'\pm1',q['13']['answer']['md'])
        self.assertEqual(q['13']['answer']['origin'],'ai')
        for sg in [-1,1]:
            for R in map(F,(0,1,5,20,100)):
                i2=-F(sg*8)/(R+10)
                self.assertEqual(F(8)+sg*8*i2,8-F(64)/(R+10))
            for s in map(F,(1,2,5,10)):
                # Current source 2 A from time 0, output 2 H and zero initial current.
                il=F(sg*16)/(s*(2*s+10))
                self.assertEqual(2*s*il,F(16*sg)/s-10*il)
        for s in map(F,(1,2,5,10)):
            U=16/(s+2)-4/(s+5)
            il=4/(s+2)-4/(s+5)
            self.assertEqual(U/4+s*U/4+il,3)
            self.assertEqual(U,(s+6)*il)

    def test_2023_reciprocity_and_nonreciprocal_pi_are_distinct(self):
        from fractions import Fraction as F
        root=Path(__file__).resolve().parents[1]/'courses'/'210045'
        tag='210045-exam-2023s-f-'
        q={r['id'][len(tag):]:r for r in map(json.loads,(root/'questions.jsonl').read_bytes().splitlines()) if r['id'].startswith(tag)}
        self.assertEqual(set(q),{f'{i:02}' for i in range(1,13)}|{'restored-ii2'})
        self.assertTrue(q['10']['quality']['quarantined'])
        self.assertEqual(q['10']['quality']['overlap_hint'],tag+'09')
        self.assertIn('4+3',q['restored-ii2']['answer']['md'])
        self.assertEqual(F(3,2)*4-F(1,2)*2,5)
        for u1,u2 in [(1,0),(0,1),(2,3),(-2,1)]:
            x=-F(1,2)*u1+F(5,18)*(u1-u2)
            y=-F(1,9)*u2+F(5,18)*(u2-u1)+F(11,18)*u1
            self.assertEqual(3*x+5*y,u1)
            self.assertEqual(-6*x-4*y,u2)
        for n,r in q.items():
            self.assertEqual(len(r['stem']['figures']),int(n!='10'))
            for f in r['stem']['figures']+r['solution']['figures']:
                self.assertEqual(f['sha256'],hashlib.sha256((root/f['path']).read_bytes()).hexdigest())

    def test_2024_recovered_resonance_and_ideal_switch_jump(self):
        from fractions import Fraction as F
        from math import sqrt,hypot
        root=Path(__file__).resolve().parents[1]/'courses'/'210045'
        prefix='210045-exam-2024s-f-'
        q={r['id'][len(prefix):]:r for r in map(json.loads,(root/'questions.jsonl').read_bytes().splitlines()) if r['id'].startswith(prefix)}
        self.assertEqual(set(q),{f'{i:02}' for i in range(1,14)}|{'restored-i3'})
        self.assertIn('10^4',q['restored-i3']['answer']['md'])
        self.assertIn('125',q['07']['answer']['md'])
        al={'08':'07','10':'09','11':'09'}
        for k,r in q.items():
            self.assertEqual(len(r['stem']['figures']),int(k not in al))
            if k in al:self.assertEqual(r['quality']['overlap_hint'],prefix+al[k])
            for f in r['stem']['figures']+r['solution']['figures']:
                self.assertEqual(f['sha256'],hashlib.sha256((root/f['path']).read_bytes()).hexdigest())
        i,u=F(25,4),F(125)
        self.assertEqual(4*i+u/5,50)
        self.assertEqual(-i/5+u/20,5)
        for w in ((sqrt(17)-1)/2,(sqrt(17)+1)/2):
            self.assertAlmostEqual(3*w/hypot(4-w*w,w),3/sqrt(2))
        for s in map(F,(1,2,5,10)):
            U1=4/s+F(1,2)/(s+F(1,4))
            U2=U1-6/s
            I1=2*s*U1-6
            I2=2*s*U2
            self.assertEqual((U1-6/s)/3+U1/3+U2/3+I1+I2,0)
            self.assertEqual(I1,3-F(1,4)/(s+F(1,4)))

    def test_2025_transformed_energy_and_complete_circuit_course(self):
        from fractions import Fraction as F
        root=Path(__file__).resolve().parents[1]/'courses'/'210045'
        rows=[json.loads(l) for l in (root/'questions.jsonl').read_bytes().splitlines()]
        index={q['id']:q for q in rows}
        self.assertEqual(len(rows),len(index))
        p='210045-exam-2025s-f-'
        self.assertIn('25/7',index[p+'11']['answer']['md'])
        self.assertEqual(index[p+'01']['answer']['origin'],'ai')
        for s in map(F,(1,2,5,10)):
            I=F(150,7)/((s+4)*(s+6))
            B=4*I
            il=-I-s*B/40
            self.assertEqual(F(5,3)*s*il+F(25,7),B)
        for u in (0,2,10,-3):
            # The short-circuit current is +1 A in the external top-to-bottom reference.
            self.assertEqual(F(1)-F(u,2),-(F(4)+F(u,3)+F(u-30,6)))
        expected=set()
        for q in rows:
            if q['quality']['quarantined'] and q['quality']['overlap_hint']:
                self.assertFalse(index[q['quality']['overlap_hint']]['quality']['quarantined'])
            for slot in ('stem','solution','answer'):
                for f in q[slot]['figures']:
                    self.assertEqual(f['sha256'],hashlib.sha256((root/f['path']).read_bytes()).hexdigest())
                    expected.add(f['path'])
        self.assertEqual(expected,{x.relative_to(root).as_posix() for x in (root/'assets').iterdir() if x.is_file()})
