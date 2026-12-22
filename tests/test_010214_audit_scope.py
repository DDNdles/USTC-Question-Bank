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
        b = 3.0 * (1.0 - a)  # visible on the source scan, not the former missing gain
        self.assertAlmostEqual(b, 0.5438077407660546)
        self.assertAlmostEqual(1.0 / b, 1.838885188709)

        q11 = record("exam-2022f-f-11")
        self.assertFalse(q11["quality"]["quarantined"])
        self.assertIn("3e^{-0.1s}", q11["stem"]["md"])
        self.assertIn("bq^2/(1-aq)", q11["answer"]["md"])
        self.assertIn("1-3q^2+2q^3", q11["answer"]["md"])
        self.assertIn("随后恒 $1/3$",q11["solution"]["md"])

        q12 = record("exam-2022f-f-12")
        self.assertTrue(q12["quality"]["quarantined"])
        self.assertEqual(q12["quality"]["overlap_hint"], "010214-exam-2022f-f-11")

    def test_z_transform_cancellation_and_lyapunov_indefinite_matrix(self):
        q17 = record("tb-17")
        self.assertEqual(q17["quality"]["overlap_hint"], "010214-tb-16")
        q16 = record("tb-16")
        self.assertFalse(q16["quality"]["quarantined"])
        self.assertIn("k(1-e^{-T/T_1})q/(1-e^{-T/T_1}q)",q16["answer"]["md"])
        self.assertIn("不额外除",q16["solution"]["md"])

        # Discrete Lyapunov equation A^T P A - P = -I for A = diag(1.5, -0.5)
        p11 = -1.0 / (1.5**2 - 1.0)
        p22 = -1.0 / ((-0.5) ** 2 - 1.0)
        self.assertAlmostEqual(p11, -0.8, places=9)
        self.assertAlmostEqual(p22, 4.0 / 3.0, places=9)
        q53 = record("tb-53")
        self.assertEqual(q53["quality"]["overlap_hint"],"010214-tb-52")
        source=record("tb-52")
        self.assertIn("-4/5", source["answer"]["md"])
        self.assertIn("4/3", source["answer"]["md"])
        self.assertIn("不定", source["answer"]["md"])
        self.assertIn("[-4.8,1.4]", source["stem"]["md"])

    def test_routh_zoh_bounds_and_difference_equation(self):
        for T_val, expected in [(0.1, 20.34), (1.0, 2.39)]:
            eT = math.exp(-T_val)
            b2 = 1.0 - eT - T_val * eT
            self.assertAlmostEqual((1.0 - eT) / b2, expected, places=2)
        q45 = record("tb-45")
        self.assertIn("零阶保持器", q45["stem"]["md"])
        self.assertNotIn("?", q45["solution"]["md"])

        q35 = record("tb-35")
        self.assertEqual(q35["quality"]["overlap_hint"],"010214-tb-34")
        q34=record("tb-34")
        self.assertIn("y[0]=1,y[1]=-1",q34["stem"]["md"])
        self.assertIn("1,-1,2,-4,8",q34["solution"]["md"])
        self.assertIn("Y=(z+1)/(z+2)",q34["answer"]["md"])

        q63 = record("tb-63")
        self.assertEqual(q63["quality"]["overlap_hint"],"010214-tb-62")
        q62 = record("tb-62")
        self.assertIn("0.8s+1",q62["stem"]["md"])
        self.assertIn("0.2(1-a)q/(1-aq)",q62["answer"]["md"])

    def test_exercise_5_9_part2_deadbeat_and_ripple_free(self):
        e1 = math.exp(-1.0)
        c1, c2 = e1, 1.0 - 2.0 * e1
        zero = c2 / c1
        self.assertAlmostEqual(zero, 0.71828, places=4)
        self.assertAlmostEqual(1.0 / (1.0 - e1), 1.58198, places=4)
        for short in ("tb-82","tb-83","tb-84","tb-85","tb-86"):
            self.assertEqual(record(short)["quality"]["overlap_hint"],"010214-tb-81")
        q81=record("tb-81")
        self.assertFalse(q81["quality"]["quarantined"])
        self.assertIn("1.5820",q81["solution"]["md"])
        self.assertIn("不能按加速度",q81["answer"]["md"])

    def test_textbook_originals_are_not_mislabeled_as_other_exam_subparts(self):
        for short in ("tb-74","tb-75","tb-76"):
            self.assertEqual(record(short)["quality"]["overlap_hint"],"010214-tb-73")
        self.assertIn("(z-0.9)^2",record("tb-73")["stem"]["md"])
        self.assertIn("1.3-1.91q+0.81q^2",record("tb-73")["solution"]["md"])
        self.assertFalse(record("tb-68")["quality"]["quarantined"])
        self.assertFalse(record("tb-79")["quality"]["quarantined"])
        self.assertTrue(record("tb-70")["quality"]["quarantined"])
        self.assertIsNone(record("tb-70")["quality"]["overlap_hint"])
        self.assertIn("不提供原法唯一评分键",record("tb-70")["quality"]["quarantine_reason"])
