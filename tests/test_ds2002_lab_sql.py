"""Independent SELECT-result checks on synthetic data; these are not MySQL DDL execution tests."""
import json, re, sqlite3, unittest
from pathlib import Path
D=Path(__file__).resolve().parents[1]/'courses'/'DS2002'
Q={r['id']:r for r in map(json.loads,(D/'questions.jsonl').read_text().splitlines())}
def query(n):
 return re.search(r'\x60{3}sql\n(.*?)\n\x60{3}', Q[f'DS2002-lab1-q-{n:02d}']['answer']['md'],re.S).group(1)
def conn():
 db=sqlite3.connect(':memory:')
 db.executescript("""CREATE TABLE Student(SNO TEXT PRIMARY KEY,NAME TEXT,GENDER TEXT,AGE TEXT,DEPART TEXT);
 CREATE TABLE Teacher(TNO TEXT PRIMARY KEY,NAME TEXT,GENDER TEXT,BIRTHDAY TEXT,POSITION TEXT,DEPART TEXT);
 CREATE TABLE Course(CNO TEXT PRIMARY KEY, NAME TEXT,CPNO TEXT,CCREDIT INTEGER,TNO TEXT);
 CREATE TABLE Score(SNO TEXT,CNO TEXT,DEGREE REAL,SEMESTER TEXT,GRADE TEXT,PRIMARY KEY(SNO,CNO,SEMESTER));""")
 students=[('s1','YH','19','229'),('PB230000002','ZY','21','11'),('s3','MM','21','229'),('s4','Zero',None,'11')]
 db.executemany('INSERT INTO Student(SNO,NAME,AGE,DEPART) VALUES(?,?,?,?)',students)
 db.executemany('INSERT INTO Teacher(TNO,NAME,DEPART) VALUES(?,?,?)',[('TA90023','ZDH','229'),('t2','Doe','11'),('t3','Empty','99')])
 db.executemany('INSERT INTO Course(CNO,NAME,CCREDIT,TNO) VALUES(?,?,?,?)',[('c1','DB_Design',4,'TA90023'),('c2','Data_Mining',2,'TA90023'),('c3','Computer_Art',4,'t2'),('c4','NoMarks',4,'t2'),('c5','Unseen',2,'t3')])
 db.executemany('INSERT INTO Score VALUES(?,?,?,?,?)',[('s1','c1',90,'1','A'),('s1','c1',90,'2','A'),('PB230000002','c1',60,'1','D'),('s3','c1',80,'1','B'),('s1','c2',90,'1','A'),('PB230000002','c2',70,'1','C'),('s3','c3',80,'1','B'),('s1','c4',None,'1',None)])
 return db
class DS2002Queries(unittest.TestCase):
 def test_complete_fixture(self):
  d=conn(); get=lambda n:d.execute(query(n)).fetchall()
  expected={
   3:[('PB230000002','ZY'),('s4','Zero')],5:[('TA90023','ZDH')],6:[(2,)],7:[('PB230000002','ZY', '21'),('s3','MM','21')],
   9:[('PB230000002','ZY',60),('s3','MM',80)],10:[('s1','YH'),('PB230000002','ZY'),('s3','MM')],
   11:[('s1',90),('s1',90),('s3',80),('PB230000002',60)],
   12:[('c1','DB_Design',80),('c2','Data_Mining',80),('c3','Computer_Art',80),('c4','NoMarks',None),('c5','Unseen',None)],
   13:[('c1','DB_Design',80),('c3','Computer_Art',80),('c4','NoMarks',None)],
   14:[('s1',),('PB230000002',)],15:[('c1','DB_Design',90,60,30),('c2','Data_Mining',90,70,20),('c3','Computer_Art',80,80,0)],
   16:[('PB230000002',2)],17:[('TA90023','ZDH')],18:[],19:[('s1',),('PB230000002',)],
   20:[('YH',90),('ZY',65),('MM',80),('Zero',None)],21:[('229',2,86),('11',2,65)],
   22:[('MM',),('Zero',)],23:[('DB_Design',61/3),('Data_Mining',20),('Computer_Art',21),('NoMarks',19),('Unseen',None)],
   24:[('s3','MM')],25:[('s3','c1',80),('s3','c3',80)],26:[('c1','DB_Design',1),('c2','Data_Mining',1),('c3','Computer_Art',0),('c4','NoMarks',0),('c5','Unseen',0)],
   27:[('Computer_Art',)],28:[('TA90023','c1',80),('TA90023','c2',80),('t2','c3',80)]}
  self.assertEqual(len(expected),24)
  for n,ans in expected.items():
   with self.subTest(n=n):self.assertCountEqual(get(n),ans)
  self.assertEqual(get(11),expected[11]);self.assertEqual([r[-1] for r in get(26)],[1,1,0,0,0])
  d.execute("UPDATE Course SET TNO='other' WHERE TNO='TA90023'")
  self.assertEqual(len(get(14)),4);d.close()
 def test_salary_safety_and_schema(self):
  self.assertEqual(len(Q),51)
  self.assertNotIn('SAFE_UPDATES',Q['DS2002-lab1-ddl-02']['answer']['md'].upper())
  v=Q['DS2002-lab1-view-01'];self.assertIn('AGE, DEPARTMENT)',v['stem']['md'])
  self.assertIn('WITH CHECK OPTION',v['answer']['md'])
  self.assertEqual(Q['DS2002-lab1-trig-03']['answer']['md'].count('NEW.SAL IS NULL'),2)
