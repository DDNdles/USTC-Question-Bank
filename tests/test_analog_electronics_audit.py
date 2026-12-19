import hashlib
import json
from fractions import Fraction as F
from pathlib import Path
import unittest
from xml.etree import ElementTree as ET


COURSE = Path(__file__).resolve().parents[1] / "courses" / "210515"


def solve(lhs, rhs):
    """Exact arithmetic for a nodal system, independent of the closed forms."""
    m = [list(map(F, row)) + [F(r)] for row, r in zip(lhs, rhs)]
    for i in range(len(m)):
        k = next(k for k in range(i, len(m)) if m[k][i])
        m[i], m[k] = m[k], m[i]
        pivot = m[i][i]
        m[i] = [x / pivot for x in m[i]]
        for k in range(len(m)):
            if k != i:
                h = m[k][i]
                m[k] = [x - h * y for x, y in zip(m[k], m[i])]
    return [row[-1] for row in m]


class AnalogElectronicsAudit(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.q = {}
        for row in (COURSE / "questions.jsonl").read_text(encoding="utf-8").splitlines():
            q = json.loads(row)
            if q["id"].startswith("210515-2017f."):
                cls.q[q["id"].split(".")[-1]] = q

    def test_2017_source_figures_and_answer_diagram(self):
        self.assertEqual(len(self.q), 13)
        for q in self.q.values():
            self.assertEqual(q["source"]["term"], "2017-2018-1")
            self.assertEqual(q["answer"]["origin"], "ai")
            for field in ("stem", "answer", "solution"):
                for asset in q[field]["figures"]:
                    data = (COURSE / asset["path"]).read_bytes()
                    self.assertEqual(hashlib.sha256(data).hexdigest(), asset["sha256"])
                    svg = ET.fromstring(data)
                    self.assertEqual(int(svg.attrib["width"]), asset["width"])
                    self.assertEqual(int(svg.attrib["height"]), asset["height"])
        self.assertEqual(len(self.q["q9"]["solution"]["figures"]), 1)
        q7 = (COURSE / self.q["q7"]["stem"]["figures"][0]["path"]).read_text(encoding="utf-8")
        self.assertIn('x1="225" y1="72" x2="252.5" y2="72"', q7)
        self.assertNotIn('x1="225" y1="100" x2="252.5" y2="100"', q7)
        self.assertIn("双向", self.q["q7"]["solution"]["md"])

    def test_collector_feedback_closed_form(self):
        # Variables are b1, e1, b2, e2, o; for intrinsic input we fix b1.
        for r1, r2, r3, r4, r5, r6, rl, rs, rp, beta in (
            (11, 7, 3, 13, 5, 17, 19, 2, 23, 29),
            (19, 5, 17, 2, 23, 13, 7, 3, 11, 4),
            (5, 7, 11, 13, 17, 19, 29, 31, 2, 3),
        ):
            a, b, c, d, e, f, g, h, y = (F(1, v) for v in (r1, r2, r3, r4, r5, r6, rl, rs, rp))
            p = F(1, c + e)
            k = beta**2 * F(r2, r2 + rp + (beta + 1) * r6) + (beta + 1) * p * e
            ff = p * e
            dd = rp + (beta + 1) * p
            gg0 = d + F(1, r3 + r5)
            emitter1 = [-(beta + 1) * y, c + e + (beta + 1) * y, 0, 0, -e]
            base2 = [beta * y, -beta * y, b + y, -y, 0]
            emitter2 = [0, 0, -(beta + 1) * y, f + (beta + 1) * y, 0]
            collector = [0, -e, beta * y, -beta * y, d + e + g]
            v = solve([[1, 0, 0, 0, 0], emitter1, base2, emitter2, collector], [1, 0, 0, 0, 0])
            self.assertEqual(v[4] / ((v[0] - v[1]) * y), k / (gg0 + g))
            self.assertEqual(1 / (a + (v[0] - v[1]) * y), 1 / (a + 1 / (dd + ff * k / (gg0 + g))))
            collector[-1] -= g
            v = solve([[a + h + y, -y, 0, 0, 0], emitter1, base2, emitter2, collector], [0, 0, 0, 0, 1])
            self.assertEqual(v[4], 1 / (gg0 + k * ff / (dd + 1 / (a + h))))

    def test_wilson_test_port_and_dc_current_ratio(self):
        for beta in (20, 100, 500):
            self.assertEqual(F(beta * (beta + 2), (beta + 1)) / (beta + F(beta + 2, beta + 1)),
                             F(1, 1 + F(2, beta * (beta + 2))))
            rpi, rce = F(10), F(10_000_000)
            a, b, i = solve([
                [1 / rpi, (beta - 1) / rpi, 0],
                [-1 / rpi, (beta + 3) / rpi, -1],
                [-beta / rpi, 1 / rce + beta / rpi, 1],
            ], [0, 0, 1 / rce])
            approx = (1 + F(beta * beta, 2 * (beta + 1))) * rce
            self.assertLess(abs(1 / i - approx) / approx, F(1, 1000))

    def test_crystal_is_conditional_and_not_a_unique_keyed_frequency(self):
        self.assertIn("不能给唯一频率", self.q["q8"]["answer"]["md"])
        self.assertIn("不能", self.q["q8"]["answer"]["md"])
        self.assertIn("小信号增益", self.q["q9"]["answer"]["md"])
        self.assertIn("行列式", self.q["q9"]["solution"]["md"])

    def test_2019_bridge_and_loaded_feedback(self):
        entries = {q["id"]: q for q in (json.loads(line) for line in (COURSE / "questions.jsonl").read_text(encoding="utf-8").splitlines())}
        # Top, left, right potentials; midpoint horizontal conductance 1 S.
        # The series +1 V source deposits opposite KCL contributions at left and right.
        t, a, b = solve([[F(3, 2), -1, -F(1, 4)], [-1, F(7, 3), -1], [-F(1, 4), -1, F(4, 3)]], [-1, 1, -1])
        self.assertEqual(t, -F(16, 9))
        # Sample node loading by R9 cannot be left out in the deep-feedback approximation.
        r1, r7, r8, r9 = 1, 2, 3, 5
        out, sample = solve([[0, F(1, r9)], [-F(1, r7), F(1, r7)+F(1, r8)+F(1, r9)]], [-F(1, r1), 0])
        self.assertEqual(out, -F(31, 3))
        q = entries["210515-2018s.q8"]
        self.assertIn("R_7/R_9", q["answer"]["md"])
        svg = ET.fromstring((COURSE / q["stem"]["figures"][0]["path"]).read_bytes())
        self.assertNotIn({"230", "84"}, [set([node.get("x"), node.get("y")]) for node in svg if node.text == "−"])

    def test_2021_pnp_inversion_source_and_equivalent(self):
        entries = {q["id"]: q for q in (json.loads(line) for line in (COURSE / "questions.jsonl").read_text(encoding="utf-8").splitlines())}
        q = entries["210515-2020s.q4"]
        self.assertIn(r"\approx-\frac", q["answer"]["md"])
        self.assertIn("原卷第2页", q["source"]["ref"])
        self.assertIn("T1 集电极", q["stem"]["figures"][0]["alt"])
        self.assertEqual(len(entries["210515-2020s.q3"]["solution"]["figures"]), 1)

    def test_undated_honest_source_and_waveform(self):
        records = [json.loads(line) for line in (COURSE / "questions.jsonl").read_text(encoding="utf-8").splitlines()]
        self.assertEqual(len(records), 55)
        self.assertEqual(len({q["id"] for q in records}), 55)
        self.assertEqual(sum(len(q["stem"]["figures"]) for q in records), 32)
        self.assertEqual(sum(len(q["solution"]["figures"]) for q in records), 4)
        past = [q for q in records if q["id"].startswith("210515-past.")]
        self.assertEqual(len(past), 14)
        for q in past:
            self.assertIsNone(q["source"]["year"])
            self.assertIn("UkElecFinal1.pdf", q["quality"]["note"])
        q = next(q for q in past if q["id"].endswith(".q8"))
        self.assertIn("按原图不能", q["answer"]["md"])
        self.assertIn("41.59", q["answer"]["md"])
        self.assertIn("交换", q["stem"]["md"])
        self.assertIn("wave", q["solution"]["figures"][0]["path"])
