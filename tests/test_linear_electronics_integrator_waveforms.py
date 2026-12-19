"""Independent circuit checks for reconstructed waveforms and root selection."""
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import unittest

from PIL import Image


class IntegratorWaveforms(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.folder = Path(__file__).resolve().parents[1] / "courses" / "023181"
        with (cls.folder / "questions.jsonl").open(encoding="utf-8") as f:
            cls.rows = {q["id"].removeprefix("023181-tb-"): q for q in map(json.loads, f)}

    def test_charge_continuity_and_plot_integrity(self):
        x = 0
        out = [x]
        for dt, u in zip((5, 10, 10, 10), (5, -5, 5, -5)):
            x -= Fraction(u * dt, 10)
            out.append(x)
        self.assertEqual(out, [0, Fraction(-5, 2), Fraction(5, 2), Fraction(-5, 2), Fraction(5, 2)])
        prop = [(y - ul, y - ur) for y, ul, ur in zip(out[1:-1], (5, -5, 5), (-5, 5, -5))]
        self.assertEqual([(a * 2, b * 2) for a, b in prop], [(-15, 5), (15, -5), (-15, 5)])
        self.assertIn("(-7.5,2.5)", self.rows["ex-6.3.2"]["solution"]["md"])
        self.assertIn("u_i(0^+)", self.rows["hw-6.12"]["answer"]["md"])
        self.assertTrue(self.rows["hw-6.11"]["quality"]["quarantined"])
        self.assertEqual(self.rows["hw-6.11"]["quality"]["overlap_hint"], "023181-tb-ex-6.3.2")
        for key in ("ex-6.3.2", "hw-6.12", "ex-6.3.9"):
            q = self.rows[key]
            (fig,) = q["solution"]["figures"]
            self.assertTrue(all(s["path"] != fig["path"] for s in q["stem"]["figures"]))
            src = self.folder / fig["path"]
            self.assertEqual(sha256(src.read_bytes()).hexdigest(), fig["sha256"])
            with Image.open(src) as rendered:
                rendered.load()
                self.assertEqual(rendered.size, (fig["width"], fig["height"]))

    def test_first_order_filter_inversion_and_branch_choice(self):
        feedback_at_dc = Fraction(1)
        for a0 in (10, 1000, 100000):
            self.assertGreater(Fraction(a0) / (1 + a0 * feedback_at_dc), Fraction(9, 10))
        self.assertIn("直流增益是1而不是0", self.rows["ex-6.3.11"]["solution"]["md"])
        k = Fraction(1, 10)
        x = 5
        for root in (-x, x):
            self.assertEqual(k * root * root, k * (3 * 3 + 4 * 4))
            delta = Fraction(1, 20)
            self.assertEqual((k * (root + delta) ** 2 - k * (root - delta) ** 2) / (2 * delta), 2 * k * root)
        self.assertIn("正根的反馈为负", self.rows["ex-6.3.5"]["solution"]["md"])
