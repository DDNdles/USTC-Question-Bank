import hashlib,json,unittest
from pathlib import Path
from PIL import Image

class ControlDorfModelChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p=Path(__file__).resolve().parents[1]/"courses"/"010159"
        cls.q={x["id"]:x for x in map(json.loads,(cls.p/"questions.jsonl").read_text(encoding="utf-8").splitlines())}

    def test_source_graph_defines_correct_input_output(self):
        self.assertIn("没有",self.q["010159-tb-34"]["solution"]["md"].replace("无","没有"))
        self.assertIn("0.03a/[s(s+a)]",self.q["010159-tb-43"]["answer"]["md"])
        self.assertIn("BC-AD",self.q["010159-tb-56"]["answer"]["md"])
        self.assertIn("Y_1/X=k_2B",self.q["010159-tb-57"]["answer"]["md"])
        self.assertIn("0.388972",self.q["010159-tb-58"]["answer"]["md"])
        self.assertIn("4.16 h",self.q["010159-tb-60"]["answer"]["md"])

    def test_generated_plotsdecode_and_retain_checksum(self):
        for n in (40,58,59):
            f,=self.q[f"010159-tb-{n}"]["solution"]["figures"]
            p=self.p/f["path"]
            with Image.open(p) as im:
                im.load()
                self.assertEqual(im.size,(f["width"],f["height"]))
            self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(),f["sha256"])
