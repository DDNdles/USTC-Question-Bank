from pathlib import Path
import json
import unittest

class ControlDorfFirstSource(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        p=Path(__file__).resolve().parents[1]/"courses"/"010159"/"questions.jsonl"
        cls.x={q["id"]:q for q in map(json.loads,p.read_text(encoding="utf-8").splitlines())}

    def test_original_data_and_equations(self):
        x=self.x
        self.assertIn("17.8",x["010159-tb-26"]["answer"]["md"])
        self.assertIn("1.5s",x["010159-tb-28"]["answer"]["md"])
        self.assertIn("0.8",x["010159-tb-28"]["stem"]["md"])
        self.assertIn("已经是完整参考到输出通道",x["010159-tb-15"]["solution"]["md"])
        self.assertEqual(len(x["010159-tb-21"]["stem"]["figures"]),1)

    def test_restricted_items_retain_only_neutral_metadata(self):
        for i in ("010159-tb-11","010159-tb-19"):
            q=self.x[i]
            self.assertTrue(q["quality"]["quarantined"])
            self.assertIsNone(q["source"]["url"])
            self.assertFalse(q["options"])
            self.assertFalse(q["solution"]["steps"])
            self.assertFalse(any(q[k]["figures"] for k in ("stem","answer","solution")))
