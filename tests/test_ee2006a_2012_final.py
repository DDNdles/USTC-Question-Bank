import hashlib
import json
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

COURSE = Path(__file__).resolve().parents[1] / 'courses/EE2006A'
EXAM = {q['id'].removeprefix('EE2006A-final-2012-'): q for q in
        map(json.loads, (COURSE / 'questions.jsonl').read_text().splitlines())
        if q['id'].startswith('EE2006A-final-2012-')}


class Final2012(unittest.TestCase):
    def test_printed_poles_and_zeros(self):
        q = EXAM['01.8']
        fig = q['stem']['figures'][0]
        svg = (COURSE / fig['path']).read_bytes()
        self.assertEqual(hashlib.sha256(svg).hexdigest(), fig['sha256'])
        circles = ET.fromstring(svg).findall('{http://www.w3.org/2000/svg}circle')
        zeros = {(int(i.get('cx')), int(i.get('cy'))) for i in circles}
        self.assertEqual(zeros, {(178, 98), (112, 32), (112, 164)})
        self.assertIn("x'''+3x''+7x'+5x", q['answer']['md'])
        for s in (0, 1j, 2j, 5j):
            h = (s-1)*((s+1)**2+4) / ((s+2)*((s+1)**2+1))
            ap = (s-1)/(s+1)
            minimum = (s**3+3*s**2+7*s+5)/(s**3+4*s**2+6*s+4)
            self.assertAlmostEqual(abs(ap), 1)
            self.assertAlmostEqual(h, minimum*ap)

    def test_delayed_inverse_z(self):
        n0 = 3
        for a in (0, 1, -1, 2):
            f = []
            for n in range(10):
                f.append(a*(f[-1] if f else 0) + (n == 0) - (n == n0))
            for n, value in enumerate(f):
                expected = ((n == 0)-(n == n0) if a == 0
                            else a**n if n < n0 else a**(n-n0)*(a**n0-1))
                self.assertEqual(value, expected)
        self.assertIn(r'\delta[n]-\delta[n-N]', EXAM['01.5']['answer']['md'])
        self.assertIn(r'$|z| < 1$', EXAM['01.7']['answer']['md'])

    def test_feedback_advance_and_sampling(self):
        for z in (1, 3, 1j, -1):
            h = .5*(1-2/z)/(1-.25/z**2)
            b = -2/(1-2/z)
            self.assertAlmostEqual(h/(1+h*b), 4*z-2*z**2)
        self.assertIn('超前', EXAM['06']['answer']['md'])
        for w in (-1.25, -.7, 0, .5, 2):
            self.assertAlmostEqual(sum(max(0, 1-abs(w-k)) for k in range(-4, 5)), 1)
        self.assertIn(r'y(t)=\delta(t)/T', EXAM['05']['answer']['md'])
