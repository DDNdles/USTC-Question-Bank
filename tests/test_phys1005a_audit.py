import hashlib
import json
import unittest
from pathlib import Path
from xml.etree import ElementTree
from PIL import Image
from jsonschema import Draft202012Validator

ROOT=Path(__file__).resolve().parents[1]
P=ROOT/'courses/PHYS1005A'
DATA={q['id']:q for q in map(json.loads,(P/'questions.jsonl').read_text(encoding='utf8').splitlines())}
def entry(s):return DATA['PHYS1005A-'+s]

class AtomicAAudit(unittest.TestCase):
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

        self.assertEqual(entry('exam-2025-c4-01')['quality']['overlap_hint'],'PHYS1005A-exam-2016-f-10')
        self.assertEqual(entry('exam-2022-f-10')['quality']['overlap_hint'],'PHYS1005A-exam-2022-f-09')
        self.assertEqual(entry('exam-2016-f-01')['answer']['origin'],'ai')
        self.assertEqual(entry('exam-2016-f-01')['answer']['md'],'B')
        self.assertEqual(entry('exam-2025-m-03')['answer']['md'],'A')
        self.assertEqual(entry('quiz-c2q-01')['answer']['md'],'A')

    def test_restored_question_content(self):
        self.assertIn('8条',entry('exam-2026-f-15')['answer']['md'])
        self.assertIn('24a_0',entry('exam-2016-f-rec-03')['answer']['md'])
        self.assertIn('2.57',entry('exam-2018-f-15')['answer']['md'])
        self.assertIn('|y|<b',entry('exam-2018-f-16')['stem']['md'])
        q=entry('exam-2022-f-rec-01')
        self.assertTrue(q['stem']['figures'] and q['solution']['figures'])
        self.assertNotEqual(q['stem']['figures'][0]['path'],q['solution']['figures'][0]['path'])
