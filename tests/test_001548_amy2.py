"""Regression anchors for the printed 2024 and 2025 complex analysis B finals."""
import json
import unittest
from pathlib import Path


class ComplexBFinalSolutions(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        path = Path(__file__).resolve().parents[1] / "courses/001548/questions.jsonl"
        cls.rows = {q["id"]: q for q in map(json.loads, path.read_text(encoding="utf-8").splitlines())}

    def test_y_transform_is_not_doubled_when_inverting(self):
        sol = self.rows["001548-exam-2024f-13"]["solution"]
        # Twice the requested transform gives y'(0) = 2 instead of 1.
        for text in (sol["md"], "\n".join(sol["steps"])):
            self.assertIn(r"Y=\frac12\left(\frac{s^{2}+4}{(s^{2}-4)^{2}}+\frac{1}{s^{2}-4}\right)", text)

    def test_laurent_solution_uses_the_coordinate_at_infinity(self):
        q = self.rows["001548-exam-2025f-12"]
        # At infinity, w=1/z gives a Taylor series starting with -w^3.
        self.assertIn(r"f(1/w)=-\dfrac{w^3}{1+w^2}", q["solution"]["md"])
        self.assertNotIn("本质奇点", q["solution"]["md"])
        self.assertIn(r"k=0", q["solution"]["md"])

    def test_2019_contour_encloses_an_essential_singularity(self):
        text = self.rows["001548-exam-2019f-06"]["solution"]["md"]
        self.assertIn("孤立本性奇点", text)
        self.assertNotIn(r"-\frac{2}{27}\mathrm{i}\cdot2\pi\mathrm{i}", text)

    def test_2019_half_line_residue_includes_log_derivative_factor(self):
        text = self.rows["001548-exam-2019f-12"]["solution"]["md"]
        self.assertIn(r"-\frac32\mathrm{e}^{-8}", text)
        self.assertNotIn(r"-\frac{3}{4}\mathrm{e}^{-8}", text)

    def test_2019_exterior_cauchy_at_zero(self):
        sol = self.rows["001548-exam-2019f-16"]["solution"]
        for text in (sol["md"], "\n".join(sol["steps"])):
            self.assertIn("$a=0$", text)
            self.assertIn(r"$0<|a|<1$", text)

    def test_2019_makeup_arclength_carries_radius(self):
        text = self.rows["001548-exam-2019makeup-05"]["solution"]["md"]
        self.assertIn(r"I=-2\mathrm{i}\cdot2\pi\mathrm{i}", text)
        self.assertNotIn(r"I=-\mathrm{i}\cdot2\pi\mathrm{i}", text)

    def test_2020_laurent_does_not_transfer_to_the_compilation(self):
        row = self.rows["001548-exam-2020f-02"]
        self.assertIn(r"z^{3}+2z^{2}", row["stem"]["md"])
        self.assertIn(r"z^3+2z", row["stem"]["md"])
        self.assertIn(r"\sqrt3", row["solution"]["md"])
        self.assertIn("汇编", row["answer"]["origin_detail"])

    def test_2020_opposite_semicircle_endpoints_flip_the_integral(self):
        row = self.rows["001548-exam-2020f-06"]
        self.assertIn(r"\operatorname{Re}z>0", row["stem"]["md"])
        self.assertIn(r"\operatorname{Re}z<0", row["stem"]["md"])
        self.assertIn(r"(12-2\sin 2)\mathrm{i}", row["answer"]["md"])

    def test_handout_example_six_is_cross_referenced_not_duplicated(self):
        path = Path(__file__).resolve().parents[1] / "courses/001548/meta.json"
        notes = "\n".join(json.loads(path.read_text(encoding="utf-8"))["known_notes"])
        self.assertIn("001548-exam-2015f-15", notes)
        self.assertNotIn("全库已清零隔离", notes)
        self.assertIn("第11页", self.rows["001548-notes-ex05"]["source"]["ref"])
        alias = self.rows["001548-notes-ex09-2"]["quality"]
        self.assertTrue(alias["quarantined"])
        self.assertEqual(alias["overlap_hint"], "001548-notes-ex09-1")

    def test_branch_and_angle_formulas_survive_json_decoding(self):
        for key, symbol in (("001548-exam-2022m-q03", r"\rho\ne 1"),
                            ("001548-yan-c02-q10", r"\theta = \pi")):
            sol = self.rows[key]["solution"]
            for text in (sol["md"], *sol["steps"]):
                self.assertNotRegex(text, r"[\r\t]")
            self.assertIn(symbol, sol["md"])

    def test_2003_polynomial_endpoint_and_parameter_limit(self):
        text = self.rows["001548-exam-2003f-08"]["solution"]["md"]
        value = (-2)**5 - 6*(-2)**3 + 2*(-2)**2 + 7
        self.assertIn(f"P(-2)=-32+48+8+7={value}", text)
        text = self.rows["001548-exam-2003f-13"]["solution"]["md"]
        self.assertNotIn(r"\lim_{a\to\infty}J(a)=0", text)
        self.assertIn(r"\lim_{a\to\infty}J(a)=\pi/8", text)
        self.assertNotIn("巧合的是", self.rows["001548-exam-2003f-01"]["solution"]["md"])

    def test_pde_parameters_characteristics_and_radial_domain(self):
        by_number = {i: self.rows[f"001548-mp2-c01-q{i:02}"] for i in (2, 3, 6, 9)}
        self.assertIn(r"x+\lambda_j y", by_number[2]["answer"]["md"])
        self.assertIn(r"2|a|\sqrt\pi", by_number[3]["answer"]["md"])
        self.assertIn("F(x,z)", by_number[6]["answer"]["md"])
        self.assertIn("G(x,z)", by_number[6]["answer"]["md"])
        self.assertNotIn("特解为 $x^3$", by_number[6]["answer"]["md"])
        self.assertIn(r"s\varphi(|s|)", by_number[9]["answer"]["md"])
        self.assertIn(r"u(t,0)", by_number[9]["answer"]["md"])

    def test_spectral_keys_obey_printed_boundary_conditions_and_signs(self):
        rows = [self.rows[f"001548-mp2-c02-q{i:02}"] for i in (1, 2, 7)]
        self.assertIn(r"\mu\tan(\mu l)=h", rows[0]["answer"]["md"])
        self.assertIn(r"\lambda_n=-(n\pi/l)^4", rows[1]["answer"]["md"])
        self.assertIn("缺少边界条件", rows[1]["answer"]["md"])
        self.assertIn("不收敛", rows[2]["answer"]["md"])
        self.assertTrue(all(q["answer"]["origin"] == "ai" for q in rows))

    def test_fourier_modes_and_missing_data(self):
        answer = self.rows["001548-mp2-c02-q05"]["answer"]["md"]
        self.assertIn(r"\sin\frac{(2n+1)\pi x}{l}", answer)
        self.assertIn(r"ha=2", answer)
        self.assertIn(r"\frac2\alpha\int_0^\alpha", answer)
        unresolved = self.rows["001548-mp2-c02-q09"]
        self.assertTrue(unresolved["quality"]["quarantined"])
        self.assertEqual(unresolved["quality"]["quarantine_reason"], "missing_boundary_conditions")
        self.assertIn(r"b(u_2-Ab/2)", self.rows["001548-mp2-c02-q11"]["answer"]["md"])

    def test_forced_waves_keep_oscillating_and_heat_uses_its_own_initial_data(self):
        row = self.rows["001548-mp2-c02-q10"]
        self.assertIn(r"\sin(\kappa_n x)", row["answer"]["md"])
        self.assertIn("不衰减", row["answer"]["md"])
        self.assertIn(r"r^2(r^2-R^2)", row["answer"]["md"])
        row = self.rows["001548-mp2-c02-q12"]
        self.assertIn("初温", row["answer"]["md"])
        self.assertNotIn("取 $Ax+B$", row["answer"]["md"])

    def test_cylinder_boundary_and_radial_projection_factors(self):
        for suffix, formula in [
            ("16", r"u_0\left[1-2\sum"),
            ("18", r"a\omega_n J_1(a\omega_n)"),
            ("19", r"1+k^2/\omega_n^2"),
        ]:
            self.assertIn(formula, self.rows["001548-mp2-c03-q" + suffix]["answer"]["md"])

    def test_spherical_solutions_respect_radius_and_exterior_nonuniqueness(self):
        a = self.rows["001548-mp2-c03-q27"]["answer"]["md"]
        self.assertIn("1-1/r", a)
        self.assertIn("不唯一", a)
        a = self.rows["001548-mp2-c03-q28"]["answer"]["md"]
        self.assertIn(r"\frac32(r/a)P_1", a)

    def test_pde_sources_neumann_modes_and_heat_order(self):
        ans = lambda code: self.rows["001548-mp2-" + code]["answer"]["md"]
        self.assertIn(r"f(\tau,\xi)", ans("c04-q01"))
        self.assertIn(r"\cos\dfrac{n\pi x}{l}", ans("c05-q03"))
        self.assertIn("辐射条件", ans("c05-q05"))
        self.assertIn("缺少", ans("c05-q09"))
        self.assertIn(r"(1+t)(x+y+z)", ans("c05-q12"))

    def test_geometry_keys_keep_degenerate_sets_and_arc_orientation(self):
        get = lambda number: self.rows[f"001548-yan-c01-q{number}"]["answer"]["md"]
        self.assertIn("b=0", get("04"))
        self.assertIn("0/0", get("07"))
        self.assertIn(r"y\sin\alpha>0", get("16"))
        self.assertIn(r"\alpha<0", get("16"))

    def test_derivatives_reciprocals_and_multivalued_keys(self):
        get = lambda number: self.rows[f"001548-yan-c02-q{number}"]["answer"]["md"]
        self.assertIn("有限复平面", get("01"))
        self.assertIn(r"-\mathrm{i}\cos x\sinh y", get("06"))
        self.assertIn(r"(-1)^n i\ln(1+\sqrt2)", get("23"))
        self.assertNotIn(r"1^{\sqrt2}=1$", get("23"))

    def test_integral_proofs_and_domain_conditions(self):
        get = lambda n: self.rows["001548-yan-c03-q" + n]
        self.assertIn(r"0 \leqslant x", get("04")["solution"]["md"])
        self.assertNotIn(r"\sqrt{2}", get("04")["solution"]["steps"][1])
        self.assertIn("两边除以", get("09")["solution"]["steps"][-1])
        self.assertIn("绕数", get("15")["answer"]["md"])
        self.assertIn(r"\operatorname{Int}(C)", get("17")["stem"]["md"])
        self.assertIn("通常积分", get("17")["answer"]["md"])

    def test_harmonic_coefficients_laurent_signs_and_singularity_domains(self):
        get = lambda key: self.rows["001548-yan-" + key]["answer"]["md"]
        self.assertIn(r"d=-b/3", get("c04-q01"))
        for key in ("c05-q09", "c05-q15"):
            self.assertIn("非零", get(key))
            self.assertNotIn("或零点", get(key))
        for center in ("a", "b"):
            self.assertIn(r"-\sum\limits_{n=-1}^{\infty}\dfrac{(z-" + center, get("c05-q11"))
        self.assertIn("非孤立", get("c05-q16"))

    def test_residue_values_principal_values_and_rouche_counts(self):
        get = lambda n: self.rows["001548-yan-c06-q" + n]
        self.assertIn(r"r=\pm1", get("04")["answer"]["md"])
        self.assertIn(r"1/(4ia)", get("05")["solution"]["md"])
        self.assertIn("普通广义积分不存在", get("06")["answer"]["md"])
        self.assertIn("1+2+1+2=6", get("08")["solution"]["md"])
        self.assertIn(r"4-1=3", get("09")["solution"]["md"])

    def test_continuation_sectors_and_conformal_scaling(self):
        get = lambda key: self.rows["001548-yan-" + key]
        self.assertIn("f(z)-z", get("c07-q02")["solution"]["md"])
        self.assertIn(r"e^{it}-1", get("c07-q04")["solution"]["md"])
        self.assertIn("第一象限", get("c07-q05")["solution"]["md"])
        self.assertIn(r"|z|>1/2", get("c08-q02")["answer"]["md"])
        template = get("c08-q12")
        self.assertTrue(template["quality"]["quarantined"])
        self.assertIn(r"\alpha_k/\pi-1", template["answer"]["md"])
        self.assertIn(r"E=-2i\bar z", get("c08-q13")["answer"]["md"])

    def test_laplace_convolutions_delays_and_missing_initial_values(self):
        get = lambda n: self.rows["001548-yan-c09-q" + n]
        self.assertIn(r"n!(p+a)", get("01")["answer"]["md"])
        self.assertIn(r"\varphi<0", get("02")["answer"]["md"])
        self.assertIn(r"n+1-t", get("04")["answer"]["md"])
        self.assertIn(r"(-1)^n\cos", get("07")["answer"]["md"])
        self.assertIn("任意常数", get("08")["answer"]["md"])
        self.assertIn(r"\omega=0", get("09")["answer"]["md"])

    def test_arc_orientation_and_degree_in_remaining_chapter3_items(self):
        get = lambda n: self.rows["001548-yan-c03-q" + n]
        self.assertIn("逆时针", get("07")["stem"]["md"])
        self.assertIn("高 4 次", get("11")["solution"]["md"])
        self.assertIn("绕数", get("14")["answer"]["md"])

    def test_harmonic_range_series_terms_and_removable_points(self):
        get = lambda key: self.rows["001548-yan-" + key]
        self.assertIn("值域", get("c04-q03")["answer"]["md"])
        self.assertIn(r"\frac{17}{315}z^7", get("c05-q03")["answer"]["md"])
        self.assertIn(r"(1-t^2)G_z", get("c05-q05")["solution"]["md"])
        self.assertIn("不可去", get("c05-q12")["answer"]["md"])
        self.assertIn(r"n=0", get("c05-q13")["answer"]["md"])
        self.assertIn(r"1+8\zeta^2", get("c05-q14")["solution"]["md"])
