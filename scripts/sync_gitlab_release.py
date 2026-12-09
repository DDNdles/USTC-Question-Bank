#!/usr/bin/env python3
"""Sync USTC GitLab project description and Release assets via GitLab API v4.

Zero third-party dependencies; streams binary uploads via curl so 200+ MB files never buffer in RAM.
"""

from __future__ import annotations

import argparse
import json
import os
import pathlib
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent


def api_request(
    base_url: str,
    token: str,
    method: str,
    path: str,
    payload: dict | None = None,
) -> tuple[int, dict | list | str]:
    url = f"{base_url.rstrip('/')}/api/v4{path}"
    data = json.dumps(payload, ensure_ascii=False).encode("utf-8") if payload is not None else None
    headers = {"PRIVATE-TOKEN": token}
    if data is not None:
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            raw = resp.read().decode("utf-8", errors="replace")
            return resp.status, json.loads(raw) if raw.strip() else {}
    except urllib.error.HTTPError as exc:
        raw = exc.read().decode("utf-8", errors="replace")
        try:
            parsed = json.loads(raw) if raw.strip() else raw
        except json.JSONDecodeError:
            parsed = raw
        return exc.code, parsed


def curl_upload(url: str, token: str, method: str, file_path: pathlib.Path, *, form_field: str | None = None) -> tuple[int, str]:
    cfg = f'header = "PRIVATE-TOKEN: {token}"\n'
    cmd = ["curl.exe" if os.name == "nt" else "curl", "-sS", "--connect-timeout", "30", "-w", "\nHTTP_CODE:%{http_code}\n", "-K", "-"]
    if form_field:
        cmd.extend(["-X", method, "-F", f"{form_field}=@{file_path}"])
    else:
        cmd.extend(["-X", method, "--upload-file", str(file_path)])
    cmd.append(url)
    p = subprocess.run(cmd, input=cfg, text=True, capture_output=True)
    stdout = p.stdout or ""
    code = 0
    body_lines: list[str] = []
    for ln in stdout.splitlines():
        if ln.startswith("HTTP_CODE:"):
            try:
                code = int(ln.split(":", 1)[1].strip())
            except ValueError:
                pass
        else:
            body_lines.append(ln)
    if p.returncode != 0:
        print(f"curl failed ({p.returncode}) for {file_path.name}: {p.stderr}", file=sys.stderr)
    return code, "\n".join(body_lines)


def upload_asset_with_fallback(
    base_url: str,
    project_enc: str,
    project_path: str,
    token: str,
    tag: str,
    file_path: pathlib.Path,
    github_release_url: str,
) -> dict[str, str]:
    name = file_path.name
    # 1. Preferred: GitLab Generic Package Registry
    pkg_ver = tag.lstrip("v") or "0.0.0"
    pkg_url = (
        f"{base_url.rstrip('/')}/api/v4/projects/{project_enc}/packages/generic/"
        f"ustc-question-bank/{urllib.parse.quote(pkg_ver, safe='')}/{urllib.parse.quote(name, safe='')}"
    )
    code, _ = curl_upload(pkg_url, token, "PUT", file_path)
    if code in (200, 201):
        print(f"Uploaded {name} to GitLab Generic Package Registry")
        return {"name": name, "url": pkg_url, "link_type": "package"}

    # 2. Fallback: GitLab Project Markdown Uploads
    up_url = f"{base_url.rstrip('/')}/api/v4/projects/{project_enc}/uploads"
    code2, body2 = curl_upload(up_url, token, "POST", file_path, form_field="file")
    if code2 in (200, 201):
        try:
            full_path = json.loads(body2).get("full_path")
            if full_path:
                full_url = f"{base_url.rstrip('/')}{full_path}"
                print(f"Uploaded {name} to GitLab Project Uploads")
                return {"name": name, "url": full_url, "link_type": "other"}
        except json.JSONDecodeError:
            pass

    # 3. Final fallback: link directly to GitHub Release asset so GitLab Release always has valid links
    print(f"::warning::GitLab upload for {name} returned package={code}, upload={code2}; linking GitHub Release asset.")
    gh_asset_url = f"{github_release_url.rstrip('/')}/releases/download/{tag}/{name}"
    return {"name": f"{name} (GitHub mirror)", "url": gh_asset_url, "link_type": "other"}


def main() -> int:
    parser = argparse.ArgumentParser(description="Sync GitLab project description and Release assets.")
    parser.add_argument("--gitlab-url", default="https://git.ustc.edu.cn")
    parser.add_argument("--project-path", default="zzl_stella05/USTC-Question-Bank")
    parser.add_argument("--tag", default="")
    parser.add_argument("--assets-dir", default="")
    parser.add_argument("--notes-file", default="")
    parser.add_argument("--github-repo-url", default="https://github.com/DDNdles/USTC-Question-Bank")
    args = parser.parse_args()

    token = os.environ.get("USTC_GITLAB_TOKEN", "").strip()
    if not token:
        print("USTC_GITLAB_TOKEN not set; skipping GitLab API sync.")
        return 0

    manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    courses_n = int(manifest["stats"]["courses"])
    questions_n = int(manifest["stats"]["questions"])
    description = (
        "中国科学技术大学本科课程结构化题库底座（USTC Question Bank）："
        f"Markdown + LaTeX 题干与分步解析、知识点树与可信分级（{courses_n} courses, {questions_n:,} questions）"
    )

    project_enc = urllib.parse.quote(args.project_path, safe="")
    status, resp = api_request(
        args.gitlab_url, token, "PUT", f"/projects/{project_enc}", {"description": description}
    )
    if status in (200, 201):
        print(f"Updated GitLab description -> {description}")
    else:
        print(
            f"::warning::GitLab description update returned HTTP {status} ({resp}); "
            "ensure USTC_GITLAB_TOKEN has 'api' scope if API sync is desired."
        )
        return 0

    tag = args.tag.strip()
    if not tag:
        return 0

    notes = ""
    if args.notes_file and pathlib.Path(args.notes_file).is_file():
        notes = pathlib.Path(args.notes_file).read_text(encoding="utf-8")
    else:
        notes = (
            f"## Release {tag}\n\n"
            f"- 全库总计：**{courses_n} 门课程、{questions_n:,} 道题目**\n"
            f"- 镜像同步自 GitHub：`{args.github_repo_url}/releases/tag/{tag}`\n"
        )

    links: list[dict[str, str]] = []
    if args.assets_dir and pathlib.Path(args.assets_dir).is_dir():
        for fp in sorted(pathlib.Path(args.assets_dir).iterdir()):
            if fp.is_file() and (
                fp.name.endswith((".sqlite", ".txt", ".whl", ".tar.gz"))
            ):
                links.append(
                    upload_asset_with_fallback(
                        args.gitlab_url,
                        project_enc,
                        args.project_path,
                        token,
                        tag,
                        fp,
                        args.github_repo_url,
                    )
                )

    rel_path = f"/projects/{project_enc}/releases"
    rel_tag_path = f"{rel_path}/{urllib.parse.quote(tag, safe='')}"
    rel_name = f"{tag} ({courses_n} courses, {questions_n:,} questions)"

    get_status, existing_rel = api_request(args.gitlab_url, token, "GET", rel_tag_path)
    if get_status == 200 and isinstance(existing_rel, dict):
        up_status, up_resp = api_request(
            args.gitlab_url,
            token,
            "PUT",
            rel_tag_path,
            {"name": rel_name, "description": notes},
        )
        print(f"Updated GitLab Release {tag}: HTTP {up_status}")
        existing_urls = {
            lk.get("url")
            for lk in ((existing_rel.get("assets") or {}).get("links") or [])
            if isinstance(lk, dict)
        }
        for lk in links:
            if lk["url"] not in existing_urls:
                api_request(args.gitlab_url, token, "POST", f"{rel_tag_path}/assets/links", lk)
    else:
        payload = {
            "name": rel_name,
            "tag_name": tag,
            "description": notes,
            "assets": {"links": links},
        }
        cr_status, cr_resp = api_request(args.gitlab_url, token, "POST", rel_path, payload)
        if cr_status in (200, 201):
            print(f"Created GitLab Release {tag} with {len(links)} asset link(s)")
        else:
            print(f"::warning::Failed to create GitLab Release {tag}: HTTP {cr_status} ({cr_resp})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
