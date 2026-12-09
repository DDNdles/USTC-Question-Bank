#!/usr/bin/env python3
"""Generate a structured Markdown diff & validation summary for Pull Requests."""

from __future__ import annotations

import argparse
import json
import pathlib
import subprocess
import sys
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
MARKER = "<!-- ustc-qbank-pr-summary -->"
SENSITIVE_PREFIXES = (".github/workflows/", "scripts/", "python/", "schema/", "tests/")


def git_lines(*args: str) -> list[str]:
    out = subprocess.check_output(["git", *args], cwd=ROOT, text=True, encoding="utf-8", errors="replace")
    return [ln for ln in out.splitlines() if ln.strip()]


def git_show_text(rev: str, rel_path: str) -> str | None:
    p = subprocess.run(
        ["git", "show", f"{rev}:{rel_path}"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    return p.stdout if p.returncode == 0 else None


def summarize_jsonl(text: str | None) -> tuple[int, Counter[str], int]:
    if not text:
        return 0, Counter(), 0
    origins: Counter[str] = Counter()
    total = 0
    quar = 0
    for ln in text.splitlines():
        if not ln.strip():
            continue
        try:
            q = json.loads(ln)
        except json.JSONDecodeError:
            continue
        total += 1
        origins[(q.get("answer") or {}).get("origin", "ai")] += 1
        if (q.get("quality") or {}).get("quarantined"):
            quar += 1
    return total, origins, quar


def fmt_delta(val: int) -> str:
    return f"+{val}" if val > 0 else str(val)


def main() -> int:
    parser = argparse.ArgumentParser(description="Build PR summary Markdown and metadata JSON.")
    parser.add_argument("--base", required=True, help="Base commit/ref (e.g. origin/main)")
    parser.add_argument("--head", default="HEAD", help="Head commit/ref")
    parser.add_argument("--pr-number", type=int, default=0)
    parser.add_argument("--validate-rc", type=int, default=0)
    parser.add_argument("--sync-rc", type=int, default=0)
    parser.add_argument("--test-rc", type=int, default=0)
    parser.add_argument("--sqlite-rc", type=int, default=0)
    parser.add_argument("--out-md", default=str(ROOT / "dist" / "pr_summary.md"))
    parser.add_argument("--out-meta", default=str(ROOT / "dist" / "pr_meta.json"))
    args = parser.parse_args()

    diff_entries = git_lines("diff", "--name-status", f"{args.base}...{args.head}")
    changed_files: list[tuple[str, str]] = []
    for ln in diff_entries:
        parts = ln.split("\t")
        status = parts[0]
        path = parts[-1]
        changed_files.append((status, path))

    courses_touched: set[str] = set()
    added_assets: list[tuple[str, int]] = []
    sensitive_touched: list[str] = []
    data_files_touched = False

    for status, path in changed_files:
        if any(path.startswith(pfx) for pfx in SENSITIVE_PREFIXES):
            sensitive_touched.append(path)
        parts = path.split("/")
        if len(parts) >= 3 and parts[0] == "courses":
            courses_touched.add(parts[1])
            if parts[2] == "assets" and not status.startswith("D"):
                fp = ROOT / path
                if fp.is_file():
                    added_assets.append((path, fp.stat().st_size))
            if parts[2] in {"questions.jsonl", "taxonomy.json"}:
                data_files_touched = True

    course_rows: list[str] = []
    for code in sorted(courses_touched):
        q_rel = f"courses/{code}/questions.jsonl"
        old_n, old_orig, old_q = summarize_jsonl(git_show_text(args.base, q_rel))
        new_p = ROOT / q_rel
        new_text = new_p.read_text(encoding="utf-8") if new_p.is_file() else None
        new_n, new_orig, new_q = summarize_jsonl(new_text)
        d_n = new_n - old_n
        d_off = new_orig["official"] - old_orig["official"]
        d_com = new_orig["community"] - old_orig["community"]
        d_ai = new_orig["ai"] - old_orig["ai"]
        d_q = new_q - old_q
        course_rows.append(
            f"| `{code}` | {old_n} → **{new_n}** ({fmt_delta(d_n)}) | {fmt_delta(d_off)} | "
            f"{fmt_delta(d_com)} | {fmt_delta(d_ai)} | {fmt_delta(d_q)} |"
        )

    def badge(rc: int) -> str:
        return "PASS" if rc == 0 else f"FAIL (exit {rc})"

    lines: list[str] = [
        MARKER,
        "### PR 自动检验摘要（USTC-Question-Bank）",
        "",
        "| 检查项 | 结果 |",
        "| --- | --- |",
        f"| 数据 Schema / 图床 / 哈希校验 (`scripts/validate.py`) | **{badge(args.validate_rc)}** |",
        f"| 元数据同步检查 (`scripts/sync_bank.py --check`) | **{badge(args.sync_rc)}** |",
        f"| 单元测试 (`python -m unittest discover -s tests`) | **{badge(args.test_rc)}** |",
        f"| SQLite FTS5 构建冒烟 (`scripts/build_sqlite.py`) | **{badge(args.sqlite_rc)}** |",
        "",
        f"- 改动文件总数：**{len(changed_files)}**；涉及课程：**{len(courses_touched)}** 门。",
    ]

    if args.sync_rc != 0:
        lines.append(
            "- ⚠️ **检测到 `meta.json` / `manifest.json` 未与题目改动同步**：请在本地运行 "
            "`python scripts/sync_bank.py` 后提交更新。"
        )
    if sensitive_touched:
        lines.append(
            f"- 🔒 **涉及脚本/测试/工作流路径（请人工重点复核）**：`{'`, `'.join(sensitive_touched[:8])}`"
            + (f" 等共 {len(sensitive_touched)} 个文件" if len(sensitive_touched) > 8 else "")
        )
    if added_assets:
        total_kb = sum(sz for _, sz in added_assets) / 1024
        lines.append(f"- 🖼️ **新增/修改题图**：{len(added_assets)} 个文件（合计 `{total_kb:.1f} KB`）")

    if course_rows:
        lines.extend([
            "",
            "| 课号 | 题数变化 | `official` | `community` | `ai` | 隔离 |",
            "| --- | --- | ---: | ---: | ---: | ---: |",
            *course_rows,
        ])
    elif not data_files_touched:
        lines.append("- 本次 PR 未改动 `courses/` 题库内容。")

    out_md = pathlib.Path(args.out_md)
    out_md.parent.mkdir(parents=True, exist_ok=True)
    out_md.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")

    labels: list[str] = []
    if courses_touched:
        labels.append("ci:data-change")
    if args.sync_rc != 0:
        labels.append("ci:sync-needed")
    if sensitive_touched:
        labels.append("ci:sensitive-paths")

    out_meta = pathlib.Path(args.out_meta)
    out_meta.write_text(
        json.dumps(
            {
                "pr_number": args.pr_number,
                "labels_add": labels,
                "sync_needed": args.sync_rc != 0,
                "sensitive_paths": sensitive_touched,
                "courses_touched": sorted(courses_touched),
            },
            ensure_ascii=False,
            indent=2,
        )
        + "\n",
        encoding="utf-8",
        newline="\n",
    )
    print(f"Wrote PR summary -> {out_md} (labels={labels})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
