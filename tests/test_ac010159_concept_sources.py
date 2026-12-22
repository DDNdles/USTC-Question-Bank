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

    def test_nyquist_sign_and_padé_limits(self):
        import cmath
        # L=2/(s-1) has P=1; the image of 1+L passes CCW around 0.
        points=[1+0j]+[1+2/(-1+1j*(i/30)) for i in range(-900,901)]+[1+0j]
        turns=sum(cmath.phase(y/x) for x,y in zip(points,points[1:]))/(2*math.pi)
        self.assertAlmostEqual(turns,1)
        self.assertIn("Z=P+N",self.q[93]["answer"]["md"])
        self.assertIn("R=-N",self.q[93]["solution"]["md"])
        for x in (.0005,.001,.002):
            approx=(1-x/2)/(1+x/2)
            self.assertLess(abs(approx-math.exp(-x)),x*x*x/10)
        self.assertIn("新增元素",self.q[119]["solution"]["md"])

    def test_minimum_phase_definition_distinguishes_inverses(self):
        for w in (.1,1,10):
            h=(2-1j*w)/(2+1j*w)
            self.assertAlmostEqual(abs(h),1)
        self.assertIn("分子分母必须同阶",self.q[116]["answer"]["md"])
        self.assertIn("一阶零点",self.q[103]["solution"]["md"])
