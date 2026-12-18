"""Independent small enumerations for the public course-plus records."""
import hashlib
import itertools
import json
import unittest
from fractions import Fraction as Q
from pathlib import Path
from xml.etree import ElementTree as ET

COURSE = Path(__file__).resolve().parents[1] / "courses" / "CS4012"
ROWS = {r["id"]: r for r in map(json.loads, (COURSE / "questions.jsonl").read_text().splitlines())}


class TestCS4012OperationsReview(unittest.TestCase):
    def test_diagrams_are_present_and_identifiable(self):
        for name in ("courseplus-hw04-q03", "courseplus-hw12-q02", "courseware-ch03-class-p72"):
            fig, = ROWS["CS4012-" + name]["solution"]["figures"]
            data = (COURSE / fig["path"]).read_bytes()
            self.assertEqual(hashlib.sha256(data).hexdigest(), fig["sha256"])
            svg = ET.fromstring(data)
            self.assertEqual(tuple(map(int, (svg.attrib["width"], svg.attrib["height"]))), (fig["width"], fig["height"]))
            self.assertEqual(svg.find("{*}desc").text, fig["alt"])

    def test_game_upper_envelope(self):
        # All candidates for the minimum are boundary points or line intersections.
        lines = ((2,-1), (-3,2), (-1,1))
        points = {Q(0), Q(1)} | {Q(d-b,a-c) for (a,b),(c,d) in itertools.combinations(lines,2)}
        pairs = sorted((max(a*t+b for a,b in lines), t) for t in points if 0 <= t <= 1)
        self.assertEqual(pairs[0], (Q(1,3), Q(2,3)))
        self.assertGreater(pairs[1][0], pairs[0][0])
        self.assertIn("(2/3,1/3)", ROWS["CS4012-courseplus-hw12-q02"]["answer"]["md"])

    def test_integer_rosters(self):
        feasible = []
        needs = (4,3,4,6,5,6,8,8)
        # Nine or more full-time workers already cost at least 900.
        for f in range(9):
            for starts in itertools.chain.from_iterable(itertools.combinations_with_replacement(range(9,14),n) for n in range(4)):
                for a in range(f+1):
                    if all(f - (a if t == 12 else f-a if t == 13 else 0)
                           + sum(s <= t < s+4 for s in starts) >= d for t,d in enumerate(needs,9)):
                        feasible.append(100*f + 40*len(starts))
        key = ROWS["CS4012-courseplus-lab03"]["answer"]["md"]
        self.assertEqual((min(feasible), feasible.count(min(feasible))), (820,18))
        self.assertIn("820", key)
        self.assertIn("18种", key)
