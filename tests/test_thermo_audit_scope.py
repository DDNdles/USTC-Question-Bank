"""Numerical and structural checks for the thermodynamics paper restorations."""
import itertools
import json
import math
from pathlib import Path
import unittest
import xml.etree.ElementTree as ET

COURSE = Path(__file__).resolve().parents[1] / "courses" / "022062"


class ThermoAuditTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = {q["id"]: q for q in map(json.loads, (COURSE / "questions.jsonl").read_text().splitlines())}

    def test_fountain_height_molar_units(self):
        # cp=2*T**6.2; integrate cp/T to molar entropy, then s/(M*g) to height.
        g, mass, n = 10, 4e-3, 6.2
        height = 2 * (1.5**(n+1) - 1) / (n * (n+1) * mass * g)
        self.assertAlmostEqual(height, 19.6, places=1)
        self.assertIn("19.6", self.rows["022062-exam-2024s-m-11"]["answer"]["md"])

    def test_onsite_degeneracies(self):
        row = self.rows["022062-exam-2023s-f-11"]
        # Enumerate the degenerate grand-canonical ground states at either threshold.
        for mu, expected in [(1, 2/3), (3, 4/3)]:
            states = [(i+j + 2*i*j - mu*(i+j), i+j, (i-j)**2)
                      for i, j in itertools.product(range(2), repeat=2)]
            gs = [(n, m2) for e, n, m2 in states if e == min(s[0] for s in states)]
            self.assertAlmostEqual(sum(n for n, _ in gs)/len(gs), expected)
            self.assertAlmostEqual(sum(m for _, m in gs)/len(gs), 2/3)
        self.assertIn("2/3", row["solution"]["md"])
        self.assertIn("4/3", row["solution"]["md"])

    def test_schottky_high_temperature(self):
        x = .001
        scaled_capacity = math.exp(x) / (1 + math.exp(x))**2
        self.assertAlmostEqual(scaled_capacity, .25, places=6)
        self.assertIn("x^2/4", self.rows["022062-exam-2022s-f-01"]["answer"]["md"])

    def test_aliases_and_educational_diagrams(self):
        for q in self.rows.values():
            alias = q["quality"].get("overlap_hint")
            if q["quality"]["quarantined"] and alias and alias.startswith("022062-"):
                self.assertFalse(self.rows[alias]["quality"]["quarantined"])
            for part in ("stem", "answer", "solution"):
                for fig in q[part]["figures"]:
                    self.assertTrue(fig["alt"].strip())
                    if fig["path"].endswith(".svg"):
                        svg = ET.parse(COURSE / fig["path"]).getroot()
                        self.assertTrue(svg.find("{http://www.w3.org/2000/svg}title").text)
