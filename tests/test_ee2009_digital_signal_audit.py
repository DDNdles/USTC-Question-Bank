from pathlib import Path
import cmath
import hashlib
import json
import math
import unittest
from xml.etree import ElementTree as ET

import jsonschema

ROOT = Path(__file__).resolve().parents[1]
COURSE = ROOT / 'courses/EE2009'


class DigitalSignalAudit(unittest.TestCase):
    def setUp(self):
        self.rows = {r['id']: r for r in map(json.loads, (COURSE / 'questions.jsonl').read_text().splitlines())}

    def test_baseline_and_referenced_diagrams(self):
        v = jsonschema.Draft202012Validator(json.loads((ROOT / 'schema/question.schema.json').read_text()))
        files = set()
        for r in self.rows.values():
            v.validate(r)
            for part in [r['stem'], r['answer'], r['solution'], *r['options']]:
                for f in part['figures']:
                    path = COURSE / f['path']
                    files.add(path)
                    self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), f['sha256'])
                    e = ET.parse(path).getroot()
                    self.assertEqual((int(e.attrib['width']), int(e.attrib['height'])), (f['width'], f['height']))
        self.assertEqual(files, set((COURSE / 'assets').glob('*')))
        for year, n in [(2020, 6), (2021, 6), (2023, 8)]:
            for i in range(1, n+1):
                self.assertIn(f'EE2009-exam-{year}f-f-{i:02}', self.rows)

    def test_bandpass_and_short_dft(self):
        answer = self.rows['EE2009-cw-06-02']['answer']['md']
        for s in ['0.02008337', '+1.56101808', '+0.64135154']:
            self.assertIn(s, answer)
        for normalized, lo, hi in [(0.4, -13, -12), (0.45, -3.02, -3), (0.5, -.001, .001), (0.6, -13, -12)]:
            t = cmath.exp(-1j*math.pi*normalized)
            mag = abs(.02008337*(1-t*t)**2/(1+1.56101808*t*t+.64135154*t**4))
            self.assertTrue(lo < 20*math.log10(mag) < hi)
        self.assertIn('不能直接', self.rows['EE2009-cw-04-03']['answer']['md'])
        self.assertIn('W₄', self.rows['EE2009-cw-04-06']['answer']['md'])
