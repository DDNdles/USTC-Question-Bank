"""Check the chapter 8 corrections as served by the public Python loader."""
import math
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "python"))
from ustc_qbank import QuestionBank


class PowerAmplifierAudit(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.by_id = {q.id.removeprefix("023181-tb-"): q
                     for q in QuestionBank(ROOT)["023181"].questions()}

    def test_exact_limits_and_discrete_resistor_selection(self):
        peak = 16
        for key, r1 in (("ex-8.3.3", 2), ("st-8.2", 1)):
            lower = r1 * (peak / math.sqrt(2) - 1)
            chosen = math.ceil(10 * lower) / 10
            self.assertLess(math.sqrt(2) * (1 + (chosen - 0.1) / r1), peak)
            self.assertGreaterEqual(math.sqrt(2) * (1 + chosen / r1), peak)
            self.assertIn(f"{chosen:.1f}", self.by_id[key].answer_md)
        self.assertIn(f"{18**2 / (math.pi**2 * 4):.3f}", self.by_id["ex-8.3.3"].answer_md)

    def test_normal_and_short_circuit_have_different_resistance(self):
        normal, short = (15**2 / (math.pi**2 * r) for r in (8.5, 0.5))
        q = self.by_id["hw-8.10"]
        self.assertIn(f"{normal:.2f}", q.solution_md)
        self.assertIn(f"{short:.0f}", q.answer_md)
        self.assertNotIn("1.03", q.solution_md)

    def test_bridge_swing_and_single_supply(self):
        expected_power = (2 * 6.5)**2 / (2 * 4)
        for key in ("hw-8.16", "hw-8.17"):
            q = self.by_id[key]
            self.assertIn("差动", q.stem_md)
            self.assertIn(f"{expected_power:.1f}", q.answer_md)
        q = self.by_id["hw-8.18"]
        for peak, precision in ((15 / 2 - 3, 3), (15 - 2 * 3, 2)):
            self.assertIn(f"{peak**2 / 64:.{precision}f}", q.answer_md)
        self.assertIn("不能", q.answer_md)
        self.assertNotIn("2.25", q.answer_md)
        self.assertEqual("ai", q.answer_origin)

    def test_answer_formats_and_two_presentations_of_solution(self):
        self.assertIn("多选", self.by_id["st-8.1"].stem_md)
        for key in ("ex-8.3.1", "st-8.1"):
            self.assertIn("B、D、E", self.by_id[key].answer_md)
        for key in ("ex-8.3.1", "ex-8.3.2", "ex-8.3.3", "st-8.1", "st-8.2",
                    "hw-8.10", "hw-8.16", "hw-8.17", "hw-8.18"):
            q = self.by_id[key]
            self.assertEqual("\n\n".join(q.solution_steps), q.solution_md)

    def test_quiescent_nodes_and_minimum_supply(self):
        midpoint = 20 / 2
        q = self.by_id["hw-8.13"]
        for node, voltage in (("A", 0.7), ("B", midpoint-0.7),
                              ("C", midpoint+1.4), ("D", midpoint)):
            self.assertIn(f"U_{node}={voltage:g}", q.answer_md)
        minimum = 2 * (3 + math.sqrt(2 * 16 * 1.5))
        self.assertIn(f"{minimum:.4f}", q.solution_md)
        self.assertLess((19.8 / 2 - 3)**2 / 32, 1.5)
        self.assertGreaterEqual((19.9 / 2 - 3)**2 / 32, 1.5)
        self.assertIn("T_5", q.solution_md)

    def test_feedback_diagram_is_a_solution_and_matches_asset(self):
        import hashlib
        import xml.etree.ElementTree as ET
        q = self.by_id["hw-8.11"]
        fig, = q.solution_figures
        self.assertNotIn(fig.path, [f.path for f in q.stem_figures])
        data = (ROOT / "courses" / "023181" / fig.path).read_bytes()
        self.assertEqual(hashlib.sha256(data).hexdigest(), fig.sha256)
        root = ET.fromstring(data)
        self.assertEqual(int(root.attrib["width"]), fig.width)
        self.assertEqual(int(root.attrib["height"]), fig.height)
        rf = (5 / .1 - 1) * 1  # kOhm, taking feedback from the load
        self.assertIn(f"{rf:g}", q.answer_md)

    def test_topology_and_amplifier_efficiency(self):
        self.assertIn("输出电容 $C_5$", self.by_id["hw-8.14"].solution_md)
        q = self.by_id["hw-8.15"]
        efficiency = 100 * math.pi / 4 * (27 / 2) / 15
        self.assertIn(f"{efficiency:.1f}", q.answer_md)
        self.assertIn("双电源", q.solution_md)
        self.assertIn("负载上端", self.by_id["hw-8.8"].answer_md)
        self.assertIn("I_{BQ5}R_1", self.by_id["hw-8.5"].answer_md)
