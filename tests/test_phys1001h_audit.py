import hashlib
import json
import unittest
from pathlib import Path
from xml.etree import ElementTree
from PIL import Image
from jsonschema import Draft202012Validator

ROOT=Path(__file__).resolve().parents[1]
P=ROOT/'courses/PHYS1001H'
DATA={q['id']:q for q in map(json.loads,(P/'questions.jsonl').read_text(encoding='utf8').splitlines())}
def entry(s):return DATA['PHYS1001H-exam-'+s]

class HonorsMechanicsAudit(unittest.TestCase):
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
    def test_provenance_and_branches(self):
        self.assertIsNone(entry('2024f-m-06')['source']['year'])
        self.assertIn('不存在',entry('2024f-m-06')['answer']['md'])
        self.assertIn('11',entry('2025f-m-08')['answer']['md'])
        self.assertIn('±',entry('2026f-m-17')['answer']['md'])
        self.assertTrue(entry('2026f-m-11')['solution']['figures'])
        self.assertTrue(entry('2026f-m-13')['quality']['quarantined'])
        self.assertTrue(all(q['answer']['origin']!='official' for s,q in DATA.items() if '-2026f-m-' in s))
