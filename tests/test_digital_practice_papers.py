import itertools
from hashlib import sha256
import hashlib
import json
from pathlib import Path
import unittest


class DigitalPracticePaperAudit(unittest.TestCase):
    def setUp(self):
        self.course = Path(__file__).resolve().parents[1] / "courses/210050"
        self.questions = {q["id"]: q for q in map(json.loads, (self.course / "questions.jsonl").read_text("utf-8").splitlines())}

    def test_shared_circuit_primary_and_archived_subquestions(self):
        p = "210050-paper2-04-01"
        self.assertIn("L\u3001Z\u3001H\u3001L\u3001L", self.questions[p]["answer"]["md"])
        self.assertFalse(self.questions[p]["quality"]["quarantined"])
        for index in range(2, 6):
            q = self.questions[f"210050-paper2-04-{index:02d}"]
            self.assertTrue(q["quality"]["quarantined"])
            self.assertEqual(q["quality"]["overlap_hint"], p)
            self.assertFalse(q["stem"]["figures"])

    def test_true_binary_terminal_decode(self):
        q = self.questions["210050-paper2-06-01"]
        f, = q["solution"]["figures"]
        svg = (self.course / f["path"]).read_bytes()
        self.assertEqual(hashlib.sha256(svg).hexdigest(), f["sha256"])
        self.assertIn(b"M=0 AND Q=1011", svg)
        self.assertIn(b"OR M=1 AND Q=1001", svg)
        for mode, modulus in ((0, 12), (1, 10)):
            exact = [n for n in range(16) if (n & 0b1101) == 0b1001 and ((n >> 1 & 1) ^ mode)]
            self.assertEqual(exact, [modulus - 1])

    def test_third_paper_gate_connections_and_state_transitions(self):
        for signal in (0, 1):
            self.assertEqual([not(signal and 1), not(signal or 0), signal ^ 1, not(signal ^ 0), not((signal and 1) or 0)], [not signal]*5)
        for initial in range(16):
            states = [initial]
            for _ in range(16):
                q = states[-1]
                states.append(4 if q & 12 == 12 else q + 1)
            self.assertIn(4, states)
        levels = [4 - .5*m for m in range(4, 13)]
        self.assertEqual(levels, [2, 1.5, 1, .5, 0, -.5, -1, -1.5, -2])
        for a,b,c,d in itertools.product((0,1), repeat=4):
            if b or c or d:
                f = ((not a and not b and not c and d) or
                     (not a and not b and c and not d) or
                     (a and not b and not c and d) or (a and c and not d))
                self.assertEqual(f, ((not b and not c) or (not b and not d) or (a and c and not d)))

    def test_third_paper_compatibility_and_reset_recovery(self):
        from math import log
        self.assertAlmostEqual(.98 * log(2), .679284, places=6)
        self.assertAlmostEqual(.98 * log(3), 1.076640, places=6)
        self.assertLess(.98 * log(2), .98 * log(3))
        records = {q['id']: q for q in map(json.loads, Path('courses/210050/questions.jsonl').read_text(encoding='utf-8').splitlines())}
        for canonical, former in [('03-01', ('03-02','03-03','03-04','03-05')), ('06-01', ('06-02',))]:
            pref = '210050-paper3-'
            self.assertFalse(records[pref + canonical]['quality']['quarantined'])
            for suffix in former:
                item = records[pref + suffix]
                self.assertTrue(item['quality']['quarantined'])
                self.assertEqual(item['quality']['overlap_hint'], pref + canonical)
                self.assertFalse(item['stem']['figures'] or item['solution']['figures'])
        for suffix in ('06-01','07-01'):
            item = records['210050-paper3-'+suffix]
            fig = item['solution']['figures'][0]
            self.assertTrue(fig['path'].endswith('-audit-timing.svg'))
            self.assertEqual(sha256((Path('courses/210050')/fig['path']).read_bytes()).hexdigest(), fig['sha256'])

    def test_fourth_paper_enable_and_parity(self):
        for p,q,n,m in itertools.product((0,1), repeat=4):
            idx = 2*n+m
            y = ((0,0,q,q)[idx] if not p else 0) | ((q,q,0,0)[idx] if p else 0)
            self.assertEqual(y, (n ^ p) & q)
            j = 8*p+4*q+2*n+m
            self.assertEqual(j in (1,2,4,7,8,11,13,14), bool(p^q^n^m))
        for m in range(53):
            t = bool(m&32 and m&16 and m&4)
            self.assertEqual(t, m==52)

    def test_fourth_paper_timer_and_ten_ttl_inputs(self):
        from math import log
        def period(r2,h):
            return (.51+.01*r2)*log((12-h/2)/(12-h))+.01*r2*log(2)
        self.assertAlmostEqual(period(47,6.05), .729, places=3)
        self.assertAlmostEqual(period(47,8.75), 1.162, places=3)
        self.assertAlmostEqual(period(27,6.05), .508, places=3)
        self.assertAlmostEqual(period(27,8.75), .852, places=3)
        self.assertAlmostEqual(4.3/(.2+(4.9/4.7+10*1.5)/100), 11.93, places=2)
        q = {i['id']: i for i in map(json.loads, Path('courses/210050/questions.jsonl').read_text(encoding='utf-8').splitlines())}
        self.assertIn('11.93', q['210050-paper4-08-01']['answer']['md'])
        self.assertTrue(q['210050-paper4-08-02']['quality']['quarantined'])
        self.assertIn('Y3', q['210050-paper4-03-01']['stem']['figures'][0]['alt'])

    def test_fourth_paper_figure_groups_keep_every_original_reference_available(self):
        root = Path('courses/210050')
        items = {r['id']: r for r in map(json.loads, (root/'questions.jsonl').read_text(encoding='utf-8').splitlines())}
        for group, count in (('01',5), ('02',5), ('03',3), ('08',2)):
            prefix = '210050-paper4-'+group+'-'
            kept = items[prefix+'01']
            figure, = kept['stem']['figures']
            self.assertFalse(kept['quality']['quarantined'])
            self.assertEqual(sha256((root/figure['path']).read_bytes()).hexdigest(),figure['sha256'])
            self.assertGreaterEqual(len(kept['solution']['steps']), count)
            for counter in range(2,count+1):
                old = items[prefix+str(counter).zfill(2)]
                self.assertTrue(old['quality']['quarantined'])
                self.assertEqual(old['quality']['overlap_hint'],prefix+'01')
                self.assertFalse(old['stem']['figures'])

    def test_fifth_paper_priority_enable_and_actual_async_counter(self):
        def priority(active):
            bankcodes = [7,7,7]
            nr = None
            for group in (2,1,0):
                sel = [j for j in range(8) if 8*group+j in active and 8*group+j<20]
                if sel:
                    bankcodes[group] = max(sel) ^ 7
                    nr = group
                    break
            low = (bankcodes[0] & bankcodes[1] & bankcodes[2]) ^ 7
            return ((nr or 0)*8 + low), nr is not None
        self.assertEqual(priority(set()), (0, False))
        for j in range(20):
            self.assertEqual(priority({j}), (j, True))
            for k in range(j):
                self.assertEqual(priority({j,k}), (j, True))
        def edge(value):
            hi, lo = divmod(value,16)
            load = bool(hi & 4 and lo & 5 == 5)
            low_c = lo == 15
            lo2 = 0 if load else (lo+1)%16
            if low_c and lo2 != 15:
                hi = 0 if load else (hi+1)%16
            return 16*hi+lo2
        seq = [0]
        for _ in range(81):
            seq.append(edge(seq[-1]))
        self.assertEqual(seq[:70], list(range(70)))
        self.assertEqual(seq[70:], list(range(64,70))*2)
        self.assertAlmostEqual(-102.4/1023, -.10009775, places=8)
        q = {i['id']: i for i in map(json.loads, Path('courses/210050/questions.jsonl').read_text(encoding='utf-8').splitlines())}
        self.assertIn('64', q['210050-paper5-07-01']['answer']['md'])
        fig = q['210050-paper5-07-01']['solution']['figures'][0]
        self.assertEqual(sha256((Path('courses/210050')/fig['path']).read_bytes()).hexdigest(),fig['sha256'])

    def test_sixth_paper_restored_waveforms_and_carry(self):
        root = Path('courses/210050')
        rows = {r['id']: r for r in map(json.loads, (root/'questions.jsonl').read_text(encoding='utf-8').splitlines())}
        r = rows['210050-paper6-03-01']
        self.assertEqual(len(r['solution']['steps']),5)
        for key in ('03-02','03-03','03-04','03-05'):
            other=rows['210050-paper6-'+key]
            self.assertTrue(other['quality']['quarantined'])
            self.assertEqual(other['quality']['overlap_hint'],r['id'])
        for mode in ('stem','solution'):
            figure,=r[mode]['figures']
            src=(root/figure['path']).read_bytes()
            self.assertEqual(sha256(src).hexdigest(),figure['sha256'])
            for phrase in (b'SR latch',b'D flip-flop',b'JK flip-flop',b'master-slave JK',b'master-slave T'):
                self.assertIn(phrase,src)
        for mode in (0,1):
            maxq=9 if mode==1 else 6
            for q in range(maxq+1):
                term=((q&9)==9 if mode==1 else (q&6)==6)
                self.assertEqual(term,q==maxq)
                self.assertNotEqual(q,15)
        for d,hz in [(0,596),(512,480),(1023,369)]:
            h=6+3*d/1024
            from math import log
            f=1000/(2.02*log((12-h/2)/(12-h))+1.24*log(2))
            self.assertAlmostEqual(f,hz,delta=.5)

    def test_seventh_paper_logic_and_three_group_consolidations(self):
        root = Path('courses/210050')
        rows = {r['id']: r for r in map(json.loads, (root/'questions.jsonl').read_text(encoding='utf-8').splitlines())}
        self.assertIn('8 ms', rows['210050-paper7-06-01']['answer']['md'])
        for addr in range(16):
            d,m=divmod(addr,8)
            active_first=[i for i in range(8) if i==8*d+m]
            active_second=[8+i for i in range(8) if i==8*(1-d)+m]
            self.assertEqual(active_first+active_second,[addr])
        state=0; order=[]
        for tick in range(9):
            order.append(state)
            state=((state>>1) + (8 if not state&1 else 0))
        self.assertEqual(order,[0,8,12,14,15,7,3,1,0])
        for suffix, head in [('01-05','01-01'),('05-02','05-01'),('06-02','06-01'),('07-02','07-01')]:
            item=rows['210050-paper7-'+suffix]
            self.assertTrue(item['quality']['quarantined'])
            self.assertEqual(item['quality']['overlap_hint'],'210050-paper7-'+head)
        w=rows['210050-paper7-01-01']['solution']['figures'][0]
        b=(root/w['path']).read_bytes()
        self.assertEqual(w['sha256'],sha256(b).hexdigest())
        for s in (b'Z2 NAND',b'Z3 XNOR',b'Z4 is driven only after C falls'):
            self.assertIn(s,b)
