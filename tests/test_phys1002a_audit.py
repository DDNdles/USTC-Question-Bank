import hashlib
import json
import unittest
from pathlib import Path
from xml.etree import ElementTree
from PIL import Image
from jsonschema import Draft202012Validator

ROOT=Path(__file__).resolve().parents[1]
P=ROOT/'courses/PHYS1002A'
DATA={q['id']:q for q in map(json.loads,(P/'questions.jsonl').read_text(encoding='utf8').splitlines())}
def entry(s):return DATA['PHYS1002A-'+s]

class ThermalAAudit(unittest.TestCase):
    def test_assets_and_schema(self):
        paths=set()
        validator=Draft202012Validator(json.loads((ROOT/'schema/question.schema.json').read_text()))
        for q in DATA.values():
            validator.validate(q)
            for part in [q['stem'],q['answer'],q['solution']]+q['options']:
                for f in part['figures']:
                    path=P/f['path'];paths.add(path)
                    self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(),f['sha256'])
                    if path.suffix=='.svg':
                        e=ElementTree.parse(path).getroot()
                        self.assertEqual(tuple(map(float,e.attrib['viewBox'].split()[2:])),(f['width'],f['height']))
                    else:
                        with Image.open(path) as im:im.load();self.assertEqual(im.size,(f['width'],f['height']))
        self.assertEqual(paths,{f for f in (P/'assets').iterdir() if f.is_file()})
    def test_question_boundaries_and_keys(self):
        for q in DATA.values():
            keys={o['key'] for o in q['options']}
            if q['type']=='single':
                self.assertIn(q['answer']['md'].strip(),keys)
            if q['type']=='multi':
                self.assertTrue(set(q['answer']['md'].strip())<=keys)
            if q['quality']['quarantined'] and q['quality']['overlap_hint']:
                target=DATA[q['quality']['overlap_hint']]
                self.assertFalse(target['quality']['quarantined'],q['id'])

        self.assertEqual(entry('exam-2016f-f-04')['quality']['overlap_hint'],'PHYS1002A-quiz-2004-m-08')
        self.assertEqual(entry('drill-wxf2023-02')['answer']['md'],'AC')
        self.assertEqual(entry('exam-2021s-f-01')['answer']['origin'],'ai')
        for s in ['exam-2021s-f-03','exam-2021s-f-13','exam-2026s-quiz-07','quiz-undated-f-02',
                  'exam-2025s-f-10','quiz-2015-f-01','quiz-2015-f3-12']:
            self.assertTrue(entry(s)['quality']['quarantined'],s)

    def test_material_physics_corrections(self):
        self.assertIn('-416',entry('bank-thu-75')['answer']['md'])
        self.assertIn('+623',entry('bank-thu-75')['answer']['md'])
        self.assertIn('4T_1T_2',entry('quiz-2021s-quiz2-03')['answer']['md'])
        self.assertIn('J/m³',entry('bank-thu-41')['answer']['md'])
        self.assertIn('百分比',entry('bank-thu-49')['solution']['md'])
        self.assertTrue(entry('quiz-2021s-quiz-06')['stem']['figures'])
        for s in ['quiz-2021s-quiz2-01','quiz-2021s-quiz3-01','drill-wxf2023-11','bank-thu-76','bank-thu-82']:
            self.assertTrue(entry(s)['solution']['figures'],s)
