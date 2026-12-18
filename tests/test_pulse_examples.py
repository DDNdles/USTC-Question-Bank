import hashlib
import json
import math
import unittest
from pathlib import Path
from xml.etree import ElementTree

COURSE=Path(__file__).resolve().parents[1]/'courses'/'210050'

class PulseExamples(unittest.TestCase):
    def setUp(self):
        self.rows={r['id']:r for r in map(json.loads,(COURSE/'questions.jsonl').read_text('utf8').splitlines())}

    def test_schmitt_threshold_by_node_balance(self):
        row=self.rows['210050-tb-ex-7-3-1']
        high,low=(2.5+5*(2.5/10+(2.5-o)/33) for o in (0,5))
        for v in (high,low,high-low):
            self.assertIn(f'{v:.3f}',row['answer']['md'])
        self.assertAlmostEqual(high-low,25/33)

    def test_monostable_waveform_only_has_two_pulses(self):
        row=self.rows['210050-tb-ex-7-3-5']
        self.assertIn(f'{1.1*math.log(3):.3f}',row['answer']['md'])
        figure,=row['solution']['figures']
        svg=(COURSE/figure['path']).read_bytes()
        self.assertEqual(hashlib.sha256(svg).hexdigest(),figure['sha256'])
        root=ElementTree.fromstring(svg)
        outputs=root.findall(".//{*}g[@stroke='#7e22ce']/{*}path")
        self.assertEqual(len(outputs),1)
        self.assertEqual(outputs[0].get('d').count('V191'),2)
