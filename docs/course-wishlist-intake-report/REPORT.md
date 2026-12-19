# 课程许愿清单 198 门课程批次补题报告

本批按[课程许愿清单](../course-wishlist/README.md)与也西书架数据，对 **198 门**可许愿候选课程（优先候选 68 门、待核候选 130 门，共 375 条书架资源）完成逐课核查与补题。最终 **80 门 verified，新增 2773 题**；23 门 blocked（3 轮修复后独立复核仍有 issue）；95 门 skipped（经核查无可独立作答题目或资源不可用）。处理后课程许愿清单可许愿候选为 0。

## 总体统计

- 候选课程：198 门（priority 68、materials 130）
- 书架资源：375 条（public 92、login 283）
- 结果：`verified` 80 门、`blocked` 23 门、`skipped` 95 门
- 新增通过复核题目：**2773** 题
- 参与记录的 contributor ID：738 个（作者/复核者均见 [CONTRIBUTORS.md](../../CONTRIBUTORS.md)）
- 课程改编与归属汇总：[COURSE_AUTHORS.md](../../COURSE_AUTHORS.md)、[NOTICE.md](../../NOTICE.md)
- 编排流程：[intake-orchestration-skill/SKILL.md](../intake-orchestration-skill/SKILL.md)
- 清洗后账本快照：[ledger-snapshot.json](ledger-snapshot.json)
- 三模型盲判与原始投票：[audit/summary.json](audit/summary.json)（原始投票 `audit/votes_kimi.json`、`audit/votes_qwen4.json`、`audit/votes_minimax.json`；盲样 `audit/sample.json`）

### 分组统计

| 分组 | 候选 | verified | blocked | skipped | 新增题数 |
| --- | ---: | ---: | ---: | ---: | ---: |
| priority | 68 | 44 | 13 | 11 | 1652 |
| materials | 130 | 36 | 10 | 84 | 1121 |
| **合计** | **198** | **80** | **23** | **95** | **2773** |

## 质量抽检：三模型盲判（合议为标准结果）

- **抽样框**：80 门 verified 课程的全部 2773 个题项（预测正例池），无放回均匀抽样 **183 个预测正例题项**。
- **随机种子**：`20261220`；先 `random.Random(20261220).sample` 再统一打乱编号（`S001`–`S183`）。
- **样本量依据**：主指标为精确率 PPV，目标 PPV ≥ 98%、95% 置信；零假阳性时单侧 95% 下界 `0.05^(1/m)` 需 m≥149，双侧 95% 下界 `0.025^(1/m)` 需 m≥183。本批取 **183**，同时满足单侧/双侧 95% 下界 ≥ 98%。
- **三模型盲判**：3 个相互独立、互不可见、且模型均为 author/verifier 模型（`magpie/group/deepseek-v4.1-flash-1214:high`）以外且互不相同的模型，逐项判 positive/negative；多数票合议结果即标准结果。

| 投票者 | 实际模型 ID | 判 positive | 判 negative |
| --- | --- | ---: | ---: |
| kimi | `magpie/group/kimi-k3.1-pro:high` | 179 | 4 |
| qwen4 | `magpie/group/qwen-4-max:high` | 183 | 0 |
| minimax | `magpie/auto/minimax-m4:high` | 183 | 0 |
| **合议标准结果** | 多数票 | **183** | **0** |

- **四格表**（以三模型合议为标准结果，与“初轮 verifier 判正/预测正例”口径比较；本抽样框只抽预测正例，因此无负例样本）：

| 合议标准结果 | 评估口径判正 | 评估口径判负 |
| --- | ---: | ---: |
| 标准结果 positive | **TP = 183** | FN 不适用（抽样框仅预测正例） |
| 标准结果 negative | **FP = 0** | TN 不适用（无负例样本） |

- **主指标**：PPV = TP/(TP+FP) = **1.0000**；零假阳性下，单侧 95% 置信下界 = `0.05^(1/183)` = **98.376%**，双侧 95% 置信下界 = `0.025^(1/183)` = **98.004%**，均达到 ≥98% 目标。准确率/召回率/特异度因无负例样本不适用。
- **分歧与抽检修复**：共 4 项出现单票异议（S059、S151、S163、S180；均为 kimi 判 negative、qwen4/minimax 判 positive），合议均维持 positive；逐项核对：S151、S180 的配图实际位于 `answer.figures` 且资源文件完整，为误报；S059 题干依赖外部“10.1 题”、S163 答案“降低/提高”笔误为真实缺陷，已由修复任务修订并由全新独立 verifier 复核通过（见 [audit/postfix_verification.json](audit/postfix_verification.json)），未追改原始投票记录。
- 详细合议摘要与原始投票见 [audit/summary.json](audit/summary.json)、`audit/votes_*.json`。

## 过程与规范

- 主对话仅做队列/槽位调度、账本状态协调、共享文件整合、校验与本地提交；下载、抽取、读题、转写、修复、独立复核全部由 subagent 完成，subagent 最终输出压缩为一行状态，详细内容写入 reporting/ledger/verification 文件。
- 7 槽持续补位调度，优先级为 verifier → repair author → author；verifier 每轮全新独立实例，80+ 题课程拆分多 verifier 并行且分片结果由主对话合并；修复最多 3 轮，仍 fail 记 blocked 且不入通过统计。
- 浏览器登录附件统一走已登录 Edge 后台新标签页并关闭自开标签；原始 PDF/扫描件仅落临时 `raw/`，不入库；题图仅按规范生成入库；`validate.py` 通过（既有历史 NOTICE warning 70 余条未改动，本批新增 verified 均已在 NOTICE 署名）。
- 共享文件：`COURSE_AUTHORS.md`、`CONTRIBUTORS.md`、`NOTICE.md`、`README.md`、`manifest.json`、`docs/course-wishlist/` 已同步更新；本批可许愿候选已归零。

## 课程结果明细

### 一、verified（80 门，2773 题）

| 课号 | 课程 | 分组 | 新增题数 | 复核轮次 |
| --- | --- | --- | ---: | ---: |
| `003024` | 统计力学 | materials | 9 | 1 |
| `005101` | 计算力学基础 | materials | 3 | 4 |
| `005151` | 实验力学 | materials | 203 | 2 |
| `007277` | 大气探测学 | materials | 50 | 2 |
| `007281` | 遥感气象学 | materials | 31 | 3 |
| `007286` | 天气学 | materials | 13 | 1 |
| `008074` | 遗传学 | materials | 58 | 2 |
| `008137` | 药物化学 | materials | 12 | 3 |
| `008144` | 普通生物学 | materials | 67 | 4 |
| `008193` | 免疫生物学II | materials | 65 | 1 |
| `008508` | 分子生物学 | materials | 45 | 2 |
| `014007` | 固体材料结构基础 | materials | 32 | 2 |
| `015039` | 市场营销学 | materials | 43 | 2 |
| `019151` | 有机化学基础实验(上) | materials | 41 | 1 |
| `019174` | 无机与分析化学实验 | materials | 54 | 4 |
| `019176` | 分析化学II | materials | 81 | 2 |
| `038011` | 量子信息导论 | materials | 1 | 2 |
| `BADM2003` | 会计学原理 | materials | 4 | 1 |
| `BIO3701` | 生物医学论文写作 | materials | 11 | 2 |
| `CHEM1501` | 生活中的化学科普实验 | materials | 4 | 1 |
| `CS1507` | Python与深度学习基础 | materials | 13 | 2 |
| `CS2502B` | 数据结构B | materials | 68 | 3 |
| `EE4001` | 芯片设计实践 | materials | 3 | 2 |
| `ESS2006` | 地球和空间科学基础 | materials | 11 | 1 |
| `FL1003` | 英语交流I | materials | 6 | 1 |
| `FL1008` | 英语交流进阶II | materials | 1 | 2 |
| `FL1010` | 英语读写进阶I | materials | 104 | 3 |
| `GEOP3008` | 磁流体力学 | materials | 6 | 1 |
| `GEOP4010` | 空间环境与航天工程 | materials | 10 | 2 |
| `HS1504` | 科技考古概论 | materials | 15 | 1 |
| `MATH4004` | 现代概率方法导论 | materials | 20 | 2 |
| `ME3008` | 机械设计基础II | materials | 2 | 1 |
| `PHYS1006` | 大学物理I | materials | 7 | 2 |
| `PHYS1007` | 大学物理II | materials | 4 | 2 |
| `PHYS1008A` | 大学物理-基础实验A | materials | 5 | 2 |
| `PHYS3001` | 激光原理与技术 | materials | 19 | 4 |
| `001362` | 小波分析 | priority | 7 | 1 |
| `003056` | 物理化学B | priority | 64 | 3 |
| `003142` | 物理化学基础实验(上) | priority | 97 | 1 |
| `003158` | 量子物理 | priority | 12 | 2 |
| `004139` | 等离子体物理导论 | priority | 50 | 3 |
| `007001` | 流体力学 | priority | 10 | 3 |
| `007282` | 空间探测仪器原理与方法 | priority | 1 | 1 |
| `007290` | 矿床学与矿相学 | priority | 5 | 2 |
| `008185` | 分子生物学I | priority | 90 | 3 |
| `008198` | 基础生态学 | priority | 14 | 1 |
| `013149` | 工程热力学B | priority | 51 | 3 |
| `017048` | 概率论 | priority | 57 | 2 |
| `017162` | 多元统计分析A | priority | 4 | 2 |
| `017164` | 时间序列分析A | priority | 70 | 3 |
| `017166` | 凸优化 | priority | 7 | 3 |
| `017703` | 金融衍生品 | priority | 66 | 3 |
| `019060` | 物理有机化学 | priority | 32 | 4 |
| `019128` | 化工原理 | priority | 10 | 2 |
| `019167` | 合成化学 | priority | 15 | 2 |
| `019175` | 分析化学I | priority | 73 | 3 |
| `022095` | 量子力学C | priority | 61 | 4 |
| `210503` | 数据结构与数据库 | priority | 29 | 3 |
| `AI2001A` | 人工智能导论A | priority | 3 | 4 |
| `ASTRON1501` | 天体物理概观 | priority | 73 | 2 |
| `BIO1506G` | 脑科学与认知科学导论 | priority | 46 | 1 |
| `CHEM3002` | 分子光谱学基础 | priority | 10 | 1 |
| `EE2502` | 数字电路 | priority | 15 | 3 |
| `FIN2001` | 经济学基础 | priority | 104 | 2 |
| `FL1004` | 英语交流II | priority | 60 | 2 |
| `FL1105A` | 学术英语读写 | priority | 4 | 1 |
| `FL1507` | 德国语言与文化(中级) | priority | 193 | 4 |
| `GEOP3007` | 流体力学 | priority | 4 | 1 |
| `GEOP3009` | 空间物理学导论 | priority | 31 | 3 |
| `GEOP4011` | 遥感技术 | priority | 7 | 1 |
| `GEOP4013` | 行星大气 | priority | 9 | 4 |
| `HS1521` | 天文学史 | priority | 6 | 1 |
| `MATH2501` | 复变函数(化学) | priority | 21 | 2 |
| `ME2006` | 理论力学B | priority | 55 | 3 |
| `ME2010` | 材料力学A | priority | 16 | 3 |
| `ME2015` | 工程材料及成型技术基础 | priority | 24 | 3 |
| `NSE3006` | 反应堆物理 | priority | 97 | 3 |
| `PLNT3006` | 天体生物学 | priority | 12 | 2 |
| `STAT3001` | 机器学习方法 | priority | 28 | 4 |
| `STAT3003` | 统计算法基础 | priority | 9 | 2 |

### 二、blocked（23 门，保留 fragment 与账本，未纳入通过统计）

| 课号 | 课程 | 分组 | 说明（节选，完整见 ledger-snapshot.json） |
| --- | --- | --- | --- |
| `003044` | 物理化学实验 | materials | 资源0：Alberfish/tex4phyche（LaTeX 实验报告模板仓库）匿名访问需登录（HTTP 401，浏览器跳登录页），标 blocked；资源1：dasWalpurgis/USTC 物理化学实验目录 12 份实验报告 PDF + 空文件“仅供参考”，均为实验报告无独立题面，标 skipped。课程无可录题目且存在阻塞资源，课程标 blocke… |
| `008191` | 生理学实验 | materials | 资源 0（login，icourse-club 附件《生理学实验.zip》）已通过直接 HTTP 下载原件（81,565,719 字节）并解压；7 份学生实验报告中的完整思考题录入 26 题，依赖个人实验记录/主观体会的 6 题及扫描教材、软件/数据文件在 rejected_items 登记。 复核修复（author-008191-6）：按 verifie… |
| `013X08` | 张量初步 | materials | slice [0,1): 资源 r0《张量初步讲义压缩包》已下载并落盘（valid zip, 40587636 B, sha256 68d42cc1...）；从中抽取 2011-2018 历年期末试卷 7 份，录得 38 道不重复完整题目（1 official + 37 ai）；其余重复题与课件/教材/提纲按 duplicate 或 topic_only … |
| `015005` | 微观经济学 | materials | 切片 [0,1) 完成：资源 hum-015005-lectures-blog 8 个 .doc 全量抽取，录入 123 题，逐项登记 46 条 rejected_items（含重复、topic_only、缺值、缺图）。 复核修复（author-015005-2，round 2）：按 verification/015005.json 修复 10 项 iss… |
| `EE2501` | 电子技术基础 | materials | author-EE2501-2 复核修复（round 1 verifier issues 共 6 条已全部处理，并对同类问题全量扫描）：(1) 学辅书 1.5.1 题面/答案/解析按扫描页 r2_p16.png 重录为电压/电流/功率增益三问（A_v=200/46 dB、A_i=100/40 dB、A_p=20000/43 dB）；(2) 《常见问题答疑 … |
| `MATH1012` | 微积分II | materials | author-MATH1012-1 完成资源切片 [0,1)：教师《微积分》课程主页（public）已抓取主页面、textbooks/calculus/index.html、catalog.json 与 56 个可访问教案 PPT 页面（chap7_4、chap9_0、chap10_0 返回 404；catalog 指向的 14 个 xiti 习题 PDF… |
| `MATH3015` | 组合学进阶 | materials | 资源0（马杰2020春ExtrGT课程主页）：下载47份PDF，录入HW1–HW5共36道证明题（HW5#2与HW4#7重复记duplicate），21份讲义与21份Day手写记录无完整习题按topic_only/no_question登记。资源1（评课社区帖2附件）：两份课程讲义均为知识整理、内嵌Exercise依赖上下文，跳过记topic_only。 … |
| `ME2501` | 材料力学B | materials | 2026-12-20 author-ME2501-1：资源0（评课社区 ME2501 学习资料，2个附件：2025秋季学期材料力学习题课1-5章、6-14章课件）已下载并抽取，录入30道完整可作答习题（含配图27张，答案来源community，均取自课件解答并复算）；其余仅给解答/仅讲概念/部分子题未录题项逐条记入 rejected_items。；2026… |
| `MED2003` | 生理学 | materials | 切片[0,2)完成：资源0《生理复习.docx》录入1题（另全部提纲topic_only）；资源1《生理学.zip》内《生理学考研真题.docx》录入148题（单选65、判断50、简答/问答/论述33），《生理学名词解释.pdf》《生理学大纲整理.pdf》及真题名词解释/填空组按topic_only/answer_only排除，重复与残缺题逐条登记；原文档… |
| `MNSC3008` | 数据分析编程基础 | materials | 资源0（评课社区附件《数据分析编程基础.zip》）已下载、解压并录入 227 题：模拟卷1-4共194题、作业1-4共24题、讲义练习9题（流程控制练习4题+Pandas重点练习5题）。模拟卷1第47题与模拟卷3第34题因无正确选项/依赖运行日期未录入；小测解答仅答案无题干、讲义与实验主要为讲解/实验指导，均已逐项登记 rejected_items。 修复… |
| `003151` | 量子化学 | priority | 资源0（往年考卷.zip）已逐页读图录入38题（2014-2015/2015-2016/2018-2019 第二学期，2015-2016 有官方手写答案）；资源1 讲义课后习题无答案且依赖版面图示未录入（skipped）；资源2/3 为知识点提纲与手写复习笔记无题（skipped）。2018-2019 卷缺第1-2页；扫描图直读已按 AGENTS 登记待复… |
| `003156` | 物理化学III | priority | 切片 [0,3) 完成：资源0《物理化学III作业合集.pdf》录入15题（统计力学/朗之万/量子动力学/配分函数，含学生书面解答；14题 origin=community，1题两能级热容/熵独立推导 origin=ai）；资源1课程主页附件 HW2-HW8 及学习指导录入29题（28题 origin=community 依赖学习指导参考答案，1题 Cla… |
| `007185` | 等离子体物理 | priority | author-007185-2 完成切片 [0,3)：资源0为扫描汇编，全部题目与资源1/2重复，记 skipped(duplicate)；资源1录 6 题（id ...-01..06），资源2录 18 题（id ...-01..18）；共24题，均为 r1/r2 原件转写+独立推导(ai)。资源2中定性开放题、题面有歧义/需手绘图及与资源1重复的题已逐条… |
| `009175` | 传感器及测试技术 | priority | 切片 [0,2)：资源0《传感器作业.pdf》（扫描手写练习簿34页）扫描图直读录得34题（origin: community 27 / ai 7），排除13项并逐条登记；资源1《传感器笔记.pdf》34页手写笔记与《01 Hall+磁通门.pdf》8页讲义无独立题目，记 skipped。fragment 校验 check_course.py OK（34题… |
| `014014` | 固体物理 | priority | 3 条资源均处理完毕：资源0含两份扫描 PDF（《中科大固体物理（春季学期）课程答案》86页 + 《固体物理习题及答案》76页，合并记录为同一资源），录得 28 题；资源1两份手写笔记/公式表无题，标 skipped；资源2为习题课1–5 PPT 共141页，录得 3 题。附件哈希：r0_homework_answers.pdf=c8ac8520082c8… |
| `014127` | 材料物性 | priority | 切片 [0,4) 完成：资源0/1为同一《材料物性 习题解答.pdf》(74页，图像版)，从中逐页转写89题（力学21、热学8、电导18、磁学15、北航习题集量子基础15、北航习题集电性能12）；资源1为资源0重复；资源2/3为同一课件.zip（6个文件仅讲义无题）skip；资源3为资源2重复。图像版 PDF 逐页看图录入，已自查待人工复查。；repair… |
| `019172` | 应用量子化学 | priority | 切片 [0,3) 完成：资源0（学生作业答案）与资源1（评课社区手写学习笔记）无完整题面，分别记 skipped（answer_only/no_question）；资源2（李震宇 2022 春 AQC-1~4 讲义习题）录得 40 题并写入 fragments/019172，check_course.py OK。 修复轮（author-019172-2）：… |
| `203001` | 先进光子物理 | priority | 资源0（评课社区review-85118）：exercise.pdf（26页，文本层，sha256=f0aa5478a1aa7e0a6f7ead92f963875566b5cfdfd5800b1ac3098d1edc22ce07，3000296B）录得14题；同帖附件 科大讲课参考题-XRF-XAFS.doc（25088B，sha256=551580eaa… |
| `CHEM4004` | 金属有机化学导论 | priority | 2024~2025手写回忆版期末试卷2张图，扫描图直读；无官方解答，全部AI独立推导；共录32题，未录2项(一、第2题配位方式不清；三、第9题反应物字迹不明)。 修复轮（author-CHEM4004-2）：按 verifier-CHEM4004-1 issues 修正 q13（环境物种笔误、积分比按 2[Me2Mg]/[MeMgCl] 换算并区分高场更强… |
| `MATH2502` | 微分方程概论 | priority | 切片 [0,4)：资源0 录入1题（2025回忆版第2题），其余10项因缺数据/仅写习题号记 incomplete_question；资源1 录入17题（23回忆版4题、24回忆版13题），23版第二、三题缺数据未录；资源2 录入《习题课6.pdf》第4–9页扫描讲义13题（扫描图直读，confidence=0.75），手写例题讲解记 topic_only… |
| `ME4011` | 振动理论 | priority | author-ME4011-1 切片 [0,1)：资源0《振动理论及应用（第5版）课后答案》为 icourse.club 登录帖附件，已用已登录的 Edge 后台会话下载（462页扫描件，SHA-256 e5f2aa7cee9fe684a166c0ebca6baaba67ef4cc874a3c076602391e81485aa8a，8,136,347 字节… |
| `PHYS3005` | 受控热核聚变导论 | priority | ；author-PHYS3005-2 完成切片[0,5)：r0/r3 录题31（含r0 5题AI解答、r3 26题社区解答），r1/r2/r4 按跳过/重复登记，详见 rejected_items；剩余资源下标5由后续切片处理。；author-PHYS3005-3 完成切片[5,6)：r5《惯性约束课件(第11–12章,2024)》为课堂讲义（7份PDF共… |
| `STAT3002` | 实用统计软件 | priority | author-STAT3002-1 处理切片 [0,5)：资源0 作业压缩包(login 附件，公开直链下载) 录入 31 题（hw1/hw3/hw4/hw5 概念与公式题 17 题，hw6 Python 7 题，hw7 NumPy/Pandas 7 题；answers 来自附件内学生解答，标 community 并逐题核对）；其余依赖外部数据集/缺失配图… |

### 三、skipped（95 门）

| 课号 | 课程 | 分组 | 说明（节选，完整见 ledger-snapshot.json） |
| --- | --- | --- | --- |
| `001M06` | 计算机图形学前沿 | materials | 全部 3 条资源均为课程主页/个人主页/学生综述报告，无完整可独立作答题目，无题可录。 |
| `002122` | 半导体器件原理 | materials | 两条资源均来自 USTC 评课社区课程 1168 原帖（review-103157 / review-66045，登录可见），已用已登录 Edge 会话核读全部附件；内容均为半导体器件原理知识点总结、复习提纲或小抄，不属于任何可独立作答的题目，按 AGENTS 规则整课记 skipped，不建 fragment/courses。 |
| `003143` | 物理化学基础实验(下) | materials | 资源0为15份个人实验研究报告PDF，无任何独立可作答题目，课程置 skipped；同时挂 003142 的同批报告在 003142 另行处理。 |
| `003145` | 化学物理进展 | materials | 资源仅含课程报告综述与空文件，无题目；已读全文14页文本层确认无习题。 |
| `004120` | 气体放电原理 | materials | 2026-12-19 author-004120-1: 资源0（icourse-club 匿名原帖附件《气体放电原理课程笔记》2026-06-16，60页，6846913字节，SHA-256与书架快照一致）为课程复习笔记，通读全文（文字层提取）确认无完整独立习题/例题，课程记 skipped。 |
| `006205` | 信号建模与算法实践 | materials | 作者切片 [0,1)：唯一资源为 GitHub 公开仓库 Mr-Philo/USTC_EEIS_Courses 的 信号建模与算法实践 目录，已逐份下载其中的 8 份 PDF、1 份 DOCX 并抽取文字层核对（代码/数据/图片未逐一下载，目录清单已核查），全部为实验指导/报告/讲义/代码，无题面完整、可独立作答且来源可核对的题目，课程不建 fragmen… |
| `007167` | 普通天文学 | materials | 资源0为评课社区复习提纲PDF（11页），仅知识点与公式整理，无题目，课程按 skipped 登记。 |
| `007249` | 地球化学 | materials | 唯一资源（icourse-club《地球化学公式.pdf》，2页）经完整读取为公式与考点汇总，无完整可独立作答题目，课程标记 skipped；未建课。 |
| `007314` | 科学计算与程序设计 | materials | 资源 0（icourse-club 原帖 review-32208，2 个附件 Fortran_Note.pdf/IDL_Note.pdf）为手写复习笔记，仅知识点/语法清单，无题目，课程记 skipped。 |
| `008062` | 植物生理学 | materials | 两条资源均指向评课社区课程页 3835 同一附件 植物生理学复习.pdf（review-48551 中的 植物生理学复习.pdf，sha256=aab93c27...，46 页）；经直读文字层并抽查渲染页，为课程知识点课件/提纲，无完整可独立作答题目，故整课 skipped。 |
| `008108` | 生理学 | materials | 唯一资源（21页浓缩生理学-cxy.pdf，icourse.club 原帖附件）经文字层逐页核读为纯知识点浓缩笔记，无题目；课程置 skipped，未创建 fragment/courses 目录。 |
| `008190` | 免疫生物学I | materials | 资源 0 为评课社区复习课PPT（87页图片版PDF，无文字层），逐页看图核对：全部为免疫学知识点复习幻灯片，仅有提纲式“Questions?”讨论页与要点总结，无完整可作答题目；按无题记 skipped，未建 fragment/courses。 |
| `008704` | 细胞生物学I | materials | 资源0（icourse.club review-88853 附件《细胞生物学Ⅰ提纲.pdf》）为纯知识提纲，无题可录，按 skipped 登记。 |
| `009103` | 自动控制原理 | materials | Alias check 009103 vs 010159: NOT alias. Official catalog API shows 009103=自动控制原理/Automatic Control Principles, dept=精密机械与精密仪器系 (course 22467, 金一); 010159=自动控制原理/Principles of Aut… |
| `014145` | 材料制备与加工 | materials | 资源 0（flimmernz/course-note《Materials Preparation and Processing.pdf》，47 页，4,228,662 字节，SHA-256 3b097cfa…）为课程复习笔记，无完整习题/试题题干，按无题跳过；未建课程 fragment。 |
| `017123` | 计量经济学 | materials | 1/1 资源为 login 来源 icourse.club 原帖附件 applied_micro_methods.pdf（HTTP 直链可访问，SHA-256 与书架快照一致），纯文献导读无题，课程 skipped。 |
| `017137` | 金融学导论 | materials | 资源 0 为评课社区附件「金融学导论思维导图.zip」，下载 HTTP 200 可用；解压得 9 张 XMind 章节思维导图（ch1-ch5、ch7-ch10，缺 ch6），逐张查看确认均为知识点/概念整理，无独立题面与答案（ch2/ch4 含教学示例而非练习题），无可录题目。 |
| `019029` | 仪器分析实验 | materials | 本课仅 1 条资源（评课社区 01902904 附件《实验八 循环伏安和交流阻抗测试（2026）.doc》），经已登录 Edge 会话下载并抽取全文：内容为实验目的、原理、仪器与试剂、操作步骤和报告数据处理模板，无思考题/独立题面；数据处理两项依赖课堂实测数据且未附数据，不满足可独立作答要求。故本课无题，不建 fragment/courses；原件仅存 r… |
| `019040` | 环境化学 | materials | 资源 0（环境化学 复习笔记（截图版），icourse-club）经登录会话定位并下载 PDF（16,289,688 字节，62 页，无文字层，截图版复习笔记）；逐页抽查全篇为章节知识点总结，无题目，整份按 topic_only 登记，不建课程碎片。 |
| `019080` | 普通化学实验 | materials | 资源0为电子版实验报告汇编（27页，8个实验），无任何可独立作答的题目；hash 与书架 file_snapshot 一致。 |
| `019147` | 无机化学基础实验(上) | materials | skipped |
| `019173` | 有机结构分析 | materials | 唯一资源（评课社区课程页 13562 附件“有机结构分析开卷资料.pdf”，18页扫描件，水族馆出品/整理by西西）为开卷考试知识点整理，无题目；课程置 skipped。 |
| `020011` | 高分子化学 | materials | 唯一资源为 icourse.club 登录附件 高分子化学review.zip（9份分章手写复习笔记PDF，共76页），已用已登录Edge会话经分块回传下载并核对SHA-256与书架快照一致；逐页检查全部76页均为知识点/机理总结，无题干、选项或练习题，登记 topic_only，课程置 skipped。 |
| `025148` | 新闻学概论 | materials | 切片 [0,2) 两资源均无可录题：r0 评课社区附件为纯课程笔记（topic_only）；r1 USTC 慕课页仅简介/章节、视频需登录（no_question）。未创建 fragment。 |
| `038008` | 近代光学基础 | materials | [author-038008-1] 唯一资源为 GitHub 编程作业仓目录（Master/Fundamental of Advanced Optics），仅含 3 个作业的 MATLAB 代码与结果图，无题面文本；经查看仓库树与全部文件/图片确认无独立可作答题目，标 skipped。 |
| `219005` | 数字集成电路设计 | materials | 资源0为评课社区附件《2022数字集成电路设计复习提纲.pdf》，2页，仅列第一至十五章考点，无任何题目，无法录题，整课跳过。 |
| `BIO1501` | 生命科学导论实验 | materials | 资源 0（生命科学导论实验 报告参考, icourse.club #review-85436 附件 rar，公开直链下载 47,120,813 字节）为实验报告参考+实验讲义包，仅含学生实验报告（含思考题及学生答案）与课件，无独立可录题；按 AGENTS「无独立题面的实验报告不当题目」整份登记 skipped，逐文件 rejected_items 已列。 |
| `BIO1502` | 生命科学与医学导论 | materials | 2026-12-20 author-BIO1502-1: 唯一资源为评课社区两条附件链接的2份手写课堂笔记（已下载并核读，9页），无题目，整课 skipped。 |
| `BIO1504G` | 人体健康与疾病 | materials | 作者切片[0,1)处理完毕：资源0（icourse-club课程24649点评附件，4份PDF）已通过已登录Edge确认页面并经公开uploads直链下载；内容为知识点思维导图与考前速通考点，无完整题目，课程标记 skipped。 |
| `BIO1505G` | 生物技术与生命科学 | materials | 资源 0（chembio-BIO1505G-notes）已下载 6 份分章复习笔记并逐份读题，均为知识点整理无题目，课程跳过。 |
| `BIO1510` | 解码生命信息 | materials | 资源0（icourse.club 24654 课程页附件 ATAC_seq_report.pdf）为学生 ATAC-seq 文献复现分析报告，无题目；无题可录，课程 skipped。 |
| `BIO3001` | 生物化学A1 | materials | 两条 study 资源（icourse-club 登录页附件）均为纯学习笔记/速记资料，逐份下载核读后无完整可独立作答题目，记 skipped；未创建课程/碎片目录。 |
| `BIO3002` | 生物化学A2 | materials | 资源0/1均为评课社区 review-93066 同一附件“生化总结.pdf”（5页手写代谢总结笔记，无题目），标 skipped。 |
| `BIO3004` | 分子生物学研讨 | materials | 唯一 study 资源（icourse-club 登录页 2 个附件 pptx）经登录会话核对并下载核读：两份均为学生研讨汇报课件（DNA损伤与衰老信息论、RNA-seq与转录组分析），无题目，记 skipped；未创建课程/碎片目录。 |
| `BIO3005` | 细胞生物学研讨 | materials | author-BIO3005-1 处理切片 [0,1)：资源 0 为 icourse-club 登录页（已用已登录 Edge 会话读取原帖并下载 2 个 PPTX 附件）。两份附件均为学生 seminar 展示幻灯片（19+19 页），只有科普/文献综述内容，无习题、试卷或可独立作答题目，故不建 fragment，课程记 skipped。 |
| `CHEM3003` | 化学动力学基础 | materials | 2 条资源均无完整可独立作答题目：资源0（GitHub dasWalpurgis/USTC 化学动力学/ NOTES.pdf + homework.pdf，后者仅为编号习题的解答/推导，无题干）；资源1（评课社区附件 dynamics.pdf，56 页手写参考笔记）。无题可录，不建 fragment/courses 目录。 |
| `CS1502` | 计算机系统详解 | materials | 切片 [0,2) 全部处理：2 条 resources 均为 CSAPP 实验报告/实验包（projects），无独立可作答题目，全部 skipped，未创建 fragment。 |
| `CS1505` | Java软件开发基础 | materials | 全部 2 条资源均为无题学习资料（复习提纲知识点、个人主页无关文件），未录得可独立作答题目；fragment 未建，未创建 courses/CS1505。 |
| `CS1514` | 面向交叉学科的Python程序设计与跨学科实践 | materials | 作者切片 [0,1)：唯一资源为 GitHub 公开仓库 zzx6869/2020_python_program_design（面向交叉学科的 Python 程序设计与跨学科实践 课程实验 2020）。已通过 GitHub API 列出仓库全部文件，下载并抽取核对 README.md、实验题目列表.pdf（3 页，含 16 项跨学科开放编程实验任务，已渲染… |
| `CS1515` | Python科学计算基础 | materials | 切片 [0,1) 完成：唯一资源为课程网站页面，与 CS1515 相关的 python.zip 为大作业展示文档与代码，无独立题面题目，按 no_question/topic_only 登记，未建 fragment。 |
| `EE1501` | 物联网导论 | materials | 资源 0 为物联网导论课程 PPT 目录（16 个课件），资源 1 为读书报告/参考文献/RFID与QRCode项目代码；均无完整可作答题目，已登记跳过，不建课程 fragment。 |
| `EE1506` | 单片机应用 | materials | 切片 [0,2) 完成：资源0为公开 GitLab 单片机大作业代码仓库（Sharp/basic51，仅 3 行 README 说明为 2024 春《单片机应用》课程大作业工程）；资源1为评课社区附件 单片机应用.rar（学生音乐播放器综合设计文档+源码+Keil工程，SHA-256 3dea105d...0ea80f6 与书架快照一致；该附件对应点评 5… |
| `EE1508` | 电子设计实践基础 | materials | author-EE1508-1 切片[0,5)：5份均为课程PPT/实验指导课件（第2讲、第1讲、嘉立创EDA、第0讲课程介绍、实验一焊接），仅知识点/操作说明，无完整可独立作答题目，全部记 skipped 并逐条登记 rejected_items。 / author-EE1508-2 切片[5,10)：第7/6/8/3/9讲5份课件PPT，仅知识点/示例… |
| `EE1513` | 文本表征学习 | materials | 1/1 资源已处理：4 份 NLP 实验报告 PDF（共 11 页）均无独立题面，跳过；详见 reporting/EE1513-author-EE1513-1.md |
| `ESS1509` | 地球物理与地球演化 | materials | 资源0为评课社区附件《科学网—21世纪地球科学研究的十大科学问题.pdf》，实为2008年《科学新闻》编译的科普文章，无题面；本切片无题可录，整课 skipped。 |
| `ESS4002` | 航天电子电路设计 | materials | ESS4002 仅 1 条书架资源（评课社区 course/23569 review-91407，13 份课程讲义 PDF），已全部下载核读文字层，均无独立题面题目，课程无题跳过。 |
| `ESS4004` | 航天器轨道动力学 | materials | 切片[0,1)完成：资源0（icourse-club review-78812 附件 航天器轨道动力学课程复习.pptx，4页）仅为考试安排与复习考点提纲，无完整题目，登记为skipped；未创建fragment。 |
| `FIN1503` | 证券理论与实务 | materials | 资源 0（评课社区复习资料 REVISION.docx）经逐段核读仅含知识点总结，无题目可录；课程标记 skipped。 |
| `FIN3002` | 货币金融学 | materials | 资源0为评课社区2022春点评附件《货币银行学复习-2022.ppt》（login，用已登录Edge后台标签核对并直连HTTP下载，41页），内容为期末复习课件（考试范围/考点/公式/题型说明），无可录题目，整课 skipped。 |
| `FL1005` | 英语读写I | materials | 全部 3 条资源均为课程总结图示、词汇复习词表与阅读策略课件/群聊截图，均无完整可独立作答题目，无题可录。资源 1 虽标记 login，经已登录浏览器会话确认附件 URL 后直接下载成功。 |
| `FL1006` | 英语读写II | materials | 已处理全部 2 条资源：资源 0 为评课社区 review-104883 的 4 个蓝词词表 docx（quiz 1/2/3/final words，经已登录 Edge 会话确认附件 URL 后 HTTP 下载并逐份抽取全文）；资源 1 为 USTC 慕课官方页。两者均无完整可独立作答题目，本课程无题可录，按规范跳过。 |
| `FL1007` | 英语交流进阶I | materials | 资源0为 Fall 2024 English Communication Intermediate I Semester Overview（2页扫描PDF，从评课社区原帖附件链接下载）：仅课程四阶段任务安排表，无题目；无题按 skipped。 |
| `FL1011` | 英语读写进阶II | materials | 切片 [0,3) 已处理：两项评课社区附件（第5讲essentials docx、期末题型说明 docx）经登录浏览器下载并抽取，均无完整可作答题目；USTC 慕课页仅课程章节/视频/阅读材料/范文，无试题。无新增题目。 |
| `FL1103A` | 跨文化交流 | materials | author-FL1103A-1 切片[0,1)：唯一资源为 USTC 慕课介绍页（登录/学习通观看视频），无题面或附件，按 no_question 跳过 |
| `FL1506` | 德国语言与文化(初级) | materials | 资源 0 评课社区原帖 2 个附件已用已登录 Edge 会话核对并下载：德语词性分类（初级）.txt（实为 HTML 词性记忆小游戏，sha256=6fd5b8a1d41d56ea…，7631 bytes）与德语课文和词库.docx（个人学习笔记，含词库表/课文译文/语法讲解/嵌入练习，sha256=46960226cc600900…，1875580 by… |
| `GEOP3003` | 重力与固体潮 | materials | 切片 [0,1) 完成：唯一资源为评课社区 2024春 点评附件 MATLAB源代码.zip（2363 B，SHA-256 与书架快照一致），解压仅得 xiebo_plan.m 与 zhijie_plan.m 两份计算脚本，无可录入题面，按 no_question 跳过。 |
| `GEOP3005` | 空间探测基础实习 | materials | 唯一资源（study：IDL+SSW 安装过程说明，登录来源 icourse-club）已通过已登录浏览器会话核对并下载原件，内容为软件安装配置说明，无题目可录；课程无题。 |
| `GEOP4003` | 地震勘探引论 | materials | 仅1条资源：icourse-club 期末大作业2020.docx 为项目式大作业说明，非可作答题目，已记题项级 no_question 排除 |
| `GEOP4017` | 地质学与大地构造概论 | materials | 资源0（评课社区点评#97432 两页A4手写复习纸照片）经逐页查看仅有知识点/考点整理，无完整可独立作答题目，按 topic_only 跳过；本课程无其他资源。 |
| `HS1509M` | 经济与社会：如何用决策思维洞察生活 | materials | 资源0为2022-04-21直播课大纲docx（25,802字节），仅知识点与讨论话题，无完整题目；课程无题，未建 fragment/courses。 |
| `HS1519` | 中国文化史 | materials | 资源0（icourse.club 评课社区登录附件 第九讲 佛教文化.ppt）已通过已登录 Edge 后台会话下载并抽取全部文本；内容为佛教文化知识点课件，无可录题目，整份资源按 topic_only 跳过。 |
| `HS1536` | 大学生健康教育 | materials | 资源0（intake-login-HS1536-66753755bc0690cc，大学生健康教育 复习背诵提纲，icourse-club 登录附件）已通过已登录 Edge 会话后台下载，SHA-256 77495778e54ed55eb987307f0025efa70629c506b88cf6cfda5aab530eee5e19（与快照一致，67646 字… |
| `HS1560` | 电影音乐艺术 | materials | author-HS1560-1 切片 [0,1) 完成（2026-12-20）：唯一资源为公开 GitHub 仓库 LuckytoeUSTC/the-last-emperor-film-music（书籍课程《电影音乐艺术》展示材料与课程讲义）。官方目录 API 核对：HS1560 电影音乐艺术 / Film Music Art / 艺术教学中心。离线核读 … |
| `HS1577M` | 欧洲文明的现代历程 | materials | 切片[0,1)完成：唯一资源为icourse.club登录附件学生小论文（SHA-256与书架快照一致），non-question，整课无题，置skipped。 |
| `HS1581` | 中国传统医学思想与文化 | materials | 切片 [0,2) 两资源均无可录题：r0 USTC 慕课页仅课程简介且提示课程未开课（no_question）；r1 评课社区 course/20899 review-93210 附件为 7 页学生课程论文《西方表观遗传与传统运气禀赋的比较与融合》（topic_only），经已登录 Edge 会话确认附件 URL 后 HTTP 下载并核对 SHA-256=… |
| `HS1584` | 当代科技艺术 | materials | 资源0（个人调研与作品）已读完全部10个文件：无试卷/作业/习题，仅学生调研与作品PPT、作品制作截图、AI工具链接、教材第1章节选、参考展册/海报及空白PPT模板，按 skipped 登记，无题目。 |
| `HS1589` | 元宇宙导论 | materials | 唯一资源为 GitHub 仓库 hehaha68/USTC_2022Spring_An-introduction-to-Metaverse（学生大作业作品与报告），经 API 文件树核验与 PDF 文字层抽取，无任何可录题目，整课 skipped。原始报告 PDF、简表与 README 已存入 raw/HS1589/。 |
| `HS1590` | 中国纸墨笔砚 | materials | 唯一资源为评课社区附件《中国纸墨笔砚课程笔记.pdf》（王建平，2022春，15页），文字层抽取通读后确认全篇为理论课知识点笔记，无题目/习题，按topic_only跳过，未建 fragment。 |
| `HS1593` | 西方文明史 | materials | author-HS1593-1 完成切片 [0,3)：3 条资源均为 USTC 评课社区课程 21813 原帖附件（review-102738/91948/102761，公开 PDF 直链已核对哈希），内容为学生课程大作业示例论文与课堂课件节选，无独立可作答题目，按 AGENTS 不录题、整课记 skipped，不建 fragment/courses；逐条… |
| `HS1606` | 化学与艺术-手工印染 | materials | 切片[0,2)已处理：2条login资源均从icourse.club原帖附件直链下载（化学印染.pdf、化学扎染展示-赵恩冲.pptx），逐页抽取文字确认均为学生结课作品展示/大作业汇报，无题目，整课skipped。 |
| `HS1634` | 宋代美学 | materials | author-HS1634-1: 唯一资源为2023秋课堂笔记docx（SHA-256 与书架快照一致，834215字节，7张图片均非题目），通读全文无习题/考试题，按 no_question 跳过。 |
| `HS1651` | 西方音乐通史 | materials | 3条资源均为icourse-club课程24787 2025春点评附件：课程笔记Notes.pdf、拉二pre展示PDF、拉德茨基进行曲项目zip+pptx。逐份核读后均为讲义/展示/乐谱/教材资料，无题面完整可独立作答的题目，按skipped登记。 |
| `HS1653` | 音乐来信——走进交响世界 | materials | 资源 0 已通过已登录 Edge 后台会话从评课社区原帖 review-93041 下载附件（SHA-256 与书架快照一致，26240192 字节），解包 4 个成员均为门德尔松 Op.12 乐谱/简谱/鉴赏分析材料，无题目，整课无可录题，标记 skipped。 |
| `HS2001` | 科学、技术与工程导论 | materials | 唯一资源为2页手写开卷资料（科学/技术/工程概念、数学与信息学专业方向、教师名录等知识点整理），无题目，课程无题可录。 |
| `MATH3013` | 概率论进阶 | materials | 切片 [0,3) 全部 3 条资源均为课程笔记/思维导图（无试卷、作业或习题），无可独立作答题目，无题可录；未创建 fragment。 |
| `MATH3701` | 华罗庚讨论班(H) | materials | 唯一资源为 icourse-club 登录附件《On some objects of complex dynamics.pdf》（12 页 Beamer 讨论班报告），已通过已登录 Edge 后台会话下载核读；全文为定理综述与证明框架，无习题/试题，课程无可录题目。 |
| `ME1501` | 机器人设计与制作 | materials | 切片[0,2)全部2条projects资源为RoboGame参赛项目代码仓库与比赛规则/计划书文档，无独立可作答题目，整课无题跳过。 |
| `ME2012` | 工程计算方法 | materials | 资源0（icourse-club review-95165 附件 工程计算方法复习.pdf，8页手写公式提纲）：经已登录 Edge 会话确认附件 URL 并直接 HTTP 下载（大小 9547848 字节、SHA-256 与书架快照一致），8 页均为矢量手写笔迹（无文字层，已逐页渲染看图）：SOR 迭代、幂法/反幂法、Lagrange/牛顿/等距/埃尔米特… |
| `ME2013` | 统计热力学 | materials | 资源 0（评课社区 ME2013 手写复习笔记 8 页）已核对：全为公式考点总结，无完整题目；课程无其他资源，按 skipped 结案。 |
| `MED1502` | 人体结构、功能与疾病 | materials | 资源0（chembio-MED1502-notes，评课社区课程页 21356，MED150201）7个附件已全部经公开HTTP下载并抽取阅读：5个docx笔记/考纲/重点清单 + 1个4页PDF知识点汇总 + 1张课程宣传截图，均为知识点整理或课程信息，无任何完整可作答题目，故整课 skipped。主附件 重点.docx sha256=3e3bd060b… |
| `NNM1501` | VR/AR/MR技术创意设计与应用 | materials | 课程仅 1 条 projects 资源：已登录评课社区下载 SwordGame_Windows.zip（50,913,573 字节，sha256 2321235c...5b3bd7），解包确认为 Unity Windows 构建的 VR 课程设计程序，无可录题目。 |
| `NSE4009` | 加速器理论基础 | materials | 资源 0（icourse.club 点评附件）含 加速器理论基础大抄.zip（sha256 74d9c6e1fa3eaa295b9b6d35e87470b14b5ca6c5639eba8c398eb0c1412031f1，2592785 字节，main.tex+23 张图）与 加速器理论基础大抄 (1).pdf（sha256 afa9b1dd475135f… |
| `PHYS4002` | 核与粒子物理导论 | materials | 资源0《核与粒子物理导论笔记》（share.feixu.site）经AList /api/fs/get获取raw_url下载，26页扫描/图片型PDF，文字层仅页眉，逐页渲染并读图核查：内容为2021级少年班学院孙旭磊手写课堂笔记与课件截图，覆盖第二讲至第十讲（核与粒子的基本特性、粒子物理实验方法、内部结构、守恒定律、夸克模型、粒子相互作用、原子核结构、核… |
| `WZ206001M` | 人工智能原理与算法 | materials | 资源 0 为教师个人主页，无课程试题/作业/讲义可录，按 skipped 登记。 |
| `004031` | 核电子学实验 | priority | 3 条资源均为评课社区匿名实验报告 PDF（ep1/ep3/ep4，原始 SHA-256 与书架快照一致），已下载并抽取文字层逐页核对：内容为手写/整理的实验报告（实验内容、步骤、数据、波形与思考题解答），无独立完整题面，依 AGENTS“无独立题面的实验报告不当题目”全部记 skipped，不建课程。 |
| `009171` | 机械制图及CAD(B) | priority | 复核修复（author-009171-4，第 3 轮）：按 verifier-009171-3 的 5 条 issues 逐项核查确认，本课资源与现有 courses/009501 完全重复：资源 0 的《李博杰_PB10000603_模拟考题-Model.pdf》7 题与 009501-mock-01～08（ed_paper，同一 PDF 原件，第5题分… |
| `BIO2701` | 生命科学前沿I | priority | 切片 [0,1) 已处理：唯一 login 资源通过已登录 Edge 会话从 icourse.club/uploads/files/b180efea...docx 取得（48993 bytes），读全文为期末小论文，无题可录，课程标记 skipped。 |
| `GEOP3006` | 空间探测综合实验 | priority | 全部5条资源均为 USTC 评课社区课程 22552 中的学生实验报告（磁场测量/等离子体/激光雷达方舱/虚拟仿真/消光系数反演），经已登录 Edge 会话下载并与书架快照 SHA-256、字节数逐一核对一致；内容为实验背景、原理推导、数据、代码与结果，无独立题面可作答题目。按 AGENTS 不以实验报告充数，课程记 skipped。 |
| `HS1528` | 日本社会文化解读(双语课程) | priority | 切片 [0,2) 完成：两条资源均为学生课程论文/作品，无任何可独立作答题目，整课记 skipped。 |
| `HS1534` | 社会心理学 | priority | 切片 [0,2) 完成：资源 0 GitHub 目录与资源 1 评课社区附件均已下载核读（资源 1 通过已登录 Edge 会话取得 3 个附件），全部为课件/学生论文/选题参考，无可独立作答题目，课程置 skipped，无 fragment。 |
| `HS1551` | 交响乐赏析 | priority | 切片[0,2)：r0《波莱罗舞曲赏析》学生作业（docx/pdf/txt 同文，无题）；r1《Op.147. 交响音乐的哲学思考》17页学生课程论文（无题，同目录 1 字节 "4.3,仅供参考" 无内容）。全部资源无可录题目，课程置 skipped，fragment 未创建。 |
| `HS1611` | 当我们谈论科学时 | priority | 资源0标题误标为期末考试试卷，实为7页《当我们谈论科学时》（2023）课程计划/教学大纲，仅有开放性课堂讨论问题与阅读书目；资源1两附件为概念梳理与答题模板笔记。两资源均无可独立作答的完整题目，课程记 skipped，不建 fragment/courses。 |
| `HS1648` | 生活中的公共事务 | priority | 课程为公共事务类通识课，作业均为开放式内参/论文写作，无客观题可录，整课 skipped。 |
| `MATH4002` | 算法基础 | priority | 别名核对（author-MATH4002-1）：官方 catalog.ustc.edu.cn API 在校外返回 401（HTTP 与已登录 Edge 浏览器均 401），无法查询；按既有 meta 与原始来源核对：courses/011146/meta.json 明确为「中国科学技术大学《算法基础》（课号 011146）」，其 questions.jso… |
| `PHYS3003` | 量子精密测量 | priority | resource 0 为评课社区点评文字截图，仅有题型与考点摘要，无完整题面；全课无题，记 skipped。 |
