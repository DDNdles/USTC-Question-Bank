import json
import math
import unittest
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
Q = {q["id"][7:]: q for q in map(json.loads, (ROOT / "courses/006200/questions.jsonl").read_text().splitlines())}


class SignalExerciseAudit(unittest.TestCase):
    def test_exact_signed_ranks(self):
        ranks = [sum(r * take for r, take in enumerate(signs, 1))
                 for signs in product((0, 1), repeat=10)]
        self.assertEqual(sum(w >= 38 for w in ranks), 165)
        self.assertEqual(sum(w >= 39 for w in ranks), 141)
        self.assertIn("141/1024", Q["hw-04-07"]["answer"]["md"])

    def test_bandwidth(self):
        def efficiency(u):
            return math.sqrt(math.pi) * math.erf(u / math.sqrt(2)) ** 2 / u
        self.assertGreater(efficiency(1.399985), efficiency(1))
        self.assertAlmostEqual(efficiency(1.399985), .8901009, places=6)
        self.assertIn("0.357147", Q["hw-03-27"]["answer"]["md"])

    def test_derivative_and_missing_evidence(self):
        for key in ("exam-2025s-f-06", "hw-06-05"):
            self.assertIn("不均方可微", Q[key]["answer"]["md"])
        self.assertTrue(Q["hw-03-43"]["quality"]["quarantined"])
        self.assertIn("未核", Q["hw-06-16"]["quality"]["note"])

    def test_source_and_figure_contract(self):
        self.assertIn("#page=13", Q["hw-03-18"]["source"]["url"])
        for q in Q.values():
            for field in ("stem", "answer", "solution"):
                for fig in q[field].get("figures", []):
                    self.assertTrue((ROOT / "courses/006200" / fig["path"]).is_file())
        self.assertIn("exam-2022s-f-04", Q)
