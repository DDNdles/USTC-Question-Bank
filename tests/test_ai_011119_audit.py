"""Recompute selected Foundations of AI exercises rather than freeze an old count."""
import hashlib
import io
import json
import unittest
from pathlib import Path
from PIL import Image
C = Path(__file__).resolve().parents[1] / "courses" / "011119"

class AIFoundations(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.q = {r["id"].removeprefix("011119-"): r for r in map(json.loads, (C / "questions.jsonl").read_text().splitlines())}

    def test_provenance_and_recovered_prompts(self):
        for k, x in self.q.items():
            if k.startswith("exam-2019s-f-"):
                self.assertEqual(x["source"]["batch"], "ai_2019_recall")
                self.assertEqual(x["source"]["rights"], "third_party_notes")
        for n in (187,188,255,262,306):
            self.assertFalse(self.q[f"tb-{n}"]["quality"]["quarantined"])
        for k in ("exam-2019s-f-08", "tb-60", "tb-70", "tb-204", "tb-216", "tb-300"):
            self.assertTrue(self.q[k]["quality"]["quarantined"])
        self.assertEqual(self.q["tb-357"]["quality"]["overlap_hint"], "011119-tb-313")

    def test_numeric_and_semantic_regressions(self):
        for k in ("tb-166","tb-167"):
            self.assertEqual(self.q[k]["answer"]["md"], "B")
        p=.01; z=p+(1-p)*p*p
        self.assertIn(f"{(p*p+(1-p)*p*p)/z:.6f}",self.q["tb-188"]["answer"]["md"])
        self.assertIn(str(512*16/10),self.q["tb-317"]["answer"]["md"])
        self.assertIn("−12.5",self.q["tb-248"]["answer"]["md"])
        self.assertAlmostEqual((-2+.8*(-10))/.8,-12.5)
        self.assertIn("2.9397",self.q["tb-326"]["answer"]["md"])

    def test_all_assets_decode_and_are_referenced(self):
        seen=set()
        for x in self.q.values():
            for ob in (x["stem"],x["answer"],x["solution"],*x["options"]):
                for f in ob.get("figures",[]):
                    fp=C/f["path"]; data=fp.read_bytes(); seen.add(fp)
                    self.assertEqual(hashlib.sha256(data).hexdigest(),f["sha256"])
                    with Image.open(io.BytesIO(data)) as im:
                        im.load(); self.assertEqual(im.size,(f["width"],f["height"]))
        self.assertEqual({fp for fp in (C/"assets").glob("*") if fp.is_file()},seen)
