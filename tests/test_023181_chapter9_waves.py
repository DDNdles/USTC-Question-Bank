"""Circuit answers evaluated at waveform and limiting-load boundaries."""
import hashlib
import json
import math
from pathlib import Path
import unittest

from PIL import Image

C = Path(__file__).resolve().parents[1] / "courses" / "023181"
Q = {q["id"].removeprefix("023181-tb-"): q
     for q in map(json.loads, (C/"questions.jsonl").read_text(encoding="utf8").splitlines())}


class RectifierAndRegulatorAudit(unittest.TestCase):
    def test_load_resistance_endpoint(self):
        q = Q["hw-9.12"]
        r = 10800 / 43
        def current_z(load, supply, shunt=600):
            return (supply-6)/360 - 6/shunt - 6/load
        self.assertAlmostEqual(current_z(r, 20), .005)
        self.assertLess(current_z(250, 20), .005)
        self.assertAlmostEqual(current_z(math.inf, 24), .040)
        self.assertAlmostEqual(current_z(math.inf, 20, 10800/61), .005)
        self.assertIn("10800/43", q["answer"]["md"])
        self.assertIn("10800/61", q["answer"]["md"])

    def test_unequal_winding_peaks_and_signed_averages(self):
        # At the first positive crest the ends are +18 sqrt(2), -22 sqrt(2).
        samples = [math.sin(2*math.pi*j/4000) for j in range(4000)]
        pos = [max(18*math.sqrt(2)*s,-22*math.sqrt(2)*s) for s in samples]
        neg = [min(18*math.sqrt(2)*s,-22*math.sqrt(2)*s) for s in samples]
        self.assertNotAlmostEqual(pos[1000], -neg[1000])
        self.assertAlmostEqual(sum(pos)/4000, math.sqrt(2)*40/math.pi, places=4)
        self.assertAlmostEqual(sum(pos), -sum(neg), places=7)
        self.assertIn("负", Q["hw-9.8"]["answer"]["md"])
        self.assertIn("2u_2", Q["hw-9.6"]["solution"]["md"])

    def test_both_waveforms_present_only_in_solutions(self):
        for key in ("hw-9.6", "hw-9.8"):
            q = Q[key]
            fig, = q["solution"]["figures"]
            filename = C/fig["path"]
            self.assertEqual(hashlib.sha256(filename.read_bytes()).hexdigest(), fig["sha256"])
            with Image.open(filename) as im:
                self.assertEqual(im.size, (fig["width"], fig["height"]))
                im.load()
            self.assertNotIn(fig["path"], {f["path"] for f in q["stem"]["figures"]})
            self.assertEqual("\n\n".join(q["solution"]["steps"]), q["solution"]["md"])

    def test_input_to_output_difference_at_both_limits(self):
        # The same fixed source would have to meet both incompatible bounds.
        self.assertGreater(50 + 3, 1.25 + 40)
        self.assertIn("53", Q["ex-9.3.11"]["answer"]["md"])
        self.assertIn("41.25", Q["ex-9.3.11"]["answer"]["md"])
        self.assertLess(.9 * 31.1 - 25, 3)
        self.assertGreaterEqual(.9 * 31.2 - 25, 3)
        self.assertIn("31.2", Q["st-9.5"]["answer"]["md"])

    def test_series_sense_resistor_and_loaded_adjustment_divider(self):
        i = .7/5
        self.assertAlmostEqual(i*(27.5 - 7.5 - i*5), 2.702)
        self.assertIn("2.702", Q["hw-9.13"]["solution"]["md"])
        # Independent node-current balance across both legs of the potentiometer.
        for upper, lower in ((50, 950), (500, 500), (900, 100)):
            ref, rz, fixed = 1.25, 5, 240
            v_wiper = (ref/fixed - rz/lower)/(1/upper + 1/lower)
            ideal_unloaded = -rz*upper/(upper+lower)
            predicted = ideal_unloaded + ref/fixed*upper*lower/(upper+lower)
            self.assertAlmostEqual(v_wiper, predicted)
            self.assertGreater(v_wiper, ideal_unloaded)
        self.assertIn("R_2'R_2''/R_2", Q["hw-9.18"]["answer"]["md"])
        self.assertIn("没有运放", Q["hw-9.18"]["solution"]["md"])

    def test_selected_voltage_range_does_not_identify_an_open_diode(self):
        unfiltered_full_wave = 2 * math.sqrt(2) * 10 / math.pi
        self.assertTrue(6 < unfiltered_full_wave < 12)
        self.assertIn("不能唯一", Q["ex-9.3.3"]["answer"]["md"])
        self.assertIn("两个回到零", Q["ex-9.3.3"]["solution"]["md"])

    def test_corrected_schematic_reuse_and_regulator_design(self):
        q = Q["ex-9.3.7"]
        corrected, = q["solution"]["figures"]
        source, = Q["ex-9.3.9"]["stem"]["figures"]
        self.assertEqual(corrected["path"], source["path"])
        self.assertNotEqual(corrected["path"], q["stem"]["figures"][0]["path"])
        self.assertEqual(hashlib.sha256((C/corrected["path"]).read_bytes()).hexdigest(), corrected["sha256"])
        self.assertEqual([1.25*(1+r/100) for r in (300, 1500)], [5, 20])
        design = Q["hw-9.22"]
        self.assertIn("300", design["answer"]["md"])
        self.assertIn("1500", design["answer"]["md"])
        self.assertIn("未重跑", design["solution"]["md"])

    def test_zener_line_regulation_is_bounded_not_fixed(self):
        parallel = 15*600/(15+600)
        upper = 4*parallel/(390+parallel)
        self.assertIn(f"{upper:.4f}", Q["hw-9.11"]["solution"]["md"])
        self.assertLess(upper, 4*15/390)
        for rz in (1, 5, 14.99):
            for load in (200, 600):
                rp = rz*load/(rz+load)
                self.assertLess(4*rp/(390+rp), upper)

    def test_three_resistor_sampling_endpoints(self):
        self.assertEqual([4*5/d for d in (4, 1)], [5, 20])
        s = Q["hw-9.21"]["solution"]["md"]
        for text in ("R_1+R_2+R_3", "未重跑", "10 Ω", "40 Ω"):
            self.assertIn(text, s)

    def test_pwm_feedback_change_is_confined_to_divider(self):
        q = Q["hw-9.20"]
        f, = q["solution"]["figures"]
        self.assertNotIn(f["path"], [s["path"] for s in q["stem"]["figures"]])
        self.assertEqual(hashlib.sha256((C/f["path"]).read_bytes()).hexdigest(), f["sha256"])
        self.assertIn("保留原功率级", q["answer"]["md"])
        self.assertIn("(R_3+r)/(R_1+R_2+R_3)", q["solution"]["md"])
        r1, pot, r3 = 1000, 250, 1000
        self.assertLess(r3/(r1+pot+r3), (r3+pot)/(r1+pot+r3))
