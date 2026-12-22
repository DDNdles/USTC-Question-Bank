"""Exact motion-control grouping, circuit normalization and control boundary checks."""
import cmath
import hashlib
import json
import math
from pathlib import Path
import unittest

ROOT=Path(__file__).resolve().parents[1]
def course(c):
    return {q["id"]:q for q in map(json.loads,(ROOT/'courses'/c/'questions.jsonl').read_text(encoding='utf8').splitlines())}


class TestMotionControlCloseout(unittest.TestCase):
    def test_semantic_figure_ownership(self):
        a=course('010205')
        self.assertEqual(len(a),95)
        n=sum(x['quality']['quarantined'] for x in a.values())
        self.assertEqual(n,37)
        for xid,pid in [('tb-18','tb-16'),('tb-40','tb-36'),('tb-83','tb-81'),('drill-class-06','tb-11')]:
            old=a['010205-'+xid]
            self.assertEqual(old['quality']['overlap_hint'],'010205-'+pid)
            self.assertFalse(a['010205-'+pid]['quality']['quarantined'])
        figures={}
        for q in a.values():
            for section in ('stem','answer','solution'):
                for f in q[section]['figures']:
                    d=ROOT/'courses'/'010205'/f['path']
                    b=hashlib.sha256(d.read_bytes()).hexdigest()
                    if f.get('sha256'):self.assertEqual(f['sha256'],b)
                    figures[f['path']]=b
        self.assertEqual(len(figures),13)
        self.assertEqual(set(figures),{'assets/'+p.name for p in (ROOT/'courses'/'010205'/'assets').iterdir()})

    def test_phase_model_and_proportional_boundary(self):
        a=course('010205')
        z_s=.35+.006j*(100*math.pi)
        z_m=.26j*(100*math.pi)
        z_r=.5/.04+.007j*(100*math.pi)
        z=z_m*z_r/(z_m+z_r)
        v=380/math.sqrt(3)
        i=v/(z_s+z)
        self.assertAlmostEqual(abs(i),16.54622,places=5)
        i_r=i*z/z_r
        torque=9*abs(i_r)**2*(.5/.04)/(100*math.pi)
        self.assertAlmostEqual(torque,90.94639,places=5)
        self.assertIn('90.95',a['010205-tb-49']['answer']['md'])
        self.assertIn('291.12',a['010205-tb-76']['answer']['md'])
        self.assertAlmostEqual(abs(v-1j*10.4*18.4),291.12194,places=5)
        T,tau,kn=.015,.075,533+1/3
        def routh(gain):
            k=gain/10
            return kn*(1+k*tau)*(tau-T*(1+k*tau))-k
        self.assertGreater(routh(369),0)
        self.assertLess(routh(371),0)
        self.assertIn('369.98',a['010205-tb-86']['answer']['md'])

    def test_limited_algebra_rows_remain_only_history(self):
        a=course('001673')
        for suffix in ('08-1-2','10','17','22','23'):
            q=a['001673-izquierdo-td1-ex'+suffix]
            self.assertTrue(q['quality']['quarantined'])
            self.assertIsNone(q['quality']['overlap_hint'])
            self.assertIsNone(q['source']['url'])
            self.assertFalse(q['options'] or q['solution']['steps'])
            self.assertFalse(any(q[k]['figures'] for k in ('stem','answer','solution')))
