# AGENTS.md — 题库贡献与自动化

本文件面向外部贡献者与 AI Coding Agent，说明在本仓库提交 PR 或处理题库改动时必须遵守的数据规范与自动化工作流。

## 一句话补题

> 给 `001046` 数值分析补题。

看到这类请求就开始查找和录入，不要只返回资料链接或要求用户预先列出题源、年份、题数和 OCR 工具。用户指定的范围优先；没指定时，从一套题面清楚、有出处、尚未入库的往年卷开始，优先选择有可靠解答的一套；没有合适试卷再找课程作业或有明确题面的讲义习题，不把它们冒充真题。若一门课找不到可靠题源，说明具体缺什么，多课程任务继续做剩余课程。需要挑选尚未入库的候选课时，可先看 [课程许愿清单](docs/course-wishlist/README.md)（按书架材料分层，已排除上一批 `skipped` / `blocked` 课程与确认别名）。

### 协作架构：主对话协调 + 多 Subagent 执行与核查

- **默认拆分机制**：主对话（协调者）默认**不直接接触原始题目正文或逐题录入**，只负责确定课号、查重盘点、拆分题源/批次任务、并行调度多个 subagent，以及汇总结果、运行同步与校验脚本并交付。
- **分工与隔离**：逐页读卷、题目转写、答案求解与逐页自查在各 subagent 的独立上下文中完成；录题 subagent 与核查 subagent 分开或交叉复核，最后再由主对话做全局校验与提交。
- **环境兜底**：若当前运行环境不支持创建 subagent，则在单会话内按同样分批方式将“录入/求解”与“独立复核”分步执行。

### 执行步骤

1. **确定课号并查重。** 先看 `manifest.json` 与现有 `courses/<课号>/` 的 `meta.json`、题目和来源批次。旧课号只有在课程记录或来源明确对应时才合并。同名不同层次或无法确定课号时才问用户。比对年份、学期、卷别、题号和题面，避免把同一试卷、镜像或答案附件重复计入。
2. **只从也西书架选题源。** 按需读[课程索引](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/index.json)，已有准确课号可直接读单课 JSON：在 `https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/` 后加 `encodeURIComponent(encodeURIComponent(课号) + '.json')`。先找试题与解析，再查作业和讲义；沿条目的 `locations` 打开对应原页或文件，确认题面、答案、课程与年份。书架是索引，不是试卷原件，也不授予转载许可。评课社区附件、校内网盘等需要登录的来源，默认直接通过已登录的浏览器会话从原帖访问并获取文件，无需用户手动操作或转发；仅在找不到已登录的浏览器会话、缺权限或触发验证时，再返回请用户兜底处理或提供原件，不把附件标题当作看过正文。自行发现但尚未被书架索引的来源（包括用户给的链接），先[向也西书架推荐原始链接](https://github.com/TwinJades/USTC_Study_Materials_Navigation/issues/new?template=suggest-source.yml)，等索引发布后再用于 Bank；待审 Issue 不算已收录。
3. **录题、补解与扫描件自查登记。**
   - **文本与扫描件读取**：可提取的 PDF 先读文字层，再对照卷面看公式和配图；扫描件可走 OCR，也可由 AI 直接逐页看图识别。`source.ref` 写清卷名与原题号，`source.url` 优先填可核对的原出处，`source.rights` 和 `NOTICE.md` 如实记录。保留回忆版身份；缺图、缺关键数值或只有考点的不补猜、不当完整题入库。
   - **扫描图直读自查与登记**：由 AI 直接看图录入的扫描件，录完后必须先由 AI（优先由独立核查 subagent）逐页对照扫描图自查一遍题干、公式、符号、数值、配图与答案；自查后再按现有字段登记，方便后续人工或其他模型二次复核——在 `courses/<课号>/meta.json` 的 `known_notes` 中注明对应批次为「扫描图直读，已自查，待人工复查」，并对含手写、模糊字迹或复杂公式/版面的题目设置较低的 `quality.confidence`（如 `0.7`–`0.8`），在 `quality.note` 中统一标注 `扫描图直读，待复查`（保持 `quarantined: false`，不要把可作答的待复查题设为隔离）。
   - **答案与独立复核**：已有官方答案标 `official`，已有非官方书面解答标 `community`；没有可靠答案时独立求解，写最终答案和分步解析，标 `answer.origin: "ai"`。若只有标答，保留标答来源，在 `answer.origin_detail` 说明分步解析另行推导。逐题对照原材料，能用代入、边界例或独立计算复核答案的就复核。`answer.origin` 不证明题干来源，也不能代替 `source`。
   - **版权与来源分级**：有明确开放许可（如 MIT、CC）的资料，按许可要求保留署名与说明后收录；无明确许可证的校内公开往年真题、作业与讲义，按本仓库结构化题库规范录入或独立重述题意与独立推导（严禁提交原始扫描 PDF、整本教材原文或未经整理的整页复制），如实标注 `source.rights` 并在 `NOTICE.md` 中完整署名，权利人提出异议时按 `NOTICE.md` 侵删流程处理；若来源明确禁止转载，则仅独立重述并记录依据。
4. **按现有格式与课程名片规范入库。**
   - **已有课与新课**：已有课复用知识点树，补写 `questions.jsonl`、`meta.json` 的批次说明及 `NOTICE.md`；新课对照 `schema/meta.schema.json`、`schema/taxonomy.schema.json`、`schema/question.schema.json` 和相近课程，编写 `meta.json`、`taxonomy.json`、`questions.jsonl` 并补充 `NOTICE.md`，有图再建 `assets/`。一个稳定题目 ID 对应一个可作答题目，每行一个 UTF-8 JSON 对象，不手改生成统计、不建空课程。无独立题面的实验报告不当题目；原创练习需另有明确要求，不拿它填真题缺口。
   - **选择题答案格式**：单选题（`single`）的 `answer.md` 仅填单个选项大写字母（如 `A`），多选题（`multi`）仅填选项字母组合（如 `ACD`），不要附带“选 A”或选项正文。
   - **课程名片（`meta.json`）官方查询来源**：新增课程填写 `meta.json` 时，`category` 仅允许 `common`（公共课）或 `professional`（专业课），不要凭猜测编写中英文课名与开课学院，优先从以下公开免登录入口查询核对：
     - **中科大官方课程目录**（[catalog.ustc.edu.cn/catalog](https://catalog.ustc.edu.cn/catalog) / [plan](https://catalog.ustc.edu.cn/plan)）：`GET https://catalog.ustc.edu.cn/api/teach/course/search?keyword=<课号或课名>` 返回官方 `number`（课号）、`name`（中文名）、`ename`（英文名）、`dept`（开课学院）；`POST https://catalog.ustc.edu.cn/api/teach/course/infos`（请求体 `{"codes": ["<课号>"]}`）可查课程简介、教学大纲与参考教材。
     - **也西书架单课 JSON**：`data/agent/courses/<课号>.json` 中的 `kind` 字段可直接对照 `meta.json` 的 `category`（`common` / `professional`）。
5. **验证并交付。** 跑下方检查，报告录入题数、来源、AI 补解数量、跳过项与原因。用户明确要求提 PR 时，先同步上游最新 `main` 并从其切出独立分支，再把通过检查的变更提交到 fork 分支并向上游 `main` 开 Draft PR，附各批次的出处和验证结果。首次外部 PR 的 CI 若待维护者批准，如实报告；不擅自发版或合并。没要求发布就保留本地变更。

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

## 批量补题质量抽检规范（三票盲判与四格表）

适用于一次批量补录完成后对录入质量的抽样验收；小规模单课补题也应保留同等核查记录。

1. **主指标与样本量**：质量验收主指标为**精确率 PPV = TP/(TP+FP)**，目标 **PPV ≥ 98%、置信水平 95%**；准确率、召回率、特异度仅作辅助指标，不得用准确率替代主指标。精确率抽样应针对**预测正例题项**（被合议/系统判为正例的题项）：零假阳性时单侧 95% 置信下界为 $0.05^{1/m}$，需 $m\ge\lceil\ln0.05/\ln0.98\rceil=149$ 个预测正例全对才使下界 ≥98%；双侧 95% 下界为 $0.025^{1/m}$，需 $m\ge\lceil\ln0.025/\ln0.98\rceil=183$。建议默认抽取 **183 个预测正例题项**（同时满足单侧/双侧 95% 下界 ≥98%）；若仅采用单侧 95% 口径，最低 149 个。出现假阳性时用 Clopper–Pearson 下界重算。该标准取代早期总体错误率/准确率抽样公式。
2. **抽样单位与负例**：主精确率抽样只抽预测正例题项；如需同时报告四格表/召回率/特异度，正例与负例必须统一为**题项级**单位：正例=已录题目，负例=author 处理资源时逐条登记的“明确排除的题项”（缺图、缺数值、只有答案、重复等）；不得用整份资源摘要或整个资源代替负例题项。负例清单写入 ledger（如 `resources[i].rejected_items` 或独立 `negatives/<code>.jsonl`），由 verifier 核对完整性。全池辅助抽样采用无放回简单随机抽样（不按正负例分层）。历史批次若无法统一单位或未按预测正例抽足，只能明确标注为“混合单位/历史口径操作性抽检（legacy）”，不作为本规范验收依据。
3. **盲判**：由 **3 个独立 subagent** 使用 **3 个互不相同的模型**分别盲判每个样本是否属于“题面完整、可独立作答、录入内容与来源一致且答案正确”（正例），或“应跳过/不应录入/录入有误”（负例）；这 3 个模型必须全部不同于该批/该课程 author 与 verifier 使用过的模型，并在报告中记录每票实际模型 ID。投票者不查看彼此结果与最终标签；每项以多数票形成合议结果，**合议结果即标准结果（最终质量判定）**，不得降级为待验证预测；保留三票明细与分歧。抽取时记录随机种子与抽样框；如需防事后挑种子，应事先公开承诺随机种子或使用外部随机源。
4. **四格表**：以三模型合议的标准结果为对照基准，与待评估口径（如初轮录入判定或自动化结果）比较，统计并报告：
   - 真阳性 TP：合议标准为正，待评估口径判正；
   - 假阳性 FP：合议标准为负，待评估口径判正；
   - 真阴性 TN：合议标准为负，待评估口径判负；
   - 假阴性 FN：合议标准为正，待评估口径判负。
   报告须以**精确率 PPV** 为主指标，准确率/召回率/特异度作辅助，给出样本量公式与代入结果、抽样清单、三票明细与各票模型 ID、四格表及 PPV 的置信区间；分母为零时写“不适用”。若报告沿用“ledger/verifier 为真值、合议为预测”的旧口径，必须标注为历史口径，不能作为新规范的标准结果。
5. **报告位置与入口**：抽检报告放入 `docs/` 下对应批次目录（例如 `docs/<batch-report>/`），包含四格表与原始投票；批次交付说明、PR 描述和 `docs/intake-orchestration-skill/SKILL.md` 应给出对应入口链接。抽检发现错误时先修复并重新核查，再更新报告，不追改投票记录。

协作层流程（author 复用、verifier 全新实例、修复复核分级、大课拆分 verifier、频繁 git commit 检查点）见 [docs/intake-orchestration-skill/SKILL.md](docs/intake-orchestration-skill/SKILL.md)，与本节及上文数据规范互补。
