# AGENT.md — PR & Automation Workflow Guide

本文件面向外部贡献者与 AI Coding Agent，说明在本仓库提交 PR 或处理题库改动时必须遵守的数据规范与自动化工作流。

## 1. 仓库约定与红线

- **禁止提交原始扫描件与大体积二进制文件**：严禁提交 `.pdf`、`.jpg`、`.jpeg`、`.sqlite`、`.zip`、`.rar`。
- **题图资产**：仅允许放在 `courses/<course_code>/assets/`（`.svg` 首选、`.webp`、`.png`，单图 `<= 500 KB`），且必须在题目 `figures` 中声明；CI 会拦截孤儿图或超限图。
- **题目 ID**：必须以 `<course_code>-` 开头且全局唯一，仅允许 `[A-Za-z0-9._-]`。
- **元数据与校验和**：不要手工计算或硬改 SHA-256；修改 `courses/` 后请统一运行同步脚本。

## 2. 修改题库后的标准本地流程

在提交 PR 前，依次运行以下 3 条命令（前两项均为纯 Python 标准库，无第三方依赖）：

```bash
python scripts/sync_bank.py        # 同步各科 meta.json 统计、batch 计数与 manifest.json SHA-256
python scripts/validate.py         # 全库 Schema、知识点引用、图床资产与校验和检查
python -m unittest discover -s tests -v
```

> 若本次 PR 为新增课程，请顺带使用 `python scripts/sync_bank.py --update-readme` 更新 `README.md` 统计表，并在 `NOTICE.md` 补齐第三方来源署名。

## 3. 仓库自动化工作流（`.github/workflows/`）

1. **PR 检验（`ci.yml` + `pr-comment.yml`）**
   - 对 `main` 与所有 PR 自动执行 `validate.py`、`sync_bank.py --check`、`unittest` 及 SQLite FTS5 构建冒烟测试。
   - 自动在 PR 下发表/更新变更摘要评论（涉及课程、增删题数与 `origin`/`quarantined` 变化、配图改动、是否遗漏 `sync_bank.py` 同步、敏感脚本改动提示），并按需添加提示标签。
2. **全自动发版与 Hero 刷新（`release.yml`）**
   - 通过 GitHub Actions `workflow_dispatch`（输入 `patch`/`minor`/`major` 或指定版本号）全自动执行：`sync_bank.py --update-readme` → `scripts/render_hero.py` 重绘 `.github/assets/hero*.svg` → 校验与单测 → 提交并推送 `vX.Y.Z` tag → 构建 `ustc-question-bank.sqlite`、`SHA256SUMS.txt` 与 Python 分发包发布 GitHub Release → 更新仓库简介 → 联动触发 GitLab 镜像同步。
   - 手动推送 `v*` tag 时也会自动触发构建与发版。
3. **USTC GitLab 全量镜像同步（`mirror-ustc-gitlab.yml`）**
   - 推送 `main` / `v*` tag 或由 `release.yml` 联动调用时，同步推送分支与标签至 `git.ustc.edu.cn`，同步更新 GitLab 项目简介，并将构建产物与 Release 说明同步挂载到 GitLab Release。
4. **Issue 勘误核验与自动隔离（`errata-quarantine.yml`）**
   - 提交或编辑 `[勘误]` Issue 时，Bot 自动只读核验 `题目 ID` 是否存在、所属课程与当前隔离状态并回复。
   - 经维护者复核后，给 Issue 打上 `confirm-quarantine` 标签或在评论发送 `/quarantine`（支持可选 `/quarantine <ID>`），Bot 将自动置 `quality.quarantined = true`、写入 `[Issue #N]` 说明、运行 `sync_bank.py` 重算哈希、通过校验后自动创建带 `Closes #N` 的 PR。
