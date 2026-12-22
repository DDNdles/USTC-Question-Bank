from pathlib import Path
import hashlib
import json
import unittest
from xml.etree import ElementTree as ET

import jsonschema

ROOT = Path(__file__).resolve().parents[1]
COURSE = ROOT / 'courses/EE3003'


class MicrowaveQuestionBoundaries(unittest.TestCase):
    def setUp(self):
        self.rows = {r['id']: r for r in map(json.loads, (COURSE / 'questions.jsonl').read_text().splitlines())}

    def test_numbered_source_boundaries(self):
        v = jsonschema.Draft202012Validator(json.loads((ROOT / 'schema/question.schema.json').read_text()))
        for r in self.rows.values():
            v.validate(r)
        for suffix in ['2022-hw-08-09','2022-hw-09','2022-hw-19-21','2022-hw-20','2022-hw-21','2025-notes-01-02','2025-notes-02','2025-notes-03-04','2025-notes-04']:
            q = self.rows['EE3003-'+suffix]
            self.assertFalse(q['quality']['quarantined'])
        self.assertNotEqual(self.rows['EE3003-2022-hw-20']['stem']['md'], self.rows['EE3003-2022-hw-21']['stem']['md'])
        for suffix in ['2022-hw-17','2022-hw-24']:
            self.assertNotIn('EE3003-'+suffix,self.rows)

    def test_new_figures_referenced_and_decodable(self):
        files = set()
        for r in self.rows.values():
            for part in [r['stem'],r['answer'],r['solution'],*r['options']]:
                for f in part['figures']:
                    path = COURSE/f['path']; self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(),f['sha256'])
                    tree = ET.parse(path).getroot(); self.assertEqual((int(tree.attrib['width']),int(tree.attrib['height'])),(f['width'],f['height']))
                    files.add(path)
        self.assertEqual(files,set((COURSE/'assets').glob('*')))
        for s in ['07','14','36']:
            self.assertTrue(self.rows['EE3003-2022-hw-'+s]['solution']['figures'])
