import json
import unittest
from pathlib import Path

from PIL import Image

COURSE = Path(__file__).resolve().parents[1] / "courses" / "019011"


class OrganicA1Evidence(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = {r["id"][7:]: r for r in
                    map(json.loads, (COURSE / "questions.jsonl").read_text(encoding="utf-8").splitlines())}

    def test_structural_counts(self):
        self.assertIn("1,1,1,2,8", self.rows["lec-02-06"]["answer"]["md"])
        self.assertIn("丁二醛", self.rows["slides24-10-07"]["answer"]["md"])
        self.assertNotIn("戊二醛", self.rows["slides24-10-07"]["answer"]["md"])
        self.assertIn("5号", self.rows["lec-02-37"]["answer"]["md"])
        self.assertIn("同侧", self.rows["lec-04-16"]["answer"]["md"])

    def test_missing_primary_spectra_not_scored(self):
        for k in ("lec-07-25", "lec-07-40", "slides24-05-35"):
            self.assertTrue(self.rows[k]["quality"]["quarantined"], k)
            self.assertEqual(self.rows[k]["quality"]["quarantine_reason"], "missing_required_figure", k)
        self.assertIn("甲二醇", self.rows["lec-10-16"]["answer"]["md"])

    def test_referenced_illustrations_decode(self):
        refs = {f["path"] for r in self.rows.values()
                for part in [r["stem"], r["answer"], r["solution"], *r["options"]] for f in part["figures"]}
        for ref in sorted(refs):
            with Image.open(COURSE / ref) as im:
                im.load()
                self.assertGreater(im.width * im.height, 0, ref)
