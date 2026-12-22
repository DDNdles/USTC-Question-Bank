"""Regression checks for Batch 5 audit (PHYS1010, 011146, 010159, 011119, 011174)."""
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


class TestBatch5Audit(unittest.TestCase):
    def test_phys1010_de_broglie_and_duplicates(self):
        rows = load_course("PHYS1010")
        h = 6.62607015e-34
        m = 9.1093837015e-31
        e = 1.602176634e-19
        ek_ev = (h**2 / (2 * m * (550e-9) ** 2)) / e
        self.assertAlmostEqual(ek_ev * 1e6, 4.9723, places=3)
        self.assertIn("4.97", rows["PHYS1010-hw2-sol-04"]["answer"]["md"])

        dup_map = {
            "PHYS1010-sol-set41-09": "PHYS1010-hw2-sol-04",
            "PHYS1010-drill-lec-01": "PHYS1010-hw2-sol-04",
            "PHYS1010-sol-ex4-02": "PHYS1010-bank-set-13",
            "PHYS1010-sol-chp3-01": "PHYS1010-hw2-sol-07",
            "PHYS1010-drill-lec-09": "PHYS1010-hw3-sol-04",
        }
        for dup, canon in dup_map.items():
            self.assertTrue(rows[dup]["quality"]["quarantined"], msg=dup)
            self.assertEqual(rows[dup]["quality"]["quarantine_reason"], "duplicate_source_question", msg=dup)
            self.assertEqual(rows[dup]["quality"]["overlap_hint"], canon, msg=dup)
            self.assertFalse(rows[canon]["quality"]["quarantined"], msg=canon)

    def test_missing_required_figures_batch5(self):
        expected = {
            "011146": [
                "011146-hw-40",
            ],
            "010159": [
                "010159-drill-tut1-01",
            ],
            "011174": [
                "011174-exam-2022s-quiz-26",
            ],
        }
        for cid, qids in expected.items():
            rows = load_course(cid)
            for qid in qids:
                self.assertTrue(rows[qid]["quality"]["quarantined"], msg=qid)
                self.assertEqual(rows[qid]["quality"]["quarantine_reason"], "missing_required_figure", msg=qid)

    def test_control_nichols_original_readback(self):
        import hashlib
        q = load_course("010159")["010159-tb-339"]
        self.assertFalse(q["quality"]["quarantined"])
        self.assertTrue(q["source"]["url"].endswith("#page=743"))
        self.assertIn("1,3,6,10", q["stem"]["md"])
        self.assertIn("由图补录", q["stem"]["md"])
        self.assertIn("9.5–10 rad/s", q["answer"]["md"])
        f, = q["solution"]["figures"]
        p = ROOT / "courses/010159" / f["path"]
        self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(), f["sha256"])

    def test_control_original_dorf_figure_restored(self):
        rows=load_course("010159")
        q=rows["010159-drill-tut2-01"]
        self.assertFalse(q["quality"]["quarantined"])
        self.assertIn("P2.3", q["source"]["ref"])
        self.assertTrue(q["source"]["url"].endswith("#page=168"))
        self.assertIn("右壁", q["stem"]["md"])
        self.assertEqual(len(q["stem"]["figures"]),1)

    def test_control_partial_tutorial_points_to_recovered_complete_question(self):
        rows=load_course("010159")
        alias=rows["010159-drill-tut1-02"]
        target=rows["010159-exam-2021f-f-12"]
        self.assertTrue(alias["quality"]["quarantined"])
        self.assertEqual(alias["quality"]["overlap_hint"], target["id"])
        self.assertFalse(target["quality"]["quarantined"])
        self.assertTrue(target["stem"].get("figures"))

    def test_ai_homework_recovers_image_inputs(self):
        rows = load_course("011119")
        a = rows["011119-hw-11"]
        self.assertFalse(a["quality"]["quarantined"])
        self.assertIn("TWO+TWO=FOUR", a["stem"]["md"])
        self.assertIn("进位", a["solution"]["md"])
        q = rows["011119-hw-12"]
        self.assertFalse(q["quality"]["quarantined"])
        self.assertIn("WA–NT", q["stem"]["md"])
        self.assertIn("T孤立", q["stem"]["md"])

    def test_ai_abstract_conditions_replace_two_unavailable_figures(self):
        rows=load_course("011119")
        x,y=(rows[f"011119-hw-{i}"] for i in (23,73))
        self.assertFalse(x["quality"]["quarantined"])
        self.assertIn("沿MAX、MIN交替",x["stem"]["md"])
        self.assertIn("任一相关MIN祖先上界",x["answer"]["md"])
        self.assertFalse(y["quality"]["quarantined"])
        self.assertIn("两读数给N条件独立",y["stem"]["md"])
        self.assertIn("(1−2e)²",y["answer"]["md"])
        self.assertIn("观测概率非零",y["solution"]["md"])

    def test_011146_unavailable_homework_figures_stay_quarantined(self):
        rows = load_course("011146")
        for alias, target, reason in [
            ("011146-hw-80", "011146-hw-79", "缺图3"),
            ("011146-hw-103", "011146-hw-101", "流量/容量图"),
        ]:
            with self.subTest(alias=alias):
                self.assertTrue(rows[alias]["quality"]["quarantined"])
                self.assertEqual(rows[alias]["quality"]["overlap_hint"], target)
                self.assertTrue(rows[target]["quality"]["quarantined"])
                self.assertIsNone(rows[target]["quality"]["overlap_hint"])
                self.assertIn(reason, rows[target]["quality"]["quarantine_reason"])
                self.assertFalse(rows[target]["stem"].get("figures"))

    def test_011146_three_missing_figures_recovered_from_visible_source(self):
        import hashlib
        from PIL import Image
        rows = load_course("011146")
        root = Path(__file__).resolve().parents[1] / "courses" / "011146"
        expectations = {
            "011146-exam-2009-f-08": ("总权值为 81", "011146-exam-2009-f-08-redraw.webp"),
            "011146-exam-2019f-f-09": ("最小根改为17", "011146-exam-2019f-f-09-input.webp"),
            "011146-exam-2019f-f-10": ("A→H：-16", "011146-exam-2019f-f-10-weighted.webp"),
        }
        for key, (answer, filename) in expectations.items():
            row = rows[key]
            self.assertFalse(row["quality"]["quarantined"], msg=key)
            self.assertIn(answer, row["answer"]["md"])
            fig, = row["stem"]["figures"]
            path = root / fig["path"]
            self.assertEqual(path.name, filename)
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), fig["sha256"])
            with Image.open(path) as im:
                im.load()
                self.assertEqual(im.size, (fig["width"], fig["height"]))

    def test_011174_cow_duplicate_and_conceptual_active(self):
        rows = load_course("011174")
        self.assertTrue(rows["011174-drill-rev-34"]["quality"]["quarantined"])
        self.assertEqual(rows["011174-drill-rev-34"]["quality"]["overlap_hint"], "011174-drill-cxq-27")
        self.assertFalse(rows["011174-drill-cxq-27"]["quality"]["quarantined"])
        self.assertFalse(rows["011174-exam-2023s-f-03"]["quality"]["quarantined"])
        self.assertFalse(rows["011174-exam-2023s-f-08"]["quality"]["quarantined"])
