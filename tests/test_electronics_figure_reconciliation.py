"""Domain checks for revised, distinct book exercises; charts are not scans."""
import hashlib
import json
import math
import unittest
from pathlib import Path

from PIL import Image


class ElectronicsReconciliation(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = Path(__file__).resolve().parents[1] / "courses" / "023181"
        cls.r = {r["id"].split("-tb-")[1]:r for r in map(json.loads,(cls.d / "questions.jsonl").read_text(encoding="utf-8").splitlines()) if "-tb-" in r["id"]}

    def test_current_not_voltage_model(self):
        i = (18 - 1.4) / 10000
        self.assertAlmostEqual(i * 100, .166)
        self.assertIn("0.166", self.r["hw-8.5"]["solution"]["md"])
        self.assertAlmostEqual(15 ** 2 / 2, 112.5)
        self.assertIn("112.5", self.r["hw-8.10"]["answer"]["md"])
        self.assertNotEqual(self.r["hw-8.19"]["stem"]["md"], self.r["hw-8.20"]["stem"]["md"])

    def test_peak_and_loaded_filter_are_not_interchangeable(self):
        vmin, vmax = 18 * math.sqrt(2), 22 * math.sqrt(2)
        stage2 = 7 / 270
        lo = (vmax-12) / (.030+stage2)
        hi = (vmin-12) / (.005+stage2)
        self.assertLess(300,lo)
        self.assertLess(lo,390)
        self.assertLess(390,hi)
        self.assertAlmostEqual((vmax-12)/780,0.02450346,places=8)
        self.assertIn("341.75",self.r["ex-9.3.6"]["solution"]["md"])
        self.assertIn("相同两节点",self.r["hw-9.14"]["solution"]["md"])

    def test_source_diagrams_distinct_from_verified_diagrams(self):
        for key in ("hw-10.2","hw-10.3","hw-10.5"):
            figs=self.r[key]["solution"]["figures"]
            self.assertEqual(len(figs),1 if key=="hw-10.3" else 2)
            for fig in figs:
                p=self.d/fig["path"]
                self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(),fig["sha256"])
                with Image.open(p) as im:
                    im.load()
                    self.assertEqual(im.size,(fig["width"],fig["height"]))
            if key!="hw-10.3":
                self.assertIn("旧图作来源对照",figs[-1]["caption"])
