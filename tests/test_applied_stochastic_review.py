import itertools
import json
import unittest
from fractions import Fraction as F
from pathlib import Path

COURSE = Path(__file__).resolve().parents[1] / 'courses' / '017129'
ROWS = {r['id']:r for r in map(json.loads,(COURSE/'questions.jsonl').read_text().splitlines())}


class AppliedStochasticReview(unittest.TestCase):
    def test_pattern_race_by_independent_first_step_equations(self):
        states = ['', '1', '2', '12', '21']
        # First five entries are coefficients; last two are mean waiting time
        # and probability of hitting 121 before 212.
        a = [[F(int(i==j)) for j in range(5)]+[F(1),F(0)] for i in range(5)]
        for i,s in enumerate(states):
            for ch,pr in zip('012',map(F,('1/6','1/3','1/2'))):
                y=s+ch
                if y=='121':a[i][6]+=pr
                elif y!='212':
                    dest=max((v for v in states if y.endswith(v)), key=len)
                    a[i][states.index(dest)]-=pr
        for j in range(5):
            v=a[j][j]
            a[j]=[x/v for x in a[j]]
            for i in range(5):
                if i!=j:
                    w=a[i][j]
                    a[i]=[x-w*y for x,y in zip(a[i],a[j])]
        self.assertEqual(a[0][5:], [F(258,23),F(8,23)])
        key=ROWS['017129-exam-2024-m-11']['answer']['md']
        for x in a[0][5:]:self.assertIn(str(x),key)

    def test_calendar_time_renewal_is_not_cumulative(self):
        # At time 2: second success through, but excluding, the third, count renewals.
        gaps=[0,1,1,0,0,1]
        times=list(itertools.accumulate(gaps))
        self.assertEqual(times.count(2),3)
        self.assertEqual(sum(t<=2 for t in times),5)
        self.assertIn('J_2',ROWS['017129-exam-2021-f-02']['stem']['md'])

    def test_archive_year_is_not_cohort(self):
        r=ROWS['017129-exam-2019-m2-01']
        self.assertEqual(r['source']['year'],2021)
        self.assertIn('2019级',r['source']['ref'])
        self.assertIn('2021Sstochmid.pdf',r['source']['url'])
