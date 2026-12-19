import json
from pathlib import Path
import unittest

D = Path(__file__).resolve().parents[1] / 'courses/PHYS1004C'
ROWS = {q['id']: q for q in map(json.loads,(D/'questions.jsonl').read_text(encoding='utf8').splitlines())}
def q(s):
    return ROWS['PHYS1004C-exam-'+s]
class ElectromagnetismCScope(unittest.TestCase):
    def test_recall_is_not_invented(self):
        missing = q('2025f-f-06')
        self.assertTrue(missing['quality']['quarantined'])
        self.assertFalse(missing['quality']['overlap_hint'])
        self.assertIn('各子图', missing['quality']['quarantine_reason'])
        for record in ROWS.values():
            key = record['quality']['overlap_hint']
            if record['quality']['quarantined'] and key:
                self.assertFalse(ROWS[key]['quality']['quarantined'])
    def test_student_variant_is_not_exam_question(self):
        for key in ('2022f-f-11','2022f-f2-11'):
            self.assertFalse(q(key)['quality']['quarantined'])
        self.assertIn('学生另编',q('2022f-f-11')['source']['ref'])
        self.assertIn('恒定电磁场',q('2022f-f2-11')['stem']['md'])
    def test_pressure_and_induced_energy(self):
        self.assertIn(r'\sigma^2/(2\epsilon_0)',q('2025f-f-11')['answer']['md'])
        self.assertIn(r'-\tfrac12\alpha',q('2023f-m-10')['answer']['md'])
        self.assertIn('奇异',q('2025f-f-03')['answer']['md'])
    def test_directed_integral_and_units(self):
        self.assertIn('路径',q('2025f-f-07')['answer']['md'])
        self.assertIn('J/m²',q('2023f-f-14')['answer']['md'])
        self.assertIn('H/m²',q('2025f-f-16')['answer']['md'])
