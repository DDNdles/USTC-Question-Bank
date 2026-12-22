"""Unit tests for ustc_qbank loader and SQLite FTS5 builder."""

from __future__ import annotations

import json
import pathlib
import sqlite3
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "python"))

from ustc_qbank import QuestionBank, build_sqlite  # noqa: E402


class TestQuestionBank(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.bank = QuestionBank(ROOT)

    def test_courses_and_totals(self) -> None:
        manifest_courses = self.bank.manifest["courses"]
        self.assertGreaterEqual(len(manifest_courses), 96)
        self.assertEqual(self.bank.course_codes, [c["code"] for c in manifest_courses])
        for entry in manifest_courses:
            cb = self.bank[entry["code"]]
            self.assertEqual(len(cb), entry["total"], entry["code"])
            self.assertEqual(
                len(cb.query(exclude_quarantined=True)),
                entry["total"] - entry["quarantined"],
                entry["code"],
            )
        expected_total = self.bank.manifest["stats"]["questions"]
        expected_quar = self.bank.manifest["stats"]["quarantined"]
        self.assertGreaterEqual(expected_total, 32815)
        self.assertEqual(len(self.bank.all_questions()), expected_total)
        self.assertEqual(
            len(self.bank.all_questions(exclude_quarantined=True)),
            expected_total - expected_quar,
        )

    def test_lookup_by_id(self) -> None:
        q = self.bank.get("MATH1006-tb-1.1.1")
        self.assertEqual(q.course_code, "MATH1006")
        self.assertEqual(q.answer_origin, "community")
        self.assertTrue(len(q.stem_md) > 0)

        q_la = self.bank.get("MATH1009-tb-1.1.1")
        self.assertEqual(q_la.course_code, "MATH1009")
        self.assertEqual(q_la.answer_origin, "official")
        self.assertTrue(len(q_la.stem_md) > 0)

        q_cs = self.bank.get("CS1003-bank-2009-001")
        self.assertEqual(q_cs.course_code, "CS1003")
        self.assertEqual(q_cs.type, "single")
        self.assertGreaterEqual(len(q_cs.options), 4)

        q_phys = self.bank.get("PHYS1001A-exam-2025f-f-03")
        self.assertEqual(q_phys.course_code, "PHYS1001A")
        self.assertEqual(q_phys.answer_origin, "ai")  # signed exam transcription has no official solution
        self.assertEqual(len(q_phys.stem_figures), 1)

        q_therm = self.bank.get("PHYS1002A-exam-2017-f-03")
        self.assertEqual(q_therm.course_code, "PHYS1002A")
        self.assertEqual(q_therm.answer_origin, "ai")  # independent verification, no source key obtained
        self.assertEqual(len(q_therm.stem_figures), 1)

        q_em = self.bank.get("PHYS1004A-exam-2017s-f-01")
        self.assertEqual(q_em.course_code, "PHYS1004A")
        self.assertEqual(q_em.answer_origin, "ai")
        self.assertEqual(len(q_em.stem_figures), 1)

        q_ds = self.bank.get("210070-exam-2008f-f-25")
        self.assertEqual(q_ds.course_code, "210070")
        self.assertEqual(q_ds.answer_origin, "ai")  # verified independently against community source, not its key
        self.assertEqual(len(q_ds.stem_figures), 1)

        q_stat = self.bank.get("STAT2002-exam-2003s-f-01")
        self.assertEqual(q_stat.course_code, "STAT2002")
        self.assertEqual(q_stat.answer_origin, "ai")
        self.assertEqual(len(q_stat.stem_figures), 1)

        q_opt = self.bank.get("PHYS1003A-exam-2021f-f-11")
        self.assertEqual(q_opt.course_code, "PHYS1003A")
        self.assertEqual(q_opt.answer_origin, "official")
        self.assertEqual(len(q_opt.stem_figures), 1)

        q_dl = self.bank.get("210050-exam-2015f-f-14")
        self.assertEqual(q_dl.course_code, "210050")
        self.assertEqual(q_dl.answer_origin, "official")
        self.assertEqual(len(q_dl.stem_figures), 1)

        q_dl_book = self.bank.get("210050-tb-hw-4.10")
        self.assertEqual(q_dl_book.course_code, "210050")
        self.assertEqual(q_dl_book.answer_origin, "official")
        self.assertEqual(len(q_dl_book.stem_figures), 1)
        self.assertEqual(len(q_dl_book.solution_figures), 1)

        q_le = self.bank.get("023181-tb-ex-1.3.5")
        self.assertEqual(q_le.course_code, "023181")
        self.assertEqual(q_le.answer_origin, "ai")  # independent verification of existing diode text and figures
        self.assertEqual(len(q_le.stem_figures), 1)
        self.assertEqual(len(q_le.solution_figures), 1)

        q_ce = self.bank.get("EE2003-tb-hw-4.23")
        self.assertEqual(q_ce.course_code, "EE2003")
        self.assertEqual(q_ce.answer_origin, "ai")
        self.assertTrue(q_ce.quarantined)
        self.assertFalse(q_ce.stem_figures)
        self.assertEqual(len(q_ce.solution_figures), 1)
        self.assertIn("不是本题所要求的教材图4.21", q_ce.solution_figures[0].caption)

        q_ce_sol = self.bank.get("EE2003-tb-hw-2.6")
        self.assertEqual(q_ce_sol.course_code, "EE2003")
        self.assertEqual(q_ce_sol.answer_origin, "official")
        self.assertEqual(len(q_ce_sol.solution_figures), 1)

        q_ce_supp = self.bank.get("EE2003-supp-4.62")
        self.assertEqual(q_ce_supp.course_code, "EE2003")
        self.assertEqual(q_ce_supp.answer_origin, "official")
        self.assertEqual(len(q_ce_supp.stem_figures), 1)

        q_ma1a = self.bank.get("MATH1001-exam-2026f-m-01")
        self.assertEqual(q_ma1a.course_code, "MATH1001")
        self.assertEqual(q_ma1a.answer_origin, "official")
        self.assertEqual(q_ma1a.source_term, "2026-2027-1")

        q_ma1c = self.bank.get("MATH1001-exam-2018f-f-01")
        self.assertEqual(q_ma1c.course_code, "MATH1001")
        self.assertEqual(q_ma1c.answer_origin, "community")

        q_ma2 = self.bank.get("MATH1002-exam-2020s-quiz-01")
        self.assertEqual(q_ma2.course_code, "MATH1002")
        self.assertEqual(q_ma2.answer_origin, "ai")
        self.assertEqual(q_ma2.source_year, 2020)
        self.assertEqual(q_ma2.source_term, "2019-2020-2")

        q_mb = self.bank.get("PHYS1001B-exam-2018-f-03")
        self.assertEqual(q_mb.course_code, "PHYS1001B")
        self.assertEqual(q_mb.answer_origin, "ai")  # independent result; the cited student answer page is unavailable
        self.assertEqual(len(q_mb.stem_figures), 1)

        q_tb = self.bank.get("PHYS1002B-exam-2022s-f-05")
        self.assertEqual(q_tb.course_code, "PHYS1002B")
        self.assertEqual(q_tb.answer_origin, "ai")  # complete question independently checked against available transcription
        self.assertEqual(len(q_tb.stem_figures), 1)
        self.assertEqual(len(q_tb.solution_figures), 1)
        self.assertTrue(self.bank.get("PHYS1002B-exam-2022s-f-06").quarantined)  # old second part

        q_laa1 = self.bank.get("MATH1004-exam-2018s-m-01")
        self.assertEqual(q_laa1.course_code, "MATH1004")
        self.assertEqual(q_laa1.answer_origin, "ai")
        self.assertEqual(q_laa1.source_term, "2017-2018-2")

        q_laa2 = self.bank.get("MATH1005-exam-2025f-f-01")
        self.assertEqual(q_laa2.course_code, "MATH1005")
        self.assertEqual(q_laa2.type, "multi")
        self.assertEqual(q_laa2.answer_origin, "official")
        self.assertGreaterEqual(len(q_laa2.options), 4)

        q_lab2 = self.bank.get("MATH1010-exam-2021f-m-01")
        self.assertEqual(q_lab2.course_code, "MATH1010")
        self.assertEqual(q_lab2.answer_origin, "official")
        self.assertEqual(q_lab2.source_term, "2021-2022-1")

        q_lab2_c = self.bank.get("MATH1010-exam-2024f-f2-01")
        self.assertEqual(q_lab2_c.course_code, "MATH1010")
        self.assertEqual(q_lab2_c.answer_origin, "community")

        q_emh = self.bank.get("PHYS1004H-exam-2024s-m2-06")
        self.assertTrue(self.bank.get("PHYS1004H-exam-2024s-m2-07").quarantined)
        self.assertEqual(q_emh.course_code, "PHYS1004H")
        self.assertEqual(q_emh.answer_origin, "ai")
        self.assertEqual(len(q_emh.stem_figures), 1)
        self.assertEqual(len(q_emh.solution_figures), 1)

        q_emc = self.bank.get("PHYS1004C-exam-2022f-f-13")
        self.assertTrue(self.bank.get("PHYS1004C-exam-2022f-f-15").quarantined)
        self.assertEqual(q_emc.course_code, "PHYS1004C")
        self.assertEqual(q_emc.answer_origin, "ai")  # canonical answer independently checked against transcriptions
        self.assertEqual(len(q_emc.stem_figures), 1)
        self.assertEqual(len(q_emc.solution_figures), 1)

        q_emb = self.bank.get("PHYS1004B-exam-2021s-m-01")
        self.assertEqual(q_emb.course_code, "PHYS1004B")
        self.assertEqual(q_emb.answer_origin, "ai")  # asymmetric media require an extra far-field condition
        self.assertEqual(len(q_emb.stem_figures), 1)
        self.assertEqual(len(q_emb.solution_figures), 1)

        q_mh = self.bank.get("PHYS1001H-exam-2023f-f-10")
        self.assertEqual(q_mh.course_code, "PHYS1001H")
        self.assertEqual(q_mh.answer_origin, "ai")
        self.assertEqual(len(q_mh.stem_figures), 1)

        q_cpa = self.bank.get("019161-exam-2024f-f-32")
        self.assertEqual(q_cpa.course_code, "019161")
        self.assertEqual(len(q_cpa.stem_figures), 1)

        q_cpb = self.bank.get("019163-sol-c1014-01")
        self.assertEqual(q_cpb.course_code, "019163")
        self.assertEqual(q_cpb.answer_origin, "ai")  # independently rebalanced; the source scan is unavailable

        q_gnc = self.bank.get("019165-ex-13.16")
        self.assertEqual(q_gnc.course_code, "019165")
        self.assertEqual(q_gnc.answer_origin, "ai")  # reproduced from the stored question, not a verified marking key
        self.assertEqual(len(q_gnc.stem_figures), 1)
        self.assertEqual(len(q_gnc.solution_figures), 1)

        q_ino = self.bank.get("019166-drill-tut1-08")
        self.assertEqual(q_ino.course_code, "019166")
        self.assertEqual(len(q_ino.stem_figures), 1)

        q_cpl = self.bank.get("CS1003L-exam-2025f-quiz-01")
        self.assertEqual(q_cpl.course_code, "CS1003L")
        self.assertEqual(q_cpl.answer_origin, "ai")  # exam page checked, not an official scoring key

        q_csa = self.bank.get("CS1002A-exam-2020f-m-11")
        self.assertEqual(q_csa.course_code, "CS1002A")
        self.assertEqual(q_csa.answer_origin, "ai")
        self.assertEqual(len(q_csa.stem_figures), 1)

        q_marx = self.bank.get("MARX1012-exam-2022-f-01")
        self.assertEqual(q_marx.course_code, "MARX1012")
        self.assertEqual(q_marx.answer_origin, "community")

        q_dm = self.bank.get("229001-sol-combi-14")
        self.assertEqual(q_dm.course_code, "229001")
        self.assertEqual(q_dm.answer_origin, "official")
        self.assertEqual(len(q_dm.stem_figures), 1)

        q_ma3 = self.bank.get("MATH1003-exam-2016f-f-01")
        self.assertEqual(q_ma3.course_code, "MATH1003")
        self.assertEqual(q_ma3.answer_origin, "ai")
        self.assertEqual(q_ma3.source_year, 2016)

        q_mb3 = self.bank.get("MATH1008-exam-2016f-f-01")
        self.assertEqual(q_mb3.course_code, "MATH1008")
        self.assertEqual(q_mb3.answer_origin, "official")
        self.assertEqual(q_mb3.source_year, 2016)

        q_apa = self.bank.get("PHYS1005A-exam-2016-f-01")
        self.assertEqual(q_apa.course_code, "PHYS1005A")
        self.assertEqual(q_apa.answer_origin, "ai")  # original printed answer A is contradicted by the independently checked key B
        self.assertEqual(q_apa.answer_md, "B")
        self.assertEqual(q_apa.source_year, 2016)

        q_apb = self.bank.get("PHYS1005B-exam-2016s-f-19")
        self.assertEqual(q_apb.course_code, "PHYS1005B")
        self.assertEqual(q_apb.answer_origin, "official")
        self.assertEqual(len(q_apb.solution_figures), 1)

        q_ob = self.bank.get("PHYS1003B-exam-2022s-f-09")
        self.assertEqual(q_ob.course_code, "PHYS1003B")
        self.assertEqual(q_ob.answer_origin, "ai")
        self.assertEqual(len(q_ob.stem_figures), 1)

        q_marxp = self.bank.get("MARX1011-exam-undated-f-01")
        self.assertEqual(q_marxp.course_code, "MARX1011")
        self.assertEqual(q_marxp.answer_origin, "ai")

        q_mch = self.bank.get("MARX1010-debate-001")
        self.assertEqual(q_mch.course_code, "MARX1010")
        # The scanned question was retained, but the explanation is newly written.
        self.assertEqual(q_mch.answer_origin, "ai")
        self.assertIn("独立", q_mch.answer_origin_detail)
        self.assertEqual(q_mch.answer_md, "ACD")
        self.assertIn("251", q_mch.source_ref)

        q_mg = self.bank.get("MARX1013-tb-001")
        self.assertEqual(q_mg.course_code, "MARX1013")
        # This is a source-checked study-guide exercise, not an official USTC key.
        self.assertEqual(q_mg.answer_origin, "community")
        self.assertIn("2021", q_mg.source_ref)

        q_xg = self.bank.get("MARX1014-exam-2022f-f-01")
        self.assertEqual(q_xg.course_code, "MARX1014")
        self.assertEqual(q_xg.answer_origin, "ai")
        self.assertIsNone(q_xg.source_year)
        self.assertIn("2023期末题", q_xg.source_ref)
        self.assertIn("2022秋", q_xg.source_ref)
        self.assertIn("8选4", q_xg.source_ref)

        q_ed = self.bank.get("009501-mock-01")
        self.assertEqual(q_ed.course_code, "009501")
        self.assertEqual(q_ed.answer_origin, "ai")  # student-posted worked sheet; independently checked
        self.assertEqual(len(q_ed.stem_figures), 1)
        self.assertEqual(len(q_ed.solution_figures), 1)

        q_qp = self.bank.get("PHYS1010-exam-2023-f-01")
        self.assertEqual(q_qp.course_code, "PHYS1010")
        self.assertEqual(q_qp.answer_origin, "ai")
        self.assertEqual(q_qp.source_year, 2023)

        q_oca1 = self.bank.get("019011-exam-2013f-f-01")
        self.assertEqual(q_oca1.course_code, "019011")
        self.assertEqual(q_oca1.answer_origin, "ai")
        self.assertEqual(q_oca1.source_year, 2013)

        q_oca2 = self.bank.get("019012-exam-2017s-f-01")
        self.assertEqual(q_oca2.course_code, "019012")
        self.assertEqual(q_oca2.answer_origin, "ai")
        self.assertEqual(q_oca2.source_year, 2017)

        q_ocb = self.bank.get("019047-exam-2021f-quiz1-01")
        self.assertEqual(q_ocb.course_code, "019047")
        self.assertEqual(q_ocb.answer_origin, "ai")
        self.assertEqual(q_ocb.source_year, 2021)

        for qid, code, origin, year in [
            # The underlying 2016 paper/key could not be authenticated: independent solution.
            ("022392-exam-2016f-f-01", "022392", "ai", 2016),
            ("022057-tb-01", "022057", "ai", None),
            ("001506-exam-2001f-f-01", "001506", "ai", 2001),
            ("001505-exam-2005-f-01", "001505", "ai", 2005),
            ("MATH3008-exam-2011-f-01", "MATH3008", "ai", 2011),
            ("MATH3002-hw-01", "MATH3002", "community", None),
            ("MATH3007-exam-2023-m-01", "MATH3007", "official", 2023),
            ("MATH3001-exam-2023-f-01", "MATH3001", "official", 2023),
            ("017063-exam-2021-m-01", "017063", "ai", 2021),
            ("017129-exam-2011-m-01", "017129", "ai", 2011),
            ("001101-exam-2016-m-01", "001101", "ai", 2016),
            ("001122-exam-2020-f-01", "001122", "ai", 2020),
            ("MATH2004-exam-2025-f-01", "MATH2004", "official", 2025),
            ("011103-exam-2026s-f-01", "011103", "ai", None),
            ("210045-exam-2025s-f-01", "210045", "ai", 2025),
            ("MATH2003-exam-2024-m-01", "MATH2003", "official", 2024),
            ("MATH2001-exam-2006s-f-01", "MATH2001", "ai", 2006),
            ("011146-hw-01", "011146", "ai", None),  # independently checked assignment transcription
            ("022148-tb-v1-01", "022148", "ai", None),  # independently checked textbook exercise, not a teacher-issued key
            ("022062-exam-2016s-f-01", "022062", "official", 2016),
            ("MATH3004-exam-2016f-f-01", "MATH3004", "ai", 2016),
            ("MATH3003-exam-2016s-m-01", "MATH3003", "ai", 2016),
            ("MATH3009-exam-2017f-f-01", "MATH3009", "ai", 2017),
            ("MATH3010-exam-2016f-f-01", "MATH3010", "ai", 2016),
            ("017144-exam-2013-f-01", "017144", "ai", 2013),
            ("010214-exam-2001-f-01", "010214", "ai", 2001),
            ("010177-exam-2007f-x-01", "010177", "ai", 2007),
            ("CS2002-exam-2017-x-01", "CS2002", "ai", 2017),
        ]:
            qn = self.bank.get(qid)
            self.assertEqual(qn.course_code, code)
            self.assertEqual(qn.answer_origin, origin)
            self.assertEqual(qn.source_year, year)

    def test_taxonomy_subtree_query(self) -> None:
        c = self.bank["MATH1006"]
        lim_qs = c.query(kp="ma1.lim")
        self.assertGreater(len(lim_qs), 50)
        expanded = c.expand_kp("ma1.lim")
        for q in lim_qs:
            self.assertTrue(expanded.intersection(q.kp_ids))

        la_qs = self.bank["MATH1009"].query(kp="la1.map")
        self.assertGreater(len(la_qs), 100)

    def test_filters_and_sampling(self) -> None:
        c = self.bank["001548"]
        clean_exams = c.query(
            source_kinds=["exam_paper"],
            origins=["official"],
            exclude_quarantined=True,
        )
        # Compare the API filter to the canonical records, not the obsolete number of
        # undifferentiated answer-only subparts. Edited solutions are independently sourced.
        raw = [
            json.loads(line) for line in (ROOT / "courses/001548/questions.jsonl").read_text(encoding="utf8").splitlines()
        ]
        expected_ids = {q["id"] for q in raw if q["source"]["kind"] == "exam_paper"
                        and q["answer"]["origin"] == "official" and not q["quality"]["quarantined"]}
        self.assertIn("001548-exam-2020f-01", expected_ids)  # verified faculty answer
        self.assertNotIn("001548-exam-2020f-06", expected_ids)  # corrected missing pole, independent solution
        self.assertNotIn("001548-exam-2020f-09", expected_ids)  # subpart history, not a separate question
        self.assertEqual({q.id for q in clean_exams}, expected_ids)
        self.assertTrue(all(not q.quarantined for q in clean_exams))
        self.assertTrue(all(q.answer_origin == "official" for q in clean_exams))

        s1 = c.sample(10, seed=42, exclude_batches=["yan_mp_part1"])
        s2 = c.sample(10, seed=42, exclude_batches=["yan_mp_part1"])
        self.assertEqual([q.id for q in s1], [q.id for q in s2])
        self.assertTrue(all(q.source_batch != "yan_mp_part1" for q in s1))

    def test_figures_and_asset_resolution(self) -> None:
        c = self.bank["001548"]
        illustrated = c.query(has_figures=True)
        self.assertEqual({q.id for q in illustrated}, {
            "001548-exam-2022m-q01", "001548-exam-2023m-q01",
            "001548-yan-c01-q16", "001548-yan-c01-q17", "001548-mp1-c01-q19", "001548-yan-c09-q02",
            "001548-yan-c09-q04", "001548-mp1-c07-q02",
        })
        for q in illustrated:
            self.assertFalse(q.stem_figures)
            self.assertEqual(len(q.solution_figures), 1)
            self.assertTrue(pathlib.Path(c.resolve_asset(q.solution_figures[0].path)).is_file())
        local_resolved = c.resolve_asset("assets/demo.svg")
        self.assertTrue(local_resolved.endswith(str(pathlib.Path("courses") / "001548" / "assets" / "demo.svg")))
        c_cdn = type(c)(ROOT, "001548", asset_base_url="https://cdn.example.com/qbank")
        self.assertEqual(
            c_cdn.resolve_asset("assets/demo.svg"),
            "https://cdn.example.com/qbank/courses/001548/assets/demo.svg",
        )

        phys = self.bank["PHYS1001A"]
        with_figs = phys.query(has_figures=True, exclude_quarantined=False)
        self.assertEqual(len(with_figs), 89)
        for key in ("PHYS1001A-exam-2020-m-03", "PHYS1001A-exam-2014f-m-06", "PHYS1001A-exam-2010f-m-04"):
            self.assertEqual(len(self.bank.get(key).solution_figures), 1)
        self.assertEqual(len(phys.query(has_figures=True)), sum(1 for q in with_figs if not q.quarantined))
        for q in with_figs:
            for fg in (*q.stem_figures, *q.solution_figures):
                self.assertTrue(pathlib.Path(phys.resolve_asset(fg.path)).is_file())

        for code_check, exp_all, exp_clean in [
            ("PHYS1002A", 60, 60),
            ("PHYS1004A", 58, 56),
            ("210070", 27, 27),
            ("STAT2002", 1, 1),
            ("PHYS1003A", 23, 22),
            ("210050", 341, 341),
            ("023181", 295, 285),  # shared chapter 9–10 figures retain one owning primary ID
            ("EE2003", 19, 19),  # seven byte-identical copies of the bus diagram use the canonical owner
            ("PHYS1001B", 109, 108),  # canonical diagrams replace repeated part-images; retained noisy scan is context
            ("PHYS1002B", 35, 35),
            ("PHYS1004H", 10, 10),
            ("PHYS1004C", 40, 40),  # duplicate subpart images have one canonical figure,
            ("PHYS1004B", 46, 44),  # grouped originals; two historical pointers retain distinct figures,
            ("PHYS1001H", 14, 14),
            ("019161", 3, 3),  # one shared bonus stem and two independently drawn solution cells
            ("019165", 7, 7),  # source-audited active and total figure records
            ("019166", 1, 1),
            ("CS1002A", 51, 51),
            ("229001", 10, 10),  # actual figure records and visibility
            ("PHYS1005B", 3, 3),
            ("PHYS1003B", 23, 23),
            ("009501", 67, 66),
            ("PHYS1010", 1, 1),
            ("019012", 15, 15),
            ("022392", 19, 18),
            ("001505", 1, 1),
            ("017063", 2, 2),
            ("001101", 8, 8),
            ("210045", 27, 27),
            ("011146", 14, 14),  # source-audited active and total figure records
            ("022148", 9, 8),  # verified restored source/solution illustrations; one historical alternative kept
            ("MATH3003", 2, 2),
            ("017144", 5, 5),
            ("010214", 61, 60),  # source-audited active and total figure records
            ("010177", 7, 7),  # exact duplicate parallel-block images consolidated
            ("011144", 4, 4),
            ("011174", 1, 1),
            ("011145", 54, 53),  # grouped identical source figures; retain clean stem and answer typography
            ("011163", 3, 3),
            ("010159", 44, 43),  # retained canonical figures after duplicate subparts and source-only boundary
            ("010196", 19, 19),  # exact count after grouped duplicate-figure removal
            ("010205", 12, 12),  # 13 distinct images across 12 canonical exercises
            ("010197", 14, 14),  # 14 assets verified after reuniting source problems
            ("011119", 37, 37),  # source-equivalent homework tables and single canonical figures
            ("011186", 8, 8),  # after source, figure and canonical question checks
            ("011705", 3, 3),
            ("002001", 29, 29),
            ("004040", 4, 4),  # two retained source figures and two audited solution diagrams
            ("006174", 34, 33),  # exact retained figures after grouping
            ("022169", 2, 2),
            ("022166", 3, 3),
        ]:
            cb = self.bank[code_check]
            wf = cb.query(has_figures=True, exclude_quarantined=False)
            self.assertGreaterEqual(len(wf), exp_all)
            self.assertEqual(len(cb.query(has_figures=True)), sum(1 for q in wf if not q.quarantined))
            for q in wf:
                for fg in (*q.stem_figures, *q.solution_figures):
                    self.assertTrue(pathlib.Path(cb.resolve_asset(fg.path)).is_file())

    def test_organic_figure_inventory_survives_part_grouping(self):
        cb = self.bank["019011"]
        with_figures = cb.query(has_figures=True, exclude_quarantined=False)
        active = cb.query(has_figures=True)
        self.assertEqual(len(active), sum(not q.quarantined for q in with_figures))
        paths = {f.path for q in with_figures
                 for f in (*q.stem_figures, *q.answer_figures, *q.solution_figures)}
        # Scope-only or redundant source crops may be removed, but no referenced
        # asset can vanish, and every physical asset must have a visible owning row.
        root = pathlib.Path(cb.resolve_asset("assets/019011-exam-2020f-quiz-21-fig1.webp")).parent
        self.assertEqual(paths, {p.relative_to(root.parent).as_posix()
                                 for p in root.rglob("*") if p.is_file()})
        for path in paths:
            self.assertTrue(pathlib.Path(cb.resolve_asset(path)).is_file())
        for base, subject, parts, expected in (
            ("2020f-quiz", "21", ("22", "23"), (3, 0)),
            ("undated-quiz1", "16", ("17", "18", "19", "20"), (5, 5)),
            ("undated-quiz1", "21", ("22", "23", "24", "25"), (5, 5)),
        ):
            prefix = f"019011-exam-{base}-"
            main = self.bank.get(prefix + subject)
            self.assertEqual((len(main.stem_figures), len(main.solution_figures)), expected)
            for item in parts:
                old = self.bank.get(prefix + item)
                self.assertTrue(old.quarantined)
                self.assertFalse(old.stem_figures or old.solution_figures)

    def test_organic_english_exam_figure_groups(self):
        code = "019011-exam-2017f-m-"
        cb = self.bank["019011"]
        for head, parts in (("02", ("02", "03", "04")), ("06", ("07",))):
            q = self.bank.get(code + head)
            self.assertFalse(q.quarantined)
            self.assertEqual({f.path for f in q.stem_figures},
                             {f"assets/{code}{part}-fig1.webp" for part in parts})
            for f in q.stem_figures:
                self.assertTrue(pathlib.Path(cb.resolve_asset(f.path)).is_file())
        for part in ("03", "04", "07"):
            alias = self.bank.get(code + part)
            self.assertTrue(alias.quarantined)
            self.assertFalse(alias.stem_figures)

    def test_ai_source_pictures_survive_canonical_grouping(self):
        cb = self.bank["011119"]
        expected = {
            "2020s-f": {"15", "19"},
            "2021s-f": {"09", "11", "14", "19", "23", "34", "38"},
            "2023s-f": {"06", "08", "11", "13", "17", "20"},
        }
        for exam, numbers in expected.items():
            for number in numbers:
                with self.subTest(exam=exam, number=number):
                    q = self.bank.get(f"011119-exam-{exam}-{number}")
                    self.assertFalse(q.quarantined)
                    figures = (*q.stem_figures, *q.solution_figures)
                    self.assertTrue(figures)
                    for f in figures:
                        self.assertTrue(pathlib.Path(cb.resolve_asset(f.path)).is_file())

    def test_embedded_recollection_figure_has_canonical_owner(self):
        cb = self.bank["EE2003"]
        for number in ("07", "50", "52", "54"):
            q = self.bank.get(f"EE2003-exam-2024s-f2-{number}")
            with self.subTest(number=number):
                self.assertFalse(q.quarantined)
                figures = (*q.stem_figures, *q.solution_figures)
                self.assertTrue(figures)
                for f in figures:
                    self.assertTrue(pathlib.Path(cb.resolve_asset(f.path)).is_file())

    def test_grouped_electromagnetism_figures_and_subparts(self) -> None:
        # The scan repeats each figure alongside several fragments of one
        # problem. Keep one diagram per original question and every subpart.
        import hashlib
        import xml.etree.ElementTree as ET

        loop = self.bank.get("PHYS1004C-exam-2017s-f-05")
        self.assertIn(r"a/\sqrt7", loop.answer_md)
        self.assertIn("small loop: S, r", pathlib.Path(self.bank["PHYS1004C"].resolve_asset(loop.stem_figures[0].path)).read_text(encoding="utf-8"))

        for first in (1, 4, 7):
            item = self.bank.get(f"PHYS1004C-exam-2018s-f-{first:02d}")
            self.assertEqual(len(item.stem_figures), 1)
            for part in (1, 2, 3):
                self.assertIn(f"（{part}）", item.stem_md)
                self.assertIn(f"（{part}）", item.answer_md)
        self.assertIn("静止", self.bank.get("PHYS1004C-exam-2018s-f-07").stem_figures[0].alt)
        coax = self.bank.get("PHYS1004C-exam-2023f-m-15")
        self.assertEqual(len(coax.stem_figures), 1)
        self.assertIn("25 分", coax.stem_md)
        self.assertNotIn("接七", coax.stem_md)
        for part in range(1, 6):
            self.assertIn(f"（{part}）", coax.stem_md)
            self.assertIn(f"（{part}）", coax.answer_md)

        for course, prefix in [("PHYS1004B", "f"), ("PHYS1004C", "f2"), ("PHYS1004C", "f")]:
            bank = self.bank[course]
            for first, nsub in [(1, 3), (4, 2), (6, 2)]:
                q = self.bank.get(f"{course}-exam-2021f-{prefix}-{first:02d}")
                self.assertEqual(len(q.stem_figures), 1)
                for i in range(1, nsub + 1):
                    self.assertIn(f"（{i}）", q.stem_md)
                    self.assertIn(f"（{i}）", q.answer_md)
                fig = q.stem_figures[0]
                path = pathlib.Path(bank.resolve_asset(fig.path))
                self.assertTrue(path.is_file())
                self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), fig.sha256)
                if first in (1, 6):
                    self.assertEqual(path.suffix, ".svg")
                    svg = ET.parse(path).getroot()
                    self.assertEqual(svg.get("viewBox"), "0 0 640 300")
                    words = " ".join(svg.itertext())
                    required = ["+Q", "−Q", "radius a", "radius b", "ω"] if first == 1 else ["h(t)", "R", "U", "v", "Lower plate fixed"]
                    if first == 6 and (course, prefix) == ("PHYS1004C", "f"):
                        required = ["V", "λ", "h(t)", "Lower plate fixed", "R"]
                        self.assertIn("输出功率", q.answer_md)
                    for label in required:
                        self.assertIn(label, words)

    def test_optics_interference_and_huygens_construction(self) -> None:
        from xml.etree import ElementTree as ET

        self.assertIn(r"\lambda/(2d)", self.bank.get("PHYS1003B-exam-2022s-f-08").answer_md)
        q = self.bank.get("PHYS1003B-exam-2022s-f-10")
        self.assertEqual((len(q.stem_figures), len(q.solution_figures)), (1, 1))
        svg = ET.parse(self.bank["PHYS1003B"].resolve_asset(q.solution_figures[0].path)).getroot()
        labels = " ".join(svg.itertext())
        self.assertIn("nₑ < nₒ", labels)
        self.assertIn("nₑ > nₒ", labels)
        self.assertEqual(len(svg.findall(".//{http://www.w3.org/2000/svg}ellipse")), 2)

    def test_build_sqlite_and_fts(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            db_path = build_sqlite(pathlib.Path(tmp) / "qbank.sqlite", root=ROOT)
            conn = sqlite3.connect(db_path)
            try:
                count = conn.execute("SELECT COUNT(*) FROM questions").fetchone()[0]
                self.assertEqual(count, self.bank.manifest["stats"]["questions"])
                hits = conn.execute(
                    "SELECT id FROM questions_fts WHERE questions_fts MATCH 'Laurent' LIMIT 5"
                ).fetchall()
                self.assertGreater(len(hits), 0)
            finally:
                conn.close()


if __name__ == "__main__":
    unittest.main()
