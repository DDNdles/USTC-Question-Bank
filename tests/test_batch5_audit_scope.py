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
            "PHYS1010-sol-ex4-02": "PHYS1010-sol-set41-24",
            "PHYS1010-sol-chp3-01": "PHYS1010-sol-ex2-04",
            "PHYS1010-drill-lec-09": "PHYS1010-sol-ex3-01",
        }
        for dup, canon in dup_map.items():
            self.assertTrue(rows[dup]["quality"]["quarantined"], msg=dup)
            self.assertEqual(rows[dup]["quality"]["quarantine_reason"], "duplicate_source_question", msg=dup)
            self.assertEqual(rows[dup]["quality"]["overlap_hint"], canon, msg=dup)
            self.assertFalse(rows[canon]["quality"]["quarantined"], msg=canon)

    def test_missing_required_figures_batch5(self):
        expected = {
            "011146": [
                "011146-exam-2009-f-08",
                "011146-exam-2019f-f-09",
                "011146-exam-2019f-f-10",
                "011146-hw-40",
                "011146-hw-79",
                "011146-hw-80",
                "011146-hw-103",
            ],
            "010159": [
                "010159-tb-339",
                "010159-drill-tut1-01",
                "010159-drill-tut1-02",
                "010159-drill-tut2-01",
            ],
            "011119": [
                "011119-hw-11",
                "011119-hw-12",
                "011119-hw-23",
                "011119-hw-73",
            ],
            "011174": [
                "011174-exam-2022s-quiz-26",
                "011174-hw-03",
                "011174-hw-04",
                "011174-hw-05",
                "011174-hw-06",
                "011174-hw-10",
            ],
        }
        for cid, qids in expected.items():
            rows = load_course(cid)
            for qid in qids:
                self.assertTrue(rows[qid]["quality"]["quarantined"], msg=qid)
                self.assertEqual(rows[qid]["quality"]["quarantine_reason"], "missing_required_figure", msg=qid)

    def test_011174_cow_duplicate_and_conceptual_active(self):
        rows = load_course("011174")
        self.assertTrue(rows["011174-drill-rev-34"]["quality"]["quarantined"])
        self.assertEqual(rows["011174-drill-rev-34"]["quality"]["overlap_hint"], "011174-drill-cxq-27")
        self.assertFalse(rows["011174-drill-cxq-27"]["quality"]["quarantined"])
        self.assertFalse(rows["011174-exam-2023s-f-03"]["quality"]["quarantined"])
        self.assertFalse(rows["011174-exam-2023s-f-08"]["quality"]["quarantined"])
