import hashlib
import json
import unittest
from pathlib import Path
from xml.etree import ElementTree
from PIL import Image
from jsonschema import Draft202012Validator

ROOT=Path(__file__).resolve().parents[1]
P=ROOT/'courses/022118'
DATA={q['id']:q for q in map(json.loads,(P/'questions.jsonl').read_text(encoding='utf8').splitlines())}
def entry(s):return DATA['022118-'+s]

class SolidStateBAudit(unittest.TestCase):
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
                        self.assertEqual(tuple(round(float(x)) for x in e.attrib['viewBox'].split()[2:]),(f['width'],f['height']))
                    else:
                        with Image.open(path) as im:im.load();self.assertEqual(im.size,(f['width'],f['height']))
        self.assertEqual(paths,{f for f in (P/'assets').iterdir() if f.is_file()})


    def test_evidence_and_problem_boundaries(self):
        recalled=entry('2026s-final-recollection-1-2')
        self.assertNotEqual(recalled['stem']['figures'][0]['sha256'],recalled['solution']['figures'][0]['sha256'])
        self.assertTrue(entry('2026s-final-recollection-1-8')['stem']['figures'])
        self.assertIn('（1）',entry('2026s-final-recollection-2-2-3')['stem']['md'])
        self.assertTrue(entry('shared-silicon-figure-unavailable')['quality']['quarantined'])
        self.assertFalse(entry('shared-phonon-concepts')['quality']['quarantined'])
        self.assertTrue(entry('shared-square-dispersion-cuts')['solution']['figures'])
