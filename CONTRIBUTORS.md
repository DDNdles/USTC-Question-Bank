# Contributors

本文件登记本批题库补录的贡献者 ID；历史贡献见 git history 与 GitHub contributors。

## 标准化工业流水线

本批已沉淀并验证了一套标准化工业流水线，用于将书架资料稳定转化为可审计、可回档、可复用的结构化题库：

1. **输入固定**：候选课程/书架资源/官方课程名片缓存固化，查重后生成队列与逐课 ledger；
2. **切片录入**：author subagent 逐课、按资源切片处理，原始下载、抽取、题目片段、配图与跳过原因实时落盘；
3. **独立复核**：每门课程由全新 verifier 独立对照原件核查；`needs_fix` 回原 author 修复，再由全新 verifier 分级复核，最多三轮；
4. **三模型合议抽检**：主指标为精确率 PPV≥98%、置信度 95%，针对预测正例题项抽样（零假阳性下至少 149 个预测正例，双侧 95% 建议 183 个），三个**互不相同且不同于 author/verifier** 的模型盲判，负例单位与正例统一为题项级，合议结果作为标准结果；
5. **仓库收尾**：主对话统一合并 NOTICE/贡献记录，运行同步、校验、单测与 SQLite 构建，并以频繁 git commit 检查点交付 Draft PR。

流程规范见 [AGENTS.md](AGENTS.md)，可复用编排说明见 [docs/intake-orchestration-skill/SKILL.md](docs/intake-orchestration-skill/SKILL.md)，批次质量报告见 [docs/xinzhi-shelf-intake-report/REPORT.md](docs/xinzhi-shelf-intake-report/REPORT.md)。

| 贡献者 ID | 署名 | 角色 | 关联课程 | 备注 |
| --- | --- | --- | --- | --- |
| author-001362-1 | AI 补题代理（author-001362-1） | 题目编写与录入 | 001362 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-001M06-1 | AI 补题代理（author-001M06-1） | 题目编写与录入 | 001M06 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-002122-1 | AI 补题代理（author-002122-1） | 题目编写与录入 | 002122 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-003024-1 | AI 补题代理（author-003024-1） | 题目编写与录入 | 003024 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-003044-1 | AI 补题代理（author-003044-1） | 题目编写与录入 | 003044 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-003056-1 | AI 补题代理（author-003056-1） | 题目编写与录入 | 003056 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-003056-2 | AI 补题代理（author-003056-2） | 题目编写与录入 | 003056 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-003056-3 | AI 补题代理（author-003056-3） | 题目编写与录入 | 003056 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-003056-4 | AI 补题代理（author-003056-4） | 题目编写与录入 | 003056 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-003142-1 | AI 补题代理（author-003142-1） | 题目编写与录入 | 003142 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-003143-1 | AI 补题代理（author-003143-1） | 题目编写与录入 | 003143 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-003145-1 | AI 补题代理（author-003145-1） | 题目编写与录入 | 003145 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-003151-1 | AI 补题代理（author-003151-1） | 题目编写与录入 | 003151 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-003151-2 | AI 补题代理（author-003151-2） | 题目编写与录入 | 003151 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-003151-3 | AI 补题代理（author-003151-3） | 题目编写与录入 | 003151 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-003151-4 | AI 补题代理（author-003151-4） | 题目编写与录入 | 003151 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-003156-1 | AI 补题代理（author-003156-1） | 题目编写与录入 | 003156 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-003156-2 | AI 补题代理（author-003156-2） | 题目编写与录入 | 003156 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-003156-3 | AI 补题代理（author-003156-3） | 题目编写与录入 | 003156 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-003156-4 | AI 补题代理（author-003156-4） | 题目编写与录入 | 003156 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-003158-1 | AI 补题代理（author-003158-1） | 题目编写与录入 | 003158 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-003158-2 | AI 补题代理（author-003158-2） | 题目编写与录入 | 003158 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-004031-1 | AI 补题代理（author-004031-1） | 题目编写与录入 | 004031 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-004120-1 | AI 补题代理（author-004120-1） | 题目编写与录入 | 004120 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-004139-1 | AI 补题代理（author-004139-1） | 题目编写与录入 | 004139 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-004139-2 | AI 补题代理（author-004139-2） | 题目编写与录入 | 004139 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-004139-3 | AI 补题代理（author-004139-3） | 题目编写与录入 | 004139 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-005101-1 | AI 补题代理（author-005101-1） | 题目编写与录入 | 005101 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-005101-2 | AI 补题代理（author-005101-2） | 题目编写与录入 | 005101 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-005101-3 | AI 补题代理（author-005101-3） | 题目编写与录入 | 005101 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-005101-4 | AI 补题代理（author-005101-4） | 题目编写与录入 | 005101 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-005151-1 | AI 补题代理（author-005151-1） | 题目编写与录入 | 005151 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-005151-2 | AI 补题代理（author-005151-2） | 题目编写与录入 | 005151 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-006204-1 | AI 补题代理（author-006204-1） | 题目编写与录入 | 006204 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-006205-1 | AI 补题代理（author-006205-1） | 题目编写与录入 | 006205 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-006502-1 | AI 补题代理（author-006502-1） | 题目编写与录入 | 006502 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-006502-2 | AI 补题代理（author-006502-2） | 题目编写与录入 | 006502 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-006502-3 | AI 补题代理（author-006502-3） | 题目编写与录入 | 006502 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-007001-1 | AI 补题代理（author-007001-1） | 题目编写与录入 | 007001 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-007001-2 | AI 补题代理（author-007001-2） | 题目编写与录入 | 007001 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-007001-3 | AI 补题代理（author-007001-3） | 题目编写与录入 | 007001 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-007167-1 | AI 补题代理（author-007167-1） | 题目编写与录入 | 007167 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-007185-1 | AI 补题代理（author-007185-1） | 题目编写与录入 | 007185 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-007185-2 | AI 补题代理（author-007185-2） | 题目编写与录入 | 007185 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-007185-3 | AI 补题代理（author-007185-3） | 题目编写与录入 | 007185 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-007185-4 | AI 补题代理（author-007185-4） | 题目编写与录入 | 007185 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-007185-5 | AI 补题代理（author-007185-5） | 题目编写与录入 | 007185 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-007249-1 | AI 补题代理（author-007249-1） | 题目编写与录入 | 007249 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-007277-1 | AI 补题代理（author-007277-1） | 题目编写与录入 | 007277 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-007277-2 | AI 补题代理（author-007277-2） | 题目编写与录入 | 007277 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-007281-1 | AI 补题代理（author-007281-1） | 题目编写与录入 | 007281 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-007281-2 | AI 补题代理（author-007281-2） | 题目编写与录入 | 007281 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-007281-3 | AI 补题代理（author-007281-3） | 题目编写与录入 | 007281 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-007282-1 | AI 补题代理（author-007282-1） | 题目编写与录入 | 007282 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-007286-1 | AI 补题代理（author-007286-1） | 题目编写与录入 | 007286 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-007290-1 | AI 补题代理（author-007290-1） | 题目编写与录入 | 007290 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-007290-2 | AI 补题代理（author-007290-2） | 题目编写与录入 | 007290 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-007314-1 | AI 补题代理（author-007314-1） | 题目编写与录入 | 007314 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-008062-1 | AI 补题代理（author-008062-1） | 题目编写与录入 | 008062 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-008074-1 | AI 补题代理（author-008074-1） | 题目编写与录入 | 008074 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-008074-2 | AI 补题代理（author-008074-2） | 题目编写与录入 | 008074 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-008108-1 | AI 补题代理（author-008108-1） | 题目编写与录入 | 008108 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-008137-1 | AI 补题代理（author-008137-1） | 题目编写与录入 | 008137 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-008137-2 | AI 补题代理（author-008137-2） | 题目编写与录入 | 008137 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-008137-3 | AI 补题代理（author-008137-3） | 题目编写与录入 | 008137 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-008137-4 | AI 补题代理（author-008137-4） | 题目编写与录入 | 008137 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-008137-5 | AI 补题代理（author-008137-5） | 题目编写与录入 | 008137 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-008137-6 | AI 补题代理（author-008137-6） | 题目编写与录入 | 008137 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-008144-1 | AI 补题代理（author-008144-1） | 题目编写与录入 | 008144 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-008144-2 | AI 补题代理（author-008144-2） | 题目编写与录入 | 008144 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-008144-3 | AI 补题代理（author-008144-3） | 题目编写与录入 | 008144 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-008144-4 | AI 补题代理（author-008144-4） | 题目编写与录入 | 008144 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-008144-5 | AI 补题代理（author-008144-5） | 题目编写与录入 | 008144 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-008185-1 | AI 补题代理（author-008185-1） | 题目编写与录入 | 008185 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-008185-2 | AI 补题代理（author-008185-2） | 题目编写与录入 | 008185 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-008185-3 | AI 补题代理（author-008185-3） | 题目编写与录入 | 008185 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-008190-1 | AI 补题代理（author-008190-1） | 题目编写与录入 | 008190 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-008191-1 | AI 补题代理（author-008191-1） | 题目编写与录入 | 008191 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-008191-2 | AI 补题代理（author-008191-2） | 题目编写与录入 | 008191 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-008191-3 | AI 补题代理（author-008191-3） | 题目编写与录入 | 008191 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-008191-4 | AI 补题代理（author-008191-4） | 题目编写与录入 | 008191 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-008191-5 | AI 补题代理（author-008191-5） | 题目编写与录入 | 008191 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-008191-6 | AI 补题代理（author-008191-6） | 题目编写与录入 | 008191 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-008191-7 | AI 补题代理（author-008191-7） | 题目编写与录入 | 008191 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-008191-8 | AI 补题代理（author-008191-8） | 题目编写与录入 | 008191 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-008193-1 | AI 补题代理（author-008193-1） | 题目编写与录入 | 008193 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-008198-1 | AI 补题代理（author-008198-1） | 题目编写与录入 | 008198 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-008508-1 | AI 补题代理（author-008508-1） | 题目编写与录入 | 008508 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-008508-2 | AI 补题代理（author-008508-2） | 题目编写与录入 | 008508 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-008704-1 | AI 补题代理（author-008704-1） | 题目编写与录入 | 008704 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-009103-1 | AI 补题代理（author-009103-1） | 题目编写与录入 | 009103 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-009103-2 | AI 补题代理（author-009103-2） | 题目编写与录入 | 009103 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-009103-3 | AI 补题代理（author-009103-3） | 题目编写与录入 | 009103 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-009171-1 | AI 补题代理（author-009171-1） | 题目编写与录入 | 009171 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-009171-2 | AI 补题代理（author-009171-2） | 题目编写与录入 | 009171 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-009171-3 | AI 补题代理（author-009171-3） | 题目编写与录入 | 009171 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-009171-4 | AI 补题代理（author-009171-4） | 题目编写与录入 | 009171 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-009175-1 | AI 补题代理（author-009175-1） | 题目编写与录入 | 009175 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-009175-2 | AI 补题代理（author-009175-2） | 题目编写与录入 | 009175 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-009175-3 | AI 补题代理（author-009175-3） | 题目编写与录入 | 009175 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-009175-4 | AI 补题代理（author-009175-4） | 题目编写与录入 | 009175 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-010009-1 | AI 补题代理（author-010009-1） | 题目编写与录入 | 010009 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-010009-2 | AI 补题代理（author-010009-2） | 题目编写与录入 | 010009 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-010209-1 | AI 补题代理（author-010209-1） | 题目编写与录入 | 010209 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-010217-1 | AI 补题代理（author-010217-1） | 题目编写与录入 | 010217 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-011044-1 | AI 补题代理（author-011044-1） | 题目编写与录入 | 011044 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-011152-1 | AI 补题代理（author-011152-1） | 题目编写与录入 | 011152 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-011179-1 | AI 补题代理（author-011179-1） | 题目编写与录入 | 011179 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-011179-2 | AI 补题代理（author-011179-2） | 题目编写与录入 | 011179 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-011179-3 | AI 补题代理（author-011179-3） | 题目编写与录入 | 011179 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-011179-4 | AI 补题代理（author-011179-4） | 题目编写与录入 | 011179 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-011187-1 | AI 补题代理（author-011187-1） | 题目编写与录入 | 011187 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-011187-2 | AI 补题代理（author-011187-2） | 题目编写与录入 | 011187 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-011187-3 | AI 补题代理（author-011187-3） | 题目编写与录入 | 011187 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-011703-1 | AI 补题代理（author-011703-1） | 题目编写与录入 | 011703 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-011703-2 | AI 补题代理（author-011703-2） | 题目编写与录入 | 011703 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-011704-1 | AI 补题代理（author-011704-1） | 题目编写与录入 | 011704 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-011704-2 | AI 补题代理（author-011704-2） | 题目编写与录入 | 011704 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-011704-3 | AI 补题代理（author-011704-3） | 题目编写与录入 | 011704 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-011704-4 | AI 补题代理（author-011704-4） | 题目编写与录入 | 011704 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-013149-1 | AI 补题代理（author-013149-1） | 题目编写与录入 | 013149 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-013149-2 | AI 补题代理（author-013149-2） | 题目编写与录入 | 013149 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-013149-3 | AI 补题代理（author-013149-3） | 题目编写与录入 | 013149 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-013X08-1 | AI 补题代理（author-013X08-1） | 题目编写与录入 | 013X08 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-013X08-2 | AI 补题代理（author-013X08-2） | 题目编写与录入 | 013X08 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-013X08-3 | AI 补题代理（author-013X08-3） | 题目编写与录入 | 013X08 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-013X08-4 | AI 补题代理（author-013X08-4） | 题目编写与录入 | 013X08 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-013X08-5 | AI 补题代理（author-013X08-5） | 题目编写与录入 | 013X08 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-013X08-6 | AI 补题代理（author-013X08-6） | 题目编写与录入 | 013X08 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-013X08-7 | AI 补题代理（author-013X08-7） | 题目编写与录入 | 013X08 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-014007-1 | AI 补题代理（author-014007-1） | 题目编写与录入 | 014007 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-014007-2 | AI 补题代理（author-014007-2） | 题目编写与录入 | 014007 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-014007-3 | AI 补题代理（author-014007-3） | 题目编写与录入 | 014007 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-014014-1 | AI 补题代理（author-014014-1） | 题目编写与录入 | 014014 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-014014-2 | AI 补题代理（author-014014-2） | 题目编写与录入 | 014014 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-014014-3 | AI 补题代理（author-014014-3） | 题目编写与录入 | 014014 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-014014-4 | AI 补题代理（author-014014-4） | 题目编写与录入 | 014014 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-014127-1 | AI 补题代理（author-014127-1） | 题目编写与录入 | 014127 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-014127-2 | AI 补题代理（author-014127-2） | 题目编写与录入 | 014127 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-014127-3 | AI 补题代理（author-014127-3） | 题目编写与录入 | 014127 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-014127-4 | AI 补题代理（author-014127-4） | 题目编写与录入 | 014127 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-014145-1 | AI 补题代理（author-014145-1） | 题目编写与录入 | 014145 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-015005-1 | AI 补题代理（author-015005-1） | 题目编写与录入 | 015005 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-015005-2 | AI 补题代理（author-015005-2） | 题目编写与录入 | 015005 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-015005-3 | AI 补题代理（author-015005-3） | 题目编写与录入 | 015005 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-015005-4 | AI 补题代理（author-015005-4） | 题目编写与录入 | 015005 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-015039-1 | AI 补题代理（author-015039-1） | 题目编写与录入 | 015039 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-015039-2 | AI 补题代理（author-015039-2） | 题目编写与录入 | 015039 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-017048-1 | AI 补题代理（author-017048-1） | 题目编写与录入 | 017048 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-017048-2 | AI 补题代理（author-017048-2） | 题目编写与录入 | 017048 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-017123-1 | AI 补题代理（author-017123-1） | 题目编写与录入 | 017123 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-017137-1 | AI 补题代理（author-017137-1） | 题目编写与录入 | 017137 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-017162-1 | AI 补题代理（author-017162-1） | 题目编写与录入 | 017162 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-017162-2 | AI 补题代理（author-017162-2） | 题目编写与录入 | 017162 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-017164-1 | AI 补题代理（author-017164-1） | 题目编写与录入 | 017164 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-017164-2 | AI 补题代理（author-017164-2） | 题目编写与录入 | 017164 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-017164-3 | AI 补题代理（author-017164-3） | 题目编写与录入 | 017164 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-017166-1 | AI 补题代理（author-017166-1） | 题目编写与录入 | 017166 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-017166-2 | AI 补题代理（author-017166-2） | 题目编写与录入 | 017166 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-017166-3 | AI 补题代理（author-017166-3） | 题目编写与录入 | 017166 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-017703-1 | AI 补题代理（author-017703-1） | 题目编写与录入 | 017703 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-017703-2 | AI 补题代理（author-017703-2） | 题目编写与录入 | 017703 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-017703-3 | AI 补题代理（author-017703-3） | 题目编写与录入 | 017703 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-019029-1 | AI 补题代理（author-019029-1） | 题目编写与录入 | 019029 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-019040-1 | AI 补题代理（author-019040-1） | 题目编写与录入 | 019040 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-019060-1 | AI 补题代理（author-019060-1） | 题目编写与录入 | 019060 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-019060-2 | AI 补题代理（author-019060-2） | 题目编写与录入 | 019060 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-019060-3 | AI 补题代理（author-019060-3） | 题目编写与录入 | 019060 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-019060-4 | AI 补题代理（author-019060-4） | 题目编写与录入 | 019060 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-019080-1 | AI 补题代理（author-019080-1） | 题目编写与录入 | 019080 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-019128-1 | AI 补题代理（author-019128-1） | 题目编写与录入 | 019128 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-019128-2 | AI 补题代理（author-019128-2） | 题目编写与录入 | 019128 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-019147-1 | AI 补题代理（author-019147-1） | 题目编写与录入 | 019147 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-019151-1 | AI 补题代理（author-019151-1） | 题目编写与录入 | 019151 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-019167-1 | AI 补题代理（author-019167-1） | 题目编写与录入 | 019167 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-019167-2 | AI 补题代理（author-019167-2） | 题目编写与录入 | 019167 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-019172-1 | AI 补题代理（author-019172-1） | 题目编写与录入 | 019172 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-019172-2 | AI 补题代理（author-019172-2） | 题目编写与录入 | 019172 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-019172-3 | AI 补题代理（author-019172-3） | 题目编写与录入 | 019172 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-019172-4 | AI 补题代理（author-019172-4） | 题目编写与录入 | 019172 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-019173-1 | AI 补题代理（author-019173-1） | 题目编写与录入 | 019173 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-019174-1 | AI 补题代理（author-019174-1） | 题目编写与录入 | 019174 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-019174-2 | AI 补题代理（author-019174-2） | 题目编写与录入 | 019174 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-019174-3 | AI 补题代理（author-019174-3） | 题目编写与录入 | 019174 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-019174-4 | AI 补题代理（author-019174-4） | 题目编写与录入 | 019174 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-019175-1 | AI 补题代理（author-019175-1） | 题目编写与录入 | 019175 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-019175-2 | AI 补题代理（author-019175-2） | 题目编写与录入 | 019175 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-019175-3 | AI 补题代理（author-019175-3） | 题目编写与录入 | 019175 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-019176-1 | AI 补题代理（author-019176-1） | 题目编写与录入 | 019176 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-019176-2 | AI 补题代理（author-019176-2） | 题目编写与录入 | 019176 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-020011-1 | AI 补题代理（author-020011-1） | 题目编写与录入 | 020011 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-022056-1 | AI 补题代理（author-022056-1） | 题目编写与录入 | 022056 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-022095-1 | AI 补题代理（author-022095-1） | 题目编写与录入 | 022095 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-022095-2 | AI 补题代理（author-022095-2） | 题目编写与录入 | 022095 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-022095-3 | AI 补题代理（author-022095-3） | 题目编写与录入 | 022095 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-022095-4 | AI 补题代理（author-022095-4） | 题目编写与录入 | 022095 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-023317-1 | AI 补题代理（author-023317-1） | 题目编写与录入 | 023317 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-023317-2 | AI 补题代理（author-023317-2） | 题目编写与录入 | 023317 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-023317-3 | AI 补题代理（author-023317-3） | 题目编写与录入 | 023317 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-025148-1 | AI 补题代理（author-025148-1） | 题目编写与录入 | 025148 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-033001-1 | AI 补题代理（author-033001-1） | 题目编写与录入 | 033001 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-033002-1 | AI 补题代理（author-033002-1） | 题目编写与录入 | 033002 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-033002-2 | AI 补题代理（author-033002-2） | 题目编写与录入 | 033002 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-038008-1 | AI 补题代理（author-038008-1） | 题目编写与录入 | 038008 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-038011-1 | AI 补题代理（author-038011-1） | 题目编写与录入 | 038011 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-038011-2 | AI 补题代理（author-038011-2） | 题目编写与录入 | 038011 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-203001-1 | AI 补题代理（author-203001-1） | 题目编写与录入 | 203001 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-203001-2 | AI 补题代理（author-203001-2） | 题目编写与录入 | 203001 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-203001-3 | AI 补题代理（author-203001-3） | 题目编写与录入 | 203001 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-203001-4 | AI 补题代理（author-203001-4） | 题目编写与录入 | 203001 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-210004-1 | AI 补题代理（author-210004-1） | 题目编写与录入 | 210004 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-210004-2 | AI 补题代理（author-210004-2） | 题目编写与录入 | 210004 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-210004-3 | AI 补题代理（author-210004-3） | 题目编写与录入 | 210004 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-210008-1 | AI 补题代理（author-210008-1） | 题目编写与录入 | 210008 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-210008-2 | AI 补题代理（author-210008-2） | 题目编写与录入 | 210008 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-210031-1 | AI 补题代理（author-210031-1） | 题目编写与录入 | 210031 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-210031-2 | AI 补题代理（author-210031-2） | 题目编写与录入 | 210031 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-210060-1 | AI 补题代理（author-210060-1） | 题目编写与录入 | 210060 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-210060-2 | AI 补题代理（author-210060-2） | 题目编写与录入 | 210060 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-210060-3 | AI 补题代理（author-210060-3） | 题目编写与录入 | 210060 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-210060-4 | AI 补题代理（author-210060-4） | 题目编写与录入 | 210060 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-210067-1 | AI 补题代理（author-210067-1） | 题目编写与录入 | 210067 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-210072-1 | AI 补题代理（author-210072-1） | 题目编写与录入 | 210072 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-210073-1 | AI 补题代理（author-210073-1） | 题目编写与录入 | 210073 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-210074-1 | AI 补题代理（author-210074-1） | 题目编写与录入 | 210074 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-210075-1 | AI 补题代理（author-210075-1） | 题目编写与录入 | 210075 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-210077-1 | AI 补题代理（author-210077-1） | 题目编写与录入 | 210077 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-210077-2 | AI 补题代理（author-210077-2） | 题目编写与录入 | 210077 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-210078-1 | AI 补题代理（author-210078-1） | 题目编写与录入 | 210078 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-210078-2 | AI 补题代理（author-210078-2） | 题目编写与录入 | 210078 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-210078-3 | AI 补题代理（author-210078-3） | 题目编写与录入 | 210078 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-210078-4 | AI 补题代理（author-210078-4） | 题目编写与录入 | 210078 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-210503-1 | AI 补题代理（author-210503-1） | 题目编写与录入 | 210503 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-210503-2 | AI 补题代理（author-210503-2） | 题目编写与录入 | 210503 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-210503-3 | AI 补题代理（author-210503-3） | 题目编写与录入 | 210503 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-210514-1 | AI 补题代理（author-210514-1） | 题目编写与录入 | 210514 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-210514-2 | AI 补题代理（author-210514-2） | 题目编写与录入 | 210514 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-210703-1 | AI 补题代理（author-210703-1） | 题目编写与录入 | 210703 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-210706-1 | AI 补题代理（author-210706-1） | 题目编写与录入 | 210706 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-210708-1 | AI 补题代理（author-210708-1） | 题目编写与录入 | 210708 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-210708-2 | AI 补题代理（author-210708-2） | 题目编写与录入 | 210708 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-210716-1 | AI 补题代理（author-210716-1） | 题目编写与录入 | 210716 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-219001-1 | AI 补题代理（author-219001-1） | 题目编写与录入 | 219001 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-219001-2 | AI 补题代理（author-219001-2） | 题目编写与录入 | 219001 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-219001-3 | AI 补题代理（author-219001-3） | 题目编写与录入 | 219001 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-219005-1 | AI 补题代理（author-219005-1） | 题目编写与录入 | 219005 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-219006-1 | AI 补题代理（author-219006-1） | 题目编写与录入 | 219006 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-221001-1 | AI 补题代理（author-221001-1） | 题目编写与录入 | 221001 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-AI1001A-1 | AI 补题代理（author-AI1001A-1） | 题目编写与录入 | AI1001A | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-AI1001B-1 | AI 补题代理（author-AI1001B-1） | 题目编写与录入 | AI1001B | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-AI1001B-2 | AI 补题代理（author-AI1001B-2） | 题目编写与录入 | AI1001B | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-AI1001B-3 | AI 补题代理（author-AI1001B-3） | 题目编写与录入 | AI1001B | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-AI2001A-1 | AI 补题代理（author-AI2001A-1） | 题目编写与录入 | AI2001A | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-AI2001A-2 | AI 补题代理（author-AI2001A-2） | 题目编写与录入 | AI2001A | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-AI2001A-3 | AI 补题代理（author-AI2001A-3） | 题目编写与录入 | AI2001A | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-AI2001A-4 | AI 补题代理（author-AI2001A-4） | 题目编写与录入 | AI2001A | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-AI2001B-1 | AI 补题代理（author-AI2001B-1） | 题目编写与录入 | AI2001B | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-AI2001B-2 | AI 补题代理（author-AI2001B-2） | 题目编写与录入 | AI2001B | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-AI3003-1 | AI 补题代理（author-AI3003-1） | 题目编写与录入 | AI3003 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-ASTRON1501-1 | AI 补题代理（author-ASTRON1501-1） | 题目编写与录入 | ASTRON1501 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-ASTRON1501-2 | AI 补题代理（author-ASTRON1501-2） | 题目编写与录入 | ASTRON1501 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-BADM2003-1 | AI 补题代理（author-BADM2003-1） | 题目编写与录入 | BADM2003 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-BIO1501-1 | AI 补题代理（author-BIO1501-1） | 题目编写与录入 | BIO1501 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-BIO1502-1 | AI 补题代理（author-BIO1502-1） | 题目编写与录入 | BIO1502 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-BIO1504G-1 | AI 补题代理（author-BIO1504G-1） | 题目编写与录入 | BIO1504G | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-BIO1505G-1 | AI 补题代理（author-BIO1505G-1） | 题目编写与录入 | BIO1505G | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-BIO1506G-1 | AI 补题代理（author-BIO1506G-1） | 题目编写与录入 | BIO1506G | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-BIO1510-1 | AI 补题代理（author-BIO1510-1） | 题目编写与录入 | BIO1510 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-BIO2701-1 | AI 补题代理（author-BIO2701-1） | 题目编写与录入 | BIO2701 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-BIO3001-1 | AI 补题代理（author-BIO3001-1） | 题目编写与录入 | BIO3001 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-BIO3002-1 | AI 补题代理（author-BIO3002-1） | 题目编写与录入 | BIO3002 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-BIO3004-1 | AI 补题代理（author-BIO3004-1） | 题目编写与录入 | BIO3004 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-BIO3005-1 | AI 补题代理（author-BIO3005-1） | 题目编写与录入 | BIO3005 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-BIO3701-1 | AI 补题代理（author-BIO3701-1） | 题目编写与录入 | BIO3701 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-BIO3701-2 | AI 补题代理（author-BIO3701-2） | 题目编写与录入 | BIO3701 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-CHEM1501-1 | AI 补题代理（author-CHEM1501-1） | 题目编写与录入 | CHEM1501 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-CHEM3002-1 | AI 补题代理（author-CHEM3002-1） | 题目编写与录入 | CHEM3002 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-CHEM3003-1 | AI 补题代理（author-CHEM3003-1） | 题目编写与录入 | CHEM3003 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-CHEM4004-1 | AI 补题代理（author-CHEM4004-1） | 题目编写与录入 | CHEM4004 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-CHEM4004-2 | AI 补题代理（author-CHEM4004-2） | 题目编写与录入 | CHEM4004 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-CHEM4004-3 | AI 补题代理（author-CHEM4004-3） | 题目编写与录入 | CHEM4004 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-CHEM4004-4 | AI 补题代理（author-CHEM4004-4） | 题目编写与录入 | CHEM4004 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-CS1502-1 | AI 补题代理（author-CS1502-1） | 题目编写与录入 | CS1502 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-CS1505-1 | AI 补题代理（author-CS1505-1） | 题目编写与录入 | CS1505 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-CS1507-1 | AI 补题代理（author-CS1507-1） | 题目编写与录入 | CS1507 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-CS1507-2 | AI 补题代理（author-CS1507-2） | 题目编写与录入 | CS1507 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-CS1514-1 | AI 补题代理（author-CS1514-1） | 题目编写与录入 | CS1514 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-CS1515-1 | AI 补题代理（author-CS1515-1） | 题目编写与录入 | CS1515 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-CS2003-1 | AI 补题代理（author-CS2003-1） | 题目编写与录入 | CS2003 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-CS2502B-1 | AI 补题代理（author-CS2502B-1） | 题目编写与录入 | CS2502B | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-CS2502B-2 | AI 补题代理（author-CS2502B-2） | 题目编写与录入 | CS2502B | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-CS2502B-3 | AI 补题代理（author-CS2502B-3） | 题目编写与录入 | CS2502B | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-CS2701-1 | AI 补题代理（author-CS2701-1） | 题目编写与录入 | CS2701 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-CS3001H-1 | AI 补题代理（author-CS3001H-1） | 题目编写与录入 | CS3001H | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-CS3001H-2 | AI 补题代理（author-CS3001H-2） | 题目编写与录入 | CS3001H | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-CS3701-1 | AI 补题代理（author-CS3701-1） | 题目编写与录入 | CS3701 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-CS4001-1 | AI 补题代理（author-CS4001-1） | 题目编写与录入 | CS4001 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-CS4001-2 | AI 补题代理（author-CS4001-2） | 题目编写与录入 | CS4001 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-CS4004-1 | AI 补题代理（author-CS4004-1） | 题目编写与录入 | CS4004 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-CS4005-1 | AI 补题代理（author-CS4005-1） | 题目编写与录入 | CS4005 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-CS4009-1 | AI 补题代理（author-CS4009-1） | 题目编写与录入 | CS4009 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-CS4027-1 | AI 补题代理（author-CS4027-1） | 题目编写与录入 | CS4027 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-CS4033-1 | AI 补题代理（author-CS4033-1） | 题目编写与录入 | CS4033 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-EE1501-1 | AI 补题代理（author-EE1501-1） | 题目编写与录入 | EE1501 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-EE1506-1 | AI 补题代理（author-EE1506-1） | 题目编写与录入 | EE1506 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-EE1508-1 | AI 补题代理（author-EE1508-1） | 题目编写与录入 | EE1508 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-EE1508-2 | AI 补题代理（author-EE1508-2） | 题目编写与录入 | EE1508 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-EE1508-3 | AI 补题代理（author-EE1508-3） | 题目编写与录入 | EE1508 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-EE1513-1 | AI 补题代理（author-EE1513-1） | 题目编写与录入 | EE1513 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-EE2004-1 | AI 补题代理（author-EE2004-1） | 题目编写与录入 | EE2004 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-EE2004-2 | AI 补题代理（author-EE2004-2） | 题目编写与录入 | EE2004 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-EE2004-3 | AI 补题代理（author-EE2004-3） | 题目编写与录入 | EE2004 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-EE2004-4 | AI 补题代理（author-EE2004-4） | 题目编写与录入 | EE2004 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-EE2004-5 | AI 补题代理（author-EE2004-5） | 题目编写与录入 | EE2004 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-EE2501-1 | AI 补题代理（author-EE2501-1） | 题目编写与录入 | EE2501 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-EE2501-2 | AI 补题代理（author-EE2501-2） | 题目编写与录入 | EE2501 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-EE2501-3 | AI 补题代理（author-EE2501-3） | 题目编写与录入 | EE2501 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-EE2501-4 | AI 补题代理（author-EE2501-4） | 题目编写与录入 | EE2501 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-EE2502-1 | AI 补题代理（author-EE2502-1） | 题目编写与录入 | EE2502 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-EE2502-2 | AI 补题代理（author-EE2502-2） | 题目编写与录入 | EE2502 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-EE2502-3 | AI 补题代理（author-EE2502-3） | 题目编写与录入 | EE2502 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-EE2506A-1 | AI 补题代理（author-EE2506A-1） | 题目编写与录入 | EE2506A | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-EE3006-1 | AI 补题代理（author-EE3006-1） | 题目编写与录入 | EE3006 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-EE3006-2 | AI 补题代理（author-EE3006-2） | 题目编写与录入 | EE3006 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-EE3007-1 | AI 补题代理（author-EE3007-1） | 题目编写与录入 | EE3007 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-EE3502-1 | AI 补题代理（author-EE3502-1） | 题目编写与录入 | EE3502 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-EE4001-1 | AI 补题代理（author-EE4001-1） | 题目编写与录入 | EE4001 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-EE4001-2 | AI 补题代理（author-EE4001-2） | 题目编写与录入 | EE4001 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-EE4501-1 | AI 补题代理（author-EE4501-1） | 题目编写与录入 | EE4501 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-ESS1509-1 | AI 补题代理（author-ESS1509-1） | 题目编写与录入 | ESS1509 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-ESS2006-1 | AI 补题代理（author-ESS2006-1） | 题目编写与录入 | ESS2006 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-ESS4002-1 | AI 补题代理（author-ESS4002-1） | 题目编写与录入 | ESS4002 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-ESS4004-1 | AI 补题代理（author-ESS4004-1） | 题目编写与录入 | ESS4004 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-FIN1503-1 | AI 补题代理（author-FIN1503-1） | 题目编写与录入 | FIN1503 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-FIN2001-1 | AI 补题代理（author-FIN2001-1） | 题目编写与录入 | FIN2001 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-FIN2001-2 | AI 补题代理（author-FIN2001-2） | 题目编写与录入 | FIN2001 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-FIN3002-1 | AI 补题代理（author-FIN3002-1） | 题目编写与录入 | FIN3002 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-FL1003-1 | AI 补题代理（author-FL1003-1） | 题目编写与录入 | FL1003 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-FL1004-1 | AI 补题代理（author-FL1004-1） | 题目编写与录入 | FL1004 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-FL1004-2 | AI 补题代理（author-FL1004-2） | 题目编写与录入 | FL1004 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-FL1005-1 | AI 补题代理（author-FL1005-1） | 题目编写与录入 | FL1005 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-FL1006-1 | AI 补题代理（author-FL1006-1） | 题目编写与录入 | FL1006 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-FL1007-1 | AI 补题代理（author-FL1007-1） | 题目编写与录入 | FL1007 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-FL1008-1 | AI 补题代理（author-FL1008-1） | 题目编写与录入 | FL1008 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-FL1008-2 | AI 补题代理（author-FL1008-2） | 题目编写与录入 | FL1008 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-FL1010-1 | AI 补题代理（author-FL1010-1） | 题目编写与录入 | FL1010 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-FL1010-2 | AI 补题代理（author-FL1010-2） | 题目编写与录入 | FL1010 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-FL1010-3 | AI 补题代理（author-FL1010-3） | 题目编写与录入 | FL1010 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-FL1011-1 | AI 补题代理（author-FL1011-1） | 题目编写与录入 | FL1011 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-FL1103A-1 | AI 补题代理（author-FL1103A-1） | 题目编写与录入 | FL1103A | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-FL1105A-1 | AI 补题代理（author-FL1105A-1） | 题目编写与录入 | FL1105A | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-FL1506-1 | AI 补题代理（author-FL1506-1） | 题目编写与录入 | FL1506 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-FL1507-1 | AI 补题代理（author-FL1507-1） | 题目编写与录入 | FL1507 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-FL1507-2 | AI 补题代理（author-FL1507-2） | 题目编写与录入 | FL1507 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-FL1507-3 | AI 补题代理（author-FL1507-3） | 题目编写与录入 | FL1507 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-FL1507-4 | AI 补题代理（author-FL1507-4） | 题目编写与录入 | FL1507 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-FS1001-1 | AI 补题代理（author-FS1001-1） | 题目编写与录入 | FS1001 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-GEOP3003-1 | AI 补题代理（author-GEOP3003-1） | 题目编写与录入 | GEOP3003 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-GEOP3005-1 | AI 补题代理（author-GEOP3005-1） | 题目编写与录入 | GEOP3005 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-GEOP3006-1 | AI 补题代理（author-GEOP3006-1） | 题目编写与录入 | GEOP3006 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-GEOP3007-1 | AI 补题代理（author-GEOP3007-1） | 题目编写与录入 | GEOP3007 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-GEOP3008-1 | AI 补题代理（author-GEOP3008-1） | 题目编写与录入 | GEOP3008 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-GEOP3009-1 | AI 补题代理（author-GEOP3009-1） | 题目编写与录入 | GEOP3009 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-GEOP3009-2 | AI 补题代理（author-GEOP3009-2） | 题目编写与录入 | GEOP3009 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-GEOP3009-3 | AI 补题代理（author-GEOP3009-3） | 题目编写与录入 | GEOP3009 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-GEOP4003-1 | AI 补题代理（author-GEOP4003-1） | 题目编写与录入 | GEOP4003 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-GEOP4010-1 | AI 补题代理（author-GEOP4010-1） | 题目编写与录入 | GEOP4010 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-GEOP4010-2 | AI 补题代理（author-GEOP4010-2） | 题目编写与录入 | GEOP4010 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-GEOP4011-1 | AI 补题代理（author-GEOP4011-1） | 题目编写与录入 | GEOP4011 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-GEOP4013-1 | AI 补题代理（author-GEOP4013-1） | 题目编写与录入 | GEOP4013 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-GEOP4013-2 | AI 补题代理（author-GEOP4013-2） | 题目编写与录入 | GEOP4013 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-GEOP4013-3 | AI 补题代理（author-GEOP4013-3） | 题目编写与录入 | GEOP4013 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-GEOP4013-4 | AI 补题代理（author-GEOP4013-4） | 题目编写与录入 | GEOP4013 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-GEOP4017-1 | AI 补题代理（author-GEOP4017-1） | 题目编写与录入 | GEOP4017 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-HS1504-1 | AI 补题代理（author-HS1504-1） | 题目编写与录入 | HS1504 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-HS1509M-1 | AI 补题代理（author-HS1509M-1） | 题目编写与录入 | HS1509M | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-HS1519-1 | AI 补题代理（author-HS1519-1） | 题目编写与录入 | HS1519 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-HS1521-1 | AI 补题代理（author-HS1521-1） | 题目编写与录入 | HS1521 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-HS1528-1 | AI 补题代理（author-HS1528-1） | 题目编写与录入 | HS1528 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-HS1531-1 | AI 补题代理（author-HS1531-1） | 题目编写与录入 | HS1531 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-HS1534-1 | AI 补题代理（author-HS1534-1） | 题目编写与录入 | HS1534 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-HS1536-1 | AI 补题代理（author-HS1536-1） | 题目编写与录入 | HS1536 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-HS1551-1 | AI 补题代理（author-HS1551-1） | 题目编写与录入 | HS1551 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-HS1560-1 | AI 补题代理（author-HS1560-1） | 题目编写与录入 | HS1560 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-HS1577M-1 | AI 补题代理（author-HS1577M-1） | 题目编写与录入 | HS1577M | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-HS1581-1 | AI 补题代理（author-HS1581-1） | 题目编写与录入 | HS1581 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-HS1584-1 | AI 补题代理（author-HS1584-1） | 题目编写与录入 | HS1584 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-HS1589-1 | AI 补题代理（author-HS1589-1） | 题目编写与录入 | HS1589 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-HS1590-1 | AI 补题代理（author-HS1590-1） | 题目编写与录入 | HS1590 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-HS1593-1 | AI 补题代理（author-HS1593-1） | 题目编写与录入 | HS1593 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-HS1606-1 | AI 补题代理（author-HS1606-1） | 题目编写与录入 | HS1606 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-HS1611-1 | AI 补题代理（author-HS1611-1） | 题目编写与录入 | HS1611 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-HS1634-1 | AI 补题代理（author-HS1634-1） | 题目编写与录入 | HS1634 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-HS1648-1 | AI 补题代理（author-HS1648-1） | 题目编写与录入 | HS1648 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-HS1651-1 | AI 补题代理（author-HS1651-1） | 题目编写与录入 | HS1651 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-HS1653-1 | AI 补题代理（author-HS1653-1） | 题目编写与录入 | HS1653 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-HS2001-1 | AI 补题代理（author-HS2001-1） | 题目编写与录入 | HS2001 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-IS3002-1 | AI 补题代理（author-IS3002-1） | 题目编写与录入 | IS3002 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-IS3003-1 | AI 补题代理（author-IS3003-1） | 题目编写与录入 | IS3003 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-MATH1012-1 | AI 补题代理（author-MATH1012-1） | 题目编写与录入 | MATH1012 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-MATH1012-2 | AI 补题代理（author-MATH1012-2） | 题目编写与录入 | MATH1012 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-MATH1012-3 | AI 补题代理（author-MATH1012-3） | 题目编写与录入 | MATH1012 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-MATH1012-4 | AI 补题代理（author-MATH1012-4） | 题目编写与录入 | MATH1012 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-MATH2501-1 | AI 补题代理（author-MATH2501-1） | 题目编写与录入 | MATH2501 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-MATH2501-2 | AI 补题代理（author-MATH2501-2） | 题目编写与录入 | MATH2501 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-MATH2502-1 | AI 补题代理（author-MATH2502-1） | 题目编写与录入 | MATH2502 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-MATH2502-2 | AI 补题代理（author-MATH2502-2） | 题目编写与录入 | MATH2502 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-MATH2502-3 | AI 补题代理（author-MATH2502-3） | 题目编写与录入 | MATH2502 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-MATH2502-4 | AI 补题代理（author-MATH2502-4） | 题目编写与录入 | MATH2502 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-MATH3013-1 | AI 补题代理（author-MATH3013-1） | 题目编写与录入 | MATH3013 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-MATH3015-1 | AI 补题代理（author-MATH3015-1） | 题目编写与录入 | MATH3015 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-MATH3015-2 | AI 补题代理（author-MATH3015-2） | 题目编写与录入 | MATH3015 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-MATH3015-3 | AI 补题代理（author-MATH3015-3） | 题目编写与录入 | MATH3015 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-MATH3015-4 | AI 补题代理（author-MATH3015-4） | 题目编写与录入 | MATH3015 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-MATH3701-1 | AI 补题代理（author-MATH3701-1） | 题目编写与录入 | MATH3701 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-MATH4002-1 | AI 补题代理（author-MATH4002-1） | 题目编写与录入 | MATH4002 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-MATH4004-1 | AI 补题代理（author-MATH4004-1） | 题目编写与录入 | MATH4004 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-MATH4004-2 | AI 补题代理（author-MATH4004-2） | 题目编写与录入 | MATH4004 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-ME1501-1 | AI 补题代理（author-ME1501-1） | 题目编写与录入 | ME1501 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-ME2006-1 | AI 补题代理（author-ME2006-1） | 题目编写与录入 | ME2006 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-ME2006-2 | AI 补题代理（author-ME2006-2） | 题目编写与录入 | ME2006 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-ME2006-3 | AI 补题代理（author-ME2006-3） | 题目编写与录入 | ME2006 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-ME2010-1 | AI 补题代理（author-ME2010-1） | 题目编写与录入 | ME2010 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-ME2010-2 | AI 补题代理（author-ME2010-2） | 题目编写与录入 | ME2010 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-ME2010-3 | AI 补题代理（author-ME2010-3） | 题目编写与录入 | ME2010 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-ME2012-1 | AI 补题代理（author-ME2012-1） | 题目编写与录入 | ME2012 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-ME2013-1 | AI 补题代理（author-ME2013-1） | 题目编写与录入 | ME2013 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-ME2015-1 | AI 补题代理（author-ME2015-1） | 题目编写与录入 | ME2015 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-ME2015-2 | AI 补题代理（author-ME2015-2） | 题目编写与录入 | ME2015 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-ME2015-3 | AI 补题代理（author-ME2015-3） | 题目编写与录入 | ME2015 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-ME2501-1 | AI 补题代理（author-ME2501-1） | 题目编写与录入 | ME2501 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-ME2501-2 | AI 补题代理（author-ME2501-2） | 题目编写与录入 | ME2501 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-ME2501-3 | AI 补题代理（author-ME2501-3） | 题目编写与录入 | ME2501 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-ME2501-4 | AI 补题代理（author-ME2501-4） | 题目编写与录入 | ME2501 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-ME3008-1 | AI 补题代理（author-ME3008-1） | 题目编写与录入 | ME3008 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-ME4011-1 | AI 补题代理（author-ME4011-1） | 题目编写与录入 | ME4011 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-ME4011-2 | AI 补题代理（author-ME4011-2） | 题目编写与录入 | ME4011 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-ME4011-3 | AI 补题代理（author-ME4011-3） | 题目编写与录入 | ME4011 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-ME4011-4 | AI 补题代理（author-ME4011-4） | 题目编写与录入 | ME4011 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-MED1502-1 | AI 补题代理（author-MED1502-1） | 题目编写与录入 | MED1502 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-MED2003-1 | AI 补题代理（author-MED2003-1） | 题目编写与录入 | MED2003 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-MED2003-2 | AI 补题代理（author-MED2003-2） | 题目编写与录入 | MED2003 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-MED2003-3 | AI 补题代理（author-MED2003-3） | 题目编写与录入 | MED2003 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-MED2003-4 | AI 补题代理（author-MED2003-4） | 题目编写与录入 | MED2003 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-MIL1001-1 | AI 补题代理（author-MIL1001-1） | 题目编写与录入 | MIL1001 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-MNSC3008-1 | AI 补题代理（author-MNSC3008-1） | 题目编写与录入 | MNSC3008 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-MNSC3008-2 | AI 补题代理（author-MNSC3008-2） | 题目编写与录入 | MNSC3008 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-MNSC3008-3 | AI 补题代理（author-MNSC3008-3） | 题目编写与录入 | MNSC3008 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-MNSC3008-4 | AI 补题代理（author-MNSC3008-4） | 题目编写与录入 | MNSC3008 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-NNM1501-1 | AI 补题代理（author-NNM1501-1） | 题目编写与录入 | NNM1501 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-NSE3006-1 | AI 补题代理（author-NSE3006-1） | 题目编写与录入 | NSE3006 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-NSE3006-2 | AI 补题代理（author-NSE3006-2） | 题目编写与录入 | NSE3006 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-NSE3006-3 | AI 补题代理（author-NSE3006-3） | 题目编写与录入 | NSE3006 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-NSE4009-1 | AI 补题代理（author-NSE4009-1） | 题目编写与录入 | NSE4009 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-PHYS1006-1 | AI 补题代理（author-PHYS1006-1） | 题目编写与录入 | PHYS1006 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-PHYS1006-2 | AI 补题代理（author-PHYS1006-2） | 题目编写与录入 | PHYS1006 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-PHYS1007-1 | AI 补题代理（author-PHYS1007-1） | 题目编写与录入 | PHYS1007 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-PHYS1007-2 | AI 补题代理（author-PHYS1007-2） | 题目编写与录入 | PHYS1007 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-PHYS1008A-1 | AI 补题代理（author-PHYS1008A-1） | 题目编写与录入 | PHYS1008A | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-PHYS1008A-2 | AI 补题代理（author-PHYS1008A-2） | 题目编写与录入 | PHYS1008A | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-PHYS1008B-1 | AI 补题代理（author-PHYS1008B-1） | 题目编写与录入 | PHYS1008B | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-PHYS1008B-2 | AI 补题代理（author-PHYS1008B-2） | 题目编写与录入 | PHYS1008B | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-PHYS1009B-1 | AI 补题代理（author-PHYS1009B-1） | 题目编写与录入 | PHYS1009B | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-PHYS3001-1 | AI 补题代理（author-PHYS3001-1） | 题目编写与录入 | PHYS3001 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-PHYS3001-2 | AI 补题代理（author-PHYS3001-2） | 题目编写与录入 | PHYS3001 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-PHYS3001-3 | AI 补题代理（author-PHYS3001-3） | 题目编写与录入 | PHYS3001 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-PHYS3001-4 | AI 补题代理（author-PHYS3001-4） | 题目编写与录入 | PHYS3001 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-PHYS3003-1 | AI 补题代理（author-PHYS3003-1） | 题目编写与录入 | PHYS3003 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-PHYS3005-1 | AI 补题代理（author-PHYS3005-1） | 题目编写与录入 | PHYS3005 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-PHYS3005-2 | AI 补题代理（author-PHYS3005-2） | 题目编写与录入 | PHYS3005 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-PHYS3005-3 | AI 补题代理（author-PHYS3005-3） | 题目编写与录入 | PHYS3005 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-PHYS3005-4 | AI 补题代理（author-PHYS3005-4） | 题目编写与录入 | PHYS3005 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-PHYS3005-5 | AI 补题代理（author-PHYS3005-5） | 题目编写与录入 | PHYS3005 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-PHYS3005-6 | AI 补题代理（author-PHYS3005-6） | 题目编写与录入 | PHYS3005 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-PHYS4002-1 | AI 补题代理（author-PHYS4002-1） | 题目编写与录入 | PHYS4002 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-PLNT3006-1 | AI 补题代理（author-PLNT3006-1） | 题目编写与录入 | PLNT3006 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-PLNT3006-2 | AI 补题代理（author-PLNT3006-2） | 题目编写与录入 | PLNT3006 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-STAT3001-1 | AI 补题代理（author-STAT3001-1） | 题目编写与录入 | STAT3001 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-STAT3001-2 | AI 补题代理（author-STAT3001-2） | 题目编写与录入 | STAT3001 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-STAT3001-3 | AI 补题代理（author-STAT3001-3） | 题目编写与录入 | STAT3001 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-STAT3001-4 | AI 补题代理（author-STAT3001-4） | 题目编写与录入 | STAT3001 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-STAT3002-1 | AI 补题代理（author-STAT3002-1） | 题目编写与录入 | STAT3002 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-STAT3002-2 | AI 补题代理（author-STAT3002-2） | 题目编写与录入 | STAT3002 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-STAT3002-3 | AI 补题代理（author-STAT3002-3） | 题目编写与录入 | STAT3002 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-STAT3002-4 | AI 补题代理（author-STAT3002-4） | 题目编写与录入 | STAT3002 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-STAT3003-1 | AI 补题代理（author-STAT3003-1） | 题目编写与录入 | STAT3003 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-STAT3003-2 | AI 补题代理（author-STAT3003-2） | 题目编写与录入 | STAT3003 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| author-WZ206001M-1 | AI 补题代理（author-WZ206001M-1） | 题目编写与录入 | WZ206001M | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| coordinator-main | AI 编排代理（coordinator-main） | 统筹、同步与全局校验 | 本批 61 门候选 | 主对话 |
| verifier-001362-1 | AI 补题代理（verifier-001362-1） | 独立复核 | 001362 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-003024-1 | AI 补题代理（verifier-003024-1） | 独立复核 | 003024 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-003056-1 | AI 补题代理（verifier-003056-1） | 独立复核 | 003056 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-003056-3 | AI 补题代理（verifier-003056-3） | 独立复核 | 003056 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-003056-4 | AI 补题代理（verifier-003056-4） | 独立复核 | 003056 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-003142-1 | AI 补题代理（verifier-003142-1） | 独立复核 | 003142 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-003142-2 | AI 补题代理（verifier-003142-2） | 独立复核 | 003142 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-003151-1 | AI 补题代理（verifier-003151-1） | 独立复核 | 003151 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-003151-2 | AI 补题代理（verifier-003151-2） | 独立复核 | 003151 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-003151-3 | AI 补题代理（verifier-003151-3） | 独立复核 | 003151 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-003151-4 | AI 补题代理（verifier-003151-4） | 独立复核 | 003151 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-003151-5 | AI 补题代理（verifier-003151-5） | 独立复核 | 003151 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-003151-6 | AI 补题代理（verifier-003151-6） | 独立复核 | 003151 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-003151-7 | AI 补题代理（verifier-003151-7） | 独立复核 | 003151 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-003156-1 | AI 补题代理（verifier-003156-1） | 独立复核 | 003156 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-003156-2 | AI 补题代理（verifier-003156-2） | 独立复核 | 003156 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-003156-3 | AI 补题代理（verifier-003156-3） | 独立复核 | 003156 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-003156-4 | AI 补题代理（verifier-003156-4） | 独立复核 | 003156 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-003156-7 | AI 补题代理（verifier-003156-7） | 独立复核 | 003156 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-003156-8 | AI 补题代理（verifier-003156-8） | 独立复核 | 003156 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-003158-1 | AI 补题代理（verifier-003158-1） | 独立复核 | 003158 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-003158-2 | AI 补题代理（verifier-003158-2） | 独立复核 | 003158 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-004139-1 | AI 补题代理（verifier-004139-1） | 独立复核 | 004139 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-004139-3 | AI 补题代理（verifier-004139-3） | 独立复核 | 004139 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-004139-4 | AI 补题代理（verifier-004139-4） | 独立复核 | 004139 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-005101-1 | AI 补题代理（verifier-005101-1） | 独立复核 | 005101 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-005101-2 | AI 补题代理（verifier-005101-2） | 独立复核 | 005101 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-005101-3 | AI 补题代理（verifier-005101-3） | 独立复核 | 005101 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-005101-4 | AI 补题代理（verifier-005101-4） | 独立复核 | 005101 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-005151-1 | AI 补题代理（verifier-005151-1） | 独立复核 | 005151 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-005151-2 | AI 补题代理（verifier-005151-2） | 独立复核 | 005151 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-005151-3 | AI 补题代理（verifier-005151-3） | 独立复核 | 005151 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-005151-4 | AI 补题代理（verifier-005151-4） | 独立复核 | 005151 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-005151-5 | AI 补题代理（verifier-005151-5） | 独立复核 | 005151 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-005151-6 | AI 补题代理（verifier-005151-6） | 独立复核 | 005151 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-006502-1 | AI 核查代理（verifier-006502-1） | 独立复核 | 006502 | 独立核查 subagent |
| verifier-006502-2 | AI 核查代理（verifier-006502-2） | 独立复核 | 006502 | 独立核查 subagent |
| verifier-007001-1 | AI 补题代理（verifier-007001-1） | 独立复核 | 007001 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-007001-2 | AI 补题代理（verifier-007001-2） | 独立复核 | 007001 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-007001-3 | AI 补题代理（verifier-007001-3） | 独立复核 | 007001 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-007185-1 | AI 补题代理（verifier-007185-1） | 独立复核 | 007185 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-007185-2 | AI 补题代理（verifier-007185-2） | 独立复核 | 007185 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-007185-3 | AI 补题代理（verifier-007185-3） | 独立复核 | 007185 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-007185-4 | AI 补题代理（verifier-007185-4） | 独立复核 | 007185 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-007277-1 | AI 补题代理（verifier-007277-1） | 独立复核 | 007277 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-007277-2 | AI 补题代理（verifier-007277-2） | 独立复核 | 007277 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-007281-1 | AI 补题代理（verifier-007281-1） | 独立复核 | 007281 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-007281-2 | AI 补题代理（verifier-007281-2） | 独立复核 | 007281 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-007281-3 | AI 补题代理（verifier-007281-3） | 独立复核 | 007281 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-007282-1 | AI 补题代理（verifier-007282-1） | 独立复核 | 007282 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-007286-1 | AI 补题代理（verifier-007286-1） | 独立复核 | 007286 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-007290-1 | AI 补题代理（verifier-007290-1） | 独立复核 | 007290 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-007290-2 | AI 补题代理（verifier-007290-2） | 独立复核 | 007290 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-008074-1 | AI 补题代理（verifier-008074-1） | 独立复核 | 008074 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-008074-2 | AI 补题代理（verifier-008074-2） | 独立复核 | 008074 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-008137-1 | AI 补题代理（verifier-008137-1） | 独立复核 | 008137 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-008137-2 | AI 补题代理（verifier-008137-2） | 独立复核 | 008137 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-008137-3 | AI 补题代理（verifier-008137-3） | 独立复核 | 008137 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-008137-4 | AI 补题代理（verifier-008137-4） | 独立复核 | 008137 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-008144-1 | AI 补题代理（verifier-008144-1） | 独立复核 | 008144 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-008144-2 | AI 补题代理（verifier-008144-2） | 独立复核 | 008144 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-008144-3 | AI 补题代理（verifier-008144-3） | 独立复核 | 008144 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-008144-4 | AI 补题代理（verifier-008144-4） | 独立复核 | 008144 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-008144-5 | AI 补题代理（verifier-008144-5） | 独立复核 | 008144 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-008144-6 | AI 补题代理（verifier-008144-6） | 独立复核 | 008144 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-008185-1 | AI 补题代理（verifier-008185-1） | 独立复核 | 008185 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-008185-2 | AI 补题代理（verifier-008185-2） | 独立复核 | 008185 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-008185-3 | AI 补题代理（verifier-008185-3） | 独立复核 | 008185 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-008185-4 | AI 补题代理（verifier-008185-4） | 独立复核 | 008185 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-008185-5 | AI 补题代理（verifier-008185-5） | 独立复核 | 008185 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-008185-6 | AI 补题代理（verifier-008185-6） | 独立复核 | 008185 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-008191-1 | AI 补题代理（verifier-008191-1） | 独立复核 | 008191 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-008191-2 | AI 补题代理（verifier-008191-2） | 独立复核 | 008191 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-008191-3 | AI 补题代理（verifier-008191-3） | 独立复核 | 008191 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-008191-4 | AI 补题代理（verifier-008191-4） | 独立复核 | 008191 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-008193-1 | AI 补题代理（verifier-008193-1） | 独立复核 | 008193 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-008198-1 | AI 补题代理（verifier-008198-1） | 独立复核 | 008198 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-008508-1 | AI 补题代理（verifier-008508-1） | 独立复核 | 008508 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-008508-2 | AI 补题代理（verifier-008508-2） | 独立复核 | 008508 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-008508-3 | AI 补题代理（verifier-008508-3） | 独立复核 | 008508 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-008508-4 | AI 补题代理（verifier-008508-4） | 独立复核 | 008508 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-008508-5 | AI 补题代理（verifier-008508-5） | 独立复核 | 008508 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-008508-6 | AI 补题代理（verifier-008508-6） | 独立复核 | 008508 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-009171-1 | AI 补题代理（verifier-009171-1） | 独立复核 | 009171 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-009171-2 | AI 补题代理（verifier-009171-2） | 独立复核 | 009171 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-009171-3 | AI 补题代理（verifier-009171-3） | 独立复核 | 009171 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-009175-1 | AI 补题代理（verifier-009175-1） | 独立复核 | 009175 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-009175-2 | AI 补题代理（verifier-009175-2） | 独立复核 | 009175 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-009175-3 | AI 补题代理（verifier-009175-3） | 独立复核 | 009175 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-009175-4 | AI 补题代理（verifier-009175-4） | 独立复核 | 009175 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-010009-1 | AI 核查代理（verifier-010009-1） | 独立复核 | 010009 | 独立核查 subagent |
| verifier-010209-1 | AI 核查代理（verifier-010209-1） | 独立复核 | 010209 | 独立核查 subagent |
| verifier-011179-1 | AI 核查代理（verifier-011179-1） | 独立复核 | 011179 | 独立核查 subagent |
| verifier-011179-2 | AI 核查代理（verifier-011179-2） | 独立复核 | 011179 | 独立核查 subagent |
| verifier-011187-1 | AI 核查代理（verifier-011187-1） | 独立复核 | 011187 | 独立核查 subagent |
| verifier-011187-2 | AI 核查代理（verifier-011187-2） | 独立复核 | 011187 | 独立核查 subagent |
| verifier-011187-3 | AI 核查代理（verifier-011187-3） | 独立复核 | 011187 | 独立核查 subagent |
| verifier-011703-1 | AI 核查代理（verifier-011703-1） | 独立复核 | 011703 | 独立核查 subagent |
| verifier-011703-2 | AI 核查代理（verifier-011703-2） | 独立复核 | 011703 | 独立核查 subagent |
| verifier-011704-1 | AI 核查代理（verifier-011704-1） | 独立复核 | 011704 | 独立核查 subagent |
| verifier-011704-2 | AI 核查代理（verifier-011704-2） | 独立复核 | 011704 | 独立核查 subagent |
| verifier-011704-3 | AI 核查代理（verifier-011704-3） | 独立复核 | 011704 | 独立核查 subagent |
| verifier-013149-1 | AI 补题代理（verifier-013149-1） | 独立复核 | 013149 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-013149-2 | AI 补题代理（verifier-013149-2） | 独立复核 | 013149 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-013149-3 | AI 补题代理（verifier-013149-3） | 独立复核 | 013149 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-013X08-1 | AI 补题代理（verifier-013X08-1） | 独立复核 | 013X08 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-013X08-2 | AI 补题代理（verifier-013X08-2） | 独立复核 | 013X08 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-013X08-3 | AI 补题代理（verifier-013X08-3） | 独立复核 | 013X08 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-013X08-4 | AI 补题代理（verifier-013X08-4） | 独立复核 | 013X08 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-014007-1 | AI 补题代理（verifier-014007-1） | 独立复核 | 014007 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-014007-2 | AI 补题代理（verifier-014007-2） | 独立复核 | 014007 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-014014-1 | AI 补题代理（verifier-014014-1） | 独立复核 | 014014 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-014014-2 | AI 补题代理（verifier-014014-2） | 独立复核 | 014014 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-014014-3 | AI 补题代理（verifier-014014-3） | 独立复核 | 014014 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-014014-4 | AI 补题代理（verifier-014014-4） | 独立复核 | 014014 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-014127-1 | AI 补题代理（verifier-014127-1） | 独立复核 | 014127 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-014127-10 | AI 补题代理（verifier-014127-10） | 独立复核 | 014127 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-014127-11 | AI 补题代理（verifier-014127-11） | 独立复核 | 014127 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-014127-12 | AI 补题代理（verifier-014127-12） | 独立复核 | 014127 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-014127-2 | AI 补题代理（verifier-014127-2） | 独立复核 | 014127 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-014127-3 | AI 补题代理（verifier-014127-3） | 独立复核 | 014127 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-014127-4 | AI 补题代理（verifier-014127-4） | 独立复核 | 014127 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-014127-5 | AI 补题代理（verifier-014127-5） | 独立复核 | 014127 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-014127-6 | AI 补题代理（verifier-014127-6） | 独立复核 | 014127 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-014127-7 | AI 补题代理（verifier-014127-7） | 独立复核 | 014127 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-014127-8 | AI 补题代理（verifier-014127-8） | 独立复核 | 014127 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-014127-9 | AI 补题代理（verifier-014127-9） | 独立复核 | 014127 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-015005-1 | AI 补题代理（verifier-015005-1） | 独立复核 | 015005 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-015005-2 | AI 补题代理（verifier-015005-2） | 独立复核 | 015005 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-015005-3 | AI 补题代理（verifier-015005-3） | 独立复核 | 015005 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-015005-4 | AI 补题代理（verifier-015005-4） | 独立复核 | 015005 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-015005-5 | AI 补题代理（verifier-015005-5） | 独立复核 | 015005 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-015005-6 | AI 补题代理（verifier-015005-6） | 独立复核 | 015005 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-015005-7 | AI 补题代理（verifier-015005-7） | 独立复核 | 015005 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-015005-8 | AI 补题代理（verifier-015005-8） | 独立复核 | 015005 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-015039-1 | AI 补题代理（verifier-015039-1） | 独立复核 | 015039 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-015039-2 | AI 补题代理（verifier-015039-2） | 独立复核 | 015039 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-017048-1 | AI 补题代理（verifier-017048-1） | 独立复核 | 017048 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-017048-2 | AI 补题代理（verifier-017048-2） | 独立复核 | 017048 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-017162-1 | AI 补题代理（verifier-017162-1） | 独立复核 | 017162 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-017162-2 | AI 补题代理（verifier-017162-2） | 独立复核 | 017162 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-017164-1 | AI 补题代理（verifier-017164-1） | 独立复核 | 017164 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-017164-2 | AI 补题代理（verifier-017164-2） | 独立复核 | 017164 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-017164-3 | AI 补题代理（verifier-017164-3） | 独立复核 | 017164 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-017166-1 | AI 补题代理（verifier-017166-1） | 独立复核 | 017166 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-017166-2 | AI 补题代理（verifier-017166-2） | 独立复核 | 017166 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-017166-3 | AI 补题代理（verifier-017166-3） | 独立复核 | 017166 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-017703-1 | AI 补题代理（verifier-017703-1） | 独立复核 | 017703 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-017703-2 | AI 补题代理（verifier-017703-2） | 独立复核 | 017703 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-017703-3 | AI 补题代理（verifier-017703-3） | 独立复核 | 017703 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-019060-1 | AI 补题代理（verifier-019060-1） | 独立复核 | 019060 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-019060-2 | AI 补题代理（verifier-019060-2） | 独立复核 | 019060 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-019060-3 | AI 补题代理（verifier-019060-3） | 独立复核 | 019060 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-019060-4 | AI 补题代理（verifier-019060-4） | 独立复核 | 019060 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-019128-1 | AI 补题代理（verifier-019128-1） | 独立复核 | 019128 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-019128-2 | AI 补题代理（verifier-019128-2） | 独立复核 | 019128 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-019151-1 | AI 补题代理（verifier-019151-1） | 独立复核 | 019151 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-019167-1 | AI 补题代理（verifier-019167-1） | 独立复核 | 019167 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-019167-2 | AI 补题代理（verifier-019167-2） | 独立复核 | 019167 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-019172-1 | AI 补题代理（verifier-019172-1） | 独立复核 | 019172 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-019172-2 | AI 补题代理（verifier-019172-2） | 独立复核 | 019172 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-019172-3 | AI 补题代理（verifier-019172-3） | 独立复核 | 019172 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-019172-4 | AI 补题代理（verifier-019172-4） | 独立复核 | 019172 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-019174-1 | AI 补题代理（verifier-019174-1） | 独立复核 | 019174 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-019174-2 | AI 补题代理（verifier-019174-2） | 独立复核 | 019174 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-019174-3 | AI 补题代理（verifier-019174-3） | 独立复核 | 019174 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-019174-4 | AI 补题代理（verifier-019174-4） | 独立复核 | 019174 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-019175-1 | AI 补题代理（verifier-019175-1） | 独立复核 | 019175 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-019175-2 | AI 补题代理（verifier-019175-2） | 独立复核 | 019175 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-019175-3 | AI 补题代理（verifier-019175-3） | 独立复核 | 019175 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-019176-1 | AI 补题代理（verifier-019176-1） | 独立复核 | 019176 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-019176-2 | AI 补题代理（verifier-019176-2） | 独立复核 | 019176 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-019176-3 | AI 补题代理（verifier-019176-3） | 独立复核 | 019176 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-019176-4 | AI 补题代理（verifier-019176-4） | 独立复核 | 019176 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-022056-2 | AI 核查代理（verifier-022056-2） | 独立复核 | 022056 | 独立核查 subagent |
| verifier-022056-3 | AI 核查代理（verifier-022056-3） | 独立复核 | 022056 | 独立核查 subagent |
| verifier-022095-1 | AI 补题代理（verifier-022095-1） | 独立复核 | 022095 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-022095-2 | AI 补题代理（verifier-022095-2） | 独立复核 | 022095 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-022095-3 | AI 补题代理（verifier-022095-3） | 独立复核 | 022095 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-022095-4 | AI 补题代理（verifier-022095-4） | 独立复核 | 022095 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-023317-1 | AI 核查代理（verifier-023317-1） | 独立复核 | 023317 | 独立核查 subagent |
| verifier-023317-2 | AI 核查代理（verifier-023317-2） | 独立复核 | 023317 | 独立核查 subagent |
| verifier-033002-1 | AI 核查代理（verifier-033002-1） | 独立复核 | 033002 | 独立核查 subagent |
| verifier-033002-2 | AI 核查代理（verifier-033002-2） | 独立复核 | 033002 | 独立核查 subagent |
| verifier-038011-1 | AI 补题代理（verifier-038011-1） | 独立复核 | 038011 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-038011-2 | AI 补题代理（verifier-038011-2） | 独立复核 | 038011 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-203001-1 | AI 补题代理（verifier-203001-1） | 独立复核 | 203001 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-203001-2 | AI 补题代理（verifier-203001-2） | 独立复核 | 203001 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-203001-3 | AI 补题代理（verifier-203001-3） | 独立复核 | 203001 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-203001-4 | AI 补题代理（verifier-203001-4） | 独立复核 | 203001 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-210004-1 | AI 核查代理（verifier-210004-1） | 独立复核 | 210004 | 独立核查 subagent |
| verifier-210004-2 | AI 核查代理（verifier-210004-2） | 独立复核 | 210004 | 独立核查 subagent |
| verifier-210008-1 | AI 核查代理（verifier-210008-1） | 独立复核 | 210008 | 独立核查 subagent |
| verifier-210008-2 | AI 核查代理（verifier-210008-2） | 独立复核 | 210008 | 独立核查 subagent |
| verifier-210031-1 | AI 核查代理（verifier-210031-1） | 独立复核 | 210031 | 独立核查 subagent |
| verifier-210031-2 | AI 核查代理（verifier-210031-2） | 独立复核 | 210031 | 独立核查 subagent |
| verifier-210060-1 | AI 核查代理（verifier-210060-1） | 独立复核 | 210060 | 独立核查 subagent |
| verifier-210073-1 | AI 核查代理（verifier-210073-1） | 独立复核 | 210073 | 独立核查 subagent |
| verifier-210074-1 | AI 核查代理（verifier-210074-1） | 独立复核 | 210074 | 独立核查 subagent |
| verifier-210074-2 | AI 核查代理（verifier-210074-2） | 独立复核 | 210074 | 独立核查 subagent |
| verifier-210075-1 | AI 核查代理（verifier-210075-1） | 独立复核 | 210075 | 独立核查 subagent |
| verifier-210077-1 | AI 核查代理（verifier-210077-1） | 独立复核 | 210077 | 独立核查 subagent |
| verifier-210077-2 | AI 核查代理（verifier-210077-2） | 独立复核 | 210077 | 独立核查 subagent |
| verifier-210078-1 | AI 核查代理（verifier-210078-1） | 独立复核 | 210078 | 独立核查 subagent |
| verifier-210078-2 | AI 核查代理（verifier-210078-2） | 独立复核 | 210078 | 独立核查 subagent |
| verifier-210078-3 | AI 核查代理（verifier-210078-3） | 独立复核 | 210078 | 独立核查 subagent |
| verifier-210503-1 | AI 补题代理（verifier-210503-1） | 独立复核 | 210503 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-210503-2 | AI 补题代理（verifier-210503-2） | 独立复核 | 210503 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-210503-3 | AI 补题代理（verifier-210503-3） | 独立复核 | 210503 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-210514-1 | AI 核查代理（verifier-210514-1） | 独立复核 | 210514 | 独立核查 subagent |
| verifier-210514-2 | AI 核查代理（verifier-210514-2） | 独立复核 | 210514 | 独立核查 subagent |
| verifier-210708-1 | AI 核查代理（verifier-210708-1） | 独立复核 | 210708 | 独立核查 subagent |
| verifier-210708-2 | AI 核查代理（verifier-210708-2） | 独立复核 | 210708 | 独立核查 subagent |
| verifier-210716-1 | AI 核查代理（verifier-210716-1） | 独立复核 | 210716 | 独立核查 subagent |
| verifier-219001-1 | AI 核查代理（verifier-219001-1） | 独立复核 | 219001 | 独立核查 subagent |
| verifier-219001-2 | AI 核查代理（verifier-219001-2） | 独立复核 | 219001 | 独立核查 subagent |
| verifier-219001-3 | AI 核查代理（verifier-219001-3） | 独立复核 | 219001 | 独立核查 subagent |
| verifier-221001-1 | AI 核查代理（verifier-221001-1） | 独立复核 | 221001 | 独立核查 subagent |
| verifier-AI1001A-1 | AI 核查代理（verifier-AI1001A-1） | 独立复核 | AI1001A | 独立核查 subagent |
| verifier-AI1001B-1 | AI 核查代理（verifier-AI1001B-1） | 独立复核 | AI1001B | 独立核查 subagent |
| verifier-AI1001B-2 | AI 核查代理（verifier-AI1001B-2） | 独立复核 | AI1001B | 独立核查 subagent |
| verifier-AI1001B-3 | AI 核查代理（verifier-AI1001B-3） | 独立复核 | AI1001B | 独立核查 subagent |
| verifier-AI2001A-1 | AI 补题代理（verifier-AI2001A-1） | 独立复核 | AI2001A | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-AI2001A-2 | AI 补题代理（verifier-AI2001A-2） | 独立复核 | AI2001A | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-AI2001A-3 | AI 补题代理（verifier-AI2001A-3） | 独立复核 | AI2001A | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-AI2001A-4 | AI 补题代理（verifier-AI2001A-4） | 独立复核 | AI2001A | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-AI2001B-1 | AI 核查代理（verifier-AI2001B-1） | 独立复核 | AI2001B | 独立核查 subagent |
| verifier-AI2001B-2 | AI 核查代理（verifier-AI2001B-2） | 独立复核 | AI2001B | 独立核查 subagent |
| verifier-ASTRON1501-1 | AI 补题代理（verifier-ASTRON1501-1） | 独立复核 | ASTRON1501 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-ASTRON1501-2 | AI 补题代理（verifier-ASTRON1501-2） | 独立复核 | ASTRON1501 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-BADM2003-1 | AI 补题代理（verifier-BADM2003-1） | 独立复核 | BADM2003 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-BIO1506G-1 | AI 补题代理（verifier-BIO1506G-1） | 独立复核 | BIO1506G | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-BIO3701-1 | AI 补题代理（verifier-BIO3701-1） | 独立复核 | BIO3701 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-BIO3701-2 | AI 补题代理（verifier-BIO3701-2） | 独立复核 | BIO3701 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-CHEM1501-1 | AI 补题代理（verifier-CHEM1501-1） | 独立复核 | CHEM1501 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-CHEM3002-1 | AI 补题代理（verifier-CHEM3002-1） | 独立复核 | CHEM3002 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-CHEM4004-1 | AI 补题代理（verifier-CHEM4004-1） | 独立复核 | CHEM4004 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-CHEM4004-2 | AI 补题代理（verifier-CHEM4004-2） | 独立复核 | CHEM4004 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-CHEM4004-3 | AI 补题代理（verifier-CHEM4004-3） | 独立复核 | CHEM4004 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-CHEM4004-4 | AI 补题代理（verifier-CHEM4004-4） | 独立复核 | CHEM4004 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-CHEM4004-5 | AI 补题代理（verifier-CHEM4004-5） | 独立复核 | CHEM4004 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-CS1507-1 | AI 补题代理（verifier-CS1507-1） | 独立复核 | CS1507 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-CS1507-2 | AI 补题代理（verifier-CS1507-2） | 独立复核 | CS1507 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-CS2003-1 | AI 核查代理（verifier-CS2003-1） | 独立复核 | CS2003 | 独立核查 subagent |
| verifier-CS2502B-1 | AI 补题代理（verifier-CS2502B-1） | 独立复核 | CS2502B | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-CS2502B-2 | AI 补题代理（verifier-CS2502B-2） | 独立复核 | CS2502B | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-CS2502B-3 | AI 补题代理（verifier-CS2502B-3） | 独立复核 | CS2502B | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-CS2502B-4 | AI 补题代理（verifier-CS2502B-4） | 独立复核 | CS2502B | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-CS3001H-1 | AI 核查代理（verifier-CS3001H-1） | 独立复核 | CS3001H | 独立核查 subagent |
| verifier-CS3001H-2 | AI 核查代理（verifier-CS3001H-2） | 独立复核 | CS3001H | 独立核查 subagent |
| verifier-CS3701-1 | AI 核查代理（verifier-CS3701-1） | 独立复核 | CS3701 | 独立核查 subagent |
| verifier-CS4001-1 | AI 核查代理（verifier-CS4001-1） | 独立复核 | CS4001 | 独立核查 subagent |
| verifier-CS4001-2 | AI 核查代理（verifier-CS4001-2） | 独立复核 | CS4001 | 独立核查 subagent |
| verifier-CS4005-1 | AI 核查代理（verifier-CS4005-1） | 独立复核 | CS4005 | 独立核查 subagent |
| verifier-CS4005-2 | AI 核查代理（verifier-CS4005-2） | 独立复核 | CS4005 | 独立核查 subagent |
| verifier-EE2004-1 | AI 核查代理（verifier-EE2004-1） | 独立复核 | EE2004 | 独立核查 subagent |
| verifier-EE2004-2 | AI 核查代理（verifier-EE2004-2） | 独立复核 | EE2004 | 独立核查 subagent |
| verifier-EE2004-3 | AI 核查代理（verifier-EE2004-3） | 独立复核 | EE2004 | 独立核查 subagent |
| verifier-EE2501-1 | AI 补题代理（verifier-EE2501-1） | 独立复核 | EE2501 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-EE2501-2 | AI 补题代理（verifier-EE2501-2） | 独立复核 | EE2501 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-EE2501-3 | AI 补题代理（verifier-EE2501-3） | 独立复核 | EE2501 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-EE2501-4 | AI 补题代理（verifier-EE2501-4） | 独立复核 | EE2501 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-EE2502-1 | AI 补题代理（verifier-EE2502-1） | 独立复核 | EE2502 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-EE2502-2 | AI 补题代理（verifier-EE2502-2） | 独立复核 | EE2502 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-EE2502-3 | AI 补题代理（verifier-EE2502-3） | 独立复核 | EE2502 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-EE2506A-1 | AI 核查代理（verifier-EE2506A-1） | 独立复核 | EE2506A | 独立核查 subagent |
| verifier-EE3006-1 | AI 核查代理（verifier-EE3006-1） | 独立复核 | EE3006 | 独立核查 subagent |
| verifier-EE3006-2 | AI 核查代理（verifier-EE3006-2） | 独立复核 | EE3006 | 独立核查 subagent |
| verifier-EE3502-2 | AI 核查代理（verifier-EE3502-2） | 独立复核 | EE3502 | 独立核查 subagent |
| verifier-EE3502-3 | AI 核查代理（verifier-EE3502-3） | 独立复核 | EE3502 | 独立核查 subagent |
| verifier-EE3502-4 | AI 核查代理（verifier-EE3502-4） | 独立复核 | EE3502 | 独立核查 subagent |
| verifier-EE3502-5 | AI 核查代理（verifier-EE3502-5） | 独立复核 | EE3502 | 独立核查 subagent |
| verifier-EE4001-1 | AI 补题代理（verifier-EE4001-1） | 独立复核 | EE4001 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-EE4001-2 | AI 补题代理（verifier-EE4001-2） | 独立复核 | EE4001 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-ESS2006-1 | AI 补题代理（verifier-ESS2006-1） | 独立复核 | ESS2006 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-FIN2001-1 | AI 补题代理（verifier-FIN2001-1） | 独立复核 | FIN2001 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-FIN2001-2 | AI 补题代理（verifier-FIN2001-2） | 独立复核 | FIN2001 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-FIN2001-3 | AI 补题代理（verifier-FIN2001-3） | 独立复核 | FIN2001 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-FIN2001-4 | AI 补题代理（verifier-FIN2001-4） | 独立复核 | FIN2001 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-FL1003-1 | AI 补题代理（verifier-FL1003-1） | 独立复核 | FL1003 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-FL1004-1 | AI 补题代理（verifier-FL1004-1） | 独立复核 | FL1004 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-FL1004-2 | AI 补题代理（verifier-FL1004-2） | 独立复核 | FL1004 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-FL1008-1 | AI 补题代理（verifier-FL1008-1） | 独立复核 | FL1008 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-FL1008-2 | AI 补题代理（verifier-FL1008-2） | 独立复核 | FL1008 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-FL1010-1 | AI 补题代理（verifier-FL1010-1） | 独立复核 | FL1010 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-FL1010-2 | AI 补题代理（verifier-FL1010-2） | 独立复核 | FL1010 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-FL1010-3 | AI 补题代理（verifier-FL1010-3） | 独立复核 | FL1010 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-FL1010-4 | AI 补题代理（verifier-FL1010-4） | 独立复核 | FL1010 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-FL1010-5 | AI 补题代理（verifier-FL1010-5） | 独立复核 | FL1010 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-FL1010-6 | AI 补题代理（verifier-FL1010-6） | 独立复核 | FL1010 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-FL1105A-1 | AI 补题代理（verifier-FL1105A-1） | 独立复核 | FL1105A | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-FL1507-1 | AI 补题代理（verifier-FL1507-1） | 独立复核 | FL1507 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-FL1507-10 | AI 补题代理（verifier-FL1507-10） | 独立复核 | FL1507 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-FL1507-11 | AI 补题代理（verifier-FL1507-11） | 独立复核 | FL1507 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-FL1507-12 | AI 补题代理（verifier-FL1507-12） | 独立复核 | FL1507 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-FL1507-2 | AI 补题代理（verifier-FL1507-2） | 独立复核 | FL1507 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-FL1507-3 | AI 补题代理（verifier-FL1507-3） | 独立复核 | FL1507 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-FL1507-4 | AI 补题代理（verifier-FL1507-4） | 独立复核 | FL1507 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-FL1507-5 | AI 补题代理（verifier-FL1507-5） | 独立复核 | FL1507 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-FL1507-6 | AI 补题代理（verifier-FL1507-6） | 独立复核 | FL1507 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-FL1507-7 | AI 补题代理（verifier-FL1507-7） | 独立复核 | FL1507 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-FL1507-8 | AI 补题代理（verifier-FL1507-8） | 独立复核 | FL1507 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-FL1507-9 | AI 补题代理（verifier-FL1507-9） | 独立复核 | FL1507 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-GEOP3007-1 | AI 补题代理（verifier-GEOP3007-1） | 独立复核 | GEOP3007 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-GEOP3008-1 | AI 补题代理（verifier-GEOP3008-1） | 独立复核 | GEOP3008 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-GEOP3009-1 | AI 补题代理（verifier-GEOP3009-1） | 独立复核 | GEOP3009 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-GEOP3009-2 | AI 补题代理（verifier-GEOP3009-2） | 独立复核 | GEOP3009 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-GEOP3009-3 | AI 补题代理（verifier-GEOP3009-3） | 独立复核 | GEOP3009 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-GEOP4010-1 | AI 补题代理（verifier-GEOP4010-1） | 独立复核 | GEOP4010 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-GEOP4010-2 | AI 补题代理（verifier-GEOP4010-2） | 独立复核 | GEOP4010 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-GEOP4011-1 | AI 补题代理（verifier-GEOP4011-1） | 独立复核 | GEOP4011 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-GEOP4013-1 | AI 补题代理（verifier-GEOP4013-1） | 独立复核 | GEOP4013 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-GEOP4013-2 | AI 补题代理（verifier-GEOP4013-2） | 独立复核 | GEOP4013 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-GEOP4013-3 | AI 补题代理（verifier-GEOP4013-3） | 独立复核 | GEOP4013 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-GEOP4013-4 | AI 补题代理（verifier-GEOP4013-4） | 独立复核 | GEOP4013 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-HS1504-1 | AI 补题代理（verifier-HS1504-1） | 独立复核 | HS1504 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-HS1521-1 | AI 补题代理（verifier-HS1521-1） | 独立复核 | HS1521 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-IS3003-1 | AI 核查代理（verifier-IS3003-1） | 独立复核 | IS3003 | 独立核查 subagent |
| verifier-MATH1012-1 | AI 补题代理（verifier-MATH1012-1） | 独立复核 | MATH1012 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-MATH1012-10 | AI 补题代理（verifier-MATH1012-10） | 独立复核 | MATH1012 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-MATH1012-11 | AI 补题代理（verifier-MATH1012-11） | 独立复核 | MATH1012 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-MATH1012-12 | AI 补题代理（verifier-MATH1012-12） | 独立复核 | MATH1012 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-MATH1012-13 | AI 补题代理（verifier-MATH1012-13） | 独立复核 | MATH1012 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-MATH1012-2 | AI 补题代理（verifier-MATH1012-2） | 独立复核 | MATH1012 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-MATH1012-3 | AI 补题代理（verifier-MATH1012-3） | 独立复核 | MATH1012 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-MATH1012-4 | AI 补题代理（verifier-MATH1012-4） | 独立复核 | MATH1012 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-MATH1012-5 | AI 补题代理（verifier-MATH1012-5） | 独立复核 | MATH1012 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-MATH1012-6 | AI 补题代理（verifier-MATH1012-6） | 独立复核 | MATH1012 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-MATH1012-7 | AI 补题代理（verifier-MATH1012-7） | 独立复核 | MATH1012 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-MATH1012-8 | AI 补题代理（verifier-MATH1012-8） | 独立复核 | MATH1012 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-MATH1012-9 | AI 补题代理（verifier-MATH1012-9） | 独立复核 | MATH1012 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-MATH2501-1 | AI 补题代理（verifier-MATH2501-1） | 独立复核 | MATH2501 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-MATH2501-2 | AI 补题代理（verifier-MATH2501-2） | 独立复核 | MATH2501 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-MATH2502-1 | AI 补题代理（verifier-MATH2502-1） | 独立复核 | MATH2502 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-MATH2502-2 | AI 补题代理（verifier-MATH2502-2） | 独立复核 | MATH2502 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-MATH2502-3 | AI 补题代理（verifier-MATH2502-3） | 独立复核 | MATH2502 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-MATH2502-4 | AI 补题代理（verifier-MATH2502-4） | 独立复核 | MATH2502 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-MATH2502-5 | AI 补题代理（verifier-MATH2502-5） | 独立复核 | MATH2502 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-MATH2502-6 | AI 补题代理（verifier-MATH2502-6） | 独立复核 | MATH2502 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-MATH3015-1 | AI 补题代理（verifier-MATH3015-1） | 独立复核 | MATH3015 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-MATH3015-2 | AI 补题代理（verifier-MATH3015-2） | 独立复核 | MATH3015 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-MATH3015-3 | AI 补题代理（verifier-MATH3015-3） | 独立复核 | MATH3015 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-MATH3015-4 | AI 补题代理（verifier-MATH3015-4） | 独立复核 | MATH3015 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-MATH4004-1 | AI 补题代理（verifier-MATH4004-1） | 独立复核 | MATH4004 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-MATH4004-2 | AI 补题代理（verifier-MATH4004-2） | 独立复核 | MATH4004 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-ME2006-1 | AI 补题代理（verifier-ME2006-1） | 独立复核 | ME2006 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-ME2006-2 | AI 补题代理（verifier-ME2006-2） | 独立复核 | ME2006 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-ME2006-3 | AI 补题代理（verifier-ME2006-3） | 独立复核 | ME2006 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-ME2010-1 | AI 补题代理（verifier-ME2010-1） | 独立复核 | ME2010 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-ME2010-2 | AI 补题代理（verifier-ME2010-2） | 独立复核 | ME2010 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-ME2010-3 | AI 补题代理（verifier-ME2010-3） | 独立复核 | ME2010 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-ME2015-1 | AI 补题代理（verifier-ME2015-1） | 独立复核 | ME2015 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-ME2015-2 | AI 补题代理（verifier-ME2015-2） | 独立复核 | ME2015 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-ME2015-3 | AI 补题代理（verifier-ME2015-3） | 独立复核 | ME2015 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-ME2501-1 | AI 补题代理（verifier-ME2501-1） | 独立复核 | ME2501 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-ME2501-2 | AI 补题代理（verifier-ME2501-2） | 独立复核 | ME2501 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-ME2501-3 | AI 补题代理（verifier-ME2501-3） | 独立复核 | ME2501 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-ME2501-4 | AI 补题代理（verifier-ME2501-4） | 独立复核 | ME2501 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-ME3008-1 | AI 补题代理（verifier-ME3008-1） | 独立复核 | ME3008 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-ME4011-1 | AI 补题代理（verifier-ME4011-1） | 独立复核 | ME4011 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-ME4011-2 | AI 补题代理（verifier-ME4011-2） | 独立复核 | ME4011 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-ME4011-3 | AI 补题代理（verifier-ME4011-3） | 独立复核 | ME4011 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-ME4011-4 | AI 补题代理（verifier-ME4011-4） | 独立复核 | ME4011 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-MED2003-1 | AI 补题代理（verifier-MED2003-1） | 独立复核 | MED2003 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-MED2003-2 | AI 补题代理（verifier-MED2003-2） | 独立复核 | MED2003 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-MED2003-3 | AI 补题代理（verifier-MED2003-3） | 独立复核 | MED2003 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-MED2003-4 | AI 补题代理（verifier-MED2003-4） | 独立复核 | MED2003 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-MED2003-5 | AI 补题代理（verifier-MED2003-5） | 独立复核 | MED2003 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-MED2003-6 | AI 补题代理（verifier-MED2003-6） | 独立复核 | MED2003 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-MED2003-7 | AI 补题代理（verifier-MED2003-7） | 独立复核 | MED2003 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-MED2003-8 | AI 补题代理（verifier-MED2003-8） | 独立复核 | MED2003 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-MIL1001-1 | AI 核查代理（verifier-MIL1001-1） | 独立复核 | MIL1001 | 独立核查 subagent |
| verifier-MNSC3008-1 | AI 补题代理（verifier-MNSC3008-1） | 独立复核 | MNSC3008 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-MNSC3008-10 | AI 补题代理（verifier-MNSC3008-10） | 独立复核 | MNSC3008 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-MNSC3008-11 | AI 补题代理（verifier-MNSC3008-11） | 独立复核 | MNSC3008 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-MNSC3008-12 | AI 补题代理（verifier-MNSC3008-12） | 独立复核 | MNSC3008 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-MNSC3008-13 | AI 补题代理（verifier-MNSC3008-13） | 独立复核 | MNSC3008 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-MNSC3008-14 | AI 补题代理（verifier-MNSC3008-14） | 独立复核 | MNSC3008 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-MNSC3008-15 | AI 补题代理（verifier-MNSC3008-15） | 独立复核 | MNSC3008 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-MNSC3008-2 | AI 补题代理（verifier-MNSC3008-2） | 独立复核 | MNSC3008 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-MNSC3008-3 | AI 补题代理（verifier-MNSC3008-3） | 独立复核 | MNSC3008 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-MNSC3008-4 | AI 补题代理（verifier-MNSC3008-4） | 独立复核 | MNSC3008 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-MNSC3008-5 | AI 补题代理（verifier-MNSC3008-5） | 独立复核 | MNSC3008 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-MNSC3008-6 | AI 补题代理（verifier-MNSC3008-6） | 独立复核 | MNSC3008 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-MNSC3008-7 | AI 补题代理（verifier-MNSC3008-7） | 独立复核 | MNSC3008 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-MNSC3008-8 | AI 补题代理（verifier-MNSC3008-8） | 独立复核 | MNSC3008 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-MNSC3008-9 | AI 补题代理（verifier-MNSC3008-9） | 独立复核 | MNSC3008 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-NSE3006-1 | AI 补题代理（verifier-NSE3006-1） | 独立复核 | NSE3006 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-NSE3006-2 | AI 补题代理（verifier-NSE3006-2） | 独立复核 | NSE3006 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-NSE3006-3 | AI 补题代理（verifier-NSE3006-3） | 独立复核 | NSE3006 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-NSE3006-4 | AI 补题代理（verifier-NSE3006-4） | 独立复核 | NSE3006 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-NSE3006-5 | AI 补题代理（verifier-NSE3006-5） | 独立复核 | NSE3006 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-NSE3006-6 | AI 补题代理（verifier-NSE3006-6） | 独立复核 | NSE3006 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-PHYS1006-1 | AI 补题代理（verifier-PHYS1006-1） | 独立复核 | PHYS1006 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-PHYS1006-2 | AI 补题代理（verifier-PHYS1006-2） | 独立复核 | PHYS1006 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-PHYS1007-1 | AI 补题代理（verifier-PHYS1007-1） | 独立复核 | PHYS1007 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-PHYS1007-2 | AI 补题代理（verifier-PHYS1007-2） | 独立复核 | PHYS1007 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-PHYS1008A-1 | AI 补题代理（verifier-PHYS1008A-1） | 独立复核 | PHYS1008A | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-PHYS1008A-2 | AI 补题代理（verifier-PHYS1008A-2） | 独立复核 | PHYS1008A | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-PHYS1008B-1 | AI 核查代理（verifier-PHYS1008B-1） | 独立复核 | PHYS1008B | 独立核查 subagent |
| verifier-PHYS1009B-1 | AI 核查代理（verifier-PHYS1009B-1） | 独立复核 | PHYS1009B | 独立核查 subagent |
| verifier-PHYS1009B-2 | AI 核查代理（verifier-PHYS1009B-2） | 独立复核 | PHYS1009B | 独立核查 subagent |
| verifier-PHYS1009B-3 | AI 核查代理（verifier-PHYS1009B-3） | 独立复核 | PHYS1009B | 独立核查 subagent |
| verifier-PHYS3001-1 | AI 补题代理（verifier-PHYS3001-1） | 独立复核 | PHYS3001 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-PHYS3001-2 | AI 补题代理（verifier-PHYS3001-2） | 独立复核 | PHYS3001 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-PHYS3001-3 | AI 补题代理（verifier-PHYS3001-3） | 独立复核 | PHYS3001 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-PHYS3001-4 | AI 补题代理（verifier-PHYS3001-4） | 独立复核 | PHYS3001 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-PHYS3005-1 | AI 补题代理（verifier-PHYS3005-1） | 独立复核 | PHYS3005 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-PHYS3005-2 | AI 补题代理（verifier-PHYS3005-2） | 独立复核 | PHYS3005 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-PHYS3005-3 | AI 补题代理（verifier-PHYS3005-3） | 独立复核 | PHYS3005 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-PHYS3005-4 | AI 补题代理（verifier-PHYS3005-4） | 独立复核 | PHYS3005 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-PHYS3005-5 | AI 补题代理（verifier-PHYS3005-5） | 独立复核 | PHYS3005 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-PHYS3005-6 | AI 补题代理（verifier-PHYS3005-6） | 独立复核 | PHYS3005 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-PHYS3005-7 | AI 补题代理（verifier-PHYS3005-7） | 独立复核 | PHYS3005 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-PHYS3005-8 | AI 补题代理（verifier-PHYS3005-8） | 独立复核 | PHYS3005 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-PLNT3006-1 | AI 补题代理（verifier-PLNT3006-1） | 独立复核 | PLNT3006 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-PLNT3006-2 | AI 补题代理（verifier-PLNT3006-2） | 独立复核 | PLNT3006 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-STAT3001-1 | AI 补题代理（verifier-STAT3001-1） | 独立复核 | STAT3001 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-STAT3001-2 | AI 补题代理（verifier-STAT3001-2） | 独立复核 | STAT3001 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-STAT3001-3 | AI 补题代理（verifier-STAT3001-3） | 独立复核 | STAT3001 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-STAT3001-4 | AI 补题代理（verifier-STAT3001-4） | 独立复核 | STAT3001 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-STAT3002-1 | AI 补题代理（verifier-STAT3002-1） | 独立复核 | STAT3002 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-STAT3002-2 | AI 补题代理（verifier-STAT3002-2） | 独立复核 | STAT3002 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-STAT3002-3 | AI 补题代理（verifier-STAT3002-3） | 独立复核 | STAT3002 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-STAT3002-4 | AI 补题代理（verifier-STAT3002-4） | 独立复核 | STAT3002 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-STAT3003-1 | AI 补题代理（verifier-STAT3003-1） | 独立复核 | STAT3003 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
| verifier-STAT3003-2 | AI 补题代理（verifier-STAT3003-2） | 独立复核 | STAT3003 | 由主对话调度的 subagent；来源与授权记录见 NOTICE.md |
