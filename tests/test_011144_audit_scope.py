"""Regression checks for audited Computer Networks (011144) records."""
import hashlib
import json
import math
import unittest
from pathlib import Path

COURSE = Path(__file__).resolve().parents[1] / "courses" / "011144"
ROWS = {
    q["id"]: q
    for q in map(json.loads, (COURSE / "questions.jsonl").read_text(encoding="utf-8").splitlines())
    if q
}


class TestComputerNetworksAudit(unittest.TestCase):
    def test_tutorial_packet_trace_and_real_scope(self):
        a=ROWS["011144-drill-tut-27"]
        self.assertTrue(a["stem"]["figures"])
        self.assertIn("R3",a["solution"]["md"])
        self.assertEqual(ROWS["011144-drill-tut-28"]["quality"]["overlap_hint"],a["id"])
        self.assertIn("≥",ROWS["011144-drill-tut-23"]["answer"]["md"])
        self.assertIn("186",ROWS["011144-drill-tut-40"]["solution"]["md"])
        self.assertIn(".117",ROWS["011144-drill-tut-41"]["solution"]["md"])
        self.assertTrue(ROWS["011144-drill-tut-33"]["quality"]["quarantined"])

    def test_review_forwarding_tables_recovered_from_originals(self):
        for n,want in [(26,"B"),(31,"194.17.24.2/S1"),(34,"TTL=61"),(41,"D"),(42,"B")]:
            r=ROWS[f"011144-drill-rev-{n}"]
            self.assertTrue(r["stem"]["figures"])
            self.assertFalse(r["quality"]["quarantined"])
            self.assertIn(want,r["answer"]["md"])
        for n,main in [(32,31),(33,31),(35,34),(36,34)]:
            self.assertEqual(ROWS[f"011144-drill-rev-{n}"]["quality"]["overlap_hint"], f"011144-drill-rev-{main}")

    def test_recovered_past_paper_review_diagrams(self):
        for n, needle in [(13,"D"),(14,"202.118.3.2/32"),(17,"45"),(19,"203.10.2.6"),(21,".254/30")]:
            r=ROWS[f"011144-drill-rev-{n}"]
            self.assertFalse(r["quality"]["quarantined"])
            self.assertTrue(r["stem"]["figures"])
            self.assertIn(needle,r["answer"]["md"])
        for n,main in [(15,14),(16,14),(18,17),(20,19),(22,21),(23,21),(24,21)]:
            self.assertEqual(ROWS[f"011144-drill-rev-{n}"]["quality"]["overlap_hint"], f"011144-drill-rev-{main}")

    def test_internet_checksum_networking_verified(self):
        data = b"Networking"
        words = [(data[i] << 8) + data[i + 1] for i in range(0, len(data), 2)]
        total = sum(words)
        while total >> 16:
            total = (total & 0xFFFF) + (total >> 16)
        cksum = (~total) & 0xFFFF
        self.assertEqual(cksum, 0xF3DF)
        q = ROWS["011144-tb-268"]
        self.assertFalse(q["quality"]["quarantined"])
        self.assertIn("11110011 11011111", q["answer"]["md"])
        self.assertIn("0xf3df", q["answer"]["md"])

    def test_utilization_90_percent_and_gbn_sr_window_bounds(self):
        n_needed = math.ceil(0.90 * 30.012 / 0.012)
        self.assertEqual(n_needed, 2251)
        q117 = ROWS["011144-tb-117"]
        self.assertFalse(q117["quality"]["quarantined"])
        self.assertIn("2251", q117["answer"]["md"])
        self.assertNotIn("0.98", q117["answer"]["md"])

        q120 = ROWS["011144-tb-120"]
        self.assertFalse(q120["quality"]["quarantined"])
        self.assertIn("k-1", q120["answer"]["md"])
        self.assertIn("k/2", q120["answer"]["md"])

    def test_duplicate_quarantine_preserves_exam_and_annotated_copy_boundary(self):
        dup = ROWS["011144-exam-2018f-f-04"]
        canon = ROWS["011144-exam-2018-f-08"]
        self.assertTrue(dup["quality"]["quarantined"])
        self.assertIn("重复入口", dup["quality"]["quarantine_reason"])
        self.assertEqual(dup["quality"]["overlap_hint"], "011144-exam-2018-f-08")
        self.assertFalse(canon["quality"]["quarantined"])
        self.assertEqual(canon["answer"]["origin"], "ai")
        self.assertIn("Lyncien", canon["source"]["ref"])
        self.assertEqual(canon["answer"]["md"], "D")

    def test_restored_exam_figures_and_substantive_answers(self):
        cases = {
            "011144-exam-2017s-f-21": "E-F-A",
            "011144-exam-2017s-f-25": "6 MSS",
            "011144-exam-2017s-f-27": "156.1.128.0/20",
            "011144-exam-2020s-f-25": "12.1.1.64/26",
            "011144-exam-2020-f-18": "B,6",
        }
        for qid, answer in cases.items():
            q = ROWS[qid]
            self.assertFalse(q["quality"]["quarantined"], qid)
            self.assertIn(answer, q["answer"]["md"], qid)
            self.assertTrue(q["source"]["url"], qid)
            fig, = q["stem"]["figures"]
            self.assertIn("重绘", fig["caption"])
            self.assertEqual(hashlib.sha256((COURSE / fig["path"]).read_bytes()).hexdigest(), fig["sha256"])

    def test_reviewed_demultiplexing_figure(self):
        r = ROWS["011144-tb-109"]
        self.assertFalse(r["quality"]["quarantined"])
        self.assertEqual(len(r["stem"]["figures"]), 1)
        self.assertIn("B:80→A:26145", r["answer"]["md"])
        self.assertIn("B:80→C:7532", r["answer"]["md"])
        self.assertIn("B:80→C:26145", r["answer"]["md"])
        self.assertIn("#page=7", r["source"]["url"])

    def test_congestion_model_and_seventh_edition_chart(self):
        b, c = ROWS["011144-tb-136"], ROWS["011144-tb-137"]
        self.assertFalse(b["quality"]["quarantined"])
        self.assertIn("R/4", b["answer"]["md"])
        self.assertEqual(len(b["solution"]["figures"]), 1)
        self.assertFalse(c["quality"]["quarantined"])
        self.assertEqual(len(c["stem"]["figures"]), 1)
        self.assertIn("第19轮阈值21、窗口4", c["answer"]["md"])
        self.assertIn("#page=2", c["source"]["url"])

    def test_network_topologies_and_missing_subnet_difference(self):
        for n, needle in [(194,"254.248/30"),(198,"40005"),(201,"h5,h6"),(202,"顺时针"),(204,"默认拒绝")]:
            r=ROWS[f"011144-tb-{n}"]
            self.assertFalse(r["quality"]["quarantined"])
            self.assertIn(needle, r["answer"]["md"]+r["solution"]["md"])
            self.assertTrue(r["stem"]["figures"])
        p4=ROWS["011144-tb-186"]
        self.assertIn("最少2槽",p4["answer"]["md"])
        self.assertIn("3槽",p4["answer"]["md"])

    def test_simple_paths_on_verified_graph(self):
        r=ROWS["011144-tb-228"]
        self.assertFalse(r["quality"]["quarantined"])
        g={}
        for a,b in ["uv","uw","ux","vw","vx","xw","xy","wy","wz","yz"]:
            g.setdefault(a,set()).add(b);g.setdefault(b,set()).add(a)
        def paths(p):
            return [p] if p[-1]=="u" else sum((paths(p+j) for j in g[p[-1]] if j not in p),[])
        for route in paths("y"):
            self.assertIn(route,r["solution"]["md"])
        self.assertIn(str(len(paths("y")))+"条",r["answer"]["md"])
        self.assertTrue(r["stem"]["figures"])

    def test_interdomain_topology_and_source_boundary(self):
        for n in (242,244,246):
            r=ROWS[f"011144-tb-{n}"]
            self.assertFalse(r["quality"]["quarantined"])
            self.assertTrue(r["stem"]["figures"])
        self.assertIn("a. I₁。b. I₂。c. I₁。",ROWS["011144-tb-242"]["answer"]["md"])
        r=ROWS["011144-tb-245"]
        self.assertTrue(r["quality"]["quarantined"])
        self.assertIn("题界",r["quality"]["quarantine_reason"])

    def test_local_network_topologies_and_uppercase_checksum(self):
        for n in (261,263):
            r=ROWS[f"011144-tb-{n}"]
            self.assertFalse(r["quality"]["quarantined"])
            self.assertTrue(r["stem"]["figures"])
        data=bytes(range(66,76))
        total=sum(int.from_bytes(data[i:i+2],"big") for i in range(0,10,2))
        while total>>16:total=(total&65535)+(total>>16)
        self.assertEqual((~total)&65535,0xa09b)
        self.assertIn("0xa09b",ROWS["011144-tb-269"]["answer"]["md"])

    def test_link_layer_original_topologies(self):
        for n in (278,279,285,286,287,288,289,292,294,295):
            r=ROWS[f"011144-tb-{n}"];self.assertFalse(r["quality"]["quarantined"])
            for f in r["stem"]["figures"]:
                self.assertEqual(hashlib.sha256((COURSE/f["path"]).read_bytes()).hexdigest(),f["sha256"])
            self.assertTrue(r["stem"]["figures"])
        self.assertEqual(len(ROWS["011144-tb-294"]["stem"]["figures"]),2)
        self.assertIn("62.5 Mb/s",ROWS["011144-tb-294"]["answer"]["md"])
        self.assertIn("0.0001%",ROWS["011144-tb-295"]["answer"]["md"])

    def test_wireless_figures_and_allocation(self):
        for n in (319,320,325):
            self.assertFalse(ROWS[f"011144-tb-{n}"]["quality"]["quarantined"])
            self.assertTrue(ROWS[f"011144-tb-{n}"]["stem"]["figures"])
        self.assertIn("3 Mb/s",ROWS["011144-tb-326"]["answer"]["md"])
        self.assertIn("依次1/4、1、1",ROWS["011144-tb-325"]["answer"]["md"])

    def test_given_mapping_and_source_only_entries(self):
        r=ROWS["011144-tb-365"];self.assertFalse(r["quality"]["quarantined"])
        self.assertTrue(r["stem"]["figures"])
        self.assertIn("uasi si mj cmiw lokngch", r["answer"]["md"])
        for n in (368,375,378):
            r=ROWS[f"011144-tb-{n}"]
            self.assertTrue(r["quality"]["quarantined"])
            self.assertIn("题界",r["quality"]["quarantine_reason"])

    def test_missing_required_figure_quarantines_and_text_solvable_preserved(self):
        quarantined_figs = [
            "011144-exam-2018f-f2-04",
            "011144-exam-2020f-m-13",
            "011144-exam-2020f-m-19",
            "011144-exam-2022f-f-19",
            "011144-drill-tut-40",
        ]
        for qid in quarantined_figs:
            q = ROWS[qid]
            self.assertTrue(q["quality"]["quarantined"], msg=qid)
            self.assertEqual(q["quality"]["quarantine_reason"], "missing_required_figure", msg=qid)

        for n in (20, 21, 22):
            a = ROWS[f"011144-exam-2020f-m-{n}"]
            self.assertTrue(a["quality"]["quarantined"])
            self.assertEqual(a["quality"]["overlap_hint"], "011144-exam-2020f-m-19")

        alias = ROWS["011144-exam-2022f-f-20"]
        self.assertTrue(alias["quality"]["quarantined"])
        self.assertEqual(alias["quality"]["overlap_hint"], "011144-exam-2022f-f-19")

        # Text-solvable items referencing figures only casually must remain active
        for qid in (
            "011144-exam-2018-f-21",
            "011144-exam-2019-m-09",
            "011144-tb-48",
            "011144-tb-49",
            "011144-tb-50",
            "011144-tb-235",
            "011144-tb-238",
            "011144-tb-325",
            "011144-tb-369",
            "011144-drill-rev-14",
            "011144-drill-rev-34",
            "011144-drill-tut-27",
        ):
            self.assertFalse(ROWS[qid]["quality"]["quarantined"], msg=qid)
