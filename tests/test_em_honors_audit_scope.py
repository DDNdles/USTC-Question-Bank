"""Regression checks for restored PHYS1004H exam questions and aliases."""
import json
import unittest
from pathlib import Path

P = Path(__file__).resolve().parents[1] / "courses/PHYS1004H/questions.jsonl"
ROWS = {q["id"]: q for q in map(json.loads, P.read_text(encoding="utf8").splitlines())}
PREFIX = "PHYS1004H-exam-"


class HonorsElectromagnetism(unittest.TestCase):
    def test_two_transcriptions_target_same_questions(self):
        for i in range(1, 20):
            q = ROWS[PREFIX + f"2024s-m-{i:02}"]
            group = 1 if i <= 5 else 6 if i <= 10 else 11 if i <= 14 else 15
            self.assertTrue(q["quality"]["quarantined"])
            target = PREFIX + f"2024s-m2-{group:02}"
            self.assertEqual(q["quality"]["overlap_hint"], target)
            self.assertFalse(ROWS[target]["quality"]["quarantined"])

    def test_sphere_plane_force_is_energy_derivative(self):
        ans = ROWS[PREFIX + "2024s-m2-06"]["answer"]["md"]
        self.assertIn("a^3/(2d^3)", ans)
        self.assertIn("a^3/(8d^3)", ans)
        a, d, h = 0.4, 2.3, 1e-5
        def energy(x):
            return 0.5 * (1/a - 1/(2*x) - a**3/(2*x)**4)
        self.assertAlmostEqual(-(energy(d+h)-energy(d-h))/(2*h),
                               -(1+a**3/(2*d**3))/(4*d*d), places=9)

    def test_student_solution_is_not_official(self):
        for term, size in (("2025s-m", 12), ("2025s-f", 16)):
            for i in range(1, size + 1):
                row = ROWS[PREFIX + f"{term}-{i:02}"]
                self.assertNotEqual(row["answer"]["origin"], "official")
                self.assertIn("25SpEMHMid.pdf#page=", row["source"]["url"])
        row = ROWS[PREFIX + "2025s-f-12"]
        self.assertIn(r"n=\sqrt{\mu_r\varepsilon_r}", row["answer"]["md"])
        self.assertIn(r"|\mathbf E|^2\hat{\mathbf k}/v", row["solution"]["md"])
