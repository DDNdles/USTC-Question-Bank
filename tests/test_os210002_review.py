import hashlib
import itertools
import json
import unittest
from pathlib import Path
from xml.etree import ElementTree

BASE = Path(__file__).resolve().parents[1] / 'courses' / '210002'
ROWS = {r['id']:r for r in map(json.loads, (BASE/'questions.jsonl').read_text().splitlines())}

class OperatingSystemsReview(unittest.TestCase):
    def test_safe_sequence(self):
        allocation = [(0,0,1,2),(2,0,0,0),(0,0,3,4),(2,3,5,4),(0,3,3,2)]
        maxima = [(0,0,3,2),(2,7,5,0),(6,6,5,6),(4,3,5,6),(0,6,5,2)]
        safe = []
        for candidate in itertools.permutations(range(5)):
            free = [2,1,2,0]
            for i in candidate:
                if any(m-a>f for m,a,f in zip(maxima[i],allocation[i],free)):
                    break
                free = [f+a for f,a in zip(free,allocation[i])]
            else:
                safe.append(' → '.join('P'+str(i+1) for i in candidate))
        self.assertEqual(len(safe), 1)
        self.assertIn(safe[0], ROWS['210002-drill-rev-07']['answer']['md'])

    def test_round_robin(self):
        from collections import deque
        arrivals = [0,1001,4001,6001]
        for quantum in (1000,2000):
            left = [3000,6000,4000,2000]
            pending = deque(range(4))
            ready = deque()
            clock = total = 0
            while pending or ready:
                if not ready:
                    clock = max(clock, arrivals[pending[0]])
                    ready.append(pending.popleft())
                i = ready.popleft()
                work = min(left[i],quantum)
                left[i] -= work
                clock += work
                while pending and arrivals[pending[0]] <= clock:
                    ready.append(pending.popleft())
                if left[i]: ready.append(i)
                else: total += clock-arrivals[i]
            self.assertIn(format(total/4000,'.2f'), ROWS['210002-drill-rev-05']['answer']['md'])

    def test_capacity_and_diagram(self):
        size=(8+sum(1024**n for n in (1,2,3)))*4096
        self.assertIn(f'{size:,}', ROWS['210002-notes-ex-04']['answer']['md'])
        fig = ROWS['210002-notes-ex-03']['stem']['figures'][0]
        path = BASE/fig['path']
        self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), fig['sha256'])
        root = ElementTree.parse(path).getroot()
        self.assertEqual((int(root.get('width')),int(root.get('height'))),(fig['width'],fig['height']))
        labels = [node.text for node in root.findall('{http://www.w3.org/2000/svg}text')]
        self.assertTrue({'页表项 1','页表项 2','代码页面 1','代码页面 2'} <= set(labels))
