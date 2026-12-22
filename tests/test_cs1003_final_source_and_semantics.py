import json
from pathlib import Path
import unittest

COURSE = Path(__file__).resolve().parents[1] / 'courses' / 'CS1003'


class CProgrammingSourceReview(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = {r['id']: r for r in map(json.loads, (COURSE / 'questions.jsonl').read_text(encoding='utf-8').splitlines())}

    def q(self, suffix):
        return self.rows['CS1003-' + suffix]

    def test_inner_dimension_constraints_and_pointer_boundaries(self):
        incomplete = self.q('drill-l1214-23')
        self.assertEqual(incomplete['type'], 'multi')
        self.assertEqual(incomplete['answer']['md'], 'BC')
        self.assertIn('a[][]', incomplete['options'][1]['md'])
        self.assertIn('a[2][]', incomplete['options'][2]['md'])
        one_past = self.q('drill-l1222-28')
        self.assertIn('未定义', one_past['answer']['md'])
        self.assertIn('尾后', one_past['solution']['md'])

    def test_duplicate_must_have_both_same_source_and_same_original_number(self):
        target = self.q('drill-l1222-23')
        pointer = self.q('drill-l1222-24')
        self.assertEqual(target['answer']['md'], 'B')
        self.assertFalse(target['quality']['quarantined'])
        self.assertTrue(pointer['quality']['quarantined'])
        self.assertEqual(pointer['quality']['overlap_hint'], target['id'])
        self.assertIn('P19T6', pointer['solution']['md'])

    def test_ungradeable_keys_are_not_silently_used(self):
        for suffix in ('drill-l1222-11', 'drill-l1222-12', 'drill-l1222-26'):
            with self.subTest(suffix=suffix):
                self.assertTrue(self.q(suffix)['quality']['quarantined'])
        encoding = self.q('drill-l1222-11')
        self.assertIn('68', encoding['solution']['md'])
        self.assertIn('对应字符则为D', encoding['solution']['md'])
        self.assertEqual(encoding['answer']['md'], 'B')
        self.assertIn('不用于评分', encoding['answer']['origin_detail'])
        self.assertIn('严格C99', self.q('drill-l1222-12')['solution']['md'])

    def test_distinguish_independent_groups_and_restored_item(self):
        restored = self.q('bank-2009-recovered-4-16')
        self.assertIn('4.16', restored['quality']['note'])
        self.assertFalse(restored['quality']['quarantined'])
        paper = self.q('exam-2020f-f2-01')
        self.assertIn('12页', paper['source']['ref'])
        self.assertEqual(paper['answer']['md'], 'C')
        self.assertIn('多字符', paper['solution']['md'])
