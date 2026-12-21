"""Regression checks for audited Organic Chemistry A1 (019011) and Complex Analysis B (001548) records."""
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


class TestOrganicAndComplexBatch2Audit(unittest.TestCase):
    def test_019011_missing_figure_quarantines_and_preserved_non_defects(self):
        rows = load_course("019011")
        quarantined_ids = [
            "019011-exam-2013f-f-sol-19",
            "019011-exam-2013f-f-sol-20",
            "019011-exam-2013f-f-sol-21",
            "019011-exam-2017f-m-sol-01",
            "019011-exam-2017f-m-sol-03",
            "019011-exam-2017f-m-sol-05",
            "019011-exam-2017f-m-sol-06",
            "019011-exam-2017f-m-sol-07",
            "019011-exam-undated-quiz1-31",
            "019011-exam-undated-quiz-sol2-23",
            "019011-mooc02-03",
            "019011-mooc05-03",
            "019011-mooc05-04",
            "019011-mooc05-05",
            "019011-mooc05-06",
            "019011-mooc05-07",
            "019011-mooc06-08",
            "019011-mooc06-09",
            "019011-mooc08-06",
            "019011-mooc09-03",
            "019011-mooc09-04",
            "019011-mooc09-07",
            "019011-mooc09-08",
            "019011-mooc10-02",
            "019011-mooc10-03",
            "019011-mooc10-04",
            "019011-mooc10-06",
            "019011-mooc10-10",
            "019011-mooc12-09",
            "019011-mooc12-10",
            "019011-mooc-ch6-02",
        ]
        for qid in quarantined_ids:
            q = rows[qid]
            self.assertTrue(q["quality"]["quarantined"], msg=qid)
            self.assertEqual(q["quality"]["quarantine_reason"], "missing_required_figure", msg=qid)

        # Generic reaction stems that actually carry distinct figures must stay active
        for qid in (
            "019011-exam-2021f-m-20",
            "019011-exam-2021f-m-24",
            "019011-exam-2016f-f-sol-20",
            "019011-exam-undated-quiz-sol2-11",
            # Text-solvable figure mentions stay active
            "019011-exam-2016f-f-12",
            "019011-exam-2018f-f-01",
            "019011-exam-undated-quiz3-06",
            "019011-mooc08-08",
            "019011-mooc-ch6-03",
        ):
            self.assertFalse(rows[qid]["quality"]["quarantined"], msg=qid)

        # The original tenth structure is retained by the complete source question.
        complete = rows["019011-exam-undated-quiz-sol2-11"]
        special = rows["019011-exam-undated-quiz-sol2-20"]
        self.assertEqual(special["quality"]["overlap_hint"], complete["id"])
        self.assertTrue(any(f["path"].endswith("quiz-sol2-20-sol1.webp") for f in complete["stem"]["figures"]))
        self.assertIn("2-氯-4-硝基", complete["answer"]["md"])

    def test_019011_same_item_image_uses_complete_paper_as_canonical(self):
        rows = load_course("019011")
        a, b = rows["019011-exam-2016f-f-sol-31"], rows["019011-exam-2016f-f-06"]
        self.assertTrue(a["quality"]["quarantined"])
        self.assertEqual(a["quality"]["overlap_hint"], b["id"])
        self.assertFalse(b["quality"]["quarantined"])
        self.assertTrue(b["stem"]["figures"])
        self.assertTrue(b["solution"]["figures"])

    def test_001548_duplicates_missing_figure_and_distinct_sign_exams(self):
        rows = load_course("001548")
        dup_map = {
            "001548-mp1-c01-q02": "001548-yan-c01-q01",
            "001548-mp1-c02-q04": "001548-yan-c02-q03",
            "001548-mp1-c02-q07": "001548-yan-c02-q06",
            "001548-mp1-c02-q10": "001548-yan-c02-q11",
            "001548-mp1-c03-q11": "001548-yan-c03-q11",
            "001548-yan-c06-q09": "001548-mp1-c05-q09",
        }
        for qid, target in dup_map.items():
            q = rows[qid]
            self.assertTrue(q["quality"]["quarantined"], msg=qid)
            self.assertEqual(q["quality"]["quarantine_reason"], "duplicate_source_question", msg=qid)
            self.assertEqual(q["quality"]["overlap_hint"], target, msg=qid)
            self.assertFalse(rows[target]["quality"]["quarantined"], msg=target)

        # Unrecoverable missing Fig 8.26 is quarantined; text-specified Fig 8.27 remains active
        self.assertTrue(rows["001548-yan-c08-q12"]["quality"]["quarantined"])
        self.assertEqual(rows["001548-yan-c08-q12"]["quality"]["quarantine_reason"], "missing_required_figure")
        self.assertFalse(rows["001548-yan-c08-q15"]["quality"]["quarantined"])

        # Distinct exam problems differing in sign must stay active
        for qid in (
            "001548-exam-2016f-07",
            "001548-exam-2016fb-03",
            "001548-exam-2018f-12",
            "001548-exam-2020f-06",
        ):
            self.assertFalse(rows[qid]["quality"]["quarantined"], msg=qid)

        # The two durations/signs belong to different papers even though one is a subpart.
        subpart = rows["001548-exam-2016f-12"]
        self.assertTrue(subpart["quality"]["quarantined"])
        self.assertEqual(subpart["quality"]["overlap_hint"], "001548-exam-2016f-07")
        self.assertIn(r"8-2\cos", rows["001548-exam-2016f-07"]["stem"]["md"])
        self.assertIn(r"8+2\cos", rows["001548-exam-2016fb-03"]["stem"]["md"])

        for part, parent, sign in (("2018f-13", "2018f-12", "-"), ("2020f-09", "2020f-06", "+")):
            alias, main = ("001548-exam-" + x for x in (part, parent))
            self.assertTrue(rows[alias]["quality"]["quarantined"])
            self.assertEqual(rows[alias]["quality"]["overlap_hint"], main)
            self.assertIn("x^{2}" + sign + "2x+5", rows[main]["stem"]["md"])
