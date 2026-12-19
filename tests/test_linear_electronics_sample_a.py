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


class LinearElectronicsScoringAndSampleBTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        records = [json.loads(s) for s in (COURSE / "questions.jsonl").read_text(encoding="utf8").splitlines()]
        cls.q = {k["id"]: k for k in records}

    def test_corrected_stability_in_scoring_copy(self):
        q = self.q["023181-exam-undated-f2-13"]
        p, b, c = 0.5, 10, 100
        left = (p + b + c) * (p*b + p*c + b*c)
        self.assertLess(left, p*b*c * (1 + 10**4 * 0.1))
        self.assertIn("不稳定", q["answer"]["md"])
        self.assertIn("466.3", q["answer"]["md"])
        self.assertEqual(q["answer"]["origin"], "ai")
        broken = self.q["023181-exam-undated-f2-11"]
        self.assertTrue(broken["quality"]["quarantined"])
        self.assertIn("正电源", broken["quality"]["quarantine_reason"])

    def test_differential_sign_loaded_bias_and_diagrams(self):
        sample = [self.q[f"023181-exam-undated-f3-{i:02}"] for i in range(1, 12)]
        self.assertTrue(all(q["answer"]["origin"] == "ai" for q in sample))
        self.assertEqual([i for i, q in enumerate(sample, 1) if q["solution"]["figures"]], [7, 8, 9])
        self.assertIn("2.758", sample[6]["answer"]["md"])
        self.assertIn("51", sample[8]["solution"]["md"])
        self.assertIn("+g_mR_D", sample[9]["answer"]["md"])
        for q in sample:
            for f in [*q["stem"]["figures"], *q["solution"]["figures"]]:
                self.assertEqual(hashlib.sha256((COURSE/f["path"]).read_bytes()).hexdigest(), f["sha256"])


class SemiconductorChapterTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        records = [json.loads(s) for s in (COURSE / "questions.jsonl").read_text(encoding="utf8").splitlines()]
        cls.q = {k["id"]: k for k in records}

    def test_no_waveform_in_clipper_prompt_and_require_no_guesses(self):
        clipper = self.q["023181-tb-ex-1.3.4"]
        self.assertIn("限幅", clipper["stem"]["figures"][0]["alt"])
        self.assertNotIn("波形", clipper["stem"]["figures"][0]["alt"])
        self.assertEqual(len(clipper["solution"]["figures"]), 1)
        self.assertEqual(self.q["023181-tb-hw-1.3"]["quality"]["overlap_hint"], clipper["id"])
        for k in ("1.9", "1.14"):
            missing = self.q["023181-tb-hw-"+k]["quality"]
            self.assertTrue(missing["quarantined"])
            self.assertIn("缺", missing["quarantine_reason"])

    def test_zener_load_and_distinct_n_channel_ordering(self):
        zener = self.q["023181-tb-st-1.4"]
        self.assertIn("20 mA", zener["answer"]["md"])
        self.assertIn("160", zener["answer"]["md"])
        mos = self.q["023181-tb-hw-1.13"]
        self.assertIn("(4,12,8)", mos["answer"]["md"])
        gate, drain, source, threshold = 12, 8, 4, 6
        self.assertTrue(0 < gate-source-threshold <= drain-source)


class BasicAmplifierChapterTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        records = [json.loads(s) for s in (COURSE / "questions.jsonl").read_text(encoding="utf8").splitlines()]
        cls.q = {k["id"]: k for k in records}

    def test_p_channel_follower_and_actual_q_points(self):
        self.assertIn("P沟道增强MOS共漏", self.q["023181-tb-ex-2.3.3"]["answer"]["md"])
        self.assertGreaterEqual(9-1, 9-0-2)
        self.assertIn("4.584", self.q["023181-tb-ex-2.3.6"]["answer"]["md"])
        self.assertIn("75 kΩ", self.q["023181-tb-hw-2.20"]["answer"]["md"])
        self.assertEqual(15*75/(150+75), 5)

    def test_wrong_circuit_not_used_as_prompt(self):
        for i in (2,3):
            q = self.q[f"023181-tb-hw-2.{i}"]
            self.assertFalse(q["stem"]["figures"])
            self.assertTrue(q["quality"]["quarantined"])
            self.assertIn("P2.2", q["quality"]["quarantine_reason"])
