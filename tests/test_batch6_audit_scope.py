"""Regression checks for Batch 6 audit (PHYS1002B, 022148, CS2002, 011145, PHYS1001A, 002001, 019165, CS1003L, MATH1008)."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load_course(code: str) -> dict[str, dict]:
    p = ROOT / "courses" / code / "questions.jsonl"
    return {
        q["id"]: q
        for q in map(json.loads, p.read_text(encoding="utf-8").splitlines())
        if q
    }


class TestBatch6Audit(unittest.TestCase):
    def test_phys1002b_sign_fix_and_quarantines(self):
        rows = load_course("PHYS1002B")
        eff = rows["PHYS1002B-quiz-undated-m2-05"]
        self.assertFalse(eff["quality"]["quarantined"])
        self.assertIn(r"\ln\frac{p_0}{p}", eff["answer"]["md"])
        self.assertIn(r"\ln\frac{p_0}{p}", eff["solution"]["md"])
        self.assertNotIn(r"\ln\frac{p}{p_0}", eff["answer"]["md"])

        old_missing = rows["PHYS1002B-quiz-undated-f-02"]
        self.assertTrue(old_missing["quality"]["quarantined"])
        self.assertIn("无所指A、B、C管图", old_missing["quality"]["quarantine_reason"])

        # A separate source inspection restored enough data to make this exercise self-contained.
        restored = rows["PHYS1002B-quiz-2004-f-04"]
        self.assertFalse(restored["quality"]["quarantined"])
        self.assertIn("9p_0", restored["stem"]["md"])
        self.assertIn("3V_0", restored["stem"]["md"])
        self.assertTrue(restored["stem"]["figures"])

        whole = rows["PHYS1002B-exam-2018f-f-03"]
        part = rows["PHYS1002B-exam-2018f-f-06"]
        self.assertFalse(whole["quality"]["quarantined"])
        self.assertTrue(part["quality"]["quarantined"])
        self.assertEqual(part["quality"]["overlap_hint"], whole["id"])

        for qid in ("PHYS1002B-quiz-undated-m2-04", "PHYS1002B-exam-2016f-f-04"):
            duplicate = rows[qid]
            self.assertTrue(duplicate["quality"]["quarantined"])
            self.assertEqual(duplicate["quality"]["overlap_hint"], "PHYS1002B-quiz-2004-m-08")
            self.assertFalse(rows[duplicate["quality"]["overlap_hint"]]["quality"]["quarantined"])

    def test_cs2002_incomplete_and_duplicates(self):
        rows = load_course("CS2002")
        self.assertFalse(rows["CS2002-tb-29"]["quality"]["quarantined"])
        self.assertIn("¬(p∧q)↔(¬p∨¬q)", rows["CS2002-tb-29"]["stem"]["md"])
        self.assertIn("32", rows["CS2002-tb-29"]["stem"]["md"])
        self.assertFalse(rows["CS2002-drill-con-05"]["quality"]["quarantined"])

        dup_map = {
            "CS2002-exam-2017-x-04": "CS2002-drill-sum-18",
            "CS2002-drill-sum-08": "CS2002-exam-2018s-f-02",
            "CS2002-drill-con-15": "CS2002-drill-sum-01",
            "CS2002-drill-sum-10": "CS2002-drill-con-21",
        }
        for dup, canon in dup_map.items():
            self.assertTrue(rows[dup]["quality"]["quarantined"], msg=dup)
            self.assertEqual(rows[dup]["quality"]["quarantine_reason"], "duplicate_source_question", msg=dup)
            self.assertEqual(rows[dup]["quality"]["overlap_hint"], canon, msg=dup)
            self.assertFalse(rows[canon]["quality"]["quarantined"], msg=canon)

        # Distinct formulas must remain active
        for qid in (
            "CS2002-exam-2018s-f-01",
            "CS2002-drill-sum-07",
            "CS2002-tb-124",
            "CS2002-tb-125",
        ):
            self.assertFalse(rows[qid]["quality"]["quarantined"], msg=qid)

    def test_phys1001a_cs1003l_math1008_duplicates(self):
        checks = {
            "PHYS1001A": {
                "PHYS1001A-exam-undated-m-01": "PHYS1001A-exam-2021-m-10",
                "PHYS1001A-exam-undated-m-03": "PHYS1001A-exam-2021-m-12",
                "PHYS1001A-exam-2012f-f-03": "PHYS1001A-exam-2011f-f-06",
            },
            "CS1003L": {
                "CS1003L-quiz-2024-s4-03": "CS1003L-drill-l1222-07",
                "CS1003L-quiz-2024-s4-18": "CS1003L-drill-l1222-09",
                "CS1003L-quiz-2024-s4-28": "CS1003L-drill-l1222-10",
            },

        }
        for cid, dup_map in checks.items():
            rows = load_course(cid)
            for dup, canon in dup_map.items():
                self.assertTrue(rows[dup]["quality"]["quarantined"], msg=dup)
                self.assertEqual(rows[dup]["quality"]["quarantine_reason"], "duplicate_source_question", msg=dup)
                self.assertEqual(rows[dup]["quality"]["overlap_hint"], canon, msg=dup)
                self.assertFalse(rows[canon]["quality"]["quarantined"], msg=canon)

        # Generic-stem CS1003L questions with distinct options stay active
        cs1003l = load_course("CS1003L")
        self.assertFalse(cs1003l["CS1003L-quiz-2024-s3-28"]["quality"]["quarantined"])
        self.assertFalse(cs1003l["CS1003L-quiz-2024-s4-30"]["quality"]["quarantined"])

    def test_analysis_archival_links_follow_the_source_exam(self):
        b3 = load_course("MATH1008")
        b2 = load_course("MATH1007")
        for source, target, home in (
            ("MATH1008-col-2020-b3-m-05", "MATH1008-exam-2020f-m-08", b3),
            ("MATH1008-col-2020-b3-m-06", "MATH1008-exam-2020f-m-09", b3),
            ("MATH1008-col-2012-f-01", "MATH1007-comp-2013s-f-01", b2),
            ("MATH1008-col-2015-f-01", "MATH1007-comp-2016s-f-01", b2),
        ):
            self.assertTrue(b3[source]["quality"]["quarantined"])
            self.assertEqual(b3[source]["quality"]["overlap_hint"], target)
            self.assertFalse(home[target]["quality"]["quarantined"])
        self.assertNotEqual(b2["MATH1007-comp-2013s-f-01"]["source"]["term"],
                            b2["MATH1007-comp-2016s-f-01"]["source"]["term"])

    def test_text_solvable_missing_fig_mentions_stay_active(self):
        for cid, qids in {
            "022148": ["022148-exam-2015f-m-06", "022148-exam-2015f-m2-06", "022148-tb-v3-51"],
            "PHYS1001A": ["PHYS1001A-exam-2012-m-17"],
        }.items():
            rows = load_course(cid)
            for qid in qids:
                self.assertFalse(rows[qid]["quality"]["quarantined"], msg=qid)
