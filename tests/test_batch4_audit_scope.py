"""Regression checks for Batch 4 audit (210070, 010196, EE2003)."""
import json
from hashlib import sha256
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


class TestBatch4Audit(unittest.TestCase):
    def test_010196_missing_figures_and_valid_short_stems(self):
        rows = load_course("010196")
        # Two formerly missing figures were located in the textbook and independently redrawn.
        for qid, figure in (
            ("010196-tb-55", "010196-tb-55-tachometer"),
            ("010196-tb-63", "010196-tb-63-fiber-gap"),
        ):
            q = rows[qid]
            self.assertFalse(q["quality"]["quarantined"], msg=qid)
            self.assertIsNone(q["quality"]["overlap_hint"], msg=qid)
            self.assertEqual([f["id"] for f in q["stem"]["figures"]], [figure])
            asset = q["stem"]["figures"][0]
            path = ROOT / "courses" / "010196" / asset["path"]
            self.assertEqual(asset["sha256"], sha256(path.read_bytes()).hexdigest())

        # Three short records are now restored to their full original multi-part questions.
        for suffix, parent in ((68, 11), (69, 25), (70, 29)):
            old, primary = rows[f"010196-tb-{suffix:02d}"], rows[f"010196-tb-{parent:02d}"]
            self.assertTrue(old["quality"]["quarantined"])
            self.assertEqual(old["quality"]["overlap_hint"], primary["id"])
            self.assertFalse(primary["quality"]["quarantined"])

        # Text-solvable and definition short stems must remain active
        for qid in (
            "010196-tb-10",
            "010196-hw-24",
            "010196-exam-undated-f-19",
            "010196-exam-undated-f-20",
        ):
            self.assertFalse(rows[qid]["quality"]["quarantined"], msg=qid)

    def test_ee2003_duplicates_quarantined_preserving_official_and_distinct_options(self):
        rows = load_course("EE2003")
        dup_map = {
            "EE2003-exam-2020s-f-34": "EE2003-tb-hw-4.40",
            "EE2003-exam-2024s-quiz-08": "EE2003-supp-1.19",
            "EE2003-exam-2024s-quiz-10": "EE2003-supp-2.27",
            "EE2003-exam-2024s-quiz-13": "EE2003-supp-3.37",
            "EE2003-exam-2024s-quiz-16": "EE2003-supp-4.65",
            "EE2003-exam-2024s-quiz-19": "EE2003-exam-2020s-f-13",
        }
        for dup, canon in dup_map.items():
            self.assertTrue(rows[dup]["quality"]["quarantined"], msg=dup)
            self.assertEqual(rows[dup]["quality"]["quarantine_reason"], "duplicate_source_question", msg=dup)
            self.assertEqual(rows[dup]["quality"]["overlap_hint"], canon, msg=dup)
            self.assertFalse(rows[canon]["quality"]["quarantined"], msg=canon)

        # Official Cache answer (C) must be preserved over conflicting AI quiz copy (A)
        self.assertEqual(rows["EE2003-supp-3.37"]["answer"]["origin"], "official")
        self.assertEqual(rows["EE2003-supp-3.37"]["answer"]["md"], "C")

        # Ambiguous combinations are ungraded but not collapsed into a quiz copy.
        rom = rows["EE2003-supp-3.32"]
        self.assertTrue(rom["quality"]["quarantined"])
        self.assertIsNone(rom["quality"]["overlap_hint"])
        self.assertIn("选项不全", rom["quality"]["quarantine_reason"])
        self.assertEqual(rom["answer"]["md"], "D")
        self.assertEqual([o["md"] for o in rom["options"]],["I、III","II、III","III、IV","V、VI"])

        # Distinct option sets / formats remain active
        for qid in (
            "EE2003-exam-2024s-quiz-12",
            "EE2003-exam-2020s-f-12",
            "EE2003-exam-2024s-quiz-07",
            "EE2003-tb-hw-8.50",
        ):
            self.assertFalse(rows[qid]["quality"]["quarantined"], msg=qid)

    def test_210070_text_embedded_graphs_and_distinct_formats_active(self):
        rows = load_course("210070")
        for qid in (
            "210070-exam-2008f-f-10",
            "210070-exam-undated-x-07",
            "210070-exam-2008f-f-11",
            "210070-yg-zh-c-02",
            "210070-cs2502a-2023-b-02",
            "210070-sim2-03",
            "210070-drill-chap3579-16",
            "210070-drill-chap3579-18",
            "210070-drill-chap3579-19",
            "210070-drill-chap3579-20",
            "210070-drill-chap3579-21",
            "210070-drill-chap2468-18",
            "210070-drill-chap2468-19",
        ):
            self.assertFalse(rows[qid]["quality"]["quarantined"], msg=qid)
