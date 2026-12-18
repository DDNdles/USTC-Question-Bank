"""Question-level checks for the electromagnetism A audit."""
import json
import math
import unittest
from pathlib import Path

COURSE = Path(__file__).resolve().parents[1] / "courses" / "PHYS1004A"
ROWS = {q["id"]: q for q in map(json.loads, (COURSE / "questions.jsonl").read_text(encoding="utf8").splitlines())}


def item(suffix):
    return ROWS["PHYS1004A-" + suffix]


class TestEMQuestionAudit(unittest.TestCase):
    def test_alternating_dipoles_from_drawing(self):
        q = item("exam-2026s-m2-05")
        self.assertIn(r"\cos(2\theta)", q["answer"]["md"])
        self.assertIn("边中点", q["stem"]["md"])
        for theta in (0, 0.25, 0.91, math.pi/2):
            u, v = math.cos(theta), math.sin(theta)
            value = 0
            for x in (-1, 0, 1):
                for y in (-1, 0, 1):
                    d = math.hypot(x,y)
                    if not d:
                        continue
                    w = v if x*y else -v
                    value += (3*(u*x+v*y)*(u*x+w*y)/d**2 - (u*u+v*w))/d**3
            self.assertAlmostEqual(value, 2*math.cos(2*theta) + 1/math.sqrt(2))

    def test_cavity_image_is_outward(self):
        self.assertIn(r"\vec F_1=+", item("exam-2021s-m-05")["answer"]["md"])
        radius, charge = 2.2, 1.7
        def energy(x):
            return -0.5*charge**2*radius/(radius**2-x**2)
        x, step = 1.1, 1e-5
        force = -(energy(x+step)-energy(x-step))/(2*step)
        self.assertGreater(force, 0)
        self.assertAlmostEqual(force, charge**2*radius*x/(radius**2-x**2)**2, places=8)

    def test_magnetic_work_and_coaxial_energy(self):
        self.assertIn(r"\ln\dfrac{b+a}{b-a}<0", item("drill-magnet-07")["answer"]["md"])
        self.assertIn("(q_1+q_2)^2", item("exam-2023s-m-02")["answer"]["md"])
        self.assertIn("有限", item("exam-2023s-m-02")["answer"]["md"])
        b, a = 4., 2.
        delta_flux = math.log(1.) - math.log((b+a)/(b-a))
        self.assertLess(delta_flux, 0)

    def test_sources_and_cross_references(self):
        for old, new in (("02","02"),("04","03")):
            rec = item("exam-2026s-f2-"+old)
            target = item("exam-2026s-f-"+new)
            self.assertEqual(rec["quality"]["overlap_hint"], target["id"])
            self.assertTrue(rec["quality"]["quarantined"])
            self.assertFalse(target["quality"]["quarantined"])
            self.assertTrue(target["stem"]["figures"])
        for suffix in ("exam-2021s-m-04","exam-2026s-m3-01"):
            self.assertTrue(item(suffix)["quality"]["quarantined"])

    def test_sample_items_have_exact_keys_and_solution_figure(self):
        for n in range(12,22):
            rec = item(f"exam-2023s-m2-{n:02d}")
            self.assertEqual(rec["type"], "single")
            self.assertIn(rec["answer"]["md"], {o["key"] for o in rec["options"]})
        figure = item("exam-2023s-m2-10")["solution"]["figures"][0]
        self.assertTrue((COURSE / figure["path"]).is_file())
