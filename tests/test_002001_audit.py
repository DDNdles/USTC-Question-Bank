import hashlib
import json
import unittest
from pathlib import Path
from xml.etree import ElementTree
from PIL import Image
from jsonschema import Draft202012Validator

ROOT=Path(__file__).resolve().parents[1]
P=ROOT/'courses/002001'
DATA={q['id']:q for q in map(json.loads,(P/'questions.jsonl').read_text(encoding='utf8').splitlines())}
def entry(s):return DATA['002001-'+s]

class SolidStateAudit(unittest.TestCase):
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


    def test_content_and_provenance(self):
        self.assertIn('六边形',entry('exam-2021s-f-06')['answer']['md'])
        self.assertIn('每支',entry('exam-2021s-f-09')['answer']['md'])
        self.assertIn('回忆',entry('exam-2026s-f-18')['source']['ref'])
        self.assertIn('一维',entry('exam-2026s-f-18')['answer']['md'])
        self.assertIn('4.92',entry('hw-36')['answer']['md'])
        self.assertIn('1+2+4+2+1+1+3=14',entry('drill-rev-11')['answer']['md'])
        self.assertTrue(entry('exam-2026s-f-03')['quality']['quarantined'])

    def test_aliases_and_plots(self):
        for q in DATA.values():
            if q['quality']['quarantined'] and q['quality'].get('overlap_hint'):
                self.assertFalse(DATA[q['quality']['overlap_hint']]['quality']['quarantined'])
        for s in ('exam-2019s-f-14','exam-2021s-f-06','exam-2022s-f-10','exam-2026s-f-15','hw-09','hw-41','hw-44','hw-45','drill-fin-03'):
            self.assertTrue(entry(s)['solution']['figures'])
