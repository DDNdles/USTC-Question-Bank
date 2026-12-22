import json
import unittest
from pathlib import Path

class LogicSourceAudit(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        file = Path(__file__).resolve().parents[1] / 'courses/CS2002/questions.jsonl'
        cls.rows = {r['id']: r for r in map(json.loads, file.read_text(encoding='utf-8').splitlines())}

    def test_teacher_reference_is_not_the_students_marking(self):
        get = lambda id: self.rows['CS2002-exam-' + id]
        self.assertIn('分值', get('2020-m-01')['quality']['note'])
        self.assertTrue(get('2022-f-01')['quality']['quarantined'])
        self.assertIn('个人', get('2022-f-01')['quality']['note'])
        for suffix in ('norm','term'):
            r = get('2022-f-rec-' + suffix)
            self.assertTrue(r['quality']['quarantined'])
            self.assertIn(r['quality']['overlap_hint'], self.rows)
        self.assertEqual(get('2023-f-02')['answer']['md'], 'A')
        self.assertIn('只有主析取', get('2023-f-02')['solution']['md'])
        self.assertIn('不需', get('2024-f-06')['answer']['md'])

    def test_recovered_scopes_and_graphs(self):
        get = lambda i: self.rows['CS2002-tb-' + str(i)]
        for i,s in [(132,'Π₃'),(180,'(n+3)̄'),(209,'A×A'),(215,'截差'),(237,'\\neg q')]:
            self.assertIn(s,get(i)['stem']['md'])
        self.assertIn('i≤n',get(247)['answer']['md'])
        self.assertIn('¬A(x)∧y=0',get(253)['solution']['md'])
        self.assertIn('CS2002-tb-58',get(260)['quality']['overlap_hint'])
        self.assertEqual(get(260)['answer']['origin'],'official')
        for r in self.rows.values():
            if r['type']=='single' and not r['quality']['quarantined']:
                self.assertIn(r['answer']['md'].strip(), {o['key'] for o in r['options']})

    def test_projection_and_zero_machine_include_empty_arguments(self):
        q = self.rows['CS2002-tb-254']
        self.assertIn('(q,A)→(写0,h)',q['solution']['md'])
        for proj in (False, True):
            for a in range(5):
                for b in range(5):
                    tape = list('1'*a+'A'+'1'*b+'0')
                    state, head = 'q', 0
                    rules = {('q','1'):('0','s'),('s','0'):('R','q'),
                             ('q','A'):('0','h' if proj else 's')}
                    for _ in range(2*(a+b+2)):
                        if (state,tape[head]) not in rules:
                            break
                        op,state = rules[state,tape[head]]
                        if op=='R': head+=1
                        else: tape[head]=op
                    else: self.fail('did not halt')
                    self.assertEqual(tape.count('1'), b if proj else 0)
