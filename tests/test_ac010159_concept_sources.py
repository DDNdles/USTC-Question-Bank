from pathlib import Path
import json
import math
import unittest

COURSE=Path(__file__).resolve().parents[1]/'courses'/'010159'


class ControlConceptAudit(unittest.TestCase):
    def setUp(self):
        p='010159-drill-qa-'
        self.q={int(q['id'][len(p):]):q for q in map(json.loads,(COURSE/'questions.jsonl').read_text(encoding='utf8').splitlines()) if q['id'].startswith(p)}

    def test_different_disturbance_and_measurement_paths(self):
        # First solve the explicit feedback equation by iteration for a stable gain.
        g=0.25; c=2; r=3; d=0.7; n=0.3
        y=0
        for _ in range(85):
            y=g*(c*(r-y-n)+d)
        sensitivity=1/(1+g*c); complementary=1-sensitivity
        self.assertAlmostEqual(y,complementary*r+g*sensitivity*d-complementary*n)
        self.assertAlmostEqual(r-y,sensitivity*r-g*sensitivity*d+complementary*n)
        self.assertIn('SR-GS D+T N',self.q[44]['answer']['md'])
        self.assertIn('T+S=1',self.q[42]['answer']['md'])

    def test_limits_are_not_absolute(self):
        # L=1/(s(s+1)), closed loop s^2+s+1 stable but |S(i)| exceeds one.
        s=1j
        l=1/(s*(s+1))
        self.assertAlmostEqual(abs(1/(1+l)),math.sqrt(2))
        self.assertIn('sqrt2>1',self.q[47]['solution']['md'])
        self.assertIn('3.912',self.q[48]['solution']['md'])
        self.assertIn('并非',self.q[36]['solution']['md'])

    def test_read_concept_pages_are_not_signed_exam_keys(self):
        for i in range(1,49):
            item=self.q[i]
            self.assertEqual(item['source']['kind'],'notes')
            self.assertEqual(item['answer']['origin'],'ai')
            self.assertIn('#page=',item['source']['url'])

    def test_damping_and_stability_distinctions(self):
        self.assertIn("=0$ 无阻尼", self.q[50]["answer"]["md"])
        self.assertIn("全状态", self.q[63]["answer"]["md"])
        self.assertIn("不是渐近稳定", self.q[64]["solution"]["md"])
        self.assertIn("At^2/2", self.q[59]["answer"]["md"])

    def test_positive_and_negative_effective_gain(self):
        self.assertIn("奇数", self.q[72]["answer"]["md"])
        self.assertIn("偶数", self.q[78]["answer"]["md"])
        self.assertIn("驻点只是候选", self.q[75]["solution"]["md"])
