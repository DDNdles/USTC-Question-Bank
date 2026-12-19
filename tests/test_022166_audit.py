import hashlib
import json
import unittest
from pathlib import Path
from xml.etree import ElementTree
from PIL import Image
from jsonschema import Draft202012Validator

ROOT=Path(__file__).resolve().parents[1]
P=ROOT/'courses/022166'
DATA={q['id']:q for q in map(json.loads,(P/'questions.jsonl').read_text(encoding='utf8').splitlines())}
def entry(s):return DATA['022166-'+s]

class IntroAstronomyAudit(unittest.TestCase):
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



    def test_source_limits_and_restored_questions(self):
        for q in DATA.values():
            dest=q["quality"].get("overlap_hint")
            if dest and q["quality"]["quarantined"]:
                self.assertIn(dest,DATA)
                self.assertFalse(DATA[dest]["quality"]["quarantined"])
            options={o["key"] for o in q["options"]}
            if q["type"]=="single":
                self.assertIn(q["answer"]["md"].strip(),options)
            if q["type"]=="multi":
                keys=q["answer"]["md"].strip()
                self.assertTrue(keys and set(keys)<=options)
        self.assertTrue(entry("mooc-177")["quality"]["quarantined"])
        self.assertFalse(entry("mooc-177")["quality"].get("overlap_hint"))
        self.assertEqual(entry("drill-tut2a-04")["quality"]["overlap_hint"],entry("hw1-19")["id"])
        self.assertIn("226",entry("hw1-19")["answer"]["md"])
        self.assertIn("5′",entry("drill-tut2c-01")["stem"]["figures"][0]["alt"])
        self.assertEqual(entry("mooc-059")["answer"]["md"],"A")
        self.assertEqual(entry("mooc-099")["answer"]["md"],"B")
