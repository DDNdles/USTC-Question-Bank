"""Independent examples, C portability and decoded instructional diagrams."""
import hashlib
import json
import statistics
import unittest
from pathlib import Path
from PIL import Image
D=Path(__file__).resolve().parents[1]/'courses'/'CS1003L'
Q={r['id'].removeprefix('CS1003L-'):r for r in map(json.loads,(D/'questions.jsonl').read_text().splitlines())}
class CS1003LReview(unittest.TestCase):
    def test_recovered_visuals(self):
        figures={}
        for r in Q.values():
            for f in r['solution']['figures']:
                p=D/f['path'];figures[p]=f
                self.assertIn('独立',f['caption'])
            self.assertNotIn('答案与解析见同卷参考答案',r['solution']['md'])
        for p,f in figures.items():
            self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(),f['sha256'])
            with Image.open(p) as im:
                im.load();self.assertEqual(im.size,(f['width'],f['height']))
        self.assertTrue({'CS1003L-quiz-2024-s1-29-independent.webp','CS1003L-drill-rev2025-02-independent.webp'}<=set(p.name for p in figures))
    def test_variance_not_mean_square(self):
        values=[3.62,2.93,3.16,3.73,2.86,3.40,2.86,3.07,3.29,3.24]
        sol=Q['quiz-2024-s2-23']['solution']['md']
        self.assertIn(f'{statistics.pvariance(values):.6f}',sol)
        self.assertIn(f'{statistics.pstdev(values):.6f}',sol)
    def test_age_and_portability(self):
        ages=[x for x in range(18,22) if sorted(str(x**3)+str(x**4))==list('0123456789')]
        self.assertEqual(ages,[18])
        self.assertIn('104976',Q['exam-2025f-quiz-02']['answer']['md'])
        self.assertTrue(Q['quiz-2024-s3-14']['quality']['quarantined'])
        self.assertTrue(Q['quiz-2024-s4-11']['quality']['quarantined'])
        self.assertIn('负',Q['quiz-2024-s4-39']['answer']['md'])
        self.assertIn('负',Q['drill-rev2023-02']['answer']['md'])
        self.assertIsNone(Q['exam-2025f-quiz-04']['source']['exam_kind'])
