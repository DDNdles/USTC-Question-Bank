# 课程许愿清单

本清单汇总**以也西书架为源、尚未入库、可许愿补题**的课程，方便直接对 Agent 许愿或认领。
当前可许愿候选 **198** 门：优先候选 68 门（书架有试卷/作业索引），待核候选 130 门（目前仅见讲义/笔记/实验/项目）。

## 怎么许愿

- 对 Agent 说：「给 `PHYS3005` 受控热核聚变导论补题」。流程与规则见 [AGENTS.md](../../AGENTS.md)。
- 或在 GitHub 提 [许愿 Issue](https://github.com/DDNdles/USTC-Question-Bank/issues/new?template=wish.yml)。
- 点击课号可打开也西书架对应的课程 JSON，查看原始条目与出处。
- 本清单由 `scripts/build_wishlist.py` 生成；课程入库或书架更新后重新运行即可刷新。

## 统计口径

| 项目 | 数量 |
| --- | ---: |
| 也西书架索引课程总数 | 1184 |
| 书架有资源（`has_resources=true`） | 405 |
| 仓库已入库课程 | 195 |
| 其中也西书架有资源 | 185 |
| 书架有资源但未入库 | 220 |
| 已确认并入别名 | 1 |
| 已核查暂不可录（`skipped` / `blocked`） | 21 |
| **可许愿候选** | **198** |
| 优先候选（含试卷/作业索引） | 68 |
| 待核候选（仅讲义/笔记/实验/项目） | 130 |

口径说明：

- 候选 = 书架 `has_resources=true` 且仓库尚无该课号目录，排除 [COURSE_AUTHORS.md](../../COURSE_AUTHORS.md) 已记为 `skipped` / `blocked` 的课程与已确认别名。
- “优先/待核”只按书架索引标注的材料类型分层，**不代表已核对题面完整或答案可靠**；录入前仍须按 [AGENTS.md](../../AGENTS.md) 打开原件逐份核对。
- 机器可读版本见 [`courses.tsv`](courses.tsv)。

## A. 优先候选：书架有试卷/作业（68 门）

> 书架索引标为 `exams` / `homework`。其中部分资源可能只有答案、回忆版考点或缺少题干，仍需逐份核对。

| 课号 | 课程 | 书架材料 | 备注 |
| --- | --- | --- | --- |
| [`GEOP3006`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/GEOP3006.json) | 空间探测综合实验 | 作业 5 | — |
| [`PHYS3005`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/PHYS3005.json) | 受控热核聚变导论 | 试卷 1、作业 3、讲义 2 | — |
| [`022095`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/022095.json) | 量子力学C | 试卷 3、讲义 2 | — |
| [`EE2502`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/EE2502.json) | 数字电路 | 试卷 2、作业 1、讲义 2 | — |
| [`004031`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/004031.json) | 核电子学实验 | 作业 3 | — |
| [`003158`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/003158.json) | 量子物理 | 试卷 1、作业 1、讲义 3 | 同名已入库：`PHYS1010`，录入前核对是否别名或重复 |
| [`019060`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/019060.json) | 物理有机化学 | 试卷 1、作业 1、讲义 3 | — |
| [`019128`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/019128.json) | 化工原理 | 试卷 2、讲义 3 | — |
| [`FIN2001`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/FIN2001.json) | 经济学基础 | 试卷 1、作业 1、讲义 3 | — |
| [`GEOP3009`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/GEOP3009.json) | 空间物理学导论 | 作业 2、讲义 3 | — |
| [`014127`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/014127.json) | 材料物性 | 作业 2、讲义 2 | — |
| [`019175`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/019175.json) | 分析化学I | 试卷 1、作业 1、讲义 2 | — |
| [`ASTRON1501`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/ASTRON1501.json) | 天体物理概观 | 试卷 2、讲义 2 | — |
| [`MATH2502`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/MATH2502.json) | 微分方程概论 | 试卷 2、讲义 2 | — |
| [`007185`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/007185.json) | 等离子体物理 | 作业 2、讲义 1 | — |
| [`009171`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/009171.json) | 机械制图及CAD(B) | 试卷 1、作业 1、讲义 1 | — |
| [`017164`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/017164.json) | 时间序列分析A | 试卷 2、讲义 1 | — |
| [`203001`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/203001.json) | 先进光子物理 | 作业 2 | — |
| [`HS1528`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/HS1528.json) | 日本社会文化解读(双语课程) | 作业 2 | — |
| [`HS1551`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/HS1551.json) | 交响乐赏析 | 作业 2 | — |
| [`003142`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/003142.json) | 物理化学基础实验(上) | 作业 1、项目 4 | — |
| [`STAT3002`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/STAT3002.json) | 实用统计软件 | 作业 1、讲义 2、项目 2 | — |
| [`003151`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/003151.json) | 量子化学 | 试卷 1、讲义 3 | — |
| [`004139`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/004139.json) | 等离子体物理导论 | 试卷 1、讲义 3 | — |
| [`007282`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/007282.json) | 空间探测仪器原理与方法 | 作业 1、讲义 3 | — |
| [`019167`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/019167.json) | 合成化学 | 试卷 1、讲义 3 | — |
| [`003156`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/003156.json) | 物理化学III | 作业 1、讲义 1、项目 1 | — |
| [`014014`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/014014.json) | 固体物理 | 作业 1、讲义 2 | — |
| [`019172`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/019172.json) | 应用量子化学 | 作业 1、讲义 2 | — |
| [`AI2001A`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/AI2001A.json) | 人工智能导论A | 试卷 1、讲义 2 | — |
| [`CHEM3002`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/CHEM3002.json) | 分子光谱学基础 | 试卷 1、讲义 2 | — |
| [`003056`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/003056.json) | 物理化学B | 作业 1、讲义 1 | — |
| [`008185`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/008185.json) | 分子生物学I | 试卷 1、讲义 1 | — |
| [`008198`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/008198.json) | 基础生态学 | 作业 1、讲义 1 | — |
| [`009175`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/009175.json) | 传感器及测试技术 | 作业 1、讲义 1 | — |
| [`017162`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/017162.json) | 多元统计分析A | 试卷 1、讲义 1 | — |
| [`017703`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/017703.json) | 金融衍生品 | 作业 1、讲义 1 | — |
| [`210503`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/210503.json) | 数据结构与数据库 | 试卷 1、讲义 1 | — |
| [`BIO1506G`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/BIO1506G.json) | 脑科学与认知科学导论 | 试卷 1、讲义 1 | — |
| [`FL1105A`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/FL1105A.json) | 学术英语读写 | 作业 1、项目 1 | — |
| [`FL1507`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/FL1507.json) | 德国语言与文化(中级) | 作业 1、讲义 1 | — |
| [`HS1534`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/HS1534.json) | 社会心理学 | 作业 1、讲义 1 | — |
| [`HS1611`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/HS1611.json) | 当我们谈论科学时 | 试卷 1、讲义 1 | — |
| [`MATH4002`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/MATH4002.json) | 算法基础 | 作业 1、项目 1 | 同名已入库：`011146`，录入前核对是否别名或重复 |
| [`ME2006`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/ME2006.json) | 理论力学B | 作业 1、讲义 1 | 同名已入库：`022056`，录入前核对是否别名或重复 |
| [`NSE3006`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/NSE3006.json) | 反应堆物理 | 试卷 1、讲义 1 | — |
| [`STAT3003`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/STAT3003.json) | 统计算法基础 | 试卷 1、讲义 1 | — |
| [`001362`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/001362.json) | 小波分析 | 试卷 1 | — |
| [`007001`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/007001.json) | 流体力学 | 试卷 1 | — |
| [`007290`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/007290.json) | 矿床学与矿相学 | 试卷 1 | — |
| [`013149`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/013149.json) | 工程热力学B | 试卷 1 | — |
| [`017048`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/017048.json) | 概率论 | 试卷 1 | 同名已入库：`MATH3007`，录入前核对是否别名或重复 |
| [`017166`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/017166.json) | 凸优化 | 试卷 1 | — |
| [`BIO2701`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/BIO2701.json) | 生命科学前沿I | 作业 1 | — |
| [`CHEM4004`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/CHEM4004.json) | 金属有机化学导论 | 试卷 1 | — |
| [`FL1004`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/FL1004.json) | 英语交流II | 试卷 1 | — |
| [`GEOP3007`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/GEOP3007.json) | 流体力学 | 试卷 1 | — |
| [`GEOP4011`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/GEOP4011.json) | 遥感技术 | 试卷 1 | — |
| [`GEOP4013`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/GEOP4013.json) | 行星大气 | 试卷 1 | — |
| [`HS1521`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/HS1521.json) | 天文学史 | 试卷 1 | — |
| [`HS1648`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/HS1648.json) | 生活中的公共事务 | 作业 1 | — |
| [`MATH2501`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/MATH2501.json) | 复变函数(化学) | 试卷 1 | — |
| [`ME2010`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/ME2010.json) | 材料力学A | 试卷 1 | — |
| [`ME2015`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/ME2015.json) | 工程材料及成型技术基础 | 试卷 1 | — |
| [`ME4011`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/ME4011.json) | 振动理论 | 作业 1 | — |
| [`PHYS3003`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/PHYS3003.json) | 量子精密测量 | 试卷 1 | — |
| [`PLNT3006`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/PLNT3006.json) | 天体生物学 | 作业 1 | — |
| [`STAT3001`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/STAT3001.json) | 机器学习方法 | 试卷 1 | — |

## B. 待核候选：仅讲义/笔记/实验/项目（130 门）

> 书架索引目前只标了 `study` / `projects`，需打开核对是否含可独立作答的题目；若没有则跳过，不硬凑。

| 课号 | 课程 | 书架材料 | 备注 |
| --- | --- | --- | --- |
| [`EE1508`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/EE1508.json) | 电子设计实践基础 | 讲义 14、项目 1 | — |
| [`EE2501`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/EE2501.json) | 电子技术基础 | 讲义 5 | — |
| [`PHYS1008A`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/PHYS1008A.json) | 大学物理-基础实验A | 讲义 2、项目 3 | — |
| [`003024`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/003024.json) | 统计力学 | 讲义 4 | — |
| [`EE4001`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/EE4001.json) | 芯片设计实践 | 讲义 3、项目 1 | — |
| [`001M06`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/001M06.json) | 计算机图形学前沿 | 讲义 2、项目 1 | — |
| [`FL1005`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/FL1005.json) | 英语读写I | 讲义 3 | — |
| [`FL1011`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/FL1011.json) | 英语读写进阶II | 讲义 3 | — |
| [`GEOP3008`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/GEOP3008.json) | 磁流体力学 | 讲义 3 | — |
| [`HS1593`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/HS1593.json) | 西方文明史 | 项目 3 | — |
| [`HS1651`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/HS1651.json) | 西方音乐通史 | 讲义 1、项目 2 | — |
| [`MATH3013`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/MATH3013.json) | 概率论进阶 | 讲义 3 | — |
| [`002122`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/002122.json) | 半导体器件原理 | 讲义 2 | — |
| [`003044`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/003044.json) | 物理化学实验 | 讲义 1、项目 1 | — |
| [`005101`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/005101.json) | 计算力学基础 | 项目 2 | — |
| [`007277`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/007277.json) | 大气探测学 | 讲义 2 | — |
| [`008062`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/008062.json) | 植物生理学 | 讲义 2 | — |
| [`008074`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/008074.json) | 遗传学 | 讲义 2 | — |
| [`014007`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/014007.json) | 固体材料结构基础 | 讲义 2 | — |
| [`019176`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/019176.json) | 分析化学II | 讲义 2 | — |
| [`025148`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/025148.json) | 新闻学概论 | 讲义 2 | — |
| [`BIO3001`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/BIO3001.json) | 生物化学A1 | 讲义 2 | — |
| [`BIO3002`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/BIO3002.json) | 生物化学A2 | 讲义 2 | — |
| [`CHEM3003`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/CHEM3003.json) | 化学动力学基础 | 讲义 2 | — |
| [`CS1502`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/CS1502.json) | 计算机系统详解 | 项目 2 | — |
| [`CS1505`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/CS1505.json) | Java软件开发基础 | 讲义 2 | — |
| [`CS1507`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/CS1507.json) | Python与深度学习基础 | 讲义 1、项目 1 | — |
| [`CS2502B`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/CS2502B.json) | 数据结构B | 讲义 2 | — |
| [`EE1501`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/EE1501.json) | 物联网导论 | 讲义 1、项目 1 | — |
| [`EE1506`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/EE1506.json) | 单片机应用 | 项目 2 | — |
| [`FL1006`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/FL1006.json) | 英语读写II | 讲义 2 | — |
| [`FL1008`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/FL1008.json) | 英语交流进阶II | 讲义 2 | — |
| [`FL1010`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/FL1010.json) | 英语读写进阶I | 讲义 2 | — |
| [`FL1506`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/FL1506.json) | 德国语言与文化(初级) | 讲义 2 | — |
| [`GEOP4010`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/GEOP4010.json) | 空间环境与航天工程 | 讲义 1、项目 1 | — |
| [`HS1504`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/HS1504.json) | 科技考古概论 | 讲义 2 | — |
| [`HS1581`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/HS1581.json) | 中国传统医学思想与文化 | 讲义 2 | — |
| [`HS1606`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/HS1606.json) | 化学与艺术-手工印染 | 讲义 1、项目 1 | — |
| [`MATH3015`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/MATH3015.json) | 组合学进阶 | 讲义 2 | — |
| [`ME1501`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/ME1501.json) | 机器人设计与制作 | 项目 2 | — |
| [`MED2003`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/MED2003.json) | 生理学 | 讲义 2 | — |
| [`003143`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/003143.json) | 物理化学基础实验(下) | 项目 1 | — |
| [`003145`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/003145.json) | 化学物理进展 | 项目 1 | — |
| [`004120`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/004120.json) | 气体放电原理 | 讲义 1 | — |
| [`005151`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/005151.json) | 实验力学 | 讲义 1 | — |
| [`006205`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/006205.json) | 信号建模与算法实践 | 项目 1 | — |
| [`007167`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/007167.json) | 普通天文学 | 讲义 1 | — |
| [`007249`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/007249.json) | 地球化学 | 讲义 1 | — |
| [`007281`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/007281.json) | 遥感气象学 | 讲义 1 | — |
| [`007286`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/007286.json) | 天气学 | 讲义 1 | — |
| [`007314`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/007314.json) | 科学计算与程序设计 | 讲义 1 | — |
| [`008108`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/008108.json) | 生理学 | 讲义 1 | — |
| [`008137`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/008137.json) | 药物化学 | 讲义 1 | — |
| [`008144`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/008144.json) | 普通生物学 | 讲义 1 | — |
| [`008190`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/008190.json) | 免疫生物学I | 讲义 1 | — |
| [`008191`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/008191.json) | 生理学实验 | 项目 1 | — |
| [`008193`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/008193.json) | 免疫生物学II | 讲义 1 | — |
| [`008508`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/008508.json) | 分子生物学 | 讲义 1 | — |
| [`008704`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/008704.json) | 细胞生物学I | 讲义 1 | — |
| [`009103`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/009103.json) | 自动控制原理 | 讲义 1 | 同名已入库：`010159`，录入前核对是否别名或重复 |
| [`013X08`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/013X08.json) | 张量初步 | 讲义 1 | — |
| [`014145`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/014145.json) | 材料制备与加工 | 讲义 1 | — |
| [`015005`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/015005.json) | 微观经济学 | 讲义 1 | — |
| [`015039`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/015039.json) | 市场营销学 | 讲义 1 | — |
| [`017123`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/017123.json) | 计量经济学 | 讲义 1 | — |
| [`017137`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/017137.json) | 金融学导论 | 讲义 1 | — |
| [`019029`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/019029.json) | 仪器分析实验 | 项目 1 | — |
| [`019040`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/019040.json) | 环境化学 | 讲义 1 | — |
| [`019080`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/019080.json) | 普通化学实验 | 讲义 1 | — |
| [`019147`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/019147.json) | 无机化学基础实验(上) | 项目 1 | — |
| [`019151`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/019151.json) | 有机化学基础实验(上) | 讲义 1 | — |
| [`019173`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/019173.json) | 有机结构分析 | 讲义 1 | — |
| [`019174`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/019174.json) | 无机与分析化学实验 | 讲义 1 | — |
| [`020011`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/020011.json) | 高分子化学 | 讲义 1 | — |
| [`038008`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/038008.json) | 近代光学基础 | 项目 1 | — |
| [`038011`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/038011.json) | 量子信息导论 | 讲义 1 | — |
| [`219005`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/219005.json) | 数字集成电路设计 | 讲义 1 | — |
| [`BADM2003`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/BADM2003.json) | 会计学原理 | 讲义 1 | — |
| [`BIO1501`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/BIO1501.json) | 生命科学导论实验 | 项目 1 | — |
| [`BIO1502`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/BIO1502.json) | 生命科学与医学导论 | 讲义 1 | — |
| [`BIO1504G`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/BIO1504G.json) | 人体健康与疾病 | 讲义 1 | — |
| [`BIO1505G`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/BIO1505G.json) | 生物技术与生命科学 | 讲义 1 | — |
| [`BIO1510`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/BIO1510.json) | 解码生命信息 | 项目 1 | — |
| [`BIO3004`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/BIO3004.json) | 分子生物学研讨 | 讲义 1 | — |
| [`BIO3005`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/BIO3005.json) | 细胞生物学研讨 | 讲义 1 | — |
| [`BIO3701`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/BIO3701.json) | 生物医学论文写作 | 讲义 1 | — |
| [`CHEM1501`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/CHEM1501.json) | 生活中的化学科普实验 | 讲义 1 | — |
| [`CS1514`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/CS1514.json) | 面向交叉学科的Python程序设计与跨学科实践 | 项目 1 | — |
| [`CS1515`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/CS1515.json) | Python科学计算基础 | 讲义 1 | — |
| [`EE1513`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/EE1513.json) | 文本表征学习 | 项目 1 | — |
| [`ESS1509`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/ESS1509.json) | 地球物理与地球演化 | 讲义 1 | — |
| [`ESS2006`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/ESS2006.json) | 地球和空间科学基础 | 讲义 1 | — |
| [`ESS4002`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/ESS4002.json) | 航天电子电路设计 | 讲义 1 | — |
| [`ESS4004`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/ESS4004.json) | 航天器轨道动力学 | 讲义 1 | — |
| [`FIN1503`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/FIN1503.json) | 证券理论与实务 | 讲义 1 | — |
| [`FIN3002`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/FIN3002.json) | 货币金融学 | 讲义 1 | — |
| [`FL1003`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/FL1003.json) | 英语交流I | 讲义 1 | — |
| [`FL1007`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/FL1007.json) | 英语交流进阶I | 讲义 1 | — |
| [`FL1103A`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/FL1103A.json) | 跨文化交流 | 讲义 1 | — |
| [`GEOP3003`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/GEOP3003.json) | 重力与固体潮 | 项目 1 | — |
| [`GEOP3005`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/GEOP3005.json) | 空间探测基础实习 | 讲义 1 | — |
| [`GEOP4003`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/GEOP4003.json) | 地震勘探引论 | 项目 1 | — |
| [`GEOP4017`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/GEOP4017.json) | 地质学与大地构造概论 | 讲义 1 | — |
| [`HS1509M`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/HS1509M.json) | 经济与社会：如何用决策思维洞察生活 | 讲义 1 | — |
| [`HS1519`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/HS1519.json) | 中国文化史 | 讲义 1 | — |
| [`HS1536`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/HS1536.json) | 大学生健康教育 | 讲义 1 | — |
| [`HS1560`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/HS1560.json) | 电影音乐艺术 | 项目 1 | — |
| [`HS1577M`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/HS1577M.json) | 欧洲文明的现代历程 | 项目 1 | — |
| [`HS1584`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/HS1584.json) | 当代科技艺术 | 项目 1 | — |
| [`HS1589`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/HS1589.json) | 元宇宙导论 | 项目 1 | — |
| [`HS1590`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/HS1590.json) | 中国纸墨笔砚 | 讲义 1 | — |
| [`HS1634`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/HS1634.json) | 宋代美学 | 讲义 1 | — |
| [`HS1653`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/HS1653.json) | 音乐来信——走进交响世界 | 讲义 1 | — |
| [`HS2001`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/HS2001.json) | 科学、技术与工程导论 | 讲义 1 | — |
| [`MATH1012`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/MATH1012.json) | 微积分II | 讲义 1 | — |
| [`MATH3701`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/MATH3701.json) | 华罗庚讨论班(H) | 讲义 1 | — |
| [`MATH4004`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/MATH4004.json) | 现代概率方法导论 | 讲义 1 | — |
| [`ME2012`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/ME2012.json) | 工程计算方法 | 讲义 1 | — |
| [`ME2013`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/ME2013.json) | 统计热力学 | 讲义 1 | — |
| [`ME2501`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/ME2501.json) | 材料力学B | 讲义 1 | — |
| [`ME3008`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/ME3008.json) | 机械设计基础II | 讲义 1 | — |
| [`MED1502`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/MED1502.json) | 人体结构、功能与疾病 | 讲义 1 | — |
| [`MNSC3008`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/MNSC3008.json) | 数据分析编程基础 | 讲义 1 | — |
| [`NNM1501`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/NNM1501.json) | VR/AR/MR技术创意设计与应用 | 项目 1 | — |
| [`NSE4009`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/NSE4009.json) | 加速器理论基础 | 讲义 1 | — |
| [`PHYS1006`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/PHYS1006.json) | 大学物理I | 讲义 1 | — |
| [`PHYS1007`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/PHYS1007.json) | 大学物理II | 讲义 1 | — |
| [`PHYS3001`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/PHYS3001.json) | 激光原理与技术 | 讲义 1 | — |
| [`PHYS4002`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/PHYS4002.json) | 核与粒子物理导论 | 讲义 1 | — |
| [`WZ206001M`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/WZ206001M.json) | 人工智能原理与算法 | 讲义 1 | — |

## C. 已核查暂不可录（21 门）

> 以下课程已在上一批核查中确认无可独立作答题目或来源不可访问，不再作为许愿候选；详细过程见 [批次报告](../xinzhi-shelf-intake-report/REPORT.md)。

| 课号 | 课程 | 状态 | 原因 |
| --- | --- | --- | --- |
| [`006204`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/006204.json) | 光通信网络基础 | `skipped` | no_question: 资源0为课程页 Week1–Week10 讲义课件（共528页幻灯片），仅含知识点讲授，无完整可独立作答的习题/测验/考试题，未创建课程目录 |
| [`010217`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/010217.json) | 系统与控制实验(1) | `skipped` | no_question: 两个资源共4个附件均为实验指导书/讲义（2025传感器讲义、自控原理实验指导书、测速发电机、自整角机与旋转变压器实验），仅含实验原理、步骤、数据记录表与依赖实验结果的实验报告思考题，无完整可独立作答的试题/习题，未创建课程目录 |
| [`011044`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/011044.json) | 计算机导论 | `skipped` | no_question: 资源0为4页课程报告《计算思维在计算机学科中的体现》（PDF+TeX，作者孙旭磊），仅含议论文正文与参考文献，无可独立作答的题目/题号/选项/答案，未创建课程目录 |
| [`011152`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/011152.json) | 模拟与数字电路实验 | `skipped` | no_question: 四个资源分别为数字逻辑实验课件PPT、数字逻辑实验指导讲义、数字逻辑进阶实验课件/报告/工程目录与数字电路实验LED大作业生成器项目，均为课件、实验指导或工程代码，仅含依赖实验装置/学生本人设计的实验任务，无完整可独立作答的题目，未创建课程目录 |
| [`033001`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/033001.json) | 编译原理B | `skipped` | 资源0为编译原理B实验压缩包（Tiny C 编译器实验代码框架、测试源码与4份实验指导PDF，共12页），仅为实验说明与代码补全任务，无完整可独立作答的题目，未创建课程目录 |
| [`210067`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/210067.json) | 近世代数与数论 | `skipped` | no_question: 资源0为2019课程主页，所有Course1作业/课件链接均404不可访问（no_accessible_content）；资源1为13页手写复习提纲扫描版，仅知识点/定理总结与讲解示例，无完整可独立作答题目（no_question）；未创建课程目录 |
| [`210072`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/210072.json) | 算法分析与设计 | `skipped` | 全部资源均无完整可独立作答题目：资源 0 为 2021 期末考试回忆版考点清单（only_topic/incomplete_question），未创建课程目录 |
| [`210703`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/210703.json) | 电子设计实践I | `skipped` | no_question：资源为课程总结/实验报告式学习笔记（7页），仅含实验目的、指标与感受，无完整可独立作答题目，按规范不录题、不建课程 |
| [`210706`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/210706.json) | 脑与认知科学导论 | `skipped` | no_question: 3 个资源均为评课社区学习资料（复习知识点/总结（上）（下）/知识点总结补充与复习提纲），仅含知识点梳理与背诵提纲，无完整可独立作答的试卷/作业/习题，未创建课程目录 |
| [`219006`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/219006.json) | 集成电路工艺原理 | `skipped` | all_resources_no_question: 两份资源均为课程讲义/笔记，仅含知识点整理与考点提示，无完整可独立作答的题面 |
| [`AI3003`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/AI3003.json) | 深度学习基础 | `skipped` | no_question: 资源0为 GitHub 课程大作业项目仓库（cbyybc/deeplearning，含模型代码、实验输出与实验报告 LaTeX），资源1为课程大作业说明 PDF（9页，任务要求/数据说明/提交要求），均无完整可独立作答的题目，按规范不录题、未创建课程目录 |
| [`CS2701`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/CS2701.json) | 图论(H) | `skipped` | no_question：资源为45页手写课堂讲义（定义、定理与证明），无作业/考试题面，未录入题目 |
| [`CS4004`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/CS4004.json) | 区块链技术与应用 | `skipped` | no_question: 5个资源均为评课社区学习资料（2026大抄、课程知识点与共识协议复习笔记、期末大抄、速查表、以太坊专题扫描书页），仅含知识点整理、公式速查与概念介绍，无完整可独立作答的题目，未创建课程目录 |
| [`CS4009`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/CS4009.json) | 程序设计进阶与实践 | `skipped` | no_question: 资源0为 01117502 程序设计II 教师课程网站（11 讲 C/C++ 课件 PDF，共745页，仅讲授知识点与 POJ 例题/思考题引用，无完整试卷或习题集，且课程号与 CS4009 不一致）；资源1为单人 Java 大作业源码仓库（无题面）；资源2为 2022 春实验源码/学生实验报告与12份软件工程课件（共1227页/张，无独立习题或试卷）。全部跳过，未创建课程目录 |
| [`CS4027`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/CS4027.json) | 人工智能安全 | `skipped` | no_question: 资源0为机器学习/深度学习课程仓库（含人工智能安全考核报告、PPT、实验报告/代码与算法笔记），资源1为 MNIST 入门教学代码仓库（README、讲稿、代码与数据集），两资源均无完整可独立作答的题面，未创建课程目录 |
| [`CS4033`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/CS4033.json) | 网络系统实验 | `skipped` | no_question: 资源0为 GitHub Kobe972/ustc_course_plus 仓库“网络系统实验”实验项目目录（1093个文件：RIP 与 exp1–exp7 实验源码、测试、实验 README、学生实验报告与综合实验讲解 PPT），无完整可独立作答的题目，未创建课程目录 |
| [`EE3007`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/EE3007.json) | 机器人创新实践 | `skipped` | no_question: 两个附件均为 RoboPRO 软件中文手册与慧鱼小车拼装手册，无完整可独立作答的题目；不创建课程目录 |
| [`EE4501`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/EE4501.json) | 脑机接口 | `skipped` | no_question |
| [`FS1001`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/FS1001.json) | “科学与社会”研讨课 | `blocked` | blocked_download: 资源0为梁永祺《怎样写一篇(学位)论文》（2021-05-11）公开写作指南 HTML，仅含写作规范建议，无可独立作答的题目；资源1为 GitHub 项目仓库链接，当前返回 404（API 404、Wayback 无快照、GitHub 搜索无同名仓库），无法访问且未发现题目。两资源均无题，未创建课程目录。 |
| [`HS1531`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/HS1531.json) | 大学生心理学 | `skipped` | no_question: 资源0为文献检索作业(1-3)与期末论文指导说明及参考论文样例，资源1为绪论课件PPT，均无完整可独立作答的题目 |
| [`IS3002`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/IS3002.json) | 复杂系统分析 | `skipped` | no_question：书架资源为课程实验报告、项目代码与演示 PPT，核查仓库 2900 个条目后未发现完整可独立作答的题目，不建课程目录。 |

## D. 已确认别名 / 并入（1 门）

| 课号 | 课程 | 已并入 | 说明 |
| --- | --- | --- | --- |
| [`CS2502A`](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/CS2502A.json) | 数据结构A | `210070` | 已确认是 `210070` 数据结构及其算法的别名，资源已并入 `210070`，不单独许愿。 |

## 重新生成

```bash
python scripts/build_wishlist.py
python scripts/build_wishlist.py --check  # 校验已提交清单是否最新
```

脚本默认在线读取也西书架索引与单课 JSON，并缓存到 `temp/wishlist-cache/`；离线时可用 `--courses-dir` 指向已下载的书架课程 JSON 目录。
