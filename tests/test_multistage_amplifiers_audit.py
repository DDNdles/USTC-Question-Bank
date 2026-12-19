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

    def test_frequency_response_prompt_assets_and_triple_pole(self):
        p43 = self.q("hw-4.3")
        p44 = self.q("hw-4.4")
        self.assertIn("印刷P4.3", p43["stem"]["figures"][0]["alt"])
        self.assertIn("印刷P4.4", p44["stem"]["figures"][0]["alt"])
        self.assertIn("5.10", p44["answer"]["md"])
        f = 10000 * (2**(1/3)-1)**.5
        self.assertAlmostEqual((1 + (f/10000)**2)**(-1.5), 2**-.5)
        computed = self.q("hw-4.6")
        self.assertIn("66.02", computed["answer"]["md"])
        self.assertIn("audit-bode.svg", computed["solution"]["figures"][0]["path"])

    def test_conditional_capacitance_and_pole_vs_cutoff(self):
        q = self.q("ex-4.3.4")
        self.assertIn("若 $C=1", q["answer"]["md"])
        self.assertIn("没有数值", q["solution"]["md"])
        pair = self.q("hw-4.8")
        self.assertIn("9.892", pair["answer"]["md"])
        check = 1 / (2*3.141592653589793*.025) / ((2**.5-1)**.5)
        self.assertAlmostEqual(check, 9.892, places=3)

    def test_feedback_critical_gain_uses_actual_phase_not_bode_corner(self):
        a,b=10_000,100_000
        crit=Fraction((a+2*b)*(b*b+2*a*b)-a*b*b, 10_000*a*b*b)
        self.assertEqual(crit, Fraction(121, 50000))
        self.assertIn("0.00242", self.q("hw-5.12")["answer"]["md"])
        self.assertIn("0.0242", self.q("ex-5.3.13")["answer"]["md"])

    def test_fault_polarity_and_wrong_figure_do_not_train_answer(self):
        self.assertIn("1/+14", self.q("hw-5.17")["answer"]["md"])
        for key in ("hw-5.18", "hw-5.19"):
            q=self.q(key)
            self.assertTrue(q["quality"]["quarantined"])
            self.assertFalse(q["stem"]["figures"])
