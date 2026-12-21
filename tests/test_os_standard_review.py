import hashlib
import json
import unittest
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1] / "courses" / "011174"
ROWS = {r["id"]:r for r in map(json.loads,(ROOT/"questions.jsonl").read_text().splitlines())}
def q(k): return ROWS["011174-"+k]

class StandardOperatingSystems(unittest.TestCase):
    def test_source_and_recovery(self):
        self.assertIn("SIGSEGV",q("exam-2018s-f-r02-03")["answer"]["md"])
        self.assertTrue(q("exam-2022s-quiz-26")["quality"]["quarantined"])
        self.assertIn("缺图",q("exam-2022s-quiz-26")["answer"]["md"])
        self.assertIn("H",q("exam-2022-f-01")["source"]["ref"])
    def test_semantics(self):
        self.assertIn("必须等待",q("drill-cxq-12")["answer"]["md"])
        self.assertIn("OPT都不会",q("drill-cxq-29")["answer"]["md"])
        self.assertIn("先组条带再镜像",q("drill-cxq-34")["answer"]["md"])
        self.assertEqual(q("drill-rev-34")["quality"]["overlap_hint"],q("drill-cxq-27")["id"])
    def test_five_source_programs_no_longer_need_a_figure(self):
        fields = {"03": ("1", "16"), "04": ("2", "execlp失败"),
                  "05": ("3", "2603"), "06": ("4", "−16"), "10": ("7", "C=5，P=0")}
        for number, (page, result) in fields.items():
            with self.subTest(number=number):
                x=q("hw-"+number)
                self.assertFalse(x["quality"]["quarantined"])
                self.assertTrue(x["source"]["url"].endswith("#page="+page))
                self.assertIn(result,x["answer"]["md"])
                self.assertGreater(len(x["stem"]["md"]),45)
    def test_figures(self):
        figs = [f for x in ROWS.values() for side in ("stem","answer","solution") for f in x[side]["figures"]]
        self.assertEqual(len({f["path"] for f in figs}),3)
        for f in figs:
            path=ROOT/f["path"]
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(),f["sha256"])
            with Image.open(path) as im:
                im.load()
                self.assertEqual(im.size,(f["width"],f["height"]))
