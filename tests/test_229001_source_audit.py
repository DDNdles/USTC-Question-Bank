"""Small source and mathematical safeguards for the audited 229001 baseline."""
from pathlib import Path
import json
import itertools
import unittest

root = Path(__file__).resolve().parents[1] / "courses" / "229001"
rows = {q["id"][7:]: q for q in map(json.loads, (root/"questions.jsonl").read_text(encoding="utf-8").splitlines())}


class DiscreteEvidenceTests(unittest.TestCase):
    def test_missing_sets_vs_recovered_graphs(self):
        for j in (16, 57, 60, 76):
            r = rows[f"sol-tb-{j:02}"]
            self.assertTrue(r["quality"]["quarantined"])
            self.assertIn("评分", r["answer"]["md"])
        for j in (45, 46, 48, 51, 52, 54, 58):
            r = rows[f"sol-tb-{j:02}"]
            self.assertFalse(r["quality"]["quarantined"])
            self.assertIsNone(r["quality"]["quarantine_reason"])
        self.assertEqual(rows["sol-tb-47"]["quality"]["overlap_hint"], "229001-sol-tb-46")

    def test_lecture_bound_and_public_text_examples(self):
        self.assertIn("没有最小值",rows["drill-l02-01"]["answer"]["md"])
        self.assertIn("不保证",rows["drill-l01-02"]["answer"]["md"])
        self.assertIn("3.4.8",rows["tb-open-23"]["source"]["ref"])
        self.assertIn("495",rows["tb-open-25"]["answer"]["md"])
        self.assertIn("度和至少75",rows["tb-open-14"]["solution"]["md"])
        self.assertIn("常数函数",rows["drill-l22-02"]["answer"]["md"])

    def test_actual_chessboard_and_allowed_colorings(self):
        self.assertIn(r"\binom{12}8^2",rows["sol-c2-03"]["answer"]["md"])
        # Not every pair of alike letters must be separated: only each full block is forbidden.
        import math
        from collections import Counter
        def words(prefix,counts):
            if not any(counts.values()):
                yield prefix
            for ch in counts:
                if counts[ch]:
                    counts[ch]-=1
                    yield from words(prefix+ch,counts)
                    counts[ch]+=1
        n=sum(all(run not in s for run in ("aaa","bbbb","cc"))
              for s in words("",Counter("aaabbbbcc")))
        self.assertEqual(n,871)
        self.assertIn(str(n),rows["sol-c4-05"]["answer"]["md"])
        # Three colors, no two adjacent reds, not "always alternate all colors".
        c=[sum("rr" not in "".join(s) for s in itertools.product("rwb",repeat=n)) for n in range(6)]
        self.assertEqual(c[:2],[1,3])
        self.assertTrue(all(c[n]==2*c[n-1]+2*c[n-2] for n in range(2,6)))
        self.assertIn("2a_{n-1}+2a_{n-2}",rows["sol-c6-05"]["answer"]["md"])
