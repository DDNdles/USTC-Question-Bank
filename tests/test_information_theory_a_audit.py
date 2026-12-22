"""Numerical and scope regressions for the 006125 audit."""
import json
import math
from pathlib import Path
import unittest

ROOT=Path(__file__).resolve().parents[1]
def rows(code):
    return {r['id']:r for r in map(json.loads,(ROOT/'courses'/code/'questions.jsonl').read_text(encoding='utf8').splitlines())}

class TestInformationTheoryA(unittest.TestCase):
    def test_scope_and_source_grouping(self):
        bank=rows('006125')
        self.assertEqual(len(bank),98)
        self.assertEqual(sum(q['quality']['quarantined'] for q in bank.values()),4)
        for old, canon in [('01b','01a'),('01c','01a'),('01d','01a'),('04b','04a')]:
            a=bank['006125-exam-2026s-f-'+old]
            b=bank['006125-exam-2026s-f-'+canon]
            self.assertEqual(a['quality']['overlap_hint'],b['id'])
            self.assertTrue(a['quality']['quarantined'])
            self.assertFalse(b['quality']['quarantined'])
        self.assertTrue(all(q['answer']['origin']!='official' for q in bank.values()))

    def test_capacity_bound_and_singleton_exception(self):
        bank=rows('006125')
        W=[(1.,0.,0.),(.5,.5,0.),(0.,.5,.5),(0.,0.,1.)]
        a=(7/18,1/9,1/9,7/18)
        r=[sum(a[i]*W[i][j] for i in range(4)) for j in range(3)]
        for wi in W:
            d=sum(p*math.log2(p/s) for p,s in zip(wi,r) if p)
            self.assertAlmostEqual(d,math.log2(9/4))
        self.assertIn('9/4',bank['006125-exam-2026s-f-04a']['answer']['md'])
        self.assertIn('单字母',bank['006125-notes-l05-04']['answer']['md'])
        self.assertIn('正联合概率',bank['006125-notes-l03-23']['answer']['md'])
        self.assertIn('不保证严格等号',bank['006125-exam-2026s-f-05']['answer']['md'])

    def test_capacity_input_measures_include_atoms(self):
        bank=rows('006125')
        for suffix in ('01','05'):
            q=bank['006125-notes-l08-'+suffix]
            self.assertIn('P_X',q['stem']['md'])
            self.assertNotIn('max_{f_X',q['stem']['md'])
        self.assertIn('支持',bank['006125-notes-l05-01']['answer']['md'])
