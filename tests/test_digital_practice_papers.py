import hashlib
import json
from pathlib import Path
import unittest


class DigitalPracticePaperAudit(unittest.TestCase):
    def setUp(self):
        self.course = Path(__file__).resolve().parents[1] / "courses/210050"
        self.questions = {q["id"]: q for q in map(json.loads, (self.course / "questions.jsonl").read_text("utf-8").splitlines())}

    def test_shared_circuit_primary_and_archived_subquestions(self):
        p = "210050-paper2-04-01"
        self.assertIn("L\u3001Z\u3001H\u3001L\u3001L", self.questions[p]["answer"]["md"])
        self.assertFalse(self.questions[p]["quality"]["quarantined"])
        for index in range(2, 6):
            q = self.questions[f"210050-paper2-04-{index:02d}"]
            self.assertTrue(q["quality"]["quarantined"])
            self.assertEqual(q["quality"]["overlap_hint"], p)
            self.assertFalse(q["stem"]["figures"])

    def test_true_binary_terminal_decode(self):
        q = self.questions["210050-paper2-06-01"]
        f, = q["solution"]["figures"]
        svg = (self.course / f["path"]).read_bytes()
        self.assertEqual(hashlib.sha256(svg).hexdigest(), f["sha256"])
        self.assertIn(b"M=0 AND Q=1011", svg)
        self.assertIn(b"OR M=1 AND Q=1001", svg)
        for mode, modulus in ((0, 12), (1, 10)):
            exact = [n for n in range(16) if (n & 0b1101) == 0b1001 and ((n >> 1 & 1) ^ mode)]
            self.assertEqual(exact, [modulus - 1])
