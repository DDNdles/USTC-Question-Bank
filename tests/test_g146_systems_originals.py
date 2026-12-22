import hashlib
import json
import unittest
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1] / "courses"
def rows(c):
    return {q["id"]:q for q in map(json.loads,(ROOT/c/"questions.jsonl").read_text(encoding="utf-8").splitlines())}

class TestSystemsSources(unittest.TestCase):
    def test_boundaries_and_real_worksheet_recoveries(self):
        course = rows("CS1002A")
        for end in ("ucd-hw2-11","ucd-hw6-05","ucd-hw7-06"):
            q = course["CS1002A-"+end]
            self.assertTrue(q["quality"]["quarantined"])
            self.assertIsNone(q["source"]["url"])
            self.assertIsNone(q["quality"]["overlap_hint"])
            self.assertLess(len(q["answer"]["md"]),16)
            self.assertFalse(any(q[key]["figures"] for key in ("stem","answer","solution")))
        for end in ("ucd-hw2-12","ucd-hw6-07"):
            self.assertFalse(course["CS1002A-"+end]["quality"]["quarantined"])

    def test_grouped_architecture_exam_illustrations(self):
        course = rows("011145")
        for suffix in ("09","10","11","12"):
            q = course["011145-exam-2025s-f-"+suffix]
            self.assertEqual(q["quality"]["overlap_hint"],"011145-exam-2025s-f-08")
            self.assertFalse(any(q[key]["figures"] for key in ("stem","answer","solution")))
        q = course["011145-exam-2025s-f-08"]
        self.assertTrue(q["stem"]["figures"])
        self.assertTrue(q["solution"]["figures"])
        self.assertFalse(set(f["path"] for f in q["stem"]["figures"]) &
                         set(f["path"] for f in q["solution"]["figures"]))
        for f in q["stem"]["figures"]+q["solution"]["figures"]:
            p = ROOT/"011145"/f["path"]
            self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(),f["sha256"])
            with Image.open(p) as im:
                im.load()
                self.assertEqual(im.size,(f["width"],f["height"]))
