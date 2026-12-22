"""Numerical checkpoints for the original page, not old key wording."""
import hashlib
import json
import unittest
from pathlib import Path
from PIL import Image

C = Path(__file__).resolve().parents[1] / 'courses' / '010159'
Q = {q['id']: q for q in map(json.loads, (C / 'questions.jsonl').read_text(encoding='utf-8').splitlines())}


class ControlRootLocusAudit(unittest.TestCase):
    def test_cubic_boundaries(self):
        self.assertIn('4<k<6', Q['010159-tb-236']['answer']['md'])
        for s in (0, -1):
            self.assertAlmostEqual(s**3 + 2*s**2 + s + 4 - 4, 0)
        for s in (-2, 1j, -1j):
            self.assertAlmostEqual(abs(s**3 + 2*s**2 + s + 6 - 4), 0)
        for s in (-19, 1j*(40/17)**.5, -1j*(40/17)**.5):
            k = 380/17
            self.assertAlmostEqual(abs(s**3 + 19*s**2 + (k-20)*s + 2*k), 0)

    def test_damping_solutions(self):
        self.assertIn('12.81476', Q['010159-tb-252']['answer']['md'])
        for k, wn in ((10.764832135, 2.15193061), (12.81476301, 2.86480788)):
            s = wn * (-.66 + 1j * (1 - .66**2)**.5)
            self.assertLess(abs(s**3 + 5*s*s + k*s + 10), 1e-6)
        q = Q['010159-tb-260']
        self.assertIn('13.464166', q['answer']['md'])
        s = -.84417351 + .84417351j
        self.assertLess(abs(s**4 + 7*s**3 + 19.84*s*s + 23.52*s + 13.464166489), 1e-6)
        self.assertIn('5.584', q['answer']['md'])

    def test_unambiguous_role_of_artifacts(self):
        n = 0
        for i in range(236, 261):
            q = Q[f'010159-tb-{i}']
            if i in (250, 258):
                self.assertEqual(q['quality']['quarantine_reason'], 'source_boundary_only')
                self.assertIsNone(q['source']['url'])
                self.assertEqual(q['solution']['steps'], [])
            else:
                for f in q['solution']['figures']:
                    if not f['path'].endswith(('-root-locus.webp', '-step.webp')):
                        continue
                    p = C / f['path']
                    self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(), f['sha256'])
                    with Image.open(p) as image:
                        image.load()
                        self.assertEqual(image.size, (f['width'], f['height']))
                    n += 1
        self.assertEqual(n, 20)
