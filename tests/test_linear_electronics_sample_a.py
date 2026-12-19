import hashlib
import json
import math
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path


COURSE = Path(__file__).resolve().parent.parent / "courses" / "023181"
PREFIX = "023181-exam-undated-f-"


class LinearElectronicsSampleATest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        records = [json.loads(line) for line in (COURSE / "questions.jsonl").read_text(encoding="utf8").splitlines()]
        cls.sample = {int(q["id"].removeprefix(PREFIX)): q for q in records if q["id"].startswith(PREFIX)}

    def test_prompt_diagrams_and_sample_provenance(self):
        self.assertEqual(set(self.sample), set(range(1, 13)))
        self.assertEqual({n for n, q in self.sample.items() if q["stem"]["figures"]}, {7, 9, 10, 11, 12})
        for n, q in self.sample.items():
            self.assertEqual(q["source"]["url"].rsplit("#page=", 1)[1], str(1 if n <= 8 else 2))
            self.assertIsNone(q["source"]["year"])
            self.assertEqual(q["answer"]["origin"], "ai")
            for field in ("stem", "solution"):
                for fig in q[field]["figures"]:
                    payload = (COURSE / fig["path"]).read_bytes()
                    dimensions = ET.fromstring(payload).attrib
                    self.assertEqual((int(dimensions["width"]), int(dimensions["height"])), (fig["width"], fig["height"]))
                    self.assertEqual(hashlib.sha256(payload).hexdigest(), fig["sha256"])
        self.assertIn("并联反馈", self.sample[11]["stem"]["figures"][0]["alt"])

    def test_loaded_base_bias_and_actual_half_power_points(self):
        answer = self.sample[9]["answer"]["md"]
        self.assertIn("311.4", answer)
        self.assertIn("685.45", answer)
        v_b = 2.272727272727273
        self.assertAlmostEqual((10 - v_b) / 68000 - v_b / 36000, 0.005 / 99)
        low, high = 962.2372447984817, 51962.23724479848
        def mag(w):
            return abs(-10000j*w/((1000+1j*w)*(50000+1j*w)))
        peak = mag(math.sqrt(5e7))
        for f in (low, high):
            self.assertAlmostEqual(mag(f)/peak, 1/math.sqrt(2))
            self.assertIn(f"{f:.2f}", self.sample[11]["answer"]["md"])
        self.assertEqual(len(self.sample[11]["solution"]["figures"]), 1)
