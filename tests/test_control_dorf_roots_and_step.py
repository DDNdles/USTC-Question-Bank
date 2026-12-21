import hashlib,json,unittest
from pathlib import Path
from PIL import Image

class ControlDorfRootsAndStep(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p=Path(__file__).resolve().parents[1]/"courses"/"010159"
        cls.q={x["id"]:x for x in map(json.loads,(cls.p/"questions.jsonl").read_text(encoding="utf-8").splitlines())}

    def test_true_model_and_complete_residues(self):
        for i, term in [(64,"长尾支配"),(65,"14500"),(70,"QS+1/R_t"),(72,">26.0517"),(73,"9.7465")]:
            u=self.q[f"010159-tb-{i}"]
            merged=u["stem"]["md"]+u["answer"]["md"]+u["solution"]["md"]
            if i == 72:
                self.assertIn("严格低于",merged)
                self.assertIn("26.0517",merged)
            else:
                self.assertIn(term,merged)
        self.assertIn("不是倒立摆",self.q["010159-tb-71"]["solution"]["md"])
        self.assertIn("不是唯一解",self.q["010159-tb-75"]["answer"]["md"])

    def test_full_step_plots(self):
        for i in (64,65,73):
            f,=self.q[f"010159-tb-{i}"]["solution"]["figures"]
            p=self.p/f["path"]
            with Image.open(p) as im:
                im.load()
                self.assertEqual(im.size,(f["width"],f["height"]))
            self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(),f["sha256"])
