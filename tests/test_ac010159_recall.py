import hashlib
import json
import math
import unittest
from pathlib import Path
from PIL import Image

COURSE=Path(__file__).resolve().parents[1]/'courses'/'010159'
ROWS={q["id"]:q for q in map(json.loads,(COURSE/'questions.jsonl').read_text(encoding='utf-8').splitlines())}
P='010159-exam-2021f-f-'

class TestAutomaticControlRecall(unittest.TestCase):
    def test_first_recollection_identity_and_missing_bode_information(self):
        original=ROWS[P+'01']
        self.assertIn("jefice",original['source']['ref'])
        self.assertIsNone(original['source']['year'])
        for i in ('02','03','04'):
            self.assertEqual(ROWS[P+i]['quality']['overlap_hint'],P+'01')
        r=ROWS[P+'13']
        self.assertTrue(r['quality']['quarantined'])
        self.assertEqual(ROWS[P+'14']['quality']['overlap_hint'],r['id'])
        self.assertIn("缺相位",r['quality']['quarantine_reason'])
        self.assertIn("198.318",r['answer']['md'])
        L=lambda w:100*(1+.1j*w)/(1j*w*(1-(w/60)**2+.4j*w/60))
        self.assertAlmostEqual(abs(L(198.3182137)),1,places=7)
        self.assertAlmostEqual(180+math.atan2(L(198.3182137).imag,L(198.3182137).real)*180/math.pi,4.701107132,places=7)

    def test_repeated_imaginary_roots_and_transition_design(self):
        r=ROWS[P+'11']
        self.assertIn('原资料为学生回忆',r['quality']['note'])
        self.assertIn('二重根',r['answer']['md'])
        self.assertIn('不稳定',r['answer']['md'])
        self.assertIn('t\\sin2t',r['solution']['md'])
        for s in (-2,0,1+3j,2j):
            self.assertAlmostEqual(abs((s+2)*(s*s+4)**2-(s**5+2*s**4+8*s**3+16*s**2+16*s+32)),0)
        for i in ('16','17','18'):
            self.assertEqual(ROWS[P+i]['quality']['overlap_hint'],P+'15')
        r=ROWS[P+'15']
        self.assertIn('5/11',r['solution']['md'])
        self.assertIn('30/(\\alpha-5)',r['solution']['md'])
        fg,=r['solution']['figures']
        path=COURSE/fg['path']
        self.assertEqual(fg['sha256'],hashlib.sha256(path.read_bytes()).hexdigest())
        with Image.open(path) as im:
            im.load()
            self.assertEqual(im.size,(fg['width'],fg['height']))
