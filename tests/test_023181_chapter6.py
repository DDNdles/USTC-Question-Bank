import hashlib
import json
import unittest
from pathlib import Path
from xml.etree import ElementTree

from PIL import Image

ROOT = Path(__file__).resolve().parents[1] / "courses" / "023181"
ROWS = {q["id"].removeprefix("023181-tb-"): q for q in
        map(json.loads, (ROOT / "questions.jsonl").read_text(encoding="utf8").splitlines())}


class OpAmpChapter6(unittest.TestCase):
    def test_original_parts_have_direct_active_targets_and_shared_drawings(self):
        for old, target in (("st-6.1", "ex-6.3.7"), ("hw-6.5", "hw-6.4"), ("hw-6.7", "hw-6.6")):
            with self.subTest(old=old):
                self.assertTrue(ROWS[old]["quality"]["quarantined"])
                self.assertEqual(ROWS[old]["quality"]["overlap_hint"], "023181-tb-" + target)
                self.assertFalse(ROWS[target]["quality"]["quarantined"])
        self.assertIn("短路", ROWS["hw-6.4"]["stem"]["md"])
        self.assertIn("共模", ROWS["hw-6.6"]["stem"]["md"])
        self.assertEqual(ROWS["hw-6.13"]["stem"]["figures"][0]["path"],
                         ROWS["hw-6.24"]["stem"]["figures"][0]["path"])

    def test_circuit_numbers_and_negative_feedback(self):
        self.assertEqual((100 + 100 + 100 * 100 / 2) / 50, 104)
        self.assertAlmostEqual(4 / (7 / (50_000 * 1e-6)), .028571428571)
        self.assertAlmostEqual(10_000 * (1 - (10 * .02 / 14)), 9857.142857, places=6)
        for key, expected in (("hw-6.4", "−104"), ("hw-6.16", "28.57"),
                              ("hw-6.9", "9.85714"), ("hw-6.10", "(V_H-V_L)"),
                              ("ex-6.3.4", "u_{o2}-u_{o1}")):
            self.assertIn(expected, ROWS[key]["answer"]["md"] + ROWS[key]["solution"]["md"])

    def test_rendered_diagram_and_complete_crop(self):
        for node in (ROWS["ex-6.3.4"]["solution"], ROWS["hw-6.15"]["stem"]):
            fg, = node["figures"]
            path = ROOT / fg["path"]
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), fg["sha256"])
            if path.suffix == ".svg":
                drawing = ElementTree.parse(path).getroot()
                self.assertEqual(tuple(map(int, drawing.attrib["viewBox"].split()[2:])),
                                 (fg["width"], fg["height"]))
                text = " ".join(el.text or "" for el in drawing.iter("{http://www.w3.org/2000/svg}text"))
                self.assertIn("uo2 − uo1", text)
                self.assertIn("A4 / −Exp", text)
            else:
                with Image.open(path) as im:
                    self.assertEqual(im.size, (fg["width"], fg["height"]))
                    im.load()
