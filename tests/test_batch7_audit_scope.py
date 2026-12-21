"""Regression checks for Batch 7 final-tier audit."""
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


class TestBatch7Audit(unittest.TestCase):
    def test_duplicate_quarantines(self):
        dup_checks = {
            "011163": {
                "011163-drill-rev-02": "011163-exam-2018f-m-01",
            },
            "019047": {
                "019047-exam-undated-quiz1-sol-11": "019047-exam-2021f-quiz1-11",
            },
            "019161": {
                "019161-drill-tut3-14": "019161-exam-undated-quiz-07",
            },
            "PHYS1005B": {
                "PHYS1005B-exam-2025-x-02": "PHYS1005B-exam-2017s-f-01",
            },
        }
        for cid, dup_map in dup_checks.items():
            rows = load_course(cid)
            for dup, canon in dup_map.items():
                self.assertTrue(rows[dup]["quality"]["quarantined"], msg=dup)
                self.assertEqual(
                    rows[dup]["quality"]["quarantine_reason"],
                    f"同题来源索引：{canon}" if cid == "019161" else "duplicate_source_question",
                    msg=dup,
                )
                self.assertEqual(rows[dup]["quality"]["overlap_hint"], canon, msg=dup)
                self.assertFalse(rows[canon]["quality"]["quarantined"], msg=canon)

    def test_revalidated_grouped_legacy_ids(self):
        for course, old, primary in (
            ("010177", "010177-exam-2007f-x-32", "010177-exam-2007f-x-09"),
            ("EE2006A", "EE2006A-mid-unk-01.3", "EE2006A-mid-unk-01.1"),
        ):
            rows = load_course(course)
            self.assertTrue(rows[old]["quality"]["quarantined"])
            self.assertEqual(rows[old]["quality"]["overlap_hint"], primary)
            self.assertFalse(rows[primary]["quality"]["quarantined"])

    def test_rechecked_2015_duplicate_points_to_source_limitation(self):
        rows = load_course("001506")
        duplicate = rows["001506-exam-2015s-f-14"]
        source = rows["001506-exam-2015s-f2-15"]
        self.assertTrue(duplicate["quality"]["quarantined"])
        self.assertEqual(duplicate["quality"]["overlap_hint"], source["id"])
        self.assertTrue(source["quality"]["quarantined"])
        self.assertIsNone(source["quality"]["overlap_hint"])
        self.assertIn("题面与参考栏相互冲突", source["quality"]["quarantine_reason"])

    def test_missing_figure_quarantines(self):
        mfig_checks = {
            "006174": ["006174-drill-ch2-06"],
            "019012": ["019012-drill-tut23-13"],
            "019047": [
                "019047-exam-2021f-m-11",
                "019047-exam-2021f-quiz1-09",
                "019047-exam-2021f-m-13",
                "019047-exam-2021f-quiz1-16",
                "019047-exam-2021f-m-16",
                "019047-exam-2021f-quiz1-18",
                "019047-exam-2021f-quiz2-06",
                "019047-exam-2022f-m-07",
            ],
        }
        for cid, qids in mfig_checks.items():
            rows = load_course(cid)
            for qid in qids:
                self.assertTrue(rows[qid]["quality"]["quarantined"], msg=qid)
                q = rows[qid]
                if cid == "006174":
                    self.assertEqual(q["quality"]["quarantine_reason"], "missing_required_figure")
                else:
                    self.assertRegex(q["quality"]["quarantine_reason"], "缺|不可见", msg=qid)
                    self.assertFalse(q["stem"]["figures"], msg=qid)

    def test_big_data_stationary_distribution_recovers_source_diagram(self):
        row = load_course("011186")["011186-tb-66"]
        self.assertFalse(row["quality"]["quarantined"])
        fig, = row["stem"]["figures"]
        self.assertEqual(fig["path"], "assets/011186-tb-4-3-chains.webp")
        self.assertEqual(row["answer"]["md"], "(a) (16,24,36,54,81)/211；(b) (0,0,0,0,1)。")
        self.assertIn("5为吸收态", row["stem"]["md"])
        self.assertIn("第118页", row["quality"]["note"])

    def test_drawing_example_recovers_with_actual_views(self):
        r = load_course("009501")["009501-lec5-11"]
        self.assertFalse(r["quality"]["quarantined"])
        self.assertTrue(r["stem"]["figures"])
        self.assertIn("三视图", r["stem"]["md"])

    def test_incomplete_source_recall_quarantines(self):
        ieee = load_course("CS1002A")["CS1002A-exam-2020f-m-04"]
        self.assertTrue(ieee["quality"]["quarantined"])
        self.assertIn("未给问题", ieee["quality"]["quarantine_reason"])
        self.assertEqual(ieee["stem"]["md"], "About IEEE.")

    def test_compiler_static_link_question_is_restored_from_source(self):
        rows = load_course("011163")
        old = rows["011163-hw2-16"]
        primary = rows["011163-hw2-15"]
        self.assertTrue(old["quality"]["quarantined"])
        self.assertEqual(old["quality"]["overlap_hint"], primary["id"])
        self.assertFalse(primary["quality"]["quarantined"])
        self.assertIn("f(17, dummy)", primary["stem"]["md"])
        self.assertIn("输出 11", primary["answer"]["md"])
        self.assertIn("合计19帧", primary["answer"]["md"])
        self.assertIn("第18页", primary["source"]["ref"])

    def test_actuator_work_question_is_now_a_duplicate_route(self):
        rows = load_course("010197")
        prior = rows["010197-hw-20"]
        canonical = rows["010197-drill-tut3-14"]
        self.assertTrue(prior["quality"]["quarantined"])
        self.assertEqual(prior["quality"]["overlap_hint"], canonical["id"])
        self.assertFalse(canonical["quality"]["quarantined"])
        self.assertEqual([f["id"] for f in canonical["solution"]["figures"]], ["two-valve-positions"])

    def test_false_positive_flags_stay_active(self):
        active_checks = {
            "006174": ["006174-drill-ch2-05"],
            "010177": ["010177-exam-2025f-f-01"],
            "AI3001": ["AI3001-2025f-hw3-02"],
            "EE2006A": ["EE2006A-mid-unk-01.1", "EE2006A-mid-2018-01.1"],
        }
        for cid, qids in active_checks.items():
            rows = load_course(cid)
            for qid in qids:
                self.assertFalse(rows[qid]["quality"]["quarantined"], msg=qid)
