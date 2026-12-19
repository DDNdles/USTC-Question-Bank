import hashlib
import json
import unittest
from pathlib import Path
from xml.etree import ElementTree
from PIL import Image
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
COURSE = ROOT / 'courses' / 'PHYS1001A'
ROWS = [json.loads(s) for s in (COURSE/'questions.jsonl').read_text(encoding='utf8').splitlines()]

class MechanicsAReview(unittest.TestCase):
    def test_metadata_and_choice_keys(self):
        validator = Draft202012Validator(json.loads((ROOT/'schema/question.schema.json').read_text()))
        for q in ROWS:
            validator.validate(q)
            opts = {o['key'] for o in q['options']}
            if q['type']=='single':
                self.assertIn(q['answer']['md'],opts,q['id'])
            if q['type']=='multi':
                self.assertTrue(set(q['answer']['md'])<=opts,q['id'])

    def test_diagrams(self):
        known=set()
        for q in ROWS:
            for part in [q['stem'],q['answer'],q['solution']]+q['options']:
                for f in part['figures']:
                    path=COURSE/f['path'];known.add(path)
                    self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), f['sha256'])
                    if path.suffix=='.svg':
                        e=ElementTree.parse(path).getroot()
                        self.assertEqual(tuple(map(float,e.attrib['viewBox'].split()[2:])),(f['width'],f['height']))
                    else:
                        with Image.open(path) as im:
                            im.load();self.assertEqual(im.size,(f['width'],f['height']))
        self.assertEqual(known,{f for f in (COURSE/'assets').iterdir() if f.is_file()})

    def test_paper_corrections(self):
        bank={q['id']:q for q in ROWS}
        def q(term,num):return bank['PHYS1001A-exam-'+term+'-'+num]
        self.assertIn('2√2R',q('2012-m','18')['answer']['md'])
        self.assertEqual([q('2006s-m',n)['answer']['md'] for n in ['01','02','03','04']],list('BBDC'))
        self.assertIn('+mVₑVᵣ',q('2006s-m','15')['answer']['md'])
        self.assertTrue(q('2006s-m','09')['quality']['quarantined'])
        self.assertTrue(q('undated-x2','01')['quality']['quarantined'])
        self.assertEqual(q('2025f-f','03')['answer']['origin'],'ai')
        self.assertEqual(q('2017f-f','04')['answer']['origin'],'official')
