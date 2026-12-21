"""Control-theory hypotheses, counterexamples, and grouped original figures."""
from pathlib import Path
import hashlib
import json
import unittest

from PIL import Image

COURSE = Path(__file__).resolve().parents[1] / "courses/010177"


class ModernControlTheoremAudit(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r = {q["id"].removeprefix("010177-"):q for q in map(json.loads, (COURSE / "questions.jsonl").read_text(encoding="utf8").splitlines())}

    def test_feedback_properties_with_missing_hypotheses(self):
        self.assertIn("a=3", self.r['drill-rev-01']['answer']['md'])
        self.assertIn("5,0", self.r['drill-rev-01']['answer']['md'])
        self.assertIn(r'\beta\ne0', self.r['drill-rev-06']['answer']['md'])
        self.assertIn(r'-1<\alpha<0', self.r['drill-rev-06']['answer']['md'])
        for n, fragment in ((21,'遗漏'),(35,'必要条件'),(38,'根本不可能'),(39,'不成立')):
            q=self.r[f'drill-proof-{n}']
            self.assertIn(fragment,q['answer']['md'])
            self.assertFalse(q['quality']['quarantined'])

    def test_course_coverage_and_parallel_asset(self):
        self.assertEqual(len(self.r),157)
        self.assertEqual(len([q for q in self.r.values() if not q['quality']['quarantined']]),77)
        q=self.r['drill-rev-08']
        self.assertEqual(len(q['stem']['figures']),1)
        f=q['stem']['figures'][0];p=COURSE / f['path']
        self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(),f['sha256'])
        with Image.open(p) as im:
            im.load()
            self.assertEqual(im.size,(f['width'],f['height']))
        for n in range(45,48):
            old=self.r[f'drill-proof-{n}']
            self.assertTrue(old['quality']['quarantined'])
            self.assertEqual(old['quality']['overlap_hint'],q['id'])
            self.assertFalse(old['stem']['figures'])
