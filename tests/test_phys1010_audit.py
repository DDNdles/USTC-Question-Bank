import hashlib
import json
import unittest
from pathlib import Path
from xml.etree import ElementTree
from PIL import Image
from jsonschema import Draft202012Validator

ROOT=Path(__file__).resolve().parents[1]
P=ROOT/'courses/PHYS1010'
DATA={q['id']:q for q in map(json.loads,(P/'questions.jsonl').read_text(encoding='utf8').splitlines())}
def entry(s):return DATA['PHYS1010-'+s]

class QuantumPhysicsAudit(unittest.TestCase):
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



    def test_scope_and_example_answers(self):
        for q in DATA.values():
            dest=q["quality"].get("overlap_hint")
            if dest and q["quality"]["quarantined"]:
                self.assertIn(dest,DATA)
                self.assertFalse(DATA[dest]["quality"]["quarantined"])
            if q["type"]=="single":
                self.assertIn(q["answer"]["md"].strip(),{o["key"] for o in q["options"]})
        for key in ["sol-ex1-01","sol-set41-01","sol-set41-02","drill-monkey-08"]:
            self.assertTrue(entry(key)["quality"]["quarantined"])
            self.assertFalse(entry(key)["quality"].get("overlap_hint"))
        self.assertIn("Darwin",entry("drill-lec-47")["solution"]["md"])
        self.assertIn("还原当时的数值",entry("exam-info-m-20")["answer"]["md"])
        self.assertEqual(entry("exam-sample-m-05")["answer"]["md"],"C")
        self.assertIn("棱镜",entry("exam-sample-m-05")["stem"]["figures"][0]["alt"])
