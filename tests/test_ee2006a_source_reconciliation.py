import cmath
import hashlib
import json
import math
from pathlib import Path
import unittest

class SourceReconciliation(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.course = Path(__file__).resolve().parents[1] / "courses" / "EE2006A"
        cls.r = {v["id"].split("final-")[-1]:v for v in map(json.loads, (cls.course/"questions.jsonl").read_text(encoding="utf-8").splitlines()) if "final-" in v["id"]}
    def test_single_active_practice_per_printed_section(self):
        for year,n in [(2012,8),(2016,8),(2017,10)]:
            parent = self.r[f"{year}-01.1"]
            for i in range(2,n+1):
                part=self.r[f"{year}-01.{i}"]
                self.assertTrue(part["quality"]["quarantined"])
                self.assertEqual(part["quality"]["overlap_hint"],parent["id"])
                self.assertIn(f"（{i}）",parent["stem"]["md"])
    def test_key_variant_and_small_dft(self):
        r=self.r["2016-01.1"]
        self.assertIn("同一频点",r["answer"]["md"])
        self.assertIn("9/5",r["answer"]["md"])
        self.assertIn("第7问",r["answer"]["origin_detail"])
        for t,expect in [(0,5),(math.pi,9/5)]:
            x=cmath.exp(-1j*t)
            h=(1-x/2-3*x*x)/(1-x/6-x*x/3)
            self.assertAlmostEqual(abs(h),expect)
    def test_attached_figures_hash_and_section_roles(self):
        checks=[("2016-01.1","stem","part2-stair"),("2016-01.1","solution","2016-response"),("2017-03","solution","2017-dft-train"),("2017-04","solution","2017-roc"),("2012-06","solution","2012-highpass"),("2016-02","solution","2016-roots"),("2016-04","solution","2016-two-delays"),("2016-05","solution","2016-sample")]
        for key,part,fid in checks:
            f=next(i for i in self.r[key][part]["figures"] if i["id"]==fid)
            self.assertEqual(hashlib.sha256((self.course/f["path"]).read_bytes()).hexdigest(),f["sha256"])
