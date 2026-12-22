import json
import hashlib
import unittest
from pathlib import Path
from PIL import Image


class ControlTutorialTwo(unittest.TestCase):
    path = Path(__file__).resolve().parents[1] / "courses" / "010159"

    @classmethod
    def setUpClass(cls):
        cls.rows = {int(q["id"].rsplit("-",1)[-1]): q for q in map(json.loads,(cls.path/"questions.jsonl").read_text(encoding="utf-8").splitlines()) if q["id"].startswith("010159-drill-tut2-")}

    def test_neutral_source_only_entry_has_no_technical_assets(self):
        q = self.rows[3]
        self.assertTrue(q["quality"]["quarantined"])
        self.assertIsNone(q["source"]["url"])
        self.assertFalse(q["solution"]["steps"])
        self.assertFalse(q["options"])
        for part in ("stem","answer","solution"):
            self.assertFalse(q[part]["figures"])

    def test_grouped_figures_answers_and_evidence(self):
        rs = self.rows
        for ids, parent in [((6,7,8),5),((11,),10),((13,14,15),12),((17,18),16),((20,21),19),((23,24),22)]:
            self.assertFalse(rs[parent]["quality"]["quarantined"])
            for i in ids: self.assertEqual(rs[i]["quality"]["overlap_hint"],rs[parent]["id"])
        for i in (4,5):
            f=rs[i]["solution"]["figures"][-1];p=self.path/f["path"]
            with Image.open(p) as im:
                im.load()
                self.assertEqual(im.size,(f["width"],f["height"]))
            self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(),f["sha256"])
        self.assertIn("3.09391", rs[5]["answer"]["md"])
        self.assertIn("无可行最快值", rs[12]["answer"]["md"])
        self.assertFalse(rs[1]["quality"]["quarantined"])
        self.assertEqual(len(rs[1]["stem"]["figures"]), 1)
        self.assertEqual(rs[2]["answer"]["md"], "D")
