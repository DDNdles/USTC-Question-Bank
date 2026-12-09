#!/usr/bin/env python3
"""Generate .github/assets/hero.svg and hero-dark.svg from manifest.json + courses/*/meta.json.

Uses fontTools to outline text into crisp, zero-dependency SVG <path> geometry so GitHub
renders identical typography across macOS, Linux, and Windows.
"""

from __future__ import annotations

import json
import os
import pathlib
from typing import Any

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent

THEMES: dict[str, dict[str, str]] = {
    "light": {
        "bg": "#F7F6F2",
        "border": "#E3E1DA",
        "arcs": "#E8E6DE",
        "accent": "#1F5FC9",
        "ink_primary": "#15181E",
        "ink_secondary": "#2B2F36",
        "ink_muted": "#6B6F76",
        "ink_subtle": "#7A7E85",
        "ink_faint": "#8A8E95",
        "divider": "#DAD7CE",
        "leader": "#CFCCC2",
        "rail_dash": "#B9B6AC",
    },
    "dark": {
        "bg": "#11161D",
        "border": "#232A33",
        "arcs": "#1B222B",
        "accent": "#5B95F0",
        "ink_primary": "#ECEEF1",
        "ink_secondary": "#C9CDD3",
        "ink_muted": "#8B929B",
        "ink_subtle": "#7D848D",
        "ink_faint": "#6F7680",
        "divider": "#2A323C",
        "leader": "#39424D",
        "rail_dash": "#46505C",
    },
}


def _find_font(*candidates: str, search_dirs: list[pathlib.Path]) -> pathlib.Path:
    for d in search_dirs:
        if not d.is_dir():
            continue
        for name in candidates:
            direct = d / name
            if direct.is_file():
                return direct
            for hit in d.rglob(name):
                if hit.is_file():
                    return hit
    raise FileNotFoundError(
        f"Missing font {candidates!r} in {[str(d) for d in search_dirs]}. "
        "Set USTC_QBANK_FONT_DIR or place open-source fonts in .cache/fonts/."
    )


def _font_search_dirs(repo_root: pathlib.Path) -> list[pathlib.Path]:
    dirs: list[pathlib.Path] = []
    env_dir = os.environ.get("USTC_QBANK_FONT_DIR")
    if env_dir:
        dirs.append(pathlib.Path(env_dir))
    dirs.extend([
        repo_root / ".cache" / "fonts",
        pathlib.Path("/usr/share/fonts"),
        pathlib.Path("/usr/local/share/fonts"),
        pathlib.Path.home() / ".local" / "share" / "fonts",
        pathlib.Path(r"C:\Windows\Fonts"),
    ])
    return dirs


class FontPack:
    """Loads Latin, Mono, and CJK TrueType/Variable fonts once for outline rendering."""

    def __init__(self, repo_root: pathlib.Path = REPO_ROOT) -> None:
        dirs = _font_search_dirs(repo_root)
        self.sans_bold = TTFont(str(_find_font("NotoSans-Bold.ttf", search_dirs=dirs)))
        self.sans_reg = TTFont(str(_find_font("NotoSans-Regular.ttf", search_dirs=dirs)))
        self.mono_reg = TTFont(str(_find_font("SourceCodePro-Regular.ttf", search_dirs=dirs)))
        # Prefer open-source SourceCodePro-Bold; retain consolab.ttf only as local Windows fallback.
        self.mono_bold = TTFont(
            str(_find_font("SourceCodePro-Bold.ttf", "consolab.ttf", search_dirs=dirs))
        )

        sc_vf_path = _find_font("NotoSansCJKsc-VF.ttf", "NotoSansSC-VF.ttf", search_dirs=dirs)
        self.cjk_med = instantiateVariableFont(TTFont(str(sc_vf_path)), {"wght": 500})
        self.cjk_reg = instantiateVariableFont(TTFont(str(sc_vf_path)), {"wght": 400})

        self._meta: dict[int, tuple[dict[int, str], Any, dict[str, tuple[int, int]], int]] = {}
        for f in (
            self.sans_bold,
            self.sans_reg,
            self.mono_reg,
            self.mono_bold,
            self.cjk_med,
            self.cjk_reg,
        ):
            self._meta[id(f)] = (
                f.getBestCmap(),
                f.getGlyphSet(),
                f["hmtx"].metrics,
                f["head"].unitsPerEm,
            )

    def _pick(self, ch: str, primary: TTFont, fallback: TTFont) -> TTFont:
        cp = ord(ch)
        if cp in self._meta[id(primary)][0]:
            return primary
        if cp in self._meta[id(fallback)][0]:
            return fallback
        return primary

    def measure(
        self,
        text: str,
        size: float,
        primary: TTFont,
        fallback: TTFont,
        tracking: float = 0.0,
    ) -> float:
        x = 0.0
        for idx, ch in enumerate(text):
            f = self._pick(ch, primary, fallback)
            cmap, _, hmtx, upm = self._meta[id(f)]
            gname = cmap.get(ord(ch))
            if not gname:
                continue
            scale = size / upm
            x += hmtx[gname][0] * scale
            if idx + 1 < len(text):
                x += tracking
        return x

    def outline_path(
        self,
        text: str,
        x: float,
        y: float,
        size: float,
        primary: TTFont,
        fallback: TTFont,
        fill: str,
        tracking: float = 0.0,
        align: str = "left",
    ) -> tuple[str, float]:
        """Render text at baseline (x, y) to an SVG <path> element. Returns (svg_el, width)."""
        total_w = self.measure(text, size, primary, fallback, tracking=tracking)
        cursor = x - total_w if align == "right" else (x - total_w / 2 if align == "center" else x)
        cmds: list[str] = []
        for idx, ch in enumerate(text):
            f = self._pick(ch, primary, fallback)
            cmap, gset, hmtx, upm = self._meta[id(f)]
            gname = cmap.get(ord(ch))
            if not gname:
                continue
            scale = size / upm
            pen = SVGPathPen(gset, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
            tpen = TransformPen(pen, (scale, 0, 0, -scale, cursor, y))
            gset[gname].draw(tpen)
            d = pen.getCommands()
            if d:
                cmds.append(d)
            cursor += hmtx[gname][0] * scale
            if idx + 1 < len(text):
                cursor += tracking
        if not cmds:
            return "", total_w
        return f'<path fill="{fill}" d="{"".join(cmds)}"/>', total_w


SUBJECT_ORDER = [
    ("MATH", "数学"),
    ("PHYS", "物理"),
    ("CHEM", "化学"),
    ("INFO", "信息"),
    ("ENG", "工程"),
    ("MARX", "政治"),
]

DEPT_TO_SUBJECT = {
    "数学科学学院": "MATH",
    "物理学院": "PHYS",
    "化学与材料科学学院": "CHEM",
    "计算机科学与技术学院": "INFO",
    "信息科学技术学院": "INFO",
    "工程科学学院": "ENG",
    "马克思主义学院": "MARX",
}


def _load_stats(repo_root: pathlib.Path) -> dict[str, Any]:
    manifest = json.loads((repo_root / "manifest.json").read_text(encoding="utf-8"))
    courses_out = []
    total_kp = 0
    subj_totals: dict[str, dict[str, int]] = {
        key: {"courses": 0, "questions": 0} for key, _ in SUBJECT_ORDER
    }
    for c in manifest["courses"]:
        meta = json.loads((repo_root / c["paths"]["meta"]).read_text(encoding="utf-8"))
        kp_n = int(meta["stats"]["taxonomy_nodes"])
        total_kp += kp_n
        q_n = int(c["total"])
        courses_out.append(
            {
                "code": c["code"],
                "name": c["name"],
                "total": q_n,
                "kp_nodes": kp_n,
            }
        )
        subj_key = DEPT_TO_SUBJECT.get(meta.get("department", ""), "INFO")
        subj_totals[subj_key]["courses"] += 1
        subj_totals[subj_key]["questions"] += q_n

    subjects = [
        {
            "code": key,
            "name": f"{zh}（{subj_totals[key]['courses']} 门）",
            "total": subj_totals[key]["questions"],
        }
        for key, zh in SUBJECT_ORDER
        if subj_totals[key]["courses"] > 0
    ]
    return {
        "version": manifest["data_version"],
        "total_questions": int(manifest["stats"]["questions"]),
        "total_courses": len(courses_out),
        "total_kp": total_kp,
        "courses": courses_out,
        "subjects": subjects,
    }


def _render_one(fonts: FontPack, stats: dict[str, Any], theme_name: str) -> str:
    t = THEMES[theme_name]
    subjects = stats["subjects"]
    w = 1040
    h = 310
    lines: list[str] = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">',
        f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="16" fill="{t["bg"]}" stroke="{t["border"]}"/>',
        f'<clipPath id="card"><rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="16"/></clipPath>',
        (
            f'<g clip-path="url(#card)" fill="none" stroke="{t["arcs"]}" stroke-width="1.2">'
            f'<circle cx="{w}" cy="{h}" r="90"/>'
            f'<circle cx="{w}" cy="{h}" r="140"/>'
            f'<circle cx="{w}" cy="{h}" r="192" stroke-dasharray="3 6" stroke-linecap="round"/>'
            f"</g>"
        ),
        f'<rect x="56" y="48" width="8" height="8" fill="{t["accent"]}"/>',
    ]

    kicker = f"USTC · QUESTION BANK · v{stats['version']}"
    el, _ = fonts.outline_path(kicker, 76, 56.5, 12.5, fonts.mono_reg, fonts.cjk_reg, t["ink_muted"], tracking=1.6)
    lines.append(el)

    el, _ = fonts.outline_path("USTC-Question-Bank", 54, 118, 50, fonts.sans_bold, fonts.cjk_med, t["ink_primary"], tracking=-0.5)
    lines.append(el)

    el, _ = fonts.outline_path("中国科学技术大学本科课程 · 结构化题库", 56, 157, 19.5, fonts.cjk_med, fonts.sans_reg, t["ink_secondary"], tracking=0.4)
    lines.append(el)

    el, _ = fonts.outline_path("Markdown + LaTeX / 分步解析 / 知识点树 / 可信分级", 56, 184, 13.2, fonts.sans_reg, fonts.cjk_reg, t["ink_subtle"], tracking=0.2)
    lines.append(el)

    kpis = [
        (f"{stats['total_questions']:,}", "QUESTIONS"),
        (f"{stats['total_courses']:02d}", "COURSES"),
        ("100%", "SOLVED"),
        (str(stats["total_kp"]), "KP NODES"),
    ]
    kpi_x = 56.0
    for idx, (val, lbl) in enumerate(kpis):
        el_v, w_v = fonts.outline_path(val, kpi_x, 245, 29, fonts.sans_bold, fonts.sans_bold, t["ink_primary"], tracking=-0.3)
        el_l, w_l = fonts.outline_path(lbl, kpi_x + 1, 268, 10.8, fonts.mono_reg, fonts.mono_reg, t["ink_subtle"], tracking=1.3)
        lines.append(el_v)
        lines.append(el_l)
        col_w = max(w_v, w_l)
        if idx + 1 < len(kpis):
            div_x = kpi_x + col_w + 26
            lines.append(f'<line x1="{div_x:.1f}" y1="218" x2="{div_x:.1f}" y2="271" stroke="{t["divider"]}"/>')
            kpi_x = div_x + 26

    rail_x = 656
    el, _ = fonts.outline_path("INDEX / SUBJECTS", rail_x + 24, 56.5, 11.5, fonts.mono_reg, fonts.mono_reg, t["ink_subtle"], tracking=1.5)
    lines.append(el)
    lines.append(f'<circle cx="{rail_x}" cy="52" r="3.5" fill="{t["accent"]}"/>')

    y_start = 82
    step = 31
    y_last_row = y_start + (len(subjects) - 1) * step
    y_tail = y_last_row + 32

    lines.append(f'<line x1="{rail_x}" y1="52" x2="{rail_x}" y2="{y_last_row}" stroke="{t["accent"]}" stroke-width="2"/>')
    lines.append(f'<line x1="{rail_x}" y1="{y_last_row}" x2="{rail_x}" y2="{y_tail - 6}" stroke="{t["rail_dash"]}" stroke-width="1.5" stroke-dasharray="3 4"/>')

    code_x = rail_x + 24
    name_x = rail_x + 86
    count_right_x = 992

    for idx, s in enumerate(subjects):
        cy = y_start + idx * step
        lines.append(f'<circle cx="{rail_x}" cy="{cy}" r="5" fill="{t["bg"]}" stroke="{t["accent"]}" stroke-width="2"/>')
        el_code, _ = fonts.outline_path(s["code"], code_x, cy + 4.5, 13.0, fonts.mono_bold, fonts.mono_reg, t["accent"], tracking=0.3)
        el_name, w_name = fonts.outline_path(s["name"], name_x, cy + 5, 14.2, fonts.cjk_med, fonts.sans_reg, t["ink_primary"], tracking=0.2)
        count_str = f"{s['total']:,}"
        el_cnt, w_cnt = fonts.outline_path(count_str, count_right_x, cy + 4.5, 13.2, fonts.mono_reg, fonts.mono_reg, t["ink_secondary"], align="right")
        lines.append(el_code)
        lines.append(el_name)
        lead_x1 = name_x + w_name + 12
        lead_x2 = count_right_x - w_cnt - 12
        if lead_x2 > lead_x1 + 8:
            lines.append(
                f'<line x1="{lead_x1:.1f}" y1="{cy + 1}" x2="{lead_x2:.1f}" y2="{cy + 1}" '
                f'stroke="{t["leader"]}" stroke-width="1.2" stroke-dasharray="1 4" stroke-linecap="round"/>'
            )
        lines.append(el_cnt)

    lines.append(f'<circle cx="{rail_x}" cy="{y_tail}" r="4.5" fill="{t["bg"]}" stroke="{t["rail_dash"]}" stroke-width="1.5" stroke-dasharray="3 3"/>')
    el_tail, _ = fonts.outline_path(f"共 {stats['total_courses']} 门课程 · 欢迎 PR", code_x, y_tail + 4.5, 13.0, fonts.cjk_reg, fonts.sans_reg, t["ink_faint"], tracking=0.3)
    lines.append(el_tail)

    lines.append("</svg>\n")
    return "\n".join(lines)


def render_hero_svgs(repo_root: pathlib.Path = REPO_ROOT) -> tuple[pathlib.Path, pathlib.Path]:
    stats = _load_stats(repo_root)
    fonts = FontPack(repo_root)
    assets_dir = repo_root / ".github" / "assets"
    assets_dir.mkdir(parents=True, exist_ok=True)
    out_light = assets_dir / "hero.svg"
    out_dark = assets_dir / "hero-dark.svg"
    out_light.write_text(_render_one(fonts, stats, "light"), encoding="utf-8", newline="\n")
    out_dark.write_text(_render_one(fonts, stats, "dark"), encoding="utf-8", newline="\n")
    print(
        f"Rendered hero SVGs (v{stats['version']}, {stats['total_courses']} courses, "
        f"{stats['total_questions']:,} questions, {stats['total_kp']} KP nodes): "
        f"light={out_light.stat().st_size/1024:.1f} KB, dark={out_dark.stat().st_size/1024:.1f} KB"
    )
    return out_light, out_dark


if __name__ == "__main__":
    render_hero_svgs()
