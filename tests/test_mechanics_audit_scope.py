"""Physics and source-boundary regressions from the mechanics paper audit."""
import json
import math
import unittest
from pathlib import Path

COURSE = Path(__file__).resolve().parents[1] / "courses" / "022392"
DATA = {r["id"]: r for r in map(json.loads, (COURSE / "questions.jsonl").read_text(encoding="utf-8").splitlines())}


def entry(short):
    return DATA["022392-exam-" + short]


class TestMechanicsAudit(unittest.TestCase):
    def test_kepler_sign_gives_initial_radial_momentum(self):
        q = entry("2018-f-01")
        self.assertIn(r"1+\epsilon\cos\theta", q["answer"]["md"])
        eps, h = .3, 1.e-6
        r = lambda a: 1 / (1 + eps * math.cos(a))
        self.assertAlmostEqual((r(math.pi/2+h)-r(math.pi/2-h))/(2*h), eps, places=7)

    def test_plate_is_not_intermediate_axis_separatrix(self):
        a = entry("2021f-f-14")
        self.assertIn("(3,2,1)", a["answer"]["md"])
        self.assertIn("1/9", a["answer"]["md"])
        self.assertTrue(a["stem"]["figures"])
        # With unit angular speed and Omegas (sqrt(3)/2,0,1/2), M^2 - 2*I2*T != 0.
        self.assertNotAlmostEqual(9*3/4 + 1/4, 2*(3*3/4 + 1/4))

    def test_sample_attribution_and_time_momentum(self):
        a = entry("2020-m-04")
        self.assertIn("SampleTMAMidZJJ.pdf", a["source"]["url"])
        self.assertIn("=-H", a["answer"]["md"])

    def test_paper_recoveries_and_missing_condition(self):
        for i, typ in [(26, "single"), (27, "multi"), (28, "multi"), (29, "multi")]:
            q = entry(f"2023-f-{i}")
            self.assertEqual(q["type"], typ)
            self.assertFalse(q["quality"]["quarantined"])
            self.assertIn("23SpTMAFinalCLM.pdf", q["source"]["url"])
            self.assertTrue(set(q["answer"]["md"]) <= {o["key"] for o in q["options"]})
        self.assertTrue(entry("2025-m-04")["quality"]["quarantined"])

    def test_archived_aliases_and_referenced_figures(self):
        for q in DATA.values():
            target = q["quality"].get("overlap_hint")
            if target in DATA:
                self.assertFalse(DATA[target]["quality"]["quarantined"], msg=q["id"])
            for block in (q["stem"], q["solution"], q["answer"], *q["options"]):
                for figure in block.get("figures", []):
                    self.assertTrue((COURSE / figure["path"]).is_file(), msg=q["id"])
