import cmath
import hashlib
import json
import math
from pathlib import Path
import unittest

class CircuitSourceRecovery(unittest.TestCase):
    def test_circuit_reference_and_port_sensitivity(self):
        root=Path('courses/210045')
        q={r['id']:r for r in map(json.loads,(root/'questions.jsonl').read_text(encoding='utf8').splitlines())}
        base='210045-exam-2016s-f-'
        for n,head in [('09','08'),('11','10'),('14','13')]:
            self.assertTrue(q[base+n]['quality']['quarantined'])
            self.assertEqual(q[base+n]['quality']['overlap_hint'],base+head)
        for n in ('05','06','08','10'):
            obj=q[base+n]
            f=obj['solution']['figures'][0] if n=='10' else obj['stem']['figures'][0]
            self.assertEqual(f['sha256'],hashlib.sha256((root/f['path']).read_bytes()).hexdigest())
        f=lambda x: abs(1/(3+1j*(x-1/x)))
        for x in ((math.sqrt(13)-3)/2,(math.sqrt(13)+3)/2):
            self.assertAlmostEqual(f(x),f(1)/math.sqrt(2))
        u=8*36/(36+4)
        self.assertAlmostEqual(1+u/8,1.9)
        self.assertAlmostEqual(abs(3/((1.5+3j)*(3+3j))),math.sqrt(10)/15)
