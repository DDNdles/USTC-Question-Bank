import hashlib
import json
import unittest
from pathlib import Path
from xml.etree import ElementTree
from PIL import Image
from jsonschema import Draft202012Validator

ROOT=Path(__file__).resolve().parents[1]
P=ROOT/'courses/PHYS1005B'
DATA={q['id']:q for q in map(json.loads,(P/'questions.jsonl').read_text(encoding='utf8').splitlines())}
def entry(s):return DATA['PHYS1005B-'+s]

class AtomicBAudit(unittest.TestCase):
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

    def test_spectroscopy_and_units(self):
        self.assertIn('79323.1883',entry('exam-2017s-f-11')['solution']['md'])
        self.assertIn('均为线偏振',entry('exam-2025-x-08')['answer']['md'])
        self.assertIn('i'+chr(92)+'hbar',entry('exam-pre2016-v1-10')['answer']['md'])
        self.assertIn('0.0396',entry('tb-03')['answer']['md'])
        self.assertIn('=Eu(x)',entry('drill-19')['answer']['md'])
        self.assertIn('Z^2',entry('tb-06')['solution']['md'])
        self.assertEqual(entry('exam-2016s-f-19')['answer']['origin'],'official')
        self.assertTrue(entry('exam-2016s-f-19')['solution']['figures'])

    def test_direct_navigation_and_keys(self):
        for q in DATA.values():
            if q['type']=='single':
                self.assertIn(q['answer']['md'].strip(),[o['key'] for o in q['options']])
            if q['quality']['quarantined']:
                target=DATA[q['quality']['overlap_hint']]
                self.assertFalse(target['quality']['quarantined'])
        self.assertEqual(entry('drill-51')['quality']['overlap_hint'],entry('exam-2017s-f-19')['id'])
