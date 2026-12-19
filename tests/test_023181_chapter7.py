import hashlib
import json
import math
import unittest
from pathlib import Path

from PIL import Image

C = Path(__file__).resolve().parents[1] / "courses" / "023181"
Q = {q["id"].removeprefix("023181-tb-"): q for q in
     map(json.loads, (C / "questions.jsonl").read_text(encoding="utf8").splitlines())}


class OscillatorAndComparatorAudit(unittest.TestCase):
    def test_opposite_sign_coil_and_open_collector(self):
        self.assertIn("共基而非共射", Q["ex-7.3.3"]["solution"]["md"])
        self.assertIn("漏极端、$L_2$ 的接地端", Q["ex-7.3.3"]["answer"]["md"])
        for x in ("高态时必须", "低态时", "不能硬套虚短"):
            self.assertIn(x, Q["ex-7.3.7"]["solution"]["md"])

    def test_period_and_textbook_ratio_conflict(self):
        r3,rw,c=1000,20000,.1e-6
        for r in (0,rw/2,rw):
            self.assertAlmostEqual(2*c*math.fsum([r3+r,r3+rw-r]),.0044)
        self.assertIn("4.4 ms", Q["ex-7.3.10"]["answer"]["md"])
        self.assertIn("若按正文", Q["ex-7.3.5"]["answer"]["md"])
        self.assertIn("±3 V", Q["ex-7.3.5"]["answer"]["md"])
        self.assertIn("±6 V", Q["ex-7.3.5"]["answer"]["md"])
        for a,b in (("st-7.2","ex-7.3.1"),("ex-7.3.11","ex-7.3.10")):
            self.assertTrue(Q[a]["quality"]["quarantined"])
            self.assertEqual(Q[a]["quality"]["overlap_hint"],"023181-tb-"+b)
            self.assertFalse(Q[b]["quality"]["quarantined"])

    def test_illustrations_quantities_and_placement(self):
        for k in ("ex-7.3.6","ex-7.3.8","ex-7.3.10","ex-7.3.12","ex-7.3.14"):
            d,=Q[k]["solution"]["figures"]
            p=C/d["path"]
            self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(),d["sha256"])
            if p.suffix==".webp":
                with Image.open(p) as im: self.assertEqual(im.size,(d["width"],d["height"]));im.load()
            self.assertTrue(all(f["path"]!=d["path"] for f in Q[k]["stem"]["figures"]))
