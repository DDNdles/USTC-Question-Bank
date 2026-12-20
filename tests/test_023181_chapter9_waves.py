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
