import hashlib
import json
import unittest
from pathlib import Path
from xml.etree import ElementTree

from PIL import Image

C = Path(__file__).resolve().parents[1] / "courses" / "023181"
D = {q["id"].removeprefix("023181-tb-"): q for q in
     map(json.loads, (C / "questions.jsonl").read_text(encoding="utf8").splitlines())}


class WaveformsAndConversion(unittest.TestCase):
    def test_clipped_reset_network_is_not_a_certified_key(self):
        q = D["hw-7.23"]
        self.assertTrue(q["quality"]["quarantined"])
        self.assertEqual(q["quality"]["quarantine_reason"], "missing_required_figure")
        self.assertIn("瞬时复位", q["answer"]["md"])
        sim = D["hw-7.30"]
        self.assertTrue(sim["quality"]["quarantined"])
        self.assertEqual(sim["quality"]["overlap_hint"], "023181-tb-hw-7.23")
        self.assertIn("不能据此重现", sim["answer"]["md"])

    def test_schmitt_timing_and_feedback_invariants(self):
        self.assertIn("指数等于1/3", D["hw-7.17"]["solution"]["md"])
        self.assertIn("17/24", D["hw-7.20"]["answer"]["md"])
        self.assertIn("不能断言稳在+12", D["hw-7.20"]["solution"]["md"])
        self.assertIn("R_f>500", D["hw-7.26"]["solution"]["md"])
        self.assertIn("4.95 ms", D["hw-7.29"]["solution"]["md"])

    def test_solution_pictures_before_and_after_shared_inputs(self):
        self.assertEqual(D["hw-7.14"]["stem"]["figures"][0]["path"],
                         D["hw-7.16"]["stem"]["figures"][0]["path"])
        for i in (14, 16, 17, 20, 21, 24, 25, 29):
            f, = D[f"hw-7.{i}"]["solution"]["figures"]
            p = C / f["path"]
            self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(), f["sha256"])
            if p.suffix == ".svg":
                e = ElementTree.parse(p).getroot()
                self.assertEqual(tuple(map(int,e.attrib["viewBox"].split()[-2:])), (f["width"], f["height"]))
            else:
                with Image.open(p) as im:
                    self.assertEqual(im.size, (f["width"],f["height"]))
                    im.load()
