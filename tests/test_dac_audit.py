import hashlib
import json
import unittest
from pathlib import Path
from xml.etree import ElementTree

COURSE = Path(__file__).resolve().parents[1] / "courses" / "210050"


class DacAudit(unittest.TestCase):
    def setUp(self):
        self.rows = {q["id"]: q for q in map(json.loads, (COURSE / "questions.jsonl").read_text(encoding="utf-8").splitlines())}

    def test_signed_code_is_not_the_physical_input(self):
        current = self.rows["210050-tb-hw-8.7"]["answer"]["md"]
        self.assertIn("3.9921875", current)
        for code in range(1024):
            n = code if code < 512 else code - 1024
            pins = code ^ 512
            self.assertEqual(8 * pins / 1024 - 4, n / 128)

    def test_two_corrected_circuit_assets(self):
        a = self.rows["210050-tb-ex-8-3-2"]["stem"]["figures"]
        b = self.rows["210050-tb-ex-8-3-3"]["solution"]["figures"]
        for figure in (a[0], b[0]):
            raw = (COURSE / figure["path"]).read_bytes()
            self.assertEqual(hashlib.sha256(raw).hexdigest(), figure["sha256"])
            words = " ".join(ElementTree.fromstring(raw).itertext())
            self.assertIn("negative feedback", words)
            self.assertIn("rising edge", words)
