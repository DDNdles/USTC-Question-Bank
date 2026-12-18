"""Regression checks for distinctions lost in the imported electrodynamics solutions."""
import json
import math
import unittest
from pathlib import Path

COURSE = Path(__file__).resolve().parents[1] / "courses" / "022057"
ROWS = {q["id"]: q for q in map(json.loads, (COURSE / "questions.jsonl").read_text(encoding="utf-8").splitlines())}


def record(short):
    return ROWS["022057-" + short]


class TestElectrodynamicsAudit(unittest.TestCase):
    def test_timelike_events_have_a_colocated_frame(self):
        q = record("exam-2016-f-16")
        self.assertIn("不能同时", q["answer"]["md"])
        self.assertIn("同地", q["answer"]["md"])
        dt, dx = 4*math.sqrt(3)-2, 2
        beta = 1/(2*math.sqrt(3)-1)
        self.assertAlmostEqual(dx-beta*dt, 0)
        self.assertGreater(dt-beta*dx, 0)
        self.assertLess(beta, 1)

    def test_course_corrects_constraint_count_and_sine_derivative(self):
        self.assertIn("两条二类约束", record("exam-2023-m-06")["answer"]["md"])
        self.assertIn(r"\sin\phi", record("exam-2025-m-03")["answer"]["md"])
        x, h = .4, 1.e-6
        potential = lambda y: 2*math.sin(y/2)**2
        self.assertAlmostEqual((potential(x+h)-potential(x-h))/(2*h), math.sin(x), places=8)

    def test_image_dipole_and_waveguide_degeneracy(self):
        self.assertIn("磁偶极和电四极", record("exam-2016-f-05")["answer"]["md"])
        self.assertIn("TEM", record("exam-2025-f-18")["answer"]["md"])
        self.assertTrue(record("exam-2020s-f-13")["solution"]["figures"])

    def test_current_dimensions_and_pure_gauge(self):
        a = record("tb-02")["answer"]["md"]
        self.assertIn("/(2r_2)", a)
        r1, r2, chi, j = .5, 1.4, 2.1, 7
        surface_current = -chi*(r2*r2-r1*r1)*j/(2*r2)
        self.assertAlmostEqual(surface_current*2*math.pi*r2 + chi*j*math.pi*(r2*r2-r1*r1), 0)
        self.assertIn("不受色散限制", record("exam-2026-f-21")["answer"]["md"])

    def test_aliases_key_integrity_and_owned_figures(self):
        for q in ROWS.values():
            target = q["quality"].get("overlap_hint")
            if target in ROWS:
                self.assertFalse(ROWS[target]["quality"]["quarantined"], msg=q["id"])
            if q["type"] == "single":
                self.assertIn(q["answer"]["md"], {o["key"] for o in q["options"]}, msg=q["id"])
            for block in (q["stem"], q["answer"], q["solution"], *q["options"]):
                for f in block.get("figures", []):
                    self.assertTrue((COURSE / f["path"]).is_file(), msg=q["id"])
