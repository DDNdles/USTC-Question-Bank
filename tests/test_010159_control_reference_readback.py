import hashlib
import json
from pathlib import Path
import unittest

from PIL import Image


class ControlReferenceReadbackTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.path = Path(__file__).resolve().parents[1] / "courses/010159"
        cls.rows = {q["id"]: q for q in map(json.loads, (cls.path / "questions.jsonl").read_text(encoding="utf-8").splitlines())}

    def test_original_servo_figure_changes_denominator_claim(self):
        q = self.rows["010159-tb-361"]
        self.assertIn("L=A_1/[(1+.02s)A_2]", q["stem"]["md"])
        self.assertIn("49.2922", q["answer"]["md"])
        self.assertIn("85.657", q["answer"]["md"])
        self.assertIn("前者不稳定，后者稳定", q["answer"]["md"])
        self.assertTrue(q["source"]["url"].endswith("#page=749"))

    def test_nonunity_measured_signal_is_not_output_and_pi_two_solutions(self):
        weld = self.rows["010159-tb-372"]
        self.assertIn("232.16", weld["answer"]["md"])
        self.assertIn("39.61", weld["answer"]["md"])
        self.assertIn("HY/R", weld["solution"]["md"])
        pi = self.rows["010159-tb-385"]
        self.assertIn("1.53515", pi["answer"]["md"])
        self.assertIn("6.95931", pi["answer"]["md"])

    def test_diagrams_decode_with_declared_size_and_digest(self):
        ids = [361, 362, 363, 364, 365, 366, 367, 369, 372, 373, 374, 375, 376, 377, 378, 379, 383, 384, 385]
        for i in ids:
            q = self.rows[f"010159-tb-{i}"]
            diagrams = [f for f in q["solution"]["figures"] if f["id"] in {"bode-readback", "delay-margin-sweep", "step-readback", "depth-versus-sensor", "five-plot-marks"}]
            self.assertEqual(len(diagrams), 1)
            f = diagrams[0]
            p = self.path / f["path"]
            self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(), f["sha256"])
            with Image.open(p) as im:
                im.load()
                self.assertEqual(im.size, (f["width"], f["height"]))
