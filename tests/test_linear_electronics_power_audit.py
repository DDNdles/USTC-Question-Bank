"""Power-amplifier topology, limiting assumptions and solution artwork checks."""
import hashlib
import json
import math
import unittest
from pathlib import Path
from xml.etree import ElementTree as ET

COURSE = Path(__file__).resolve().parents[1] / 'courses' / '023181'


class PowerAmplifierAudit(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = {q['id'].removeprefix('023181-tb-'): q for q in map(json.loads, (COURSE / 'questions.jsonl').read_text(encoding='utf8').splitlines())}

    def test_fault_peak_and_cycle_are_not_interchangeable(self):
        r, v, sat = 0.5, 15, 2
        ipk = (v - sat) / r
        self.assertEqual(ipk, 26)
        self.assertAlmostEqual(v*v/(4*r), 112.5)
        best = 2*v/(math.pi*r)
        self.assertLess(best, ipk)
        n = 32768
        samples = (max(0, best*math.sin(2*math.pi*j/n)) for j in range(n))
        heat = sum(i*(v-r*i) for i in samples)/n
        self.assertAlmostEqual(heat, 450/math.pi**2, places=5)
        answer = self.rows['hw-8.10']['solution']['md']
        for s in ('26 A', '45.59 W', '112.5 W'):
            self.assertIn(s, answer)
        self.assertIsNone(self.rows['hw-8.10']['quality']['overlap_hint'])
        self.assertIn('1.53', self.rows['hw-8.9']['answer']['md'])

    def test_distinguishes_rail_swing_and_models(self):
        q = self.rows['ex-8.3.6']
        self.assertIn('25', q['answer']['md'])
        self.assertAlmostEqual(20**2/(2*8), 25)
        q = self.rows['hw-8.18']['answer']['md']
        self.assertIn('双电源接法不能由所给单路', q)
        q = self.rows['hw-8.17']
        self.assertIn('TDA1551', q['quality']['note'])
        self.assertIn('差动', self.rows['hw-8.16']['solution']['md'])
        self.assertIn('未重跑 Multisim', self.rows['hw-8.19']['answer']['md'])
        self.assertIn('2 W', self.rows['hw-8.14']['solution']['md'])

    def test_feedback_schematics_and_grouped_history(self):
        values = {
            'ex-8.3.5': '36 V', 'hw-8.3': '14.3',
            'hw-8.4': '24.5 W', 'hw-8.6': '16.6',
            'hw-8.7': '69.8', 'hw-8.8': '并联', 'hw-8.20': '串联',
        }
        for qid, phrase in values.items():
            with self.subTest(qid=qid):
                q = self.rows[qid]
                self.assertFalse(q['quality']['quarantined'])
                self.assertIsNone(q['quality']['overlap_hint'])
                self.assertIn(phrase, q['answer']['md'])
        for k in ('hw-8.11', 'hw-8.20'):
            f, = self.rows[k]['solution']['figures']
            path = COURSE/f['path']
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), f['sha256'])
            svg = ET.parse(path).getroot()
            self.assertEqual((int(svg.get('width')), int(svg.get('height'))), (f['width'], f['height']))
