#!/usr/bin/env python3
"""Generate the public course wishlist from the Yexi shelf and local inventory.

The wishlist lists shelf courses that are not in this repository yet and have
not already been reviewed as skipped/blocked. Zero third-party dependencies
(runs on stock Python >= 3.10).
"""

from __future__ import annotations

import argparse
import concurrent.futures
import json
import pathlib
import sys
import urllib.parse
import urllib.request
from collections import Counter, defaultdict
from typing import Any

ROOT = pathlib.Path(__file__).resolve().parent.parent
SHELF_INDEX_URL = (
    "https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/index.json"
)
SHELF_COURSE_BASE_URL = (
    "https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/"
)
ISSUE_TEMPLATE_URL = (
    "https://github.com/DDNdles/USTC-Question-Bank/issues/new?template=wish.yml"
)

# Confirmed aliases already merged into an existing course (see the linked meta.json).
KNOWN_ALIASES = {
    "CS2502A": {
        "code": "210070",
        "note": "已确认是 `210070` 数据结构及其算法的别名，资源已并入 `210070`，不单独许愿。",
    }
}

TYPE_LABELS = {
    "exams": "试卷",
    "homework": "作业",
    "study": "讲义",
    "projects": "项目",
}
TYPE_ORDER = ("exams", "homework", "study", "projects")


def fetch_bytes(url: str, cache_path: pathlib.Path | None) -> bytes:
    if cache_path is not None and cache_path.is_file():
        return cache_path.read_bytes()
    request = urllib.request.Request(
        url, headers={"User-Agent": "ustc-question-bank-wishlist-builder"}
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        data = response.read()
    if cache_path is not None:
        cache_path.parent.mkdir(parents=True, exist_ok=True)
        cache_path.write_bytes(data)
    return data


def load_json(source: str, cache_path: pathlib.Path | None = None) -> Any:
    if source.startswith(("http://", "https://")):
        return json.loads(fetch_bytes(source, cache_path).decode("utf-8"))
    return json.loads(pathlib.Path(source).read_text(encoding="utf-8"))


def shelf_course_url(code: str) -> str:
    encoded = urllib.parse.quote(
        urllib.parse.quote(code, safe="") + ".json", safe=""
    )
    return SHELF_COURSE_BASE_URL + encoded


def load_course_payload(
    code: str,
    *,
    courses_dir: str | None,
    cache_dir: pathlib.Path | None,
) -> dict[str, Any]:
    if courses_dir:
        path = pathlib.Path(courses_dir) / f"{code}.json"
        return json.loads(path.read_text(encoding="utf-8"))
    cache_path = None if cache_dir is None else cache_dir / "courses" / f"{code}.json"
    return json.loads(fetch_bytes(shelf_course_url(code), cache_path).decode("utf-8"))


def load_entered(root: pathlib.Path) -> dict[str, str]:
    manifest = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
    names = {
        course["code"]: course.get("name", "")
        for course in manifest.get("courses", [])
    }
    courses_dir = root / "courses"
    if courses_dir.is_dir():
        for entry in courses_dir.iterdir():
            if not entry.is_dir() or entry.name in names:
                continue
            meta_path = entry / "meta.json"
            name = ""
            if meta_path.is_file():
                name = json.loads(meta_path.read_text(encoding="utf-8")).get(
                    "name", ""
                )
            names[entry.name] = name
    return names


def load_course_authors(root: pathlib.Path) -> dict[str, dict[str, str]]:
    path = root / "COURSE_AUTHORS.md"
    if not path.is_file():
        return {}
    rows: dict[str, dict[str, str]] = {}
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line.startswith("|"):
            continue
        columns = [part.strip() for part in line.strip("|").split("|")]
        if len(columns) < 8:
            continue
        code = columns[0]
        if not code or code == "课号" or set(code) <= set("-: "):
            continue
        rows[code] = {
            "name": columns[1],
            "status": columns[2],
            "note": columns[7],
        }
    return rows


def count_resource_types(payload: dict[str, Any]) -> Counter[str]:
    counts: Counter[str] = Counter()
    for resource in payload.get("resources") or []:
        resource_type = resource.get("type")
        if resource_type:
            counts[resource_type] += 1
    return counts


def material_text(counts: Counter[str]) -> str:
    parts = [
        f"{TYPE_LABELS[resource_type]} {counts[resource_type]}"
        for resource_type in TYPE_ORDER
        if counts.get(resource_type)
    ]
    parts.extend(
        f"{resource_type} {counts[resource_type]}"
        for resource_type in sorted(
            key for key in counts if key not in TYPE_LABELS
        )
        if counts[resource_type]
    )
    return "、".join(parts) or "—"


def markdown_escape(text: str) -> str:
    return " ".join(str(text).split()).replace("|", "\\|")


def tsv_field(value: Any) -> str:
    return " ".join(str(value).replace("\t", " ").splitlines()).strip()


def build_markdown(
    *,
    shelf_total: int,
    shelf_has_resources: int,
    entered_total: int,
    entered_with_shelf: int,
    unentered_total: int,
    priority: list[dict[str, Any]],
    materials: list[dict[str, Any]],
    excluded: list[dict[str, Any]],
    aliases: list[dict[str, Any]],
) -> str:
    candidate_total = len(priority) + len(materials)
    example = next(
        (row for row in priority if row["counts"].get("exams")),
        (priority or materials or [{"code": "001046", "name": "数值分析"}])[0],
    )
    lines: list[str] = [
        "# 课程许愿清单",
        "",
        "本清单汇总**以也西书架为源、尚未入库、可许愿补题**的课程，方便直接对 Agent 许愿或认领。",
        f"当前可许愿候选 **{candidate_total}** 门：优先候选 {len(priority)} 门（书架有试卷/作业索引），"
        f"待核候选 {len(materials)} 门（目前仅见讲义/笔记/实验/项目）。",
        "",
        "## 怎么许愿",
        "",
        f"- 对 Agent 说：「给 `{example['code']}` {example['name']}补题」。流程与规则见 [AGENTS.md](../../AGENTS.md)。",
        f"- 或在 GitHub 提 [许愿 Issue]({ISSUE_TEMPLATE_URL})。",
        "- 点击课号可打开也西书架对应的课程 JSON，查看原始条目与出处。",
        "- 本清单由 `scripts/build_wishlist.py` 生成；课程入库或书架更新后重新运行即可刷新。",
        "",
        "## 统计口径",
        "",
        "| 项目 | 数量 |",
        "| --- | ---: |",
        f"| 也西书架索引课程总数 | {shelf_total} |",
        f"| 书架有资源（`has_resources=true`） | {shelf_has_resources} |",
        f"| 仓库已入库课程 | {entered_total} |",
        f"| 其中也西书架有资源 | {entered_with_shelf} |",
        f"| 书架有资源但未入库 | {unentered_total} |",
        f"| 已确认并入别名 | {len(aliases)} |",
        f"| 已核查暂不可录（`skipped` / `blocked`） | {len(excluded)} |",
        f"| **可许愿候选** | **{candidate_total}** |",
        f"| 优先候选（含试卷/作业索引） | {len(priority)} |",
        f"| 待核候选（仅讲义/笔记/实验/项目） | {len(materials)} |",
        "",
        "口径说明：",
        "",
        "- 候选 = 书架 `has_resources=true` 且仓库尚无该课号目录，排除 [COURSE_AUTHORS.md](../../COURSE_AUTHORS.md) 已记为 `skipped` / `blocked` 的课程与已确认别名。",
        "- “优先/待核”只按书架索引标注的材料类型分层，**不代表已核对题面完整或答案可靠**；录入前仍须按 [AGENTS.md](../../AGENTS.md) 打开原件逐份核对。",
        "- 机器可读版本见 [`courses.tsv`](courses.tsv)。",
        "",
        f"## A. 优先候选：书架有试卷/作业（{len(priority)} 门）",
        "",
        "> 书架索引标为 `exams` / `homework`。其中部分资源可能只有答案、回忆版考点或缺少题干，仍需逐份核对。",
        "",
        "| 课号 | 课程 | 书架材料 | 备注 |",
        "| --- | --- | --- | --- |",
    ]
    for row in priority:
        lines.append(
            f"| [`{row['code']}`]({shelf_course_url(row['code'])}) | "
            f"{markdown_escape(row['name'])} | {markdown_escape(material_text(row['counts']))} | "
            f"{row['note']} |"
        )
    lines += [
        "",
        f"## B. 待核候选：仅讲义/笔记/实验/项目（{len(materials)} 门）",
        "",
        "> 书架索引目前只标了 `study` / `projects`，需打开核对是否含可独立作答的题目；若没有则跳过，不硬凑。",
        "",
        "| 课号 | 课程 | 书架材料 | 备注 |",
        "| --- | --- | --- | --- |",
    ]
    for row in materials:
        lines.append(
            f"| [`{row['code']}`]({shelf_course_url(row['code'])}) | "
            f"{markdown_escape(row['name'])} | {markdown_escape(material_text(row['counts']))} | "
            f"{row['note']} |"
        )
    lines += [
        "",
        f"## C. 已核查暂不可录（{len(excluded)} 门）",
        "",
        "> 以下课程已在上一批核查中确认无可独立作答题目或来源不可访问，不再作为许愿候选；详细过程见 [批次报告](../xinzhi-shelf-intake-report/REPORT.md)。",
        "",
        "| 课号 | 课程 | 状态 | 原因 |",
        "| --- | --- | --- | --- |",
    ]
    for row in excluded:
        lines.append(
            f"| [`{row['code']}`]({shelf_course_url(row['code'])}) | "
            f"{markdown_escape(row['name'])} | `{row['status']}` | "
            f"{markdown_escape(row['note'])} |"
        )
    lines += [
        "",
        f"## D. 已确认别名 / 并入（{len(aliases)} 门）",
        "",
        "| 课号 | 课程 | 已并入 | 说明 |",
        "| --- | --- | --- | --- |",
    ]
    for row in aliases:
        lines.append(
            f"| [`{row['code']}`]({shelf_course_url(row['code'])}) | "
            f"{markdown_escape(row['name'])} | `{row['alias_of']}` | {row['alias_note']} |"
        )
    lines += [
        "",
        "## 重新生成",
        "",
        "```bash",
        "python scripts/build_wishlist.py",
        "python scripts/build_wishlist.py --check  # 校验已提交清单是否最新",
        "```",
        "",
        "脚本默认在线读取也西书架索引与单课 JSON，并缓存到 `temp/wishlist-cache/`；"
        "离线时可用 `--courses-dir` 指向已下载的书架课程 JSON 目录。",
        "",
    ]
    return "\n".join(lines)


def build_tsv(rows: list[dict[str, Any]]) -> str:
    header = [
        "status",
        "code",
        "name",
        "kind",
        "exams",
        "homework",
        "study",
        "projects",
        "total_resources",
        "note",
        "shelf_url",
    ]
    lines = ["\t".join(header)]
    for row in rows:
        counts: Counter[str] = row.get("counts") or Counter()
        lines.append(
            "\t".join(
                tsv_field(value)
                for value in (
                    row["status"],
                    row["code"],
                    row["name"],
                    row.get("kind", ""),
                    counts.get("exams", 0),
                    counts.get("homework", 0),
                    counts.get("study", 0),
                    counts.get("projects", 0),
                    row.get("total", 0),
                    row.get("tsv_note", ""),
                    shelf_course_url(row["code"]),
                )
            )
        )
    return "\n".join(lines) + "\n"


def generate(args: argparse.Namespace) -> tuple[str, str, dict[str, int]]:
    cache_dir = pathlib.Path(args.cache_dir) if args.cache_dir else None
    index = load_json(
        args.shelf_index,
        None if cache_dir is None else cache_dir / "index.json",
    )
    shelf_courses = index.get("courses", [])
    shelf_has = [course for course in shelf_courses if course.get("has_resources")]

    entered = load_entered(ROOT)
    authors = load_course_authors(ROOT)
    entered_by_name: defaultdict[str, list[str]] = defaultdict(list)
    for code, name in entered.items():
        if name:
            entered_by_name[name].append(code)

    unentered = [
        course for course in shelf_has if course["code"] not in entered
    ]
    codes = sorted({course["code"] for course in unentered})

    def load_one(code: str) -> tuple[str, dict[str, Any]]:
        return (
            code,
            load_course_payload(
                code, courses_dir=args.courses_dir, cache_dir=cache_dir
            ),
        )

    payloads: dict[str, dict[str, Any]] = {}
    if codes:
        with concurrent.futures.ThreadPoolExecutor(max_workers=16) as executor:
            payloads = dict(executor.map(load_one, codes))

    priority: list[dict[str, Any]] = []
    materials: list[dict[str, Any]] = []
    excluded: list[dict[str, Any]] = []
    aliases: list[dict[str, Any]] = []
    tsv_rows: list[dict[str, Any]] = []

    for course in sorted(unentered, key=lambda item: item["code"]):
        code = course["code"]
        name = course.get("name", "")
        payload = payloads[code]
        counts = count_resource_types(payload)
        total = sum(counts.values())
        kind = payload.get("kind", "")
        duplicate_codes = sorted(entered_by_name.get(name, []))
        duplicate_note = (
            "同名已入库：" + "、".join(f"`{item}`" for item in duplicate_codes)
            + "，录入前核对是否别名或重复"
            if duplicate_codes
            else "—"
        )
        tsv_note = duplicate_note if duplicate_codes else ""
        base = {
            "code": code,
            "name": name,
            "counts": counts,
            "total": total,
            "kind": kind,
            "note": duplicate_note,
            "tsv_note": tsv_note,
        }
        if code in KNOWN_ALIASES:
            alias = KNOWN_ALIASES[code]
            row = {
                **base,
                "status": "alias",
                "alias_of": alias["code"],
                "alias_note": alias["note"],
            }
            aliases.append(row)
            tsv_rows.append({**base, "status": "alias", "tsv_note": f"并入 {alias['code']}"})
        elif (
            code in authors
            and authors[code]["status"] in {"skipped", "blocked"}
        ):
            status = authors[code]["status"]
            reason = authors[code]["note"] or status
            row = {**base, "status": status, "note": reason}
            excluded.append(row)
            tsv_rows.append({**base, "status": status, "tsv_note": reason})
        elif counts.get("exams") or counts.get("homework"):
            priority.append({**base, "status": "priority"})
            tsv_rows.append({**base, "status": "priority"})
        else:
            materials.append({**base, "status": "materials"})
            tsv_rows.append({**base, "status": "materials"})

    priority.sort(
        key=lambda row: (
            -(row["counts"].get("exams", 0) + row["counts"].get("homework", 0)),
            -row["total"],
            row["code"],
        )
    )
    materials.sort(key=lambda row: (-row["total"], row["code"]))
    excluded.sort(key=lambda row: row["code"])
    aliases.sort(key=lambda row: row["code"])

    markdown = build_markdown(
        shelf_total=len(shelf_courses),
        shelf_has_resources=len(shelf_has),
        entered_total=len(entered),
        entered_with_shelf=sum(
            1 for course in shelf_has if course["code"] in entered
        ),
        unentered_total=len(unentered),
        priority=priority,
        materials=materials,
        excluded=excluded,
        aliases=aliases,
    )
    tsv = build_tsv(tsv_rows)
    summary = {
        "shelf_courses": len(shelf_courses),
        "shelf_has_resources": len(shelf_has),
        "entered_courses": len(entered),
        "unentered_with_resources": len(unentered),
        "wishlist_candidates": len(priority) + len(materials),
        "priority": len(priority),
        "materials": len(materials),
        "excluded": len(excluded),
        "aliases": len(aliases),
    }
    return markdown, tsv, summary


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Generate docs/course-wishlist from the Yexi shelf and repository courses."
    )
    parser.add_argument(
        "--shelf-index",
        default=SHELF_INDEX_URL,
        help="Shelf index URL or local JSON path.",
    )
    parser.add_argument(
        "--courses-dir",
        help="Local directory containing shelf <code>.json files; omit to fetch live.",
    )
    parser.add_argument(
        "--cache-dir",
        default=str(ROOT / "temp" / "wishlist-cache"),
        help="Cache directory for downloaded shelf JSONs (empty string disables caching).",
    )
    parser.add_argument(
        "--out-dir",
        default=str(ROOT / "docs" / "course-wishlist"),
        help="Output directory for README.md and courses.tsv.",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Verify output files are up to date instead of writing them.",
    )
    args = parser.parse_args(argv)
    args.cache_dir = args.cache_dir or None

    markdown, tsv, summary = generate(args)
    out_dir = pathlib.Path(args.out_dir)
    outputs = {
        out_dir / "README.md": markdown,
        out_dir / "courses.tsv": tsv,
    }
    if args.check:
        stale = []
        for path, expected in outputs.items():
            actual = path.read_text(encoding="utf-8") if path.is_file() else None
            if actual != expected:
                stale.append(path)
        if stale:
            for path in stale:
                print(f"Out of date: {path}", file=sys.stderr)
            return 1
        print("Wishlist is up to date:", json.dumps(summary, ensure_ascii=False))
        return 0

    out_dir.mkdir(parents=True, exist_ok=True)
    for path, content in outputs.items():
        path.write_text(content, encoding="utf-8", newline="\n")
    print("Wrote wishlist:", json.dumps(summary, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
