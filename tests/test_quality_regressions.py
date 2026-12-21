"""Regression tests guarding data quality invariants and GitHub Issue #1 fixes."""

from __future__ import annotations

import json
import pathlib
import re
import unittest

from ustc_qbank import QuestionBank  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
CTRL_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")
_INTERNAL_BATCH_RE = (
    r"子代理|题解代理|intake-|work/|白名单|任务包|options_broken|[\uf000-\uf0ff]"
    r"|\b(?:048|049|03|19|20)_[A-Za-z0-9_\u4e00-\u9fff]+"
    r"|\b(?:tma|ed|mpea|cva|cplx|real|prob|alg|stat|stoc|ode|pde|num|agf|qma|tsp)_[0-9a-zA-Z_]+\b"
    r"|\b(?:fa|top|dg|cmb)_(?:\d+[a-zA-Z0-9_]*|exset|recite|xiti|hw|hyt|xkjy)\b"
    r"|\b(?:spb|cc|mct|mlg)_(?:20\d{2}[a-z0-9_]*|spexam|review|bkt|book|partial|scanunk|xiti|hw|proof|shiti|concept)\b"
    r"|\b(?:cn|os|co|cp)_(?:20\d{2}[a-z0-9_]*|b20\d{2}[a-z0-9_]*|b_mid|b_unk|book\w*|hw\w*|review\w*|tiku|H\d{4}[a-z0-9_]*|Hold|mem|notes|proc|quiz|zhengli|old|final[45]|lianxi|mid|zhenti)\b"
    r"|\b(?:ac|sn|mc|at)_(?:20\d{2}[a-z0-9_]*|book|calc|qa|tut[123]?|kaoyan|paper|recall|selftest|think|hw|class|examples|review)\b"
)
CONTENT_LEAK_RE = re.compile(rf"原件|\bOCR\b|{_INTERNAL_BATCH_RE}")
NOTE_LEAK_RE = re.compile(_INTERNAL_BATCH_RE)


class TestQualityRegressions(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.bank = QuestionBank(ROOT)

    def test_real_analysis_workbook_source_and_qm_exam_groups(self) -> None:
        def rows(code: str) -> dict:
            path = ROOT / "courses" / code / "questions.jsonl"
            return {r["id"]: r for r in map(json.loads, path.read_text(encoding="utf-8").splitlines())}
        real = [r for r in rows("MATH3002").values() if r["source"]["batch"] == "real_hw"]
        self.assertEqual(len(real), 40)
        for r in real:
            self.assertIn(r["answer"]["origin"], {"community", "ai"})
            self.assertIn("Weiyu-USTC/USTCmath-stat", r["source"]["url"])
        quantum = rows("022059")
        for qn, parts in ((1, 4), (5, 2)):
            r = quantum[f"022059-2026f-m-{qn:02d}"]
            self.assertEqual(len(r["solution"]["steps"]), parts)
            for i in range(1, parts + 1):
                self.assertIn(f"{i}. ", r["stem"]["md"])
                self.assertIn(f"({i})", r["answer"]["md"])

    def test_version_and_no_control_chars(self) -> None:
        self.assertRegex(self.bank.manifest["data_version"], r"^\d+\.\d+\.\d+$")
        self.assertRegex(self.bank.manifest["updated_at"], r"^\d{4}-\d{2}-\d{2}$")
        for q in self.bank.all_questions():
            texts = [q.stem_md, q.answer_md, q.solution_md, q.note or "", *q.solution_steps]
            texts.extend(opt.md for opt in q.options)
            for txt in texts:
                self.assertIsNone(CTRL_RE.search(txt), f"Control char found in {q.id}: {txt!r}")

    def test_choice_answer_option_consistency(self) -> None:
        for q in self.bank.all_questions():
            opt_keys = {opt.key for opt in q.options}
            ans = q.answer_md.strip()
            if q.type == "single":
                self.assertGreaterEqual(len(opt_keys), 2, f"{q.id} missing options")
                self.assertIn(ans, opt_keys, f"{q.id} single answer {ans!r} not in {sorted(opt_keys)}")
            elif q.type == "multi":
                self.assertGreaterEqual(len(opt_keys), 2, f"{q.id} missing options")
                letters = set(re.findall(r"[A-Z]", ans))
                self.assertGreaterEqual(len(letters), 2, f"{q.id} multi answer {ans!r} has <2 keys")
                self.assertTrue(letters.issubset(opt_keys), f"{q.id} multi keys {letters} not subset of {opt_keys}")

    def test_marx_issue1_and_no_spun_bleed(self) -> None:
        self.assertEqual(self.bank.get("MARX1011-misc3-034").answer_md, "错误")
        self.assertEqual(self.bank.get("MARX1011-kaoyan-judge-023").answer_md, "错误")
        self.assertEqual(self.bank.get("MARX1011-kaoyan-bank-003").answer_md, "错误")
        self.assertIn("（3）科学文化实践", self.bank.get("MARX1011-rev2018-009").solution_md)
        self.assertNotIn(
            "第一，实践是改造世界的客观物质活动，具有直接现实性。\n第一，",
            self.bank.get("MARX1011-rev2018-009").answer_md,
        )
        self.assertNotIn("近年来资本主义社会发生了哪些新变化", self.bank.get("MARX1011-tb2023-016").solution_md)
        self.assertIn("辩证否定观", self.bank.get("MARX1011-judge-v1-009").solution_md)
        self.assertIn("革命性", self.bank.get("MARX1011-kaoyan-bank-008").solution_md)
        for q in self.bank["MARX1011"]:
            self.assertNotIn("必须坚持的原则是什么", q.stem_md, f"Spun stem in {q.id}")
            self.assertNotIn("的道理去解析", q.stem_md, f"Spun stem in {q.id}")
            self.assertNotIn("的详细做法", q.stem_md, f"Spun stem in {q.id}")

    def test_cs_ds_dm_stat_phys_issue1_fixes(self) -> None:
        # 210070
        self.assertEqual(self.bank.get("210070-exam-2018f-f-09").answer_md, "C")
        self.assertEqual(self.bank.get("210070-exam-2018f-f-27").answer_md, "81")
        self.assertEqual(self.bank.get("210070-exam-2008f-f-23").answer_md, "地址依次为：100, 1084, 1256")
        self.assertIn(r"\left(\frac{1}{2}+n\right)i", self.bank.get("210070-drill-chap1024-22").solution_md)
        self.assertNotIn("92>65", self.bank.get("210070-drill-chap3579-02").solution_md)
        reversal = self.bank.get("210070-drill-chap1024-07")
        self.assertIn("不能无条件成立", reversal.answer_md)
        self.assertIn("Θ(n)", reversal.answer_md)
        self.assertIn("逻辑反转视图可O(1)", reversal.solution_md)
        q_scc = self.bank.get("210070-drill-chap3579-16")
        self.assertIn("v6→3→2", q_scc.solution_md)
        self.assertNotIn("v5 只有入边", q_scc.solution_md)
        q_bst = self.bank.get("210070-drill-chap2468-24")
        self.assertIn("prev=nullptr", q_bst.solution_md)
        self.assertIn("prev && !(prev->data<t->data)", q_bst.solution_md)
        self.assertIn("最小可表示值", q_bst.solution_md)

        # 229001
        self.assertIn("(13)(24)(5)", self.bank.get("229001-sol-c8-01").answer_md)
        # Textbook exercise 8.19 is a linear stick (identity and reversal), not an octagon.
        stick = self.bank.get("229001-sol-c8-05")
        self.assertIn("直棍", stick.stem_md)
        for leaf, multiplicities, expected, polygon in [
            ("06", (3, 3, 2), 280, 38), ("07", (3, 1, 2, 2), 840, 108)
        ]:
            import itertools
            colors = [i for i, n in enumerate(multiplicities) for _ in range(n)]
            linear = set(itertools.permutations(colors))
            self.assertEqual(len({min(s, s[::-1]) for s in linear}), expected)
            self.assertEqual(len({min(t[i:] + t[:i] for t in [s, s[::-1]] for i in range(8))
                                  for s in linear}), polygon)
            self.assertIn(str(expected), stick.answer_md)
            self.assertIn("229001-sol-c8-05", self.bank.get("229001-sol-c8-" + leaf).answer_md)
        self.assertIn("范数绝对值为 $2$", self.bank.get("229001-hw2-14").solution_md)
        q_combi13 = self.bank.get("229001-sol-combi-13")
        self.assertIn("6$ 个入口", q_combi13.stem_md)
        self.assertEqual(len(q_combi13.stem_figures), 1)
        self.assertTrue(pathlib.Path(self.bank["229001"].resolve_asset(q_combi13.stem_figures[0].path)).is_file())

        # STAT2002
        self.assertEqual(self.bank.get("STAT2002-exam-2020s-f-09").answer_md, "D")
        self.assertIn("N(-0.36,1)", self.bank.get("STAT2002-exam-2024s-f-14").solution_md)
        self.assertNotIn("N(-1.8,1)", self.bank.get("STAT2002-exam-2024s-f-14").solution_md)

        # CS1002A & CS1003 & PHYS1005A
        q_csa17 = self.bank.get("CS1002A-exam-2023f-m-17")
        self.assertEqual(len(q_csa17.stem_figures), 3)
        self.assertIn("只有 **c**", self.bank.get("CS1002A-hw4-04").answer_md)
        cs_file = self.bank.get("CS1003-exam-2025f-f-24")
        self.assertEqual(cs_file.answer_md, "BDE")
        self.assertIn("从传入的流格式化读取", next(x.md for x in cs_file.options if x.key == "B"))
        invalid_choice = self.bank.get("CS1003-exam-2025f-f-23")
        self.assertTrue(invalid_choice.quarantined)
        self.assertIn("仅存档，不用于评分", invalid_choice.note)
        self.assertEqual(self.bank.get("PHYS1005A-exam-2026-f-01").answer_md, "B")
        self.assertEqual(self.bank.get("PHYS1005A-exam-2026-f-03").answer_md, "B")

    def test_topology_2022_fall_grouped_picture_claims(self) -> None:
        # The scanned fall paper has ten judgments in question 1; question 2
        # independently asks for a proof/counterexample for any one of them.
        judgments = self.bank.get("MATH3003-exam-2022s-m-01")
        choose_one = self.bank.get("MATH3003-exam-2022s-m-11")
        expected = ["对", "错", "错", "对", "对", "对", "错", "错", "错", "错"]
        self.assertEqual(judgments.answer_md, "依次为：" + "、".join(expected) + "。")
        self.assertEqual(
            re.findall(r"(?m)^\((\d+)\) ([对错])。", judgments.solution_md),
            [(str(i), verdict) for i, verdict in enumerate(expected, 1)],
        )
        picture_paths = [
            "assets/MATH3003-exam-2022s-m-01-fig1.webp",
            "assets/MATH3003-exam-2022s-m-02-fig1.webp",
        ]
        for question in (judgments, choose_one):
            self.assertEqual(question.source_term, "2022-2023-1")
            self.assertEqual([fig.path for fig in question.stem_figures], picture_paths)
            self.assertIn("杯子", question.stem_figures[0].alt)
            self.assertIn("迪西", question.stem_figures[1].alt)
            for path in picture_paths:
                self.assertTrue(pathlib.Path(self.bank["MATH3003"].resolve_asset(path)).is_file())
        claims = re.findall(r"(?m)^(\d+)\. (.+)$", judgments.stem_md)
        self.assertEqual([n for n, _ in claims], [str(i) for i in range(1, 11)])
        self.assertEqual(claims, re.findall(r"(?m)^(\d+)\. (.+)$", choose_one.stem_md))
        self.assertIn("任选", choose_one.stem_md)

    def test_new12_courses_quality_invariants(self) -> None:
        new_codes = [
            "022392", "022057", "001506", "001505", "MATH3008", "MATH3002",
            "MATH3007", "MATH3001", "017063", "017129", "001101", "001122",
            "MATH2004", "011103", "210045", "MATH2003",
            "MATH2001", "011146", "022148", "022062",
            "MATH3004", "MATH3003", "MATH3009", "MATH3010",
            "017144", "010214", "010177", "CS2002",
            "011144", "011174", "011145", "011163",
            "010159", "010196", "010205", "010197",
            "011147", "011119", "011186", "011705",
            "002001", "022012", "004040", "006174",
        ]
        for code in new_codes:
            for q in self.bank[code]:
                for txt in (q.stem_md, q.answer_md, q.solution_md):
                    self.assertIsNone(CONTENT_LEAK_RE.search(txt), f"Internal leak in {q.id}: {txt!r}")
                self.assertIsNone(NOTE_LEAK_RE.search(q.note or ""), f"Internal leak in {q.id} note: {q.note!r}")
        self.assertEqual(self.bank.get("022392-exam-2021f-m-01").source_exam_kind, "midterm")
        self.assertEqual(self.bank.get("022392-exam-2021f-f-01").source_exam_kind, "final")
        self.assertEqual(self.bank.get("022057-tb-01").answer_origin, "ai")
        self.assertEqual(self.bank.get("001101-hw1-01").source_kind, "notes")
        self.assertEqual(self.bank.get("001122-hw1-01").source_kind, "notes")
        self.assertEqual(self.bank.get("011103-exam-2021s-f-01").source_year, 2021)
        self.assertEqual(self.bank.get("210045-exam-2025s-f-01").source_term, "2024-2025-2")
        self.assertEqual(self.bank.get("MATH1006-exam-2026m-01").answer_origin, "official")
        self.assertEqual(self.bank.get("MATH2001-hw23-01").source_kind, "notes")
        self.assertEqual(self.bank.get("011146-hw-01").source_kind, "notes")
        self.assertEqual(self.bank.get("022148-hw-01").source_kind, "notes")
        dg5 = self.bank.get("MATH3009-exam-2017f-f2-07")
        self.assertIn("平面片即反例", dg5.answer_md)
        self.assertIn("闭连通凸曲面", dg5.answer_md)
        self.assertEqual(self.bank.get("CS2002-tb-260").answer_origin, "official")
        self.assertEqual(self.bank.get("CS2002-exam-2024-f-04").answer_md, "B")
        self.assertEqual(self.bank.get("017144-exam-2024f-f-03").answer_origin, "official")
        self.assertEqual(self.bank.get("017144-exam-2024f-f-03").answer_md, "B")
        self.assertEqual(self.bank.get("010214-exam-2013f-f-02").answer_md, "A")
        self.assertEqual(self.bank.get("010214-exam-2013f-f-07").answer_md, "ABC")
        self.assertEqual(self.bank.get("010177-drill-proof-45").answer_origin, "ai")
        self.assertEqual(len(self.bank.get("010177-drill-rev-08").stem_figures), 1)
        self.assertTrue(self.bank.get("010177-drill-proof-45").quarantined)
        self.assertFalse(self.bank.get("010177-drill-rev-08").quarantined)
        self.assertTrue(dg5.quarantined)
        self.assertIn("暂缺", dg5.stem_md)
        comb = self.bank.get("MATH3010-exam-2020f-f-01")
        self.assertFalse(comb.quarantined)
        self.assertIn("n+1", comb.stem_md)
        self.assertIn("非空", comb.stem_md)
        self.assertIn("交换", comb.answer_md)
        self.assertEqual(self.bank.get("022148-tb-v1-01").source_kind, "book")
        self.assertEqual(self.bank.get("022062-exam-2016s-f-01").source_term, "2015-2016-2")
        self.assertFalse(self.bank.get("022392-exam-2018f-f-06").quarantined)
        self.assertFalse(self.bank.get("210045-exam-2016s-f-04").quarantined)
        q_oca2_missing = self.bank.get("019012-exam-2016s-f-08")
        self.assertTrue(q_oca2_missing.quarantined)
        self.assertIn("起始结构与四个候选产物图均不可见", q_oca2_missing.quarantine_reason)
        self.assertEqual(self.bank.get("017129-exam-2022-f-02").answer_md, "错误")
        self.assertEqual(self.bank.get("010159-drill-tut2-02").answer_md, "D")
        self.assertEqual(len(self.bank.get("010159-exam-2021f-f-10").stem_figures), 1)
        self.assertTrue(self.bank.get("010196-drill-self-13").quarantined)
        self.assertEqual(len(self.bank.get("010196-drill-self-12").stem_figures), 1)
        self.assertEqual(len(self.bank.get("010205-drill-class-09").stem_figures), 1)
        self.assertEqual(self.bank.get("010197-drill-tut3-20").answer_md, "D")
        self.assertEqual(self.bank.get("010197-drill-tut3-20").answer_origin, "official")
        self.assertTrue(self.bank.get("011119-exam-2019s-f-08").quarantined)
        self.assertEqual(len(self.bank.get("011119-exam-2020s-f-15").stem_figures), 1)
        self.assertEqual(self.bank.get("011186-tb-40").answer_origin, "ai")
        self.assertEqual(len(self.bank.get("011186-tb-40").stem_figures), 1)
        self.assertEqual(len(self.bank.get("011705-exam-2023s-f-03").stem_figures), 1)
        self.assertTrue(self.bank.get("011705-exam-2025s-f-09").quarantined)
        self.assertIn("金属", self.bank.get("002001-exam-2021s-f-18").answer_md)
        self.assertEqual(len(self.bank.get("002001-exam-2021s-f-18").stem_figures), 1)
        split_cuo = self.bank.get("002001-exam-2019s-f-08")
        self.assertTrue(split_cuo.quarantined)
        self.assertIn("002001-exam-2019s-f-06", split_cuo.answer_md)
        cuo = self.bank.get("002001-exam-2019s-f-06")
        self.assertFalse(cuo.quarantined)
        self.assertEqual(len(cuo.stem_figures), 1)
        self.assertIn("2mm", cuo.answer_md)
        self.assertTrue(self.bank.get("002001-exam-2026s-f-03").quarantined)
        self.assertFalse(self.bank.get("022012-drill-ans-17").quarantined)
        self.assertTrue(self.bank.get("004040-exam-2023f-f-14").answer_md.startswith("（1）DF"))
        self.assertEqual(self.bank.get("004040-exam-2025s-f-01").answer_origin, "ai")
        self.assertEqual(len(self.bank.get("004040-exam-2025s-f-11").stem_figures), 1)
        self.assertFalse(self.bank.get("006174-exam-2022f-f-03").quarantined)
        self.assertEqual(len(self.bank.get("006174-exam-2022f-f-03").stem_figures), 1)
        self.assertFalse(self.bank.get("006174-exam-2022f-f-16").quarantined)
        em = self.bank.get("006174-exam-2023f-f-02")
        self.assertIn("三项均错", em.answer_md)
        self.assertIn("B、B、B", em.answer_md)
        self.assertTrue(self.bank.get("006174-exam-2023f-f-03").quarantined)
        self.assertTrue(self.bank.get("006174-exam-2023f-f-04").quarantined)
        self.assertTrue(self.bank.get("006174-exam-2024f-f-11").quarantined)
        self.assertFalse(self.bank.get("022171-exam-undated-x3-06").quarantined)
        self.assertFalse(self.bank.get("022007-exam-undated-x-01").quarantined)
        self.assertFalse(self.bank.get("022169-exam-undated-x-01").quarantined)
        self.assertEqual(len(self.bank.get("022169-exam-undated-x-01").stem_figures), 1)
        self.assertEqual(len(self.bank.get("022169-exam-undated-x-08").stem_figures), 1)
        self.assertIn("-\\dfrac{\\dot\\xi^2+\\dot\\eta^2}{2}", self.bank.get("022169-exam-undated-x-08").answer_md)
        astro = self.bank.get("022169-exam-undated-x-08")
        self.assertIn("（3）", astro.stem_md)
        self.assertIn("11}{8}", astro.answer_md)
        self.assertIn("atan2", self.bank.get("022169-exam-undated-x-01").answer_md)
        self.assertIn("字面公式没有非碰撞驻点", self.bank.get("022169-exam-undated-x-07").answer_md)
        self.assertIn("631", self.bank.get("022166-hw1-01").answer_md)
        self.assertEqual(len(self.bank.get("022166-hw1-28").stem_figures), 1)
        # The accessible MOOC compilation is student-sourced, not a grading key.
        self.assertEqual(self.bank.get("022166-mooc-153").answer_origin, "ai")
        self.assertEqual(self.bank.get("022166-mooc-153").answer_md, "B")
        self.assertEqual(self.bank.get("022166-mooc-188").answer_md, "B")
        self.assertEqual(self.bank.get("022166-mooc-199").answer_md, "A")
        self.assertFalse(self.bank.get("022166-drill-tut2c-01").quarantined)
        self.assertEqual(len(self.bank.get("022166-drill-tut2c-01").stem_figures), 1)
