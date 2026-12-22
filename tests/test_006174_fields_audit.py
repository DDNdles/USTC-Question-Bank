from pathlib import Path
import hashlib
import json
import unittest
from xml.etree import ElementTree as ET

import jsonschema
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
COURSE = ROOT / 'courses/006174'


class ElectromagneticFields(unittest.TestCase):
    def setUp(self):
        self.data = {r['id']: r for r in map(json.loads, (COURSE / 'questions.jsonl').read_text(encoding='utf8').splitlines())}

    def test_data_and_scoped_legacy_links(self):
        v = jsonschema.Draft202012Validator(json.loads((ROOT / 'schema/question.schema.json').read_text(encoding='utf8')))
        for r in self.data.values():
            v.validate(r)
            target = r['quality']['overlap_hint']
            if target:
                self.assertTrue(r['quality']['quarantined'])
                self.assertIn(target, self.data)
                self.assertIsNone(self.data[target]['quality']['overlap_hint'])
        for suffix in ('exam-2022f-f-09','exam-2024f-f-11','drill-ch3a-01','drill-ch2-06'):
            q = self.data['006174-' + suffix]
            self.assertTrue(q['quality']['quarantined'])
            self.assertIsNone(q['quality']['overlap_hint'])
        self.assertIn('0.1257',self.data['006174-drill-ch7a-02']['answer']['md'])
        self.assertIn('2πρ',self.data['006174-tb-69']['answer']['md'])
        self.assertIn('常电导率', self.data['006174-exam-2024f-f-04']['answer']['md'])

    def test_images_and_requested_worked_plots(self):
        files = set()
        for r in self.data.values():
            for part in [r['stem'],r['answer'],r['solution'],*r['options']]:
                for f in part['figures']:
                    path = COURSE / f['path']
                    files.add(path)
                    self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(),f['sha256'])
                    if path.suffix == '.svg':
                        e = ET.parse(path).getroot()
                        size = int(e.attrib['width']),int(e.attrib['height'])
                    else:
                        with Image.open(path) as im:
                            im.load()
                            size = im.size
                    self.assertEqual(size,(f['width'],f['height']))
        self.assertEqual(files,set((COURSE / 'assets').glob('*')))
        for suffix in ['tb-72','drill-ch78-10']:
            self.assertTrue(any(x['path'].endswith('.svg') for x in self.data['006174-'+suffix]['solution']['figures']))
