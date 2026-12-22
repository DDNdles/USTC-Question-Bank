import collections
import hashlib
import json
import unittest
from pathlib import Path
from PIL import Image

ROOT=Path(__file__).resolve().parents[1]/'courses'/'011705'
R={x['id']:x for x in map(json.loads,(ROOT/'questions.jsonl').read_text().splitlines())}

def lru(seq,cap):
    frames=[];faults=0
    for page in seq:
        if page in frames: frames.remove(page)
        else:
            faults+=1
            if len(frames)==cap: frames.pop(0)
        frames.append(page)
    return faults

class HonorsOSReview(unittest.TestCase):
    def test_matrix_pages(self):
        # 10x20 integers; an aligned physical page holds 20.
        for column,faults in [(False,10),(True,100)]:
            seq=[(j*10+i if column else i*20+j)//20 for i in range(10) for j in range(20)]
            self.assertEqual(lru(seq,2),faults)
            self.assertIn(str(faults)+'次',R['011705-exam-2021-f-15']['answer']['md'])

    def test_cropped_and_optional_material(self):
        self.assertIn('七问选五',R['011705-exam-2021-f-19']['stem']['md'])
        self.assertIn('选五',R['011705-exam-2022-f-28']['stem']['md'])
        self.assertIn('五问选三',R['011705-exam-2025s-f-17']['stem']['md'])
        self.assertIn('710.3',R['011705-exam-2025s-f-08']['answer']['md'])
        self.assertTrue(R['011705-exam-2025s-f-16']['quality']['quarantined'])
        for i in range(1,21):
            self.assertNotEqual(R[f'011705-drill-notes-{i:02}']['answer']['origin'],'official')

    def test_original_figures(self):
        for i in (3,4,8):
            f=R[f'011705-exam-2023s-f-{i:02}']['stem']['figures'][0]
            path=ROOT/f['path']
            with Image.open(path) as im:
                im.load()
                self.assertEqual(im.size,(f['width'],f['height']))
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(),f['sha256'])
