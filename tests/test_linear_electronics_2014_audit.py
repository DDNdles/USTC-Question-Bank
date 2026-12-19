from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import unittest


class LinearElectronics2014Audit(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.course = Path(__file__).resolve().parents[1] / "courses" / "023181"
        cls.q = {}
        for l in (cls.course / "questions.jsonl").read_text(encoding="utf-8").splitlines():
            d = json.loads(l)
            if d["id"].startswith("023181-exam-2014f-f-"):
                cls.q[int(d["id"][-2:])] = d

    def test_2014_reference_document_and_figure_integrity(self):
        self.assertEqual(len(self.q), 6)
        self.assertEqual([k for k,q in self.q.items() if q["answer"]["origin"] == "official"], [2,3,5])
        self.assertIn("反相端经 $R_5$ 接其自身输出", self.q[5]["stem"]["md"])
        for q in self.q.values():
            self.assertIn("14Fa16FaLElecFinal.pdf", q["source"]["url"])
            for role in ("stem","solution"):
                for f in q[role]["figures"]:
                    self.assertEqual(sha256((self.course / f["path"]).read_bytes()).hexdigest(), f["sha256"])

    def test_exact_margin_differs_from_piecewise_plot_estimate(self):
        r=Fraction(1,20)
        xx=1+2*r
        self.assertEqual((1+xx/r**2)*(1+xx)**2, Fraction(441,10)**2)
        self.assertIn("14.83", self.q[6]["answer"]["md"])
        self.assertEqual(len(self.q[6]["solution"]["figures"]),1)
