"""Source-checked final textbook block: no external engine or network needed."""
import hashlib
import io
import json
import math
from pathlib import Path
import unittest
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
COURSE = ROOT / 'courses' / '010159'
PREFIX = '010159-tb-'


class FinalTextbookAudit(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        rows = [json.loads(s) for s in (COURSE / 'questions.jsonl').read_text(encoding='utf8').splitlines()]
        cls.rows = {i: next(r for r in rows if r['id'] == PREFIX + str(i)) for i in range(386,572)}

    def test_source_only_records_stay_neutral_and_separate(self):
        expected = {397,435,437,442,495,510,551}
        actual = {i for i,r in self.rows.items() if r['quality'].get('quarantine_reason') == 'source_boundary_only'}
        self.assertEqual(actual, expected)
        for i in actual:
            r = self.rows[i]
            self.assertTrue(r['quality']['quarantined'])
            self.assertFalse(r['source'].get('url'))
            self.assertFalse(r['options'])
            for key in ('stem','answer','solution'):
                self.assertFalse(r[key].get('figures'))
        self.assertIn(PREFIX+'395', self.rows[396]['stem']['md'])
        for i in (445,484):
            self.assertTrue(self.rows[i]['quality']['quarantined'])
            self.assertNotIn(i, actual)

    def test_independent_figure_bytes_and_accessibility(self):
        figures = [(i,f) for i,r in self.rows.items() for k in ('stem','answer','solution') for f in r[k]['figures']]
        covered = {i for i,_ in figures}
        self.assertTrue({410,417,452,471,474,483,496,503,506,511,515,518,531,545,553,561,565,571} <= covered)
        for i,f in figures:
            with self.subTest(i=i, figure=f['path']):
                raw=(COURSE/f['path']).read_bytes()
                self.assertEqual(hashlib.sha256(raw).hexdigest(),f['sha256'])
                with Image.open(io.BytesIO(raw)) as im:
                    im.load()
                    self.assertEqual(im.size,(f['width'],f['height']))
                self.assertTrue(f['alt'].strip())
                self.assertTrue(f['caption'].strip())

    def test_sampled_shared_plant_and_three_distinct_tasks(self):
        a = math.exp(-2)
        pole = 2*a-1
        ys = [(1-pole**k)/2 for k in range(5)]
        self.assertIn('2/(s+2)', self.rows[548]['stem']['md'])
        for y in ys:
            self.assertIn(f'{y:.5f}', self.rows[549]['answer']['md'])
        self.assertIn('1/2', self.rows[550]['answer']['md'])
        self.assertTrue(all(not self.rows[i]['quality']['quarantined'] for i in (548,549,550)))

    def test_printed_matrix_and_interval_bound_not_guessed(self):
        self.assertIn('x₁(t)=1',self.rows[499]['answer']['md'])
        self.assertIn('∞',self.rows[499]['solution']['md'])
        self.assertIn('0.4<K<58/55',self.rows[570]['answer']['md'])
        lower = 21/219547
        self.assertIn(f'{lower:.12f}',self.rows[556]['answer']['md'])
        self.assertIn('连续',self.rows[520]['answer']['md'])

    def test_common_stability_certificate_needs_all_eight_vertices(self):
        text = self.rows[528]['solution']['md']
        self.assertIn('0.26P',text); self.assertIn('8个顶点',text)
        p = [[.3159,.2726,.1110],[.2726,.5013,.1867],[.1110,.1867,.1828]]
        self.assertIn('51.5',self.rows[528]['answer']['md'])
        self.assertIn('3869.5',self.rows[528]['answer']['md'])
        self.assertIn('108000',self.rows[528]['answer']['md'])
        def positive(m):
            a,b,c=m[0]; _,d,e=m[1]; _,_,f=m[2]
            return a>0 and a*d>b*b and a*d*f+2*b*c*e-a*e*e-d*c*c-f*b*b>0
        self.assertTrue(positive(p))
        for a in (1,3):
            for b in (1,9):
                for k in (2,4):
                    h=[[0,1,0],[0,0,1],[-k*108000/60**3,-(b+k*3869.5)/60**2,-(2*a+k*51.5)/60]]
                    m=[[-sum(h[l][i]*p[l][j]+p[i][l]*h[l][j] for l in range(3))-.26*p[i][j] for j in range(3)] for i in range(3)]
                    self.assertTrue(positive(m),(a,b,k))


if __name__=='__main__':
    unittest.main()
