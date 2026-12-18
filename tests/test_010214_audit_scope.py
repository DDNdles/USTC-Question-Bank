"""Regression checks for audited Computer Control (010214) solutions and OCR quarantines."""
import json
import math
import unittest
from pathlib import Path

COURSE = Path(__file__).resolve().parents[1] / "courses" / "010214"
ROWS = {
    q["id"]: q
    for q in map(json.loads, (COURSE / "questions.jsonl").read_text(encoding="utf-8").splitlines())
    if q
}


def record(short: str) -> dict:
    return ROWS["010214-" + short]


class TestComputerControlAudit(unittest.TestCase):
    def test_2022_deadbeat_and_ripple_free_delay_two(self):
        a = math.exp(-0.2)
        b = 1.0 - a
        self.assertAlmostEqual(b, 0.181269, places=5)
        self.assertAlmostEqual(1.0 / b, 5.516656, places=4)

        q11 = record("exam-2022f-f-11")
        self.assertFalse(q11["quality"]["quarantined"])
        self.assertIn("0.1813z^{-2}", q11["answer"]["md"])
        self.assertIn("1-z^{-2}", q11["answer"]["md"])
        self.assertIn("3z^{-2}-2z^{-3}", q11["answer"]["md"])

        q12 = record("exam-2022f-f-12")
        self.assertFalse(q12["quality"]["quarantined"])
        self.assertIn("0.1813z^{-2}", q12["answer"]["md"])
        self.assertIn("1-z^{-2}", q12["answer"]["md"])
        self.assertIn("0.2", q12["answer"]["md"])

    def test_z_transform_cancellation_and_lyapunov_indefinite_matrix(self):
        q17 = record("tb-17")
        self.assertNotIn("?", q17["solution"]["md"])
        self.assertNotIn("(1-z^{-1})", q17["answer"]["md"])
        self.assertIn("1-e^{-T}z^{-1}", q17["answer"]["md"])

        # Discrete Lyapunov equation A^T P A - P = -I for A = diag(1.5, -0.5)
        p11 = -1.0 / (1.5**2 - 1.0)
        p22 = -1.0 / ((-0.5) ** 2 - 1.0)
        self.assertAlmostEqual(p11, -0.8, places=9)
        self.assertAlmostEqual(p22, 4.0 / 3.0, places=9)
        q53 = record("tb-53")
        self.assertIn("-4/5", q53["answer"]["md"])
        self.assertIn("4/3", q53["answer"]["md"])
        self.assertIn("不定", q53["answer"]["md"])

    def test_routh_zoh_bounds_and_difference_equation(self):
        for T_val, expected in [(0.1, 20.34), (1.0, 2.39)]:
            eT = math.exp(-T_val)
            b2 = 1.0 - eT - T_val * eT
            self.assertAlmostEqual((1.0 - eT) / b2, expected, places=2)
        q45 = record("tb-45")
        self.assertIn("零阶保持器", q45["stem"]["md"])
        self.assertNotIn("?", q45["solution"]["md"])

        q35 = record("tb-35")
        self.assertNotIn("?", q35["solution"]["md"])
        self.assertIn("y(1)=-1", q35["answer"]["md"])

        q63 = record("tb-63")
        self.assertIn("0.8T^{2}", q63["answer"]["md"])
        self.assertIn("1.25(1-e^{-0.8T})", q63["answer"]["md"])

    def test_exercise_5_9_part2_deadbeat_and_ripple_free(self):
        e1 = math.exp(-1.0)
        c1, c2 = e1, 1.0 - 2.0 * e1
        zero = c2 / c1
        self.assertAlmostEqual(zero, 0.71828, places=4)
        self.assertAlmostEqual(1.0 / (1.0 - e1), 1.58198, places=4)

        for short in ("tb-84", "tb-85", "tb-86"):
            q = record(short)
            self.assertFalse(q["quality"]["quarantined"])
            self.assertNotIn("?", q["answer"]["md"])
            self.assertNotIn("?", q["solution"]["md"])

        self.assertIn("1.5820", record("tb-85")["answer"]["md"])
        self.assertIn("能", record("tb-86")["answer"]["md"])
        self.assertIn("不能", record("tb-86")["answer"]["md"])

    def test_corrupted_ocr_duplicates_and_incomplete_records_quarantined(self):
        dup_map = {
            "tb-73": "010214-exam-2009f-f-14",
            "tb-74": "010214-exam-2009f-f-15",
            "tb-75": "010214-exam-2009f-f-16",
            "tb-76": "010214-exam-2009f-f-17",
            "tb-81": "010214-exam-2007f-f-08",
            "tb-82": "010214-exam-2007f-f-09",
            "tb-83": "010214-exam-2007f-f-10",
        }
        for short, target in dup_map.items():
            q = record(short)
            self.assertTrue(q["quality"]["quarantined"], msg=short)
            self.assertEqual(q["quality"]["overlap_hint"], target)
            self.assertFalse(ROWS[target]["quality"]["quarantined"], msg=target)

        for short in ("tb-54", "tb-55", "tb-58", "tb-59", "tb-60", "tb-61", "tb-69", "tb-79", "tb-80"):
            q = record(short)
            self.assertTrue(q["quality"]["quarantined"], msg=short)
            self.assertTrue(q["quality"]["quarantine_reason"], msg=short)
