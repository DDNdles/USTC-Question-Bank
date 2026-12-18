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
