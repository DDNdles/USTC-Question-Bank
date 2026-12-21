import hashlib
import json
import math
import unittest
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
C = ROOT / "courses/023181"
Q = {q["id"].removeprefix("023181-tb-"): q for q in
     map(json.loads, (C / "questions.jsonl").read_text(encoding="utf-8").splitlines())}


class AnalogIndependentlyCheckedCircuits(unittest.TestCase):
    def test_two_correctly_assigned_circuit_images(self):
        for n, short_label, result in (("hw-7.6", "P7.6", "144.69"),
                                       ("hw-7.7", "P7.7", "9.95 Hz")):
            fig, = Q[n]["stem"]["figures"]
            self.assertIn(short_label, fig["alt"])
            self.assertIn(result, Q[n]["answer"]["md"])
            f = C / fig["path"]
            self.assertEqual(hashlib.sha256(f.read_bytes()).hexdigest(), fig["sha256"])
            with Image.open(f) as m:
                self.assertEqual(m.size, (fig["width"], fig["height"]))
                m.load()

    def test_two_oscillators_and_textual_recovery(self):
        self.assertAlmostEqual(1/(2*math.pi*110_000*1e-8), 144.686312, places=5)
        self.assertIn("2.00", Q["st-7.5"]["answer"]["md"])
        self.assertIn("1.5R(1-j)", Q["hw-7.3"]["solution"]["md"])
        self.assertIn("不能从", Q["hw-7.8"]["solution"]["md"])
        self.assertFalse(Q["st-7.1"]["stem"]["figures"])
        self.assertIn("重绘", Q["st-7.1"]["source"]["ref"])
        self.assertIn("同名点", Q["st-7.1"]["stem"]["md"])

    def test_source_aliases_land_on_complete_exercises(self):
        for k, t in (("hw-7.5", "hw-7.4"), ("hw-7.11", "hw-7.10")):
            self.assertTrue(Q[k]["quality"]["quarantined"])
            self.assertEqual(Q[k]["quality"]["overlap_hint"], "023181-tb-"+t)
            self.assertFalse(Q[t]["quality"]["quarantined"])
            self.assertTrue(Q[t]["stem"]["figures"])
