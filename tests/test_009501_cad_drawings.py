from pathlib import Path
import hashlib
import json
import unittest

import jsonschema
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
COURSE = ROOT/'courses/009501'


class DrawingAudit(unittest.TestCase):
    def setUp(self):
        self.rows = {r['id']:r for r in map(json.loads,(COURSE/'questions.jsonl').read_text().splitlines())}

    def test_image_integrity_and_coverage(self):
        v = jsonschema.Draft202012Validator(json.loads((ROOT/'schema/question.schema.json').read_text()))
        files = set()
        for r in self.rows.values():
            v.validate(r)
            for part in [r['stem'],r['answer'],r['solution'],*r['options']]:
                for f in part['figures']:
                    path=COURSE/f['path'];files.add(path)
                    self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(),f['sha256'])
                    with Image.open(path) as im:
                        im.load();self.assertEqual(im.size,(f['width'],f['height']))
        self.assertEqual(files,set((COURSE/'assets').glob('*')))

    def test_source_drawings_and_missing_material(self):
        for suffix in ['mock-08','lec1-03','tut-138','tut-140']:
            r=self.rows['009501-'+suffix];self.assertTrue(r['quality']['quarantined']);self.assertIsNone(r['quality']['overlap_hint'])
        for short,target in [('mock-06','mock-05'),('lec5-01','lec4-10'),('lec5-02','lec4-11'),('tut-139','tut-138'),('tut-141','tut-140'),('tut-142','tut-140')]:
            r=self.rows['009501-'+short];self.assertTrue(r['quality']['quarantined']);self.assertEqual(r['quality']['overlap_hint'],'009501-'+target)
        self.assertIn('双曲线',self.rows['009501-lec6-03']['answer']['md'])
        self.assertIn('R20',self.rows['009501-lec8-05']['answer']['md'])
