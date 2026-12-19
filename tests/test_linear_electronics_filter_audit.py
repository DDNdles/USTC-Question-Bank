"""Numerical checks for the circuit values and figure evidence of Chapter 6."""
from hashlib import sha256
import json
from math import pi, sqrt
from pathlib import Path
import unittest

from PIL import Image


class FilterAudit(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.folder = Path(__file__).resolve().parents[1] / "courses" / "023181"
        with (cls.folder / "questions.jsonl").open(encoding="utf-8") as f:
            cls.rows = {q["id"].removeprefix("023181-tb-"): q for q in map(json.loads, f)}

    def test_filter_component_scale_and_turning_frequencies(self):
        cutoff = 1000
        cap = 1e-6
        res = sqrt((1 + sqrt(5)) / 2) / (2 * pi * cutoff * cap)
        z = 2j*pi*cutoff*res*cap
        self.assertAlmostEqual(res, 202.44821493018)
        self.assertAlmostEqual(abs(2/(1+z+z*z)), sqrt(2))
        self.assertIn("202.45", self.rows["hw-6.22"]["answer"]["md"])
        self.assertTrue(abs(2/(1+160000*2j*pi*cap*cutoff+(160000*2j*pi*cap*cutoff)**2)) < 0.001)
        c, r1, r2, r3, k = sqrt(1.5)/(2*pi*1000*10000), 10000, 10000, 20000, 2
        d0, d1, d2 = 1/r1+1/r3, 2*c+r2*c*(1/r1+(1-k)/r3), r2*c*c
        def response(f):
            s=2j*pi*f
            return k*r2*c*s/r1/(d0+d1*s+d2*s*s)
        self.assertAlmostEqual(abs(response(1000)), .8)
        self.assertAlmostEqual(abs(response(sqrt(1e6/6))), .8/sqrt(2))
        self.assertAlmostEqual(abs(response(sqrt(6e6))), .8/sqrt(2))
        self.assertIn("0.800", self.rows["hw-6.25"]["answer"]["md"])
        self.assertIn("200$ kΩ", self.rows["hw-6.26"]["answer"]["md"])
        self.assertAlmostEqual(200000*0.05e-6*1000,10)

    def test_balanced_twin_t_and_figures(self):
        a,b=2,.5
        def h(z):
            n=1+2*b*z+2*b*z*z+a*b*z*z*z
            return n/(n+(2+a)*z+a*(1+2*b)*z*z)
        self.assertAlmostEqual(abs(h(1j)),0)
        self.assertAlmostEqual(abs(h(0)),1)
        self.assertIn("一般三阶", self.rows["hw-6.20"]["answer"]["md"])
        for key in ("hw-6.19", "hw-6.21", "hw-6.24", "hw-6.25", "hw-6.26", "ex-6.3.13"):
            q=self.rows[key]
            figures=q["stem"]["figures"] if key=="ex-6.3.13" else q["solution"]["figures"]
            f,=figures
            src=self.folder/f["path"]
            self.assertEqual(sha256(src.read_bytes()).hexdigest(),f["sha256"])
            with Image.open(src) as im:
                im.load()
                self.assertEqual(im.size,(f["width"],f["height"]))
