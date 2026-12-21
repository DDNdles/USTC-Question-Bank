import json
import math
import unittest
from pathlib import Path

class ChemistryB(unittest.TestCase):
    def test_source_boundaries_and_choices(self):
        d=Path(__file__).resolve().parents[1]/'courses'/'019163'
        rs=list(map(json.loads,(d/'questions.jsonl').read_text().splitlines()))
        rows={r['id']:r for r in rs}
        self.assertEqual(len(rows),86)
        self.assertEqual(sum(not r['quality']['quarantined'] for r in rs),65)
        self.assertEqual(sum(bool(r['quality']['overlap_hint']) for r in rs),15)
        for r in rs:
            if r['type']=='single':
                self.assertIn(r['answer']['md'],[o['key'] for o in r['options']])
            t=r['quality']['overlap_hint']
            if t:
                self.assertFalse(rows[t]['quality']['quarantined'])
            self.assertTrue(r['source']['url'])
        self.assertEqual(rows['019163-drill-tut4-01']['type'],'solve')
        self.assertIn('Z 可以是气体',rows['019163-drill-tut4-01']['answer']['md'])
        self.assertEqual(rows['019163-sol-c1014-07']['quality']['overlap_hint'],'019163-sol-c1014-05')
        for r in rs:
            for part in ('stem','solution','answer'):
                self.assertFalse(r[part]['figures'])

    def test_transformed_redox_constants(self):
        d=Path(__file__).resolve().parents[1]/'courses'/'019163'
        row=next(r for r in map(json.loads,(d/'questions.jsonl').read_text().splitlines()) if r['id']=='019163-sol-c1014-09')
        K=10**(2*(.163+.320)/.05916)
        self.assertAlmostEqual(math.log10(K*1e-7),math.log10(2.1e9),places=1)
        self.assertAlmostEqual(math.log10(K*1e-14),math.log10(2.1e2),places=1)
        self.assertIn('2.1×10⁹',row['answer']['md'])
        self.assertIn('2.1×10²',row['answer']['md'])
