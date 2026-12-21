"""Database course review: check query outputs, exact diagram bytes and provenance."""
import hashlib
import json
import re
import sqlite3
import unittest
from itertools import combinations
from pathlib import Path
from PIL import Image
D = Path(__file__).resolve().parents[1] / 'courses' / '011147'
Q = {r['id'].removeprefix('011147-'): r for r in map(json.loads, (D/'questions.jsonl').read_text().splitlines())}
def sqls(k):
    return re.findall(r'\x60{3}sql\n(.*?)\n\x60{3}', Q[k]['answer']['md'], re.S)
class Course(unittest.TestCase):
    def test_borrowers_not_borrowings(self):
        db=sqlite3.connect(':memory:')
        db.executescript('CREATE TABLE Book(book_id INTEGER,name TEXT,author TEXT);CREATE TABLE Borrow(book_id INTEGER,reader_id INTEGER);INSERT INTO Book VALUES (1,"A","P"),(2,"B","Q");')
        db.executemany('INSERT INTO Borrow VALUES(?,?)',[(1,i) for i in range(500)]+[(1,0)]*9+[(2,i) for i in range(501)])
        query=next(q for q in sqls('drill-ex-18') if 'HAVING' in q)
        self.assertEqual(db.execute(query).fetchall(),[('B','Q',501)])
    def test_every_score(self):
        db=sqlite3.connect(':memory:')
        db.executescript('CREATE TABLE student(sid,sname);CREATE TABLE SC(sid,cid,score);INSERT INTO student VALUES(1,"Good"),(2,"Low"),(3,"Unknown");')
        db.executemany('INSERT INTO SC VALUES(?,?,?)', [(s,c,96) for s in (1,2,3) for c in range(4)]+[(2,5,91),(3,5,None)])
        self.assertEqual(db.execute(sqls('exam-2020s-f-25')[-1]).fetchall(),[('Good',4,96.)])
    def test_source_specific_keys(self):
        u=set('ABCDE')
        def keys(extra):
            out=[]
            for k in range(6):
                for x in map(set,combinations(sorted(u),k)):
                    y=x.copy()
                    while True:
                        z=y.copy()
                        for l,r in [('A','BC'),('B','CE'),('A','B'),('AB','C'),('AC','DE')]+extra:
                            if set(l)<=y:y.update(r)
                        if y==z:break
                    if y==u and not any(a<=x for a in out):out.append(x)
            return [''.join(sorted(k)) for k in out]
        self.assertEqual(keys([('E','A')]),['A','B','E'])
        self.assertEqual(keys([]),['A'])
        self.assertIn('A、B、E',Q['exam-2019f-f-17']['answer']['md'])
        self.assertIn('唯一候选码为{A}',Q['drill-ex-23']['answer']['md'])
    def test_media_and_aliases(self):
        figures=[]
        for r in Q.values():
            hint=r['quality'].get('overlap_hint')
            if hint and hint.startswith('011147-'):
                self.assertFalse(Q[hint.removeprefix('011147-')]['quality']['quarantined'])
            for f in r['solution'].get('figures',[]):
                p=D/f['path'];figures.append(p)
                self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(),f['sha256'])
                with Image.open(p) as im:
                    im.load();self.assertEqual(im.size,(f['width'],f['height']))
                self.assertIn('独立',f['caption'])
        self.assertEqual(set(figures),set((D/'assets').glob('*.webp')))
