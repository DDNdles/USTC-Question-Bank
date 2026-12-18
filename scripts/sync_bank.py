#!/usr/bin/env python3
"""Recompute per-course meta.json stats, manifest.json checksums, and optional README.md table.

Zero third-party dependencies (runs on stock Python >= 3.10).
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import pathlib
import re
import sys
from collections import Counter
from typing import Any

ROOT = pathlib.Path(__file__).resolve().parent.parent
SEMVER_RE = re.compile(r"^(\d+)\.(\d+)\.(\d+)$")
README_ROW_RE = re.compile(r"^\| `([^`]+)` \| (.+?) \|$")
README_TOTAL_RE = re.compile(r"^\| \*\*合计\*\* \|")
README_FIG_RE = re.compile(r"^(.*?)（含\s*\d+\s*张(配图|解图)）$")
README_YEAR_NUM_RE = re.compile(r"\b(?:19|20)\d{2}\b")


def sha256_file(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def bump_semver(current: str, spec: str) -> str:
    spec_clean = spec.strip().lstrip("v")
    if SEMVER_RE.match(spec_clean):
        return spec_clean
    m = SEMVER_RE.match(current.strip())
    if not m:
        raise ValueError(f"Current data_version {current!r} is not X.Y.Z semver")
    major, minor, patch = int(m.group(1)), int(m.group(2)), int(m.group(3))
    if spec_clean == "patch":
        return f"{major}.{minor}.{patch + 1}"
    if spec_clean == "minor":
        return f"{major}.{minor + 1}.0"
    if spec_clean == "major":
        return f"{major + 1}.0.0"
    raise ValueError(f"Unsupported version spec {spec!r}; expected patch/minor/major or X.Y.Z")


def format_year_range(years: list[int]) -> str:
    if not years:
        return "—"
    if len(years) == 1 or min(years) == max(years):
        return str(years[0])
    return f"{min(years)}–{max(years)}"


def recompute_course(
    root: pathlib.Path,
    code: str,
    *,
    check_only: bool,
    key_order: tuple[str, ...] = ("questions", "taxonomy", "meta"),
) -> tuple[dict[str, Any], int, bool]:
    """Recompute stats & sha256 for one course. Returns (manifest_entry, kp_nodes, changed)."""
    cdir = root / "courses" / code
    meta_path = cdir / "meta.json"
    tax_path = cdir / "taxonomy.json"
    q_path = cdir / "questions.jsonl"

    meta_raw = meta_path.read_text(encoding="utf-8")
    meta = json.loads(meta_raw)
    tax = json.loads(tax_path.read_text(encoding="utf-8"))
    kp_nodes = len(tax.get("nodes", []))

    total = 0
    quarantined = 0
    origin_counts: Counter[str] = Counter()
    type_counts: Counter[str] = Counter()
    diff_counts: Counter[str] = Counter()
    batch_counts: Counter[str] = Counter()
    years: set[int] = set()

    for line in q_path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        q = json.loads(line)
        total += 1
        if (q.get("quality") or {}).get("quarantined"):
            quarantined += 1
        origin_counts[(q.get("answer") or {}).get("origin", "ai")] += 1
        type_counts[q.get("type", "solve")] += 1
        diff_counts[str((q.get("tags") or {}).get("difficulty", 3))] += 1
        src = q.get("source") or {}
        if src.get("batch"):
            batch_counts[src["batch"]] += 1
        if src.get("year") is not None:
            years.add(int(src["year"]))

    new_stats = {
        "total": total,
        "quarantined": quarantined,
        "taxonomy_nodes": kp_nodes,
        "by_origin": {
            "official": origin_counts["official"],
            "community": origin_counts["community"],
            "ai": origin_counts["ai"],
        },
        "by_type": dict(sorted(type_counts.items())),
        "by_difficulty": {str(k): diff_counts[str(k)] for k in range(1, 6)},
        "exam_years": sorted(years),
    }

    updated_meta = dict(meta)
    updated_meta["stats"] = new_stats
    if isinstance(meta.get("batches"), list):
        new_batches = []
        for b in meta["batches"]:
            nb = dict(b)
            nb["count"] = batch_counts.get(b["id"], 0)
            new_batches.append(nb)
        updated_meta["batches"] = new_batches
    updated_meta["files"] = {
        "questions": f"courses/{code}/questions.jsonl",
        "taxonomy": f"courses/{code}/taxonomy.json",
    }
    updated_meta["sha256"] = {
        "questions": sha256_file(q_path),
        "taxonomy": sha256_file(tax_path),
    }

    rendered_meta = json.dumps(updated_meta, ensure_ascii=False, indent=2) + "\n"
    meta_changed = rendered_meta != meta_raw
    if meta_changed and not check_only:
        meta_path.write_text(rendered_meta, encoding="utf-8", newline="\n")

    path_map = {
        "questions": f"courses/{code}/questions.jsonl",
        "taxonomy": f"courses/{code}/taxonomy.json",
        "meta": f"courses/{code}/meta.json",
    }
    sha_map = {
        "questions": updated_meta["sha256"]["questions"],
        "taxonomy": updated_meta["sha256"]["taxonomy"],
        "meta": hashlib.sha256(rendered_meta.encode("utf-8")).hexdigest()
        if check_only
        else sha256_file(meta_path),
    }

    entry = {
        "code": code,
        "name": updated_meta["name"],
        "name_en": updated_meta["name_en"],
        "department": updated_meta["department"],
        "category": updated_meta["category"],
        "total": total,
        "quarantined": quarantined,
        "by_origin": new_stats["by_origin"],
        "exam_years": new_stats["exam_years"],
        "paths": {k: path_map[k] for k in key_order},
        "sha256": {k: sha_map[k] for k in key_order},
    }
    return entry, kp_nodes, meta_changed


def _sync_readme_name_col(course_name: str, existing_name_col: str | None, fig_n: int) -> str:
    if existing_name_col is None:
        return f"{course_name}（含 {fig_n} 张配图）" if fig_n > 0 else course_name
    m = README_FIG_RE.match(existing_name_col)
    if m:
        base, label = m.group(1), m.group(2)
        return f"{base}（含 {fig_n} 张{label}）" if fig_n > 0 else base
    return f"{existing_name_col}（含 {fig_n} 张配图）" if fig_n > 0 else existing_name_col


def _sync_readme_years_col(years: list[int], existing_years_col: str | None) -> str:
    if existing_years_col is None:
        return format_year_range(years)
    if not years:
        return existing_years_col
    if existing_years_col.strip() in {"—", "-", ""}:
        return format_year_range(years)
    found = [int(y) for y in README_YEAR_NUM_RE.findall(existing_years_col)]
    if "、" in existing_years_col:
        return existing_years_col if set(found) == set(years) else format_year_range(years)
    if found and (min(found), max(found)) == (min(years), max(years)):
        return existing_years_col
    return format_year_range(years)


def update_readme_table(
    readme_path: pathlib.Path,
    course_entries: list[dict[str, Any]],
    kp_by_code: dict[str, int],
    *,
    check_only: bool,
) -> bool:
    if not readme_path.is_file():
        return False
    orig = readme_path.read_text(encoding="utf-8")
    lines = orig.splitlines()
    by_code = {c["code"]: c for c in course_entries}
    seen_codes: set[str] = set()
    new_lines: list[str] = []

    total_q = sum(c["total"] for c in course_entries)
    total_off = sum(c["by_origin"]["official"] for c in course_entries)
    total_com = sum(c["by_origin"]["community"] for c in course_entries)
    total_ai = sum(c["by_origin"]["ai"] for c in course_entries)
    total_quar = sum(c["quarantined"] for c in course_entries)
    total_kp = sum(kp_by_code.values())

    def format_course_row(code: str, name_col: str | None = None, years_col: str | None = None) -> str:
        c = by_code[code]
        kp_n = kp_by_code[code]
        assets_dir = readme_path.parent / "courses" / code / "assets"
        fig_n = sum(1 for p in assets_dir.iterdir() if p.is_file()) if assets_dir.is_dir() else 0
        synced_name = _sync_readme_name_col(c["name"], name_col, fig_n)
        synced_years = _sync_readme_years_col(c["exam_years"], years_col)
        return (
            f"| `{code}` | {synced_name} | {c['total']:,} | {c['by_origin']['official']:,} | "
            f"{c['by_origin']['community']:,} | {c['by_origin']['ai']:,} | {c['quarantined']:,} | "
            f"{synced_years} | {kp_n:,} |"
        )

    for line in lines:
        m = README_ROW_RE.match(line)
        if m and m.group(1) in by_code:
            code = m.group(1)
            seen_codes.add(code)
            parts = [p.strip() for p in line.strip("|").split("|")]
            name_col = parts[1] if len(parts) >= 9 else None
            years_col = parts[7] if len(parts) >= 9 else None
            new_lines.append(format_course_row(code, name_col=name_col, years_col=years_col))
            continue

        if README_TOTAL_RE.match(line):
            for c in course_entries:
                if c["code"] not in seen_codes:
                    new_lines.append(format_course_row(c["code"]))
                    seen_codes.add(c["code"])
            new_lines.append(
                f"| **合计** | **{len(course_entries)} 门课程** | **{total_q:,}** | **{total_off:,}** | "
                f"**{total_com:,}** | **{total_ai:,}** | **{total_quar:,}** | — | **{total_kp:,}** |"
            )
            continue

        new_lines.append(line)

    rendered = "\n".join(new_lines) + ("\n" if orig.endswith("\n") else "")
    changed = rendered != orig
    if changed and not check_only:
        readme_path.write_text(rendered, encoding="utf-8", newline="\n")
    return changed


def sync_bank(
    root: pathlib.Path = ROOT,
    *,
    version: str | None = None,
    updated_at: str | None = None,
    update_readme: bool = False,
    check_only: bool = False,
) -> dict[str, Any]:
    manifest_path = root / "manifest.json"
    manifest_raw = manifest_path.read_text(encoding="utf-8")
    manifest = json.loads(manifest_raw)

    existing_entries = {c["code"]: c for c in manifest.get("courses", [])}
    existing_codes = [c["code"] for c in manifest.get("courses", [])]
    courses_dir = root / "courses"
    discovered = sorted(
        p.name
        for p in courses_dir.iterdir()
        if p.is_dir()
        and (p / "meta.json").is_file()
        and (p / "taxonomy.json").is_file()
        and (p / "questions.jsonl").is_file()
    )
    ordered_codes = [c for c in existing_codes if c in discovered]
    for code in discovered:
        if code not in ordered_codes:
            ordered_codes.append(code)

    course_entries: list[dict[str, Any]] = []
    kp_by_code: dict[str, int] = {}
    changed_files: list[str] = []

    for code in ordered_codes:
        prev_paths = (existing_entries.get(code) or {}).get("paths") or {}
        key_order = tuple(prev_paths.keys()) if set(prev_paths.keys()) == {"questions", "taxonomy", "meta"} else ("questions", "taxonomy", "meta")
        entry, kp_n, meta_changed = recompute_course(root, code, check_only=check_only, key_order=key_order)
        course_entries.append(entry)
        kp_by_code[code] = kp_n
        if meta_changed:
            changed_files.append(f"courses/{code}/meta.json")

    new_version = bump_semver(manifest["data_version"], version) if version else manifest["data_version"]
    new_updated_at = updated_at or manifest["updated_at"]

    total_q = sum(c["total"] for c in course_entries)
    total_quar = sum(c["quarantined"] for c in course_entries)
    total_by_origin = {
        k: sum(c["by_origin"][k] for c in course_entries) for k in ("official", "community", "ai")
    }

    updated_manifest = dict(manifest)
    updated_manifest["data_version"] = new_version
    updated_manifest["updated_at"] = new_updated_at
    updated_manifest["stats"] = {
        "courses": len(course_entries),
        "questions": total_q,
        "quarantined": total_quar,
        "by_origin": total_by_origin,
    }
    updated_manifest["courses"] = course_entries

    rendered_manifest = json.dumps(updated_manifest, ensure_ascii=False, indent=2) + "\n"
    if rendered_manifest != manifest_raw:
        changed_files.append("manifest.json")
        if not check_only:
            manifest_path.write_text(rendered_manifest, encoding="utf-8", newline="\n")

    if update_readme:
        readme_changed = update_readme_table(
            root / "README.md", course_entries, kp_by_code, check_only=check_only
        )
        if readme_changed:
            changed_files.append("README.md")

    return {
        "version": new_version,
        "updated_at": new_updated_at,
        "courses": len(course_entries),
        "questions": total_q,
        "quarantined": total_quar,
        "by_origin": total_by_origin,
        "taxonomy_nodes": sum(kp_by_code.values()),
        "changed_files": changed_files,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Sync meta.json, manifest.json, and README.md stats.")
    parser.add_argument("--version", help="Explicit X.Y.Z or patch/minor/major bump")
    parser.add_argument("--updated-at", help="Override updated_at (YYYY-MM-DD), or 'today'")
    parser.add_argument("--update-readme", action="store_true", help="Also sync README.md summary table")
    parser.add_argument("--check", action="store_true", help="Exit 1 if any tracked metadata is out of sync")
    parser.add_argument("--json", action="store_true", help="Print JSON summary")
    args = parser.parse_args()

    updated_at = args.updated_at
    if updated_at == "today":
        updated_at = dt.datetime.now(dt.timezone(dt.timedelta(hours=8))).strftime("%Y-%m-%d")

    res = sync_bank(
        ROOT,
        version=args.version,
        updated_at=updated_at,
        update_readme=args.update_readme,
        check_only=args.check,
    )
    if args.json:
        print(json.dumps(res, ensure_ascii=False))
    else:
        status = "OUT OF SYNC" if (args.check and res["changed_files"]) else "OK"
        print(
            f"[{status}] v{res['version']} ({res['courses']} courses, {res['questions']} questions, "
            f"quarantined={res['quarantined']}); changed={res['changed_files']}"
        )

    if args.check and res["changed_files"]:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
