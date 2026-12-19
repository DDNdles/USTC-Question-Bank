import hashlib
import json
import unittest
from pathlib import Path
from xml.etree import ElementTree
from PIL import Image
from jsonschema import Draft202012Validator

ROOT=Path(__file__).resolve().parents[1]
P=ROOT/'courses/022148'
DATA={q['id']:q for q in map(json.loads,(P/'questions.jsonl').read_text(encoding='utf8').splitlines())}
def entry(s):return DATA['022148-'+s]

class QuantumMechanicsAAudit(unittest.TestCase):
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



    def test_aliases_and_source_grades(self):
        restored=[q for q in DATA.values() if "-restored-" in q["id"]]
        self.assertEqual(len(restored),4)
        for q in DATA.values():
            dest=q["quality"].get("overlap_hint")
            if q["quality"]["quarantined"] and dest:
                self.assertIn(dest,DATA)
                self.assertFalse(DATA[dest]["quality"]["quarantined"])
            if q["type"]=="single":
                self.assertIn(q["answer"]["md"].strip(),{o["key"] for o in q["options"]})
        self.assertTrue(entry("exam-2018f-f-13")["quality"]["quarantined"])
        self.assertTrue(all(q["answer"]["origin"]=="ai" for q in DATA.values() if "-hw-" in q["id"] or "-tb-" in q["id"]))
        self.assertEqual(sum(q["source"]["batch"]=="qma_chapter_practice" for q in DATA.values()),25)

    def test_mathematical_and_figure_regressions(self):
        self.assertIn("u_N",entry("hw-26")["solution"]["md"])
        self.assertIn("质心",entry("hw-92")["stem"]["figures"][0]["alt"])
        self.assertTrue(any("turning" in f["path"] for f in entry("tb-v1-05")["stem"]["figures"]))
        self.assertTrue(any("overlap" in f["path"] for f in entry("tb-v1-24")["solution"]["figures"]))
        self.assertIn("只有越过阈值新态才可归一化",entry("tb-v1-28")["solution"]["md"])
        self.assertIn("2.53",entry("tb-v2-56")["answer"]["md"])
        self.assertIn("1024",entry("tb-v3-68")["answer"]["md"])
