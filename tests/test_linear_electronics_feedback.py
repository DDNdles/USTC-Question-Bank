"""Regression checks for the sign, sampling points, and shared Chapter 5 figures."""
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import unittest


class FeedbackChapter(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.course = Path(__file__).resolve().parents[1] / "courses" / "023181"
        cls.rows = {}
        for raw in (cls.course / "questions.jsonl").read_text(encoding="utf-8").splitlines():
            q = json.loads(raw)
            if q["id"].startswith("023181-tb-"):
                cls.rows[q["id"].removeprefix("023181-tb-")] = q

    def test_same_source_figure_has_direct_legacy_links(self):
        expected = {
            "ex-5.3.10": "ex-5.3.3",
            "hw-5.6": "hw-5.4",
            "hw-5.8": "hw-5.4",
            "hw-5.7": "hw-5.5",
            "hw-5.9": "hw-5.5",
            "st-5.1": "ex-5.3.5",
            "hw-5.13": "ex-5.3.6",
        }
        for old, new in expected.items():
            with self.subTest(old=old):
                q = self.rows[old]
                self.assertTrue(q["quality"]["quarantined"])
                self.assertEqual(q["quality"]["overlap_hint"], "023181-tb-" + new)
                self.assertFalse(self.rows[new]["quality"]["quarantined"])
                self.assertFalse(q["stem"]["figures"])
        q = self.rows["ex-5.3.6"]
        self.assertFalse(q["stem"]["figures"])
        fig, = q["solution"]["figures"]
        self.assertEqual(sha256((self.course / fig["path"]).read_bytes()).hexdigest(), fig["sha256"])
        self.assertEqual(fig["path"], self.rows["ex-5.3.9"]["stem"]["figures"][0]["path"])

    def test_feedback_tracks_two_stage_polarity_and_actual_emitter_resistors(self):
        # P5.4(b): a positive bump in output raises A1's + pin and
        # its output; the inverting second stage returns a negative bump.
        beta = Fraction(10, 10 + 100)
        returned_bump = beta * 1000 * Fraction(-50, 5)
        self.assertLess(returned_bump, 0)
        self.assertIn("(b)误判成正反馈", self.rows["hw-5.4"]["answer"]["md"])
        self.assertIn("18.5", self.rows["hw-5.14"]["answer"]["md"])
        r1, r6, rf = 10, Fraction(3, 2), Fraction(37, 2)
        self.assertEqual(r1*r6/(r1+r6+rf), Fraction(1, 2))
        # P5.5(f): same emitter KCL in the image, check R9 gives
        # the declared sampling resistance and R8 the collector load.
        r2, r4, r9, r8, rl = map(Fraction, (2, 3, 5, 7, 11))
        emitter_voltage = 1 / (1/r9 + 1/(r2+r4))
        returned_voltage = r2/(r2+r4)*emitter_voltage
        self.assertEqual(returned_voltage, r2*r9/(r2+r4+r9))
        self.assertLess(-(1/(1/r8+1/rl))/returned_voltage, 0)
        answer = self.rows["hw-5.5"]["answer"]["md"]
        self.assertIn("-(R_2+R_4+R_9)(R_8", answer)
        self.assertIn("R_2R_9", answer)
