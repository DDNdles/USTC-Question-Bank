# AGENTS.md — 题库贡献与自动化

本文件面向外部贡献者与 AI Coding Agent，说明在本仓库提交 PR 或处理题库改动时必须遵守的数据规范与自动化工作流。

## 一句话补题

> 给 `001046` 数值分析补题。

看到这类请求就开始查找和录入，不要只返回资料链接或要求用户预先列出题源、年份、题数和 OCR 工具。用户指定的范围优先；没指定时，从一套题面清楚、有出处、尚未入库的往年卷开始，优先选择有可靠解答的一套；没有合适试卷再找课程作业或有明确题面的讲义习题，不把它们冒充真题。若一门课找不到可靠题源，说明具体缺什么，多课程任务继续做其余课程。

1. **确定课号并查重。** 先看 `manifest.json` 与现有 `courses/<课号>/` 的 `meta.json`、题目和来源批次。旧课号只有在课程记录或来源明确对应时才合并。同名不同层次或无法确定课号时才问用户。比对年份、学期、卷别、题号和题面，避免把同一试卷、镜像或答案附件重复计入。
2. **只从也西书架选题源。** 按需读[课程索引](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/index.json)，已有准确课号可直接读单课 JSON：在 `https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/` 后加 `encodeURIComponent(encodeURIComponent(课号) + '.json')`。先找试题与解析，再查作业和讲义；沿条目的 `locations` 打开对应原页或文件，确认题面、答案、课程与年份。书架是索引，不是试卷原件，也不授予转载许可。需登录时，在用户授权的浏览器会话里从原帖正常访问；若未登录、缺权限或需验证，请用户在原站处理或提供有权访问的原件，不把附件标题当作看过正文。自行发现但尚未被书架索引的来源（包括用户给的链接），先[向也西书架推荐原始链接](https://github.com/TwinJades/USTC_Study_Materials_Navigation/issues/new?template=suggest-source.yml)，等索引发布后再用于 Bank；待审 Issue 不算已收录。
3. **录题与补解分开。** 可提取的 PDF 先读文字层，再对照卷面看公式和配图；扫描件走 OCR 或逐页读图。`source.ref` 写清卷名与原题号，`source.url` 优先填可核对的原出处，`source.rights` 和 `NOTICE.md` 如实记录。保留回忆版身份；缺图、缺关键数值或只有考点的不补猜、不当完整题入库。已有官方答案标 `official`，已有非官方书面解答标 `community`；没有可靠答案时独立求解，写最终答案和分步解析，标 `answer.origin: "ai"`。若只有标答，保留标答来源，在 `answer.origin_detail` 说明分步解析另行推导。逐题对照原材料，能用代入、边界例或独立计算复核答案的就复核。`answer.origin` 不证明题干来源，也不能代替 `source`。能访问不等于能转载；仅在有许可或其他明确依据时复制第三方内容。
4. **按现有格式入库。** 已有课复用知识点树，补写 `questions.jsonl` 和 `meta.json` 的批次及说明；新课参考 `schema/` 和相近课程，写 `meta.json`、`taxonomy.json` 和 `questions.jsonl`，有图再建 `assets/`。一个稳定题目 ID 对应一个可作答题目，每行一个 UTF-8 JSON 对象，不手改生成统计、不建空课程。无独立题面的实验报告不当题目；原创练习需另有明确要求，不拿它填真题缺口。
5. **验证并交付。** 跑下方检查，报告录入题数、来源、AI 补解数量、跳过项与原因。用户明确要求提 PR 时，把通过检查的变更提交到 fork 分支并向上游 `main` 开 Draft PR，附各批次的出处和验证结果。首次外部 PR 的 CI 若待维护者批准，如实报告；不擅自发版或合并。没要求发布就保留本地变更。

## 仓库约定与红线

- **禁止提交原始扫描件与大体积二进制文件**：严禁提交 `.pdf`、`.jpg`、`.jpeg`、`.sqlite`、`.zip`、`.rar`。
- **题图资产**：仅允许放在 `courses/<course_code>/assets/`（`.svg` 首选、`.webp`、`.png`，单图 `<= 500 KB`），且必须在题目 `figures` 中声明；CI 会拦截孤儿图或超限图。
- **题目 ID**：必须以 `<course_code>-` 开头且全局唯一，仅允许 `[A-Za-z0-9._-]`。
- **元数据与校验和**：不要手工计算或硬改 SHA-256；修改 `courses/` 后请统一运行同步脚本。

## 提交前检查

在仓库根目录运行（Python ≥ 3.10，无需先安装题库包）：

```bash
python scripts/sync_bank.py --update-readme
python scripts/validate.py
python scripts/sync_bank.py --check --update-readme
python -m unittest discover -s tests -v
python scripts/build_sqlite.py -o dist/ustc-question-bank.sqlite
```

补录题目和新增课程都要更新 README 统计；同步脚本不替代来源署名。校验通过不代表题面和解析正确，仍须对照原材料复核。

## 仓库自动化工作流（`.github/workflows/`）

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
