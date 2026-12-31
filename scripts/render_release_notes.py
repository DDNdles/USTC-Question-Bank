#!/usr/bin/env python3
"""Generate GitHub Release notes that stay under the 125000-character body limit."""

from __future__ import annotations

import argparse
import json
import os
import pathlib
import subprocess
import sys
from typing import Any

ROOT = pathlib.Path(__file__).resolve().parent.parent
GITHUB_RELEASE_BODY_LIMIT = 125_000
SAFE_NOTES_LIMIT = 120_000
TRUNCATION_MARK = "\n\n…（说明已截断，以免超过 GitHub Release 上限）\n"


def cap_notes(notes: str, limit: int = SAFE_NOTES_LIMIT) -> str:
    if limit > GITHUB_RELEASE_BODY_LIMIT:
        raise ValueError(f"notes limit {limit} exceeds GitHub maximum {GITHUB_RELEASE_BODY_LIMIT}")
    if len(notes) <= limit:
        return notes
    keep = max(0, limit - len(TRUNCATION_MARK))
    return notes[:keep] + TRUNCATION_MARK


def _course_codes_at(ref: str, root: pathlib.Path) -> set[str]:
    raw = subprocess.check_output(
        ["git", "show", f"{ref}:manifest.json"],
        cwd=root,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    manifest = json.loads(raw)
    return {str(course["code"]) for course in manifest.get("courses", [])}


def summarize_course_changes(prev: str, tag: str, root: pathlib.Path = ROOT) -> str:
    prev = prev.strip()
    tag = tag.strip()
    if not prev or not tag:
        return ""

    lines = [f"### 相对 `{prev}` 的摘要", ""]
    try:
        old_codes = _course_codes_at(prev, root)
        new_codes = _course_codes_at(tag, root)
        added = sorted(new_codes - old_codes)
        removed = sorted(old_codes - new_codes)
        lines.append(f"- 新增课程：`{len(added)}`")
        lines.append(f"- 移除课程：`{len(removed)}`")
        if added:
            preview = ", ".join(f"`{code}`" for code in added[:20])
            extra = "" if len(added) <= 20 else f" 等 {len(added)} 门"
            lines.append(f"- 新增课号：{preview}{extra}")
        if removed:
            preview = ", ".join(f"`{code}`" for code in removed[:20])
            extra = "" if len(removed) <= 20 else f" 等 {len(removed)} 门"
            lines.append(f"- 移除课号：{preview}{extra}")
    except (subprocess.CalledProcessError, json.JSONDecodeError, KeyError):
        lines.append("- 未能读取前后 `manifest.json` 课程清单，仅保留文件变更计数。")

    shortstat = subprocess.check_output(
        ["git", "diff", "--shortstat", f"{prev}..{tag}", "--", "courses/"],
        cwd=root,
        text=True,
        encoding="utf-8",
        errors="replace",
    ).strip()
    if shortstat:
        lines.append(f"- `courses/` 变更计数：{shortstat}")
    lines.append("")
    return "\n".join(lines) + "\n"


def build_auto_notes(
    *,
    tag: str,
    prev: str,
    manifest: dict[str, Any],
    sums: str,
    root: pathlib.Path = ROOT,
) -> str:
    st = manifest["stats"]
    by_orig = st["by_origin"]
    summary = summarize_course_changes(prev, tag, root=root) if prev else ""
    notes = (
        f"## Release {tag}\n\n"
        f"- **全库总计**：`{st['courses']}` courses / `{st['questions']:,}` questions"
        f"（`official={by_orig['official']:,}`, `community={by_orig['community']:,}`, "
        f"`ai={by_orig['ai']:,}`, `quarantined={st['quarantined']:,}`）\n"
        f"- **更新日期**：`{manifest['updated_at']}`\n\n"
        f"{summary}"
        f"### 产物校验（`SHA256SUMS.txt`）\n```text\n{sums.strip()}\n```\n"
    )
    return cap_notes(notes)


def render_release_notes(
    *,
    tag: str,
    prev: str = "",
    custom: str = "",
    manifest_path: pathlib.Path | None = None,
    sums_path: pathlib.Path | None = None,
    root: pathlib.Path = ROOT,
) -> str:
    custom = custom.strip()
    if custom:
        if len(custom) > GITHUB_RELEASE_BODY_LIMIT:
            raise ValueError(
                f"custom release notes are {len(custom)} characters; "
                f"GitHub maximum is {GITHUB_RELEASE_BODY_LIMIT}"
            )
        return cap_notes(custom)

    manifest = json.loads((manifest_path or (root / "manifest.json")).read_text(encoding="utf-8"))
    sums = (sums_path or (root / "dist" / "SHA256SUMS.txt")).read_text(encoding="utf-8")
    return build_auto_notes(tag=tag, prev=prev, manifest=manifest, sums=sums, root=root)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tag", default=os.environ.get("DISPATCH_TAG") or os.environ.get("GITHUB_REF_NAME") or "")
    parser.add_argument("--prev", default=os.environ.get("PREV_TAG", ""))
    parser.add_argument("--custom", default=os.environ.get("CUSTOM_NOTES", ""))
    parser.add_argument("--manifest", default=str(ROOT / "manifest.json"))
    parser.add_argument("--sums", default=str(ROOT / "dist" / "SHA256SUMS.txt"))
    parser.add_argument("-o", "--output", default="/tmp/release_notes.md")
    args = parser.parse_args()
    if not args.tag:
        print("missing release tag", file=sys.stderr)
        return 2
    notes = render_release_notes(
        tag=args.tag,
        prev=args.prev,
        custom=args.custom,
        manifest_path=pathlib.Path(args.manifest),
        sums_path=pathlib.Path(args.sums),
        root=ROOT,
    )
    pathlib.Path(args.output).write_text(notes, encoding="utf-8")
    print(f"wrote {args.output} ({len(notes)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
