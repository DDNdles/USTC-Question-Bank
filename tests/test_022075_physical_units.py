import json
import unittest
from pathlib import Path

class IntroAstrophysicsUnits(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        p = Path(__file__).resolve().parents[1] / 'courses/022075/questions.jsonl'
        cls.rows = {q['id'].rsplit('-',1)[1]:q for q in map(json.loads, p.read_text('utf8').splitlines())}

    def test_thomson_scattering_is_not_kramers_absorption(self):
        sol=self.rows['02']['solution']
        self.assertIn('Thomson',sol['md'])
        self.assertIn('电子散射不透明度近似为常数',sol['md'])

    def test_photon_mass_density_and_source_errata(self):
        sol=self.rows['10']['solution']
        self.assertIn(r'\rho_\gamma=u_\gamma/c^2',sol['md'])
        self.assertNotIn(r'\rho_{\rm rel}=aT^{4}',sol['md'])
        self.assertNotIn('原样保留',self.rows['10']['quality']['note'])
        self.assertIn('太阳的质量为10 Gyr',self.rows['05']['quality']['note'])
