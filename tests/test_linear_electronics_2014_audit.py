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

    def test_2016_ripple_and_feedback_figures(self):
        pref = "023181-exam-2016f-f-"
        subset = {
            d["id"]: d
            for d in (json.loads(l) for l in (self.course / "questions.jsonl").read_text(encoding="utf-8").splitlines())
            if d["id"].startswith(pref)
        }
        self.assertEqual(len(subset), 10)
        rectifier = subset[pref + "07"]
        self.assertIn("cos", rectifier["answer"]["md"])
        self.assertIn("A点为约9", rectifier["answer"]["md"])
        self.assertIn("D2严格6", rectifier["answer"]["md"])
        source = self.course / rectifier["stem"]["figures"][0]["path"]
        svg = source.read_text(encoding="utf-8")
        self.assertNotIn("M137 185v66", svg)
        for n in ("07", "08", "09", "10"):
            for part in ("stem", "solution"):
                for img in subset[pref+n][part]["figures"]:
                    self.assertEqual(sha256((self.course / img["path"]).read_bytes()).hexdigest(), img["sha256"])

    def test_2019_actual_lowpass_and_stability_limits(self):
        import math
        records = {
            q['id']:q
            for q in (json.loads(l) for l in (self.course / 'questions.jsonl').read_text(encoding='utf-8').splitlines())
            if q['id'].startswith('023181-exam-2019s-f-')
        }
        self.assertEqual(len(records),13)
        w=3.215132915828514
        self.assertAlmostEqual(1/((1+(w/5)**2)*math.sqrt(1+(w/100)**2)),1/math.sqrt(2))
        self.assertIn("没有正的下截止",records['023181-exam-2019s-f-02']['answer']['md'])
        x=math.sqrt(1.02)
        f=math.sqrt(1+10000*x*x)*(1+x*x)/10000
        self.assertAlmostEqual(f,0.020402)
        self.assertIn("0.020402",records['023181-exam-2019s-f-13']['answer']['md'])
        self.assertIn("PNP", records['023181-exam-2019s-f-11']['stem']['md'])
