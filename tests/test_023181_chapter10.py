import json
import math
from pathlib import Path
import unittest

C = Path(__file__).resolve().parents[1] / "courses" / "023181"
Q = {q["id"].removeprefix("023181-tb-"): q
     for q in map(json.loads, (C/"questions.jsonl").read_text(encoding="utf8").splitlines())}


class AnalogFeedbackAudit(unittest.TestCase):
    def test_loaded_divider_drives_return_amplifier(self):
        a = Q["hw-10.1"]["answer"]["md"]
        self.assertIn("R_5R_6+R_5R_7+R_6R_7", a)
        # Take every resistor = 1. The feedback divider node has three branches:
        # (x - uo) + x + x = 0. Return amplifier is unity and inverting.
        uo = 1
        x = uo / 3
        self.assertAlmostEqual((x - uo) + x + x, 0)
        self.assertNotAlmostEqual(x, uo / 2)

    def test_twenty_percent_amplitude_compensation(self):
        r1, r2 = 4700, 1000
        def k(r):
            return r / (r1 + (1 + r1/r2)*r)
        for r in (50, 250, 1000):
            for delta in (.2, -.2):
                ratio = 1/(1+delta)
                adjusted = r*ratio/(1+(1-ratio)*r*(1/r1 + 1/r2))
                self.assertAlmostEqual((1+delta)*k(adjusted), k(r))
        answer = Q["hw-10.4"]["answer"]["md"]
        self.assertIn("不能给唯一", answer)
        self.assertIn("(1-q)", answer)

    def test_bandpass_peak_is_not_the_oscillator_frequency(self):
        c = 1e-8
        r10, r11, r12 = 76800, 11000, 167000
        fbp = math.sqrt((1/r10+1/r11)/(r12*c*c))/(2*math.pi)
        fosc = 1/(2*math.pi*39200*c)
        def gain(f):
            w = 2*math.pi*f
            den = 1/r10 + 1/r11 - r12*c*c*w*w + 2j*c*w
            return abs(-1j*w*c*r12/r10 / den)
        self.assertGreater(gain(fbp), gain(.9*fbp))
        self.assertGreater(gain(fbp), gain(1.1*fbp))
        answer = Q["hw-10.6"]["answer"]["md"]
        self.assertIn(f"{fbp:.0f}", answer)
        self.assertIn(f"{fosc:.0f}", answer)
        self.assertIn("−0.03", answer)
        self.assertNotAlmostEqual(fbp, fosc)

    def test_steps_match_markdown(self):
        for i in range(1, 8):
            s = Q[f"hw-10.{i}"]["solution"]
            self.assertEqual("\n\n".join(s["steps"]), s["md"])

    def test_cropped_rail_schematic_never_claims_a_complete_diagnosis(self):
        items = [Q[f"hw-10.{i}"] for i in (8, 9, 10)]
        self.assertEqual(len({q["stem"]["figures"][0]["sha256"] for q in items}), 1)
        for q in items:
            self.assertTrue(q["quality"]["quarantined"])
            self.assertIn("图 P10.8", q["quality"]["quarantine_reason"])
        peak = 1.25*(1+3000/240)
        self.assertIn(str(peak), items[0]["answer"]["md"])
        self.assertAlmostEqual((peak+3)/.9, 22.0833333333)
        self.assertIn("22.0833", items[1]["answer"]["md"])
        self.assertIn("不能核实", items[2]["answer"]["md"])
