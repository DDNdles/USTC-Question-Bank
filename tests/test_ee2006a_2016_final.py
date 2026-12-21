import cmath
import json
import math
import unittest
from pathlib import Path
from urllib.parse import unquote

COURSE = Path(__file__).resolve().parents[1] / 'courses/EE2006A'
Q = {q['id'].removeprefix('EE2006A-final-2016-'): q for q in
     map(json.loads, (COURSE / 'questions.jsonl').read_text().splitlines())
     if q['id'].startswith('EE2006A-final-2016-')}


class SignalsFinal2016(unittest.TestCase):
    def test_printed_papers(self):
        self.assertEqual(len(Q), 12)
        for key, q in Q.items():
            page = 1 if key.startswith('01.') else 2
            self.assertIn(f'第二学期期末试卷.pdf#page={page}', unquote(q['source']['url']))
            if key == '01.1':
                self.assertEqual(q['answer']['origin'], 'ai')
                self.assertIn('配套计分答案第1–4页', q['answer']['origin_detail'])
                self.assertIn('与试卷相反', q['answer']['origin_detail'])
            else:
                self.assertIn('第二学期期末答案.pdf#page=', unquote(q['answer']['origin_detail']))

    def test_advance(self):
        self.assertIn(r'{e^{s}}', Q['01.4']['stem']['md'])
        self.assertIn('u(t+1-k)', Q['01.4']['answer']['md'])
        for s in (1, 2, 1+1j):
            # Integrate on successive occupied intervals [-1,0), [1,2), ...
            y = sum((cmath.exp(-s*(2*k-1))-cmath.exp(-s*2*k))/s for k in range(60))
            self.assertAlmostEqual(y, cmath.exp(s)/(s*(1+cmath.exp(-s))))

    def test_dft_aliases(self):
        self.assertIn('d_N(k+2)', Q['01.3']['answer']['md'])
        for n in range(1, 11):
            for k in range(n):
                xk = sum((cmath.exp(2j*math.pi*t/n)+math.sin(4*math.pi*t/n)) *
                         cmath.exp(-2j*math.pi*k*t/n) for t in range(n))
                formula = (n*((k-1) % n == 0) - .5j*n*((k-2) % n == 0)
                           + .5j*n*((k+2) % n == 0))
                self.assertAlmostEqual(xk, formula)

    def test_magnitude_against_original_recursion(self):
        last = math.inf
        for i in range(65):
            w = i*math.pi/64
            u = cmath.exp(-1j*w)
            c = math.cos(w)
            h = (1-.5*u-3*u*u)/(1-u/6-u*u/3)
            m = math.sqrt((5-4*c)*(13/4+3*c)/((5/4+c)*(13/9-4*c/3)))
            self.assertAlmostEqual(m, abs(h))
            self.assertLess(m, last)
            last = m
        self.assertIn('9/5', Q['01.7']['answer']['md'])
