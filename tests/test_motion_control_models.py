"""Independently checked textbook model ranges and figure ownership."""
from hashlib import sha256
import json
import math
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1] / 'courses' / '010205'


class TestMotionControlModels(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.q = {q['id']: q for q in map(json.loads, (ROOT/'questions.jsonl').read_text(encoding='utf-8').splitlines())}

    def test_stability_and_steady_state_incompatibility(self):
        ce = (220-12.5*1.5)/1500
        limit = 1500/20*.05/.95
        min_gain = 1.6*12.5/ce/limit-1
        tl, ts, j = .015/1.6, 1/8000, .16/(4*9.80665)
        tm = j*1.6/(ce*60/(2*math.pi))**2
        max_gain = ((tl+ts)*(tm+ts))/(tl*ts)-1
        self.assertAlmostEqual(min_gain, 36.764, places=3)
        self.assertAlmostEqual(max_gain, 32.244, places=3)
        self.assertGreater(min_gain, max_gain)
        self.assertIn('不兼容',self.q['010205-tb-19']['answer']['md'])

    def test_step_models_and_assets(self):
        for k, b, f in [(6.9, True, False),(10.,False,True)]:
            d = math.sqrt(.4*k-1)
            self.assertEqual(math.exp(-math.pi/d)<.10,b)
            self.assertEqual(.2*(math.pi-math.atan(d))/d<.25,f)
        for original, owner in [(33,31),(37,36),(38,36),(39,36)]:
            canonical = self.q[f'010205-tb-{owner:02d}']
            prev = self.q[f'010205-tb-{original:02d}']
            self.assertEqual(prev['quality']['overlap_hint'],canonical['id'])
            self.assertFalse(canonical['quality']['quarantined'])
            self.assertEqual(len(canonical['solution']['figures']),1)
            fg=canonical['solution']['figures'][0]
            self.assertEqual(fg['sha256'],sha256((ROOT/fg['path']).read_bytes()).hexdigest())
        self.assertIn('2.5',self.q['010205-tb-36']['solution']['md'])
        self.assertIn('47.37',self.q['010205-tb-36']['answer']['md'])
