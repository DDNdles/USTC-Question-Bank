import json
import math
import unittest
from pathlib import Path

P = Path(__file__).resolve().parents[1] / "courses/PHYS1004B/questions.jsonl"
ROWS = {q["id"]: q for q in map(json.loads, P.read_text(encoding="utf8").splitlines())}

def item(s):
    return ROWS["PHYS1004B-" + s]

class TutorialPhysics(unittest.TestCase):
    def test_no_dangling_or_chained_alias_in_audited_snapshot(self):
        for q in ROWS.values():
            if q["quality"]["quarantined"] and q["quality"]["overlap_hint"]:
                target = ROWS[q["quality"]["overlap_hint"]]
                self.assertFalse(target["quality"]["quarantined"])

    def test_no_second_exam_for_duplicate_end_page(self):
        for i in range(1, 5):
            alias = item(f"exam-2020s-f2-{i:02}")
            self.assertEqual(alias["quality"]["overlap_hint"], "PHYS1004B-exam-2020s-f-18")
        self.assertIn("20SpEMAFinal.pdf#page=3", item("exam-2020s-f-18")["source"]["url"])

    def test_induction_sign_and_response_energy(self):
        self.assertIn("+0.790", item("drill-tut4-23")["answer"]["md"])
        self.assertIn(r"+\Phi_m^2/(2L)", item("drill-tut4-31")["answer"]["md"])
        def flux(z):
            return (1+z*z)**-1.5
        def energy(z):
            return flux(z)**2/2
        z, h = 0.85, 1e-5
        grad = (energy(z+h)-energy(z-h))/(2*h)
        self.assertAlmostEqual(-grad, 3*z/(1+z*z)**4, places=8)

    def test_image_interface_and_piston(self):
        self.assertIn(r"(\rho^2+h^2)^{3/2}", item("drill-tut2-10")["answer"]["md"])
        self.assertIn(r"\pm L\sqrt", item("drill-tut2-16")["answer"]["md"])
        for q2 in (0.8, 1, 1.4):
            def force(x):
                return x * (q2 - 1/(1-x*x))
            self.assertEqual(force(0), 0)
            self.assertEqual(force(0.01)<0, q2<=1)
            if q2>1:
                for root in (-math.sqrt(1-1/q2),math.sqrt(1-1/q2)):
                    self.assertAlmostEqual(force(root),0)
                    self.assertGreater(force(root-0.001),force(root+0.001))
