"""Paper provenance, restored sections and independently computed control results."""
from pathlib import Path
import hashlib
import json
import math
import unittest
from PIL import Image

COURSE = Path(__file__).resolve().parents[1] / 'courses' / '010159'


class Original2013Control(unittest.TestCase):
    def setUp(self):
        p = '010159-exam-2013-x-'
        self.rows = {q['id'][len(p):]:q for q in map(json.loads,(COURSE/'questions.jsonl').read_text(encoding='utf8').splitlines()) if q['id'].startswith(p)}

    def test_exact_paper_boundary(self):
        real = {f'{i:02}' for i in range(1,12)} | {'restored-i05','restored-i06','restored-v','restored-vi','restored-vii'}
        self.assertEqual({k for k,v in self.rows.items() if v['source']['batch']=='ac_grad2013_verified'},real)
        for k,d in {'06':'05','07':'05','09':'08','11':'10'}.items():
            self.assertEqual(self.rows[k]['quality']['overlap_hint'],self.rows[d]['id'])
        for k in (f'{i:02}' for i in range(12,35)):
            self.assertEqual(self.rows[k]['source']['kind'],'notes')
            self.assertIsNone(self.rows[k]['source']['year'])
        for k,d in {'01':'D','02':'C','03':'A','04':'B','restored-i05':'C','restored-i06':'A'}.items():
            self.assertEqual(self.rows[k]['answer']['md'],d)
        self.assertIn('零点及实极点',self.rows['03']['stem']['md'])

    def test_independent_numeric_checks(self):
        x=math.sqrt(15)*1j
        self.assertLess(abs(x**3+8*x*x+15*x+120),1e-11)
        self.assertGreater(((-1)/(3*x*x+16*x+15)).real,0)
        self.assertIn('75\\le K<120',self.rows['05']['answer']['md'])
        w=math.sqrt(10); l=1/(1j*w*(1+1j*w)*(1+.1j*w))
        self.assertAlmostEqual(l.real,-1/11); self.assertAlmostEqual(l.imag,0)
        def char_pade(s,k):
            return s*s+(21-k)*s+20*(k+1)
        self.assertLess(abs(char_pade(1j*math.sqrt(440),21)),1e-11)
        self.assertIn('0<K<21',self.rows['34']['answer']['md'])
        self.assertIn('20.976',self.rows['34']['answer']['md'])
        for k in ('08','34'):
            f,=self.rows[k]['solution']['figures']
            path=COURSE/f['path']
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(),f['sha256'])
            with Image.open(path) as im:
                im.load()
                self.assertEqual(im.size,(f['width'],f['height']))

    def test_direct_and_hidden_modes(self):
        for s in (-1,0,1,7):
            direct=2-5/(s+2)+6/(s+3)
            self.assertAlmostEqual(direct,(2*s*s+11*s+9)/(s*s+5*s+6))
        self.assertIn('李雅普诺夫稳定、非渐近稳定',self.rows['restored-v']['answer']['md'])
        self.assertIn(r'e^t(t+2)-1',self.rows['restored-vi']['answer']['md'])
        self.assertIn('仿射',self.rows['restored-vii']['answer']['md'])
