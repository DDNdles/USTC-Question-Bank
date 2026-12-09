#!/usr/bin/env python3
"""Parse [勘误] Issue Form body, verify question ID, and quarantine questions via PR."""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys
from typing import Any

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import sync_bank  # noqa: E402

HEADER_RE = re.compile(r"^###\s+(.+?)\s*$", re.MULTILINE)
QID_CLEAN_RE = re.compile(r"[A-Za-z0-9]+-[A-Za-z0-9._-]+")
CHECK_MARKER = "<!-- ustc-qbank-errata-check -->"


def parse_issue_form(body: str) -> dict[str, str]:
    sections: dict[str, str] = {}
    matches = list(HEADER_RE.finditer(body))
    for i, m in enumerate(matches):
        title = m.group(1).strip()
        start = m.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(body)
        val = body[start:end].strip()
        if val == "_No response_":
            val = ""
        sections[title] = val
    return sections


def extract_fields(body: str, override_qid: str = "") -> dict[str, str]:
    sec = parse_issue_form(body)
    raw_qid = override_qid.strip() or sec.get("题目 ID", "")
    m = QID_CLEAN_RE.search(raw_qid.strip("` \t\r\n"))
    qid = m.group(0) if m else ""
    return {
        "qid": qid,
        "field": sec.get("出错位置", ""),
        "detail": sec.get("问题描述与修正建议", ""),
        "reference": sec.get("原卷 / 教材页码依据（可选）", ""),
    }


def locate_question(root: pathlib.Path, qid: str) -> dict[str, Any] | None:
    if not qid or "-" not in qid:
        return None
    course_code = qid.split("-", 1)[0]
    q_path = root / "courses" / course_code / "questions.jsonl"
    if not q_path.is_file():
        return None
    lines = q_path.read_text(encoding="utf-8").splitlines()
    for idx, line in enumerate(lines, start=1):
        if not line.strip():
            continue
        rec = json.loads(line)
        if rec.get("id") == qid:
            return {
                "course_code": course_code,
                "q_path": q_path,
                "line_no": idx,
                "lines": lines,
                "record": rec,
            }
    return None


def cmd_check(args: argparse.Namespace) -> int:
    body = pathlib.Path(args.body_file).read_text(encoding="utf-8")
    fields = extract_fields(body, args.override_qid or "")
    qid = fields["qid"]
    if not qid:
        msg = "\n".join([
            CHECK_MARKER,
            "### 勘误自动核验失败",
            "",
            "未能在 `### 题目 ID` 字段中解析出合法的题目 ID（格式应如 `MATH1006-exam-2024f-03`）。请编辑 Issue 补全正确题目 ID。",
        ])
        status = "invalid_id"
    else:
        hit = locate_question(ROOT, qid)
        if hit is None:
            msg = "\n".join([
                CHECK_MARKER,
                "### 勘误自动核验：未找到题目",
                "",
                f"- 解析到题目 ID：`{qid}`",
                "- 在 `courses/*/questions.jsonl` 中未找到该 ID，请核对课号前缀与连字符是否完整。",
            ])
            status = "not_found"
        else:
            rec = hit["record"]
            qual = rec.get("quality") or {}
            ans = rec.get("answer") or {}
            stem = ((rec.get("stem") or {}).get("md") or "").replace("\n", " ").strip()
            snippet = stem[:120] + ("…" if len(stem) > 120 else "")
            rel = hit["q_path"].relative_to(ROOT).as_posix()
            quar_flag = bool(qual.get("quarantined"))
            lines = [
                CHECK_MARKER,
                "### 勘误自动核验结果",
                "",
                f"- **题目 ID**：`{qid}`",
                f"- **所在位置**：`{rel}#L{hit['line_no']}`（课程 `{hit['course_code']}`）",
                f"- **答案来源**：`{ans.get('origin')}`",
                f"- **当前隔离状态**：`{'已隔离 (quarantined=true)' if quar_flag else '未隔离 (quarantined=false)'}`",
                f"- **题干预览**：{snippet}",
            ]
            if qual.get("note"):
                lines.append(f"- **当前备注**：{qual['note']}")
            lines.append("")
            if quar_flag:
                lines.append("ℹ️ 该题当前已处于隔离状态，维护者可直接确认并修订题面/解析。")
                status = "already_quarantined"
            else:
                lines.append(
                    "👉 维护者核实后，给本 Issue 添加 **`confirm-quarantine`** 标签或在评论区回复 **`/quarantine`**，"
                    "Bot 将自动隔离该题、重算校验和并提交修复 PR。"
                )
                status = "ready"
            msg = "\n".join(lines)

    if args.out_md:
        pathlib.Path(args.out_md).write_text(msg + "\n", encoding="utf-8", newline="\n")
    if args.out_json:
        pathlib.Path(args.out_json).write_text(
            json.dumps({"status": status, "qid": qid}, ensure_ascii=False) + "\n",
            encoding="utf-8",
            newline="\n",
        )
    print(f"[check] status={status} qid={qid!r}")
    return 0


def cmd_quarantine(args: argparse.Namespace) -> int:
    body = pathlib.Path(args.body_file).read_text(encoding="utf-8")
    fields = extract_fields(body, args.override_qid or "")
    qid = fields["qid"]
    if not qid:
        print("ERROR: Missing valid question ID in issue.", file=sys.stderr)
        return 2
    hit = locate_question(ROOT, qid)
    if hit is None:
        print(f"ERROR: Question ID {qid!r} not found.", file=sys.stderr)
        return 2

    rec = hit["record"]
    qual = dict(rec.get("quality") or {})
    already = bool(qual.get("quarantined"))
    issue_tag = f"[Issue #{args.issue_number}]"
    detail_short = re.sub(r"\s+", " ", fields["detail"]).strip()[:140]
    field_label = fields["field"] or "勘误待核实"
    addition = f"{issue_tag} ({field_label}) {detail_short}".strip()

    old_note = (qual.get("note") or "").strip()
    if issue_tag not in old_note:
        qual["note"] = f"{old_note}；{addition}".strip("；") if old_note else addition
    qual["quarantined"] = True
    if not qual.get("quarantine_reason"):
        qual["quarantine_reason"] = f"Issue #{args.issue_number}: {field_label}"
    rec["quality"] = qual

    lines = list(hit["lines"])
    lines[hit["line_no"] - 1] = json.dumps(rec, ensure_ascii=False)
    hit["q_path"].write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")

    sync_res = sync_bank.sync_bank(ROOT, update_readme=True)
    result = {
        "qid": qid,
        "course_code": hit["course_code"],
        "line_no": hit["line_no"],
        "already_quarantined": already,
        "field": field_label,
        "changed_files": [hit["q_path"].relative_to(ROOT).as_posix(), *sync_res["changed_files"]],
    }
    if args.out_json:
        pathlib.Path(args.out_json).write_text(
            json.dumps(result, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
            newline="\n",
        )
    print(f"[quarantine] Updated {qid} (already={already}), changed={result['changed_files']}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Handle [勘误] errata issues.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_chk = sub.add_parser("check")
    p_chk.add_argument("--body-file", required=True)
    p_chk.add_argument("--override-qid", default="")
    p_chk.add_argument("--out-md", default="")
    p_chk.add_argument("--out-json", default="")

    p_q = sub.add_parser("quarantine")
    p_q.add_argument("--body-file", required=True)
    p_q.add_argument("--issue-number", type=int, required=True)
    p_q.add_argument("--override-qid", default="")
    p_q.add_argument("--out-json", default="")

    args = parser.parse_args()
    if args.cmd == "check":
        return cmd_check(args)
    return cmd_quarantine(args)


if __name__ == "__main__":
    raise SystemExit(main())
