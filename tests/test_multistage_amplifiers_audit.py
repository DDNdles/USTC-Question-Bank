import json
from pathlib import Path
import unittest
from fractions import Fraction

ROOT = Path(__file__).resolve().parents[1]


def records(code):
    path = ROOT / "courses" / code / "questions.jsonl"
    return {q["id"]: q for q in map(json.loads, path.read_text().splitlines())}


class MultistageAmplifierAuditTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.le = records("023181")
        cls.oa = records("PHYS1003A")
        cls.ob = records("PHYS1003B")
        cls.atomic = records("PHYS1005A")

    def q(self, suffix):
        return self.le[f"023181-tb-{suffix}"]

    def test_restore_printed_figure_assignments(self):
        common_source = self.q("hw-3.13")["stem"]["figures"][0]
        differential = self.q("hw-3.14")["stem"]["figures"][0]
        self.assertIn("印刷图 P3.13", common_source["alt"])
        self.assertIn("印刷图 P3.14", differential["alt"])
        self.assertNotEqual(common_source["sha256"], differential["sha256"])
        self.assertIn("镜像", common_source["alt"])
        self.assertTrue(self.q("hw-3.15")["quality"]["quarantined"])
        self.assertTrue(self.q("st-3.5")["quality"]["quarantined"])

    def test_loaded_differential_gain_and_test_design_polarity(self):
        e = (Fraction(6) - Fraction(7, 10)) / (2*Fraction(51, 10) + Fraction(1, 20))
        rpi = Fraction(1, 10) + 81 * Fraction(26, 1000)/e
        gain = -80 * Fraction(10, 3)/(rpi+81*Fraction(1, 20))
        self.assertEqual(round(float(gain), 2), -32.43)
        self.assertIn("-32.43", self.q("ex-3.3.3")["answer"]["md"])
        self.assertIn("-418", self.q("hw-3.22")["answer"]["md"])
        self.assertIn("不是Multisim实测", self.q("hw-3.22")["answer"]["md"])

    def test_cross_course_optics_mock_directs_to_active_full_records(self):
        mapped = []
        for i in range(1, 18):
            q = self.oa[f"PHYS1003A-exam-2020f-f-{i:02d}"]
            self.assertTrue(q["quality"]["quarantined"])
            target_id = q["quality"]["overlap_hint"]
            self.assertTrue(target_id.startswith("PHYS1003B-notes-lec-"))
            self.assertFalse(self.ob[target_id]["quality"]["quarantined"])
            mapped.append(target_id)
        self.assertEqual(len(set(mapped)), 17)

    def test_printed_atomic_choice_key_retained_as_evidence_not_answer(self):
        q = self.atomic["PHYS1005A-exam-2016-f-01"]
        self.assertEqual(q["answer"]["md"], "B")
        self.assertEqual(q["answer"]["origin"], "ai")
        self.assertIn("4/9", q["solution"]["md"].replace(" ", ""))
