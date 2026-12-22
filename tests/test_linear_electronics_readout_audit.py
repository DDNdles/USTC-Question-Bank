"""Independent checks of the last two chapter's corrections and figure evidence."""
import hashlib
import json
import math
from pathlib import Path
import unittest
from xml.etree import ElementTree

from PIL import Image

COURSE = Path(__file__).resolve().parents[1] / 'courses' / '023181'


class LinearElectronicsReadoutAudit(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = {q['id'].removeprefix('023181-tb-'): q for q in map(json.loads, (COURSE / 'questions.jsonl').read_text(encoding='utf8').splitlines())}

    def test_rectifier_exact_with_reservoir(self):
        def rect(period, rc):
            a = 2 * math.pi * rc
            end = math.pi / 2 + math.atan(1 / a)
            lo, hi = 0, math.pi / 2
            for _ in range(54):
                x = (lo + hi) / 2
                if math.sin(x) > math.sin(end) * math.exp(-(period + x - end) / a):
                    hi = x
                else:
                    lo = x
            return (math.cos(x) - math.cos(end) + a * (math.sin(end) - math.sin(x))) / period
        self.assertAlmostEqual(rect(math.pi, 2) * 30 * math.sqrt(2), 38.7982016138, places=8)
        self.assertGreater(rect(2*math.pi, 3) * 10 * math.sqrt(2), 12)
        self.assertIn('-36', self.rows['ex-9.3.2']['answer']['md'])
        self.assertIn('−38.80 V', self.rows['ex-9.3.2']['solution']['md'])
        self.assertIn('不能唯一判定', self.rows['ex-9.3.3']['answer']['md'])
        self.assertAlmostEqual(0.14 * (27.5 - 7.5 - 0.7), 2.702)
        self.assertIn(r'2.70\ \mathrm W', self.rows['hw-9.13']['answer']['md'])

    def test_loaded_integrator_and_readout_bandpass(self):
        loaded = 1 / (1 + 1)
        self.assertAlmostEqual(loaded / (1 + loaded), 1/3)
        self.assertIn('R_6\\parallel R_7', self.rows['hw-10.1']['solution']['md'])
        center = math.sqrt((1/76800 + 1/11000) / 167000) / (2*math.pi*1e-8)
        oscillator = 1/(2*math.pi*39200*1e-8)
        self.assertAlmostEqual(center, 397.038116017)
        self.assertAlmostEqual(oscillator, 406.007507887)
        self.assertIn('397.0', self.rows['hw-10.5']['solution']['md'])
        self.assertIn('1.2', self.rows['hw-10.2']['solution']['md'])
        self.assertIn('-j', self.rows['hw-10.5']['solution']['md'])

    def test_quarantine_does_not_pass_as_an_original_schematic(self):
        parent = self.rows['hw-10.8']
        self.assertTrue(parent['quality']['quarantined'])
        self.assertIsNone(parent['quality']['overlap_hint'])
        self.assertIn('右侧', parent['quality']['quarantine_reason'])
        self.assertIn('下侧', parent['quality']['quarantine_reason'])
        for k in ('hw-10.9', 'hw-10.10'):
            self.assertTrue(self.rows[k]['quality']['quarantined'])
            self.assertIsNone(self.rows[k]['quality']['overlap_hint'])
            self.assertEqual(self.rows[k]['quality']['quarantine_reason'], parent['quality']['quarantine_reason'])
        self.assertIn('16.875', self.rows['hw-10.9']['solution']['md'])
        self.assertIn('远端', self.rows['hw-10.10']['solution']['md'])
        seen = set()
        for q in self.rows.values():
            for part in (q['stem'], q['answer'], q['solution'], *q['options']):
                seen.update(f['path'] for f in part['figures'])
        orphan = {p.relative_to(COURSE).as_posix() for p in (COURSE / 'assets').glob('023181-tb-*.webp')} - seen
        self.assertEqual(orphan, set())
        for k in ('hw-9.6','hw-9.8','hw-9.20','hw-10.2','hw-10.5'):
            for f in self.rows[k]['solution']['figures']:
                p = COURSE/f['path']
                self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(), f['sha256'])
                if p.suffix == '.svg':
                    root = ElementTree.parse(p).getroot()
                    dims = int(root.get('width')), int(root.get('height'))
                else:
                    with Image.open(p) as im:
                        im.load()
                        dims = im.size
                self.assertEqual(dims, (f['width'], f['height']))
