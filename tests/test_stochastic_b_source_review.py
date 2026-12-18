import json
import unittest
from fractions import Fraction as F
from pathlib import Path

ROWS = {q['id']: q for q in map(json.loads, (Path(__file__).resolve().parents[1] /
        'courses/017144/questions.jsonl').read_text().splitlines())}

class StochasticBSourceReview(unittest.TestCase):
    def test_2013_fourth_question_reflects_at_three(self):
        P = [[1,0,0,0],[F(1,3),F(1,3),F(1,3),0],
             [0,F(1,3),F(1,3),F(1,3)],[0,0,1,0]]
        v = [0,7,11,12]
        for i in (1,2,3):
            self.assertEqual(v[i], 1+sum(p*x for p,x in zip(P[i],v)))
        row = ROWS['017144-exam-2013-f-09']
        self.assertIn('0&0&1&0',row['stem']['md'])
        self.assertIn('(7,11,12)',row['answer']['md'])

    def test_2016_source_graph_and_2013_reprint(self):
        import xml.etree.ElementTree as ET
        row = ROWS['017144-exam-2023-x-22']
        f = row['stem']['figures'][0]
        root = ET.parse(Path(__file__).resolve().parents[1]/'courses'/'017144'/f['path'])
        ns = {'s':'http://www.w3.org/2000/svg'}
        edges = {}
        for group in root.findall(".//s:g[@class='edge']",ns):
            i,j = map(int,group.find('s:title',ns).text.split('->'))
            edges[i,j] = F(group.find('s:text',ns).text)
        self.assertEqual(set(edges), {(1,1),(1,2),(2,3),(2,7),(3,4),(4,3),(4,5),(5,6),
                                     (6,3),(6,6),(7,8),(8,7),(8,8)})
        for i in range(1,9):
            self.assertEqual(sum(v for (a,b),v in edges.items() if a==i),1)
        self.assertEqual(edges[8,7], F(3,4))
        self.assertEqual(ROWS['017144-exam-2023-x-12']['quality']['overlap_hint'],
                         '017144-exam-2013-f-10')
        self.assertIn('均值遍历', ROWS['017144-exam-2013-f-10']['stem']['md'])

    def test_2020_lunch_rate_matches_scan_and_marking_scheme(self):
        row = ROWS['017144-exam-2019f-f-14']
        self.assertIn('2+t/2', row['stem']['md'])
        self.assertEqual(2*(5-3) + F(5**2-3**2,4), 8)
        self.assertIn('e^{-8}', row['answer']['md'])
        alias = ROWS['017144-exam-2019f-f-15']
        self.assertIn('2+t/2', alias['stem']['md'])
        self.assertEqual(alias['quality']['overlap_hint'], row['id'])
        for key in ['exam-2023-x-82','drill-rev-32','drill-rev-33']:
            alias = ROWS['017144-'+key]
            self.assertEqual(alias['quality']['overlap_hint'], row['id'])
            self.assertNotIn('110/3', alias['answer']['md'])
