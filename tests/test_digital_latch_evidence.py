from pathlib import Path
import hashlib
import json
import unittest

ROOT = Path(__file__).resolve().parents[1] / "courses" / "210050"

class DigitalLatchEvidenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with (ROOT / "questions.jsonl").open(encoding="utf-8") as f:
            cls.rows = {r["id"]: r for r in map(json.loads, f)}

    def test_exercise_has_a_distinct_solution_waveform(self):
        r = self.rows["210050-tb-hw-5.1"]
        data = [r[section]["figures"][0] for section in ("stem", "solution")]
        for f in data:
            self.assertEqual(hashlib.sha256((ROOT / f["path"]).read_bytes()).hexdigest(), f["sha256"])
        self.assertNotEqual(data[0]["sha256"], data[1]["sha256"])
        self.assertIn("(1,1)", r["answer"]["md"])

    def test_figure_solutions_are_not_in_the_stem(self):
        for n in (1, 2):
            r = self.rows[f"210050-tb-ex-5-3-{n}"]
            solution_refs = {f["sha256"] for f in r["solution"]["figures"]}
            stem_refs = {f["sha256"] for f in r["stem"]["figures"]}
            self.assertTrue(solution_refs and stem_refs)
            self.assertFalse(solution_refs & stem_refs)

    def test_jk_truth_table_and_stated_output_follow_the_same_order(self):
        r = self.rows["210050-tb-hw-5.9"]
        self.assertIn("00 \u4fdd\u6301\u300101 \u6e05\u96f6\u300110 \u7f6e\u4f4d\u300111 \u7ffb\u8f6c", r["solution"]["md"])
        self.assertIn("0\u30010\u30011\u30010\u30011", r["answer"]["md"])

    def test_literal_feedback_is_distinct_from_corrected_pulse_design(self):
        r = self.rows["210050-tb-hw-5.22"]
        self.assertIn("$D=Q", r["solution"]["steps"][0])
        self.assertIn(r"$D=\bar Q", r["solution"]["steps"][2])
        self.assertEqual(r["answer"]["origin"], "ai")
        refs = {f["sha256"] for f in r["solution"]["figures"]}
        self.assertEqual(len(refs), 2)
        self.assertNotIn(r["stem"]["figures"][0]["sha256"], refs)

    def test_decade_cascade_reload_uses_low_digit_enable(self):
        # High-stage terminal carry is gated by the low-stage carry.
        high, low = 7, 0
        observed = []
        for _ in range(30):
            observed.append(10 * high + low)
            enable = int(low == 9)
            high, low = (7 if high == 9 and enable else high + enable), (low + 1) % 10
        self.assertEqual(observed, list(range(70, 100)))
        self.assertEqual((high, low), (7, 0))
        answer = self.rows["210050-tb-hw-6.19"]["answer"]["md"]
        self.assertIn("ET", answer)
        self.assertIn("99", answer)
        self.assertIn("70", answer)

    def test_lamp_duplicate_preserves_the_alternate_wiring(self):
        canonical = self.rows["210050-tb-ex-6-3-5"]
        duplicate = self.rows["210050-tb-hw-6.30"]
        self.assertFalse(canonical["quality"]["quarantined"])
        self.assertTrue(duplicate["quality"]["quarantined"])
        self.assertEqual(duplicate["quality"]["overlap_hint"], canonical["id"])
        self.assertIn("74HC153", canonical["solution"]["md"])
        self.assertIn("sol-mux-alternative", {f["id"] for f in canonical["solution"]["figures"]})
