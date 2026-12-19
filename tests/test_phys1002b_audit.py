import hashlib
import json
import unittest
from pathlib import Path
from xml.etree import ElementTree
from PIL import Image
from jsonschema import Draft202012Validator

ROOT=Path(__file__).resolve().parents[1]
P=ROOT/'courses/PHYS1002B'
DATA={q['id']:q for q in map(json.loads,(P/'questions.jsonl').read_text(encoding='utf8').splitlines())}
def entry(s):return DATA['PHYS1002B-'+s]

class ThermalBAudit(unittest.TestCase):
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
        for i in range(2,6):
            self.assertEqual(entry(f'drill-tut2-{i:02}')['quality']['overlap_hint'],
                             'PHYS1002B-exam-2018f-f-03')
        self.assertEqual(entry('quiz-2009s-f-07')['answer']['md'],'B')
        self.assertEqual(entry('quiz-2015-f3-10')['answer']['md'],'D')
        self.assertEqual(entry('quiz-2015-f3-07')['answer']['md'],'A')
        self.assertEqual(entry('quiz-2015-f2-02')['answer']['md'],'BC')

    def test_independent_solutions_and_limits(self):
        self.assertIn('1.66%',entry('quiz-2004-m-02')['answer']['md'])
        self.assertIn('D',entry('quiz-undated-f-08')['answer']['md'])
        self.assertTrue(entry('quiz-undated-f-08')['solution']['figures'])
        self.assertTrue(entry('exam-2021s-f-15')['solution']['figures'])
        self.assertIn('68fd5acd',entry('exam-2021s-f-15')['source']['url'])
        self.assertIn('降温',entry('exam-2020s-f-02')['answer']['md'])
        self.assertIn('升温',entry('exam-2020s-f-02')['answer']['md'])
        for s in ('quiz-2015-f3-12','quiz-2015-f-01'):
            self.assertTrue(entry(s)['quality']['quarantined'])
            self.assertIn('未核定',entry(s)['answer']['md'])
