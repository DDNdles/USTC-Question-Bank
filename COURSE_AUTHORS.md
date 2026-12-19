# 课程题目贡献者记录

本文件记录本批每门候选课程的录入与复核贡献者；所有贡献者 ID 对应 `CONTRIBUTORS.md`。

| 课号 | 课程名 | 状态 | 新增题数 | 编写/录入贡献者 | 独立复核贡献者 | 来源批次 | 备注 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 003056 | 物理化学B | verified | 64 | author-003056-1, author-003056-2, author-003056-3, author-003056-4 | verifier-003056-1, verifier-003056-3, verifier-003056-4 | xhs2-homework, xhs2-study | verified |
| 003151 | 量子化学 | blocked | 0 | author-003151-1, author-003151-2, author-003151-3, author-003151-4 | verifier-003151-1, verifier-003151-2, verifier-003151-3, verifier-003151-4, verifier-003151-5, verifier-003151-6, verifier-003151-7 | — | 资源0（往年考卷.zip）已逐页读图录入38题（2014-2015/2015-2016/2018-2019 第二学期，2015-2016 有官方手写答案）；资源1 讲义课后习题无答案且依赖版面图示未录入（skipped）；资源2/3 为知识点提纲与手写复习笔记无题（skipped）。2018-2019 卷缺第1-2页；扫描图直读已按 AGENTS 登记待复查。；修复轮（author-003151-2）：按 verifier 意见修正选择题 steps、q24/q28/q35/q37 题面与答案、q21/23/25/27 题面、q05/26/29/31/36/38/10 及删除重复 q22 并补登记拒绝项；补录讲义 QC-1～QC-4 习题 46 题（习题33 记 incomplete_question、习题43 记 duplicate），更新 meta/stats/batches。；修复轮（author-003151-3）：按第2轮 verifier（2 个分片合并 31 条 issues）修正自由价漏减 3 条 σ 键（-09/-28/-36、lectures-36/37）、离域能符号表述（-28）、-26 题面与官方口径/删去跨物种排序、-30 补全对称操作、-25 改 ai 并注明官方手绘曲线差异、-23 解析病句、-35 CO 频率数值、批次题 source.ref 节标题（-04~-08/-21/-23~-25/-29/-30）；修正讲义习题9(b)非群、11表2改为C4群、13区分奇偶n的Dnh共轭类、16(g)改C2h、23 D3解析笔误、28补H编号配图并更正为Ag+B1g+B2u+B3u、35对称性标号a2u/eg、36/37自由价；全量扫描同类问题；更新 meta stats/sha256。；修复轮（author-003151-4）：按第3轮 verifier（verifier-003151-4/5 合并 8 条 issues）修正 lectures-04/05 映轴数量（D3h 1 条 S3 轴；Td 3 条 S4 轴、D3d 1 条 S6 轴、Oh 3 条 S4/4 条 S6 轴）、lectures-42 四面体场 CFSE 配对能 P 基准（弱场 d6/d7 无 P，强场 d6 +P、d7 0P）、-29 官方答案按 d2 口径与原卷 FeCl4^2+ 电荷笔误说明、-31 删除题干重复选项、-37 将“分子属 C3 群”改为“本题按 C3 群处理”；补录 2018-2019 二、5（含“并举出两个群的例子”子问）为 -39 并移除对应 duplicate 拒绝项；更正 ledger 中 4 处卷别/节次引文。 / round 4 verifier needs_fix: blocked after 3 repair rounds |
| 003156 | 物理化学III | blocked | 0 | author-003156-1, author-003156-2, author-003156-3, author-003156-4 | verifier-003156-1, verifier-003156-2, verifier-003156-3, verifier-003156-4, verifier-003156-7, verifier-003156-8 | — | 切片 [0,3) 完成：资源0《物理化学III作业合集.pdf》录入15题（统计力学/朗之万/量子动力学/配分函数，含学生书面解答；14题 origin=community，1题两能级热容/熵独立推导 origin=ai）；资源1课程主页附件 HW2-HW8 及学习指导录入29题（28题 origin=community 依赖学习指导参考答案，1题 Clapeyron 相变温度独立推导 origin=ai）；资源2课程报告无题记为 skipped。资源1为多附件资源，local_path 为 raw/003156/ 目录，sha256 为目录内 r1_* 文件按文件名排序的 'name:sha256' 文本的 SHA-256，bytes 为总字节数。原始附件均保留在 temp/wishlist-batch/raw/003156/，提取文本在 temp/wishlist-batch/extracted/003156/。 修复轮（author-003156-2，verifier-003156-1 第1轮 issues）：补录 HW3 第5/8/9题、HW4 第4-7题、HW5 第三大题、HW6 第1题、HW7 选择题第6题为 lectures-2021-30..39（资源1 共39题，全课54题），HW7 第二大题与 HW6 第3题同题已补登 rejected_items(duplicate)；修正 lectures-2021-18 选项 C 漏印“<”并注明原题漏印；将 lectures-2021-21/22 的 answer.origin 由 community 改为 ai 并更正 origin_detail 依据；同步更新 meta.json 的 stats/batches/sha256 与 known_notes。 修复轮（author-003156-3，verifier-003156-2 第2轮 issues）：(1) 抽取并核读 raw/003156/r1_RC2.pdf（26页《作业习题汇总》，Q1–Q54），修正 extracted/003156/r1_RC2.txt（原先 0 字节）并在 ledger 中不再将其误记为 topic_only；(2) lectures-2021-21/22/23/39 的 answer.origin 由 ai 改为 community，origin_detail 改为引用 RC2.pdf 对应 Q39/Q40/Q42/Q36；(3) 补录漏登题：HW2 第1题(2)(3)、HW3 第2题、HW5 二、第5/6题（lectures-2021-40..43）；(4) 评估并录入课程学习指导 Chapter 1/2/3/5 独立练习题中完整可作答题目（lectures-2021-44..70，其中 Chapter 1 练习题1 第1–4 题有参考答案标 community，其余无答案独立推导标 ai）；(5) 将 rejected_items 全部改为题项级逐条登记（拆分 HW8 第5/6题、HW9 第1–4题、HW10 第1–4题、幻灯片/RC1/学习指导正文/复习题重复项与练习题未录项），修正 HW8 第5–7题题号错误；(6) 修正 lectures-2021-18 选项 C 与 B 重复问题：按原卷保留漏印“<”的选项 C 并在题干/解析注明，答案 D 不变；(7) 同步更新 meta.json 的 stats/batches/known_notes/sha256。当前共 70 题（资源1）+15题（资源0）=85题。 修复轮（author-003156-4，verifier-003156-3/4 第3轮 merged issues，共12条）：(1) lectures-2021-09：answer.md 术语“电负性”改为“有效负电荷”；solution.steps 第2步 Sc_Ti'' 改为两个 Sc_Ti′（各带 -1）。(2) lectures-2021-52：改写 answer/solution，明确 Ca_Zr'' 有效电荷 -2、与 V_O•• 按 1:1 配比；修正 2CaO 方程漏配系数导致的电荷不平衡及“每两个产生一个氧空位”错误；同步更新 steps。(3) lectures-2021-53：solution 的阳离子空位补偿示例方程左侧补 2M_M×（3MfO+2M_M×→3Mf_i••+3O_O×+2V_M'''+2M），恢复原子与格位守恒。(4) lectures-2021-30：solution 删除“两个 Ml_M'' 可由 2 个氧间隙补偿”的错误表述；明确 4 个空穴为电荷补偿，Ml_2O+2O_i'' 式仅为消耗氧过量 M2O3+x 中氧间隙的等价写法（两侧有效电荷均为 -4，O_i'' 带负电不为受主补偿）；同步修正 steps 第4步。(5) lectures-2021-62：answer 高 pO2 区斜率 3/8 改为 3/16；A=+2/B=+4 讨论改为空位有效电荷与斜率均改变（A 空位 +1/6、B 空位 +1/5）；solution 删除将 2 个空位合为计量单元得 3/8 的错误注记，并将 B 空位氧化反应与斜率由 +3/16 修正为 O2(g)+B_B×→V_B''''+4h•+2O_O×、K=[V_B'''']h^4 pO2^{-1}、[V_B'''']∝pO2^{1/5}。(6) lectures-2021-63：answer/solution 低 pO2 区补充完整填隙反应并给出斜率 A_i••∝pO2^{-1/6}、B_i•••∝pO2^{-3/16}（电子同斜率），删除未定义的 -n 与错误 -1/3 及氧空位支线；高 pO2 区补明 A 空位 +1/6、B 空位 +3/16，Frenkel 平衡反号一致。(7) lectures-2021-65：answer/solution 按课程指导 Chapter 5 §5.2 重写 van't Hoff 规则为热力学规则（纯固相 ΔS≈0 → ΔG≈ΔH → 总向放热方向进行；有气/液参与时 ΔS 大，ΔG=ΔH−TΔS 由焓变与熵变共同决定，吸热反应高温亦可自发，如 CaCO3 分解），删除动力学“每 10 K 增 2–4 倍”误述；同步更新 steps 与 keywords。同类问题全量扫描：修正全部“电负性/每两个产生一个/氧间隙补偿受主/3/8 斜率”等表述；同步更新 meta.json 的 stats/batches/sha256（stats 不变：85 题，origin community 61/ai 24）。 / round 4 verifier needs_fix: blocked after 3 repair rounds |
| 007282 | 空间探测仪器原理与方法 | verified | 1 | author-007282-1 | verifier-007282-1 | xhs2-homework | verified |
| 007290 | 矿床学与矿相学 | verified | 5 | author-007290-1, author-007290-2 | verifier-007290-1, verifier-007290-2 | xhs2-exams | verified |
| 008198 | 基础生态学 | verified | 14 | author-008198-1 | verifier-008198-1 | xhs2-homework | verified |
| 001362 | 小波分析 | verified | 7 | author-001362-1 | verifier-001362-1 | xhs2-exams | verified |
| 003142 | 物理化学基础实验(上) | verified | 97 | author-003142-1 | verifier-003142-1, verifier-003142-2 | xhs2-homework, xhs2-projects | verified |
| 003158 | 量子物理 | verified | 12 | author-003158-1, author-003158-2 | verifier-003158-1, verifier-003158-2 | xhs2-exams | verified |
| 004031 | 核电子学实验 | skipped | 0 | author-004031-1 | — | — | 3 条资源均为评课社区匿名实验报告 PDF（ep1/ep3/ep4，原始 SHA-256 与书架快照一致），已下载并抽取文字层逐页核对：内容为手写/整理的实验报告（实验内容、步骤、数据、波形与思考题解答），无独立完整题面，依 AGENTS“无独立题面的实验报告不当题目”全部记 skipped，不建课程。 |
| 007001 | 流体力学 | verified | 10 | author-007001-1, author-007001-2, author-007001-3 | verifier-007001-1, verifier-007001-2, verifier-007001-3 | xhs2-exams | verified |
| 006502 | 信号与系统B | verified | 29 | author-006502-1, author-006502-2, author-006502-3 | verifier-006502-2 | xh_exams, xh_homework | verified |
| 010009 | 模式识别导论 | verified | 9 | author-010009-1, author-010009-2 | verifier-010009-1 | xh_homework | verified |
| 011179 | Web信息处理与应用 | verified | 40 | author-011179-1, author-011179-2, author-011179-3, author-011179-4 | verifier-011179-2 | xh_study | verified |
| 011187 | 数据隐私的方法伦理和实践 | verified | 29 | author-011187-1, author-011187-2, author-011187-3 | verifier-011187-3 | xh_homework | verified |
| 011704 | 计算机系统概论(H) | verified | 82 | author-011704-1, author-011704-2, author-011704-3, author-011704-4 | verifier-011704-3 | xh_homework, xh_exams, xh_study, xh_projects | verified |
| 023317 | 电磁场与波 | verified | 19 | author-023317-1, author-023317-2, author-023317-3 | verifier-023317-2 | xh_homework | verified |
| 210004 | 密码学导论 | verified | 46 | author-210004-1, author-210004-2, author-210004-3 | verifier-210004-2 | xh_exams | verified |
| 210031 | 网络安全协议 | verified | 35 | author-210031-1, author-210031-2 | verifier-210031-2 | xh_exams, xh_study | verified |
| 210060 | 计算机网络 | verified | 53 | author-210060-1, author-210060-2, author-210060-3, author-210060-4 | verifier-210060-1 | xh_exams, xh_study | verified |
| 210072 | 算法分析与设计 | skipped | 0 | author-210072-1 | — | — | 全部资源均无完整可独立作答题目：资源 0 为 2021 期末考试回忆版考点清单（only_topic/incomplete_question），未创建课程目录 |
| 210077 | 非线性电子线路 | verified | 13 | author-210077-1, author-210077-2 | verifier-210077-2 | xh_exams | verified |
| 210078 | 电子系统设计 | verified | 80 | author-210078-1, author-210078-2, author-210078-3, author-210078-4 | verifier-210078-3 | xh_exams, xh_homework, xh_projects | verified |
| 210514 | 数据库基础 | verified | 40 | author-210514-1, author-210514-2 | verifier-210514-2 | xh_homework | verified |
| 210708 | 数字图像处理B | verified | 21 | author-210708-1, author-210708-2 | verifier-210708-2 | xh_exams | verified |
| 219001 | 量子物理B | verified | 65 | author-219001-1, author-219001-2, author-219001-3 | verifier-219001-3 | xh_exams | verified |
| 221001 | 网络空间安全导论 | verified | 31 | author-221001-1 | verifier-221001-1 | xh_homework | verified |
| AI1001B | 人工智能数学原理与算法B | verified | 46 | author-AI1001B-1, author-AI1001B-2, author-AI1001B-3 | verifier-AI1001B-3 | xh_exams, xh_homework, xh_study | verified |
| AI2001B | 人工智能导论B | verified | 43 | author-AI2001B-1, author-AI2001B-2 | verifier-AI2001B-2 | xh_exams, xh_study | verified |
| CS2003 | 系统程序设计基础 | verified | 9 | author-CS2003-1 | verifier-CS2003-1 | xh_exams, xh_study | verified |
| CS3001H | 计算机组成原理(H) | verified | 19 | author-CS3001H-1, author-CS3001H-2 | verifier-CS3001H-2 | xh_exams, xh_study | verified |
| CS4001 | 数字图像处理与分析 | verified | 48 | author-CS4001-1, author-CS4001-2 | verifier-CS4001-2 | xh_exams | verified |
| EE2004 | 计算机网络B | verified | 197 | author-EE2004-1, author-EE2004-2, author-EE2004-3, author-EE2004-4, author-EE2004-5 | verifier-EE2004-3 | xh_exams, xh_study | verified |
| EE2506A | 模拟与数字电路A | verified | 1 | author-EE2506A-1 | verifier-EE2506A-1 | xh_exams | verified |
| EE3006 | 计算机控制基础 | verified | 71 | author-EE3006-1, author-EE3006-2 | verifier-EE3006-2 | xh_exams, xh_homework | verified |
| HS1531 | 大学生心理学 | skipped | 0 | author-HS1531-1 | — | — | no_question: 资源0为文献检索作业(1-3)与期末论文指导说明及参考论文样例，资源1为绪论课件PPT，均无完整可独立作答的题目 |
| IS3003 | 密码工程原理与实践 | verified | 9 | author-IS3003-1 | verifier-IS3003-1 | xh_exams | verified |
| MIL1001 | 军事理论 | verified | 50 | author-MIL1001-1 | verifier-MIL1001-1 | xh_homework | verified |
| PHYS1008B | 大学物理-基础实验B | verified | 146 | author-PHYS1008B-1, author-PHYS1008B-2 | verifier-PHYS1008B-1 | xh_study | verified |
| 033002 | 信息论B | verified | 29 | author-033002-1, author-033002-2 | verifier-033002-2 | xh_study | verified |
| 006204 | 光通信网络基础 | skipped | 0 | author-006204-1 | — | — | no_question: 资源0为课程页 Week1–Week10 讲义课件（共528页幻灯片），仅含知识点讲授，无完整可独立作答的习题/测验/考试题，未创建课程目录 |
| 010209 | 系统工程概论 | verified | 6 | author-010209-1 | verifier-010209-1 | xh_study | verified |
| 010217 | 系统与控制实验(1) | skipped | 0 | author-010217-1 | — | — | no_question: 两个资源共4个附件均为实验指导书/讲义（2025传感器讲义、自控原理实验指导书、测速发电机、自整角机与旋转变压器实验），仅含实验原理、步骤、数据记录表与依赖实验结果的实验报告思考题，无完整可独立作答的试题/习题，未创建课程目录 |
| 011044 | 计算机导论 | skipped | 0 | author-011044-1 | — | — | no_question: 资源0为4页课程报告《计算思维在计算机学科中的体现》（PDF+TeX，作者孙旭磊），仅含议论文正文与参考文献，无可独立作答的题目/题号/选项/答案，未创建课程目录 |
| 011152 | 模拟与数字电路实验 | skipped | 0 | author-011152-1 | — | — | no_question: 四个资源分别为数字逻辑实验课件PPT、数字逻辑实验指导讲义、数字逻辑进阶实验课件/报告/工程目录与数字电路实验LED大作业生成器项目，均为课件、实验指导或工程代码，仅含依赖实验装置/学生本人设计的实验任务，无完整可独立作答的题目，未创建课程目录 |
| 011703 | 编译原理和技术(H) | verified | 9 | author-011703-1, author-011703-2 | verifier-011703-2 | xh_study | verified |
| 022056 | 理论力学B | verified | 28 | author-022056-1 | verifier-022056-3 | xh_study, xh_projects | verified |
| 033001 | 编译原理B | skipped | 0 | author-033001-1 | — | — | 资源0为编译原理B实验压缩包（Tiny C 编译器实验代码框架、测试源码与4份实验指导PDF，共12页），仅为实验说明与代码补全任务，无完整可独立作答的题目，未创建课程目录 |
| 210008 | 计算机安全 | verified | 4 | author-210008-1, author-210008-2 | verifier-210008-2 | xh_study | verified |
| 210067 | 近世代数与数论 | skipped | 0 | author-210067-1 | — | — | no_question: 资源0为2019课程主页，所有Course1作业/课件链接均404不可访问（no_accessible_content）；资源1为13页手写复习提纲扫描版，仅知识点/定理总结与讲解示例，无完整可独立作答题目（no_question）；未创建课程目录 |
| 210073 | 电子技术实验I | verified | 28 | author-210073-1 | verifier-210073-1 | xh_study, xh_projects | verified |
| 210074 | 电子技术实验II | verified | 23 | author-210074-1 | verifier-210074-2 | xh_study | verified |
| 210075 | 电子技术实验III | verified | 15 | author-210075-1 | verifier-210075-1 | xh_study | verified |
| 210703 | 电子设计实践I | skipped | 0 | author-210703-1 | — | — | no_question：资源为课程总结/实验报告式学习笔记（7页），仅含实验目的、指标与感受，无完整可独立作答题目，按规范不录题、不建课程 |
| 210706 | 脑与认知科学导论 | skipped | 0 | author-210706-1 | — | — | no_question: 3 个资源均为评课社区学习资料（复习知识点/总结（上）（下）/知识点总结补充与复习提纲），仅含知识点梳理与背诵提纲，无完整可独立作答的试卷/作业/习题，未创建课程目录 |
| 210716 | 深度学习实践 | verified | 14 | author-210716-1 | verifier-210716-1 | xh_study | verified |
| 219006 | 集成电路工艺原理 | skipped | 0 | author-219006-1 | — | — | all_resources_no_question: 两份资源均为课程讲义/笔记，仅含知识点整理与考点提示，无完整可独立作答的题面 |
| AI1001A | 人工智能数学原理与算法A | verified | 17 | author-AI1001A-1 | verifier-AI1001A-1 | xh_study | verified |
| AI3003 | 深度学习基础 | skipped | 0 | author-AI3003-1 | — | — | no_question: 资源0为 GitHub 课程大作业项目仓库（cbyybc/deeplearning，含模型代码、实验输出与实验报告 LaTeX），资源1为课程大作业说明 PDF（9页，任务要求/数据说明/提交要求），均无完整可独立作答的题目，按规范不录题、未创建课程目录 |
| CS2701 | 图论(H) | skipped | 0 | author-CS2701-1 | — | — | no_question：资源为45页手写课堂讲义（定义、定理与证明），无作业/考试题面，未录入题目 |
| CS3701 | 算法基础(H) | verified | 2 | author-CS3701-1 | verifier-CS3701-1 | xh_study | verified |
| CS4004 | 区块链技术与应用 | skipped | 0 | author-CS4004-1 | — | — | no_question: 5个资源均为评课社区学习资料（2026大抄、课程知识点与共识协议复习笔记、期末大抄、速查表、以太坊专题扫描书页），仅含知识点整理、公式速查与概念介绍，无完整可独立作答的题目，未创建课程目录 |
| CS4005 | 形式化方法导引 | verified | 11 | author-CS4005-1 | verifier-CS4005-2 | xh_study | verified |
| CS4009 | 程序设计进阶与实践 | skipped | 0 | author-CS4009-1 | — | — | no_question: 资源0为 01117502 程序设计II 教师课程网站（11 讲 C/C++ 课件 PDF，共745页，仅讲授知识点与 POJ 例题/思考题引用，无完整试卷或习题集，且课程号与 CS4009 不一致）；资源1为单人 Java 大作业源码仓库（无题面）；资源2为 2022 春实验源码/学生实验报告与12份软件工程课件（共1227页/张，无独立习题或试卷）。全部跳过，未创建课程目录 |
| CS4027 | 人工智能安全 | skipped | 0 | author-CS4027-1 | — | — | no_question: 资源0为机器学习/深度学习课程仓库（含人工智能安全考核报告、PPT、实验报告/代码与算法笔记），资源1为 MNIST 入门教学代码仓库（README、讲稿、代码与数据集），两资源均无完整可独立作答的题面，未创建课程目录 |
| CS4033 | 网络系统实验 | skipped | 0 | author-CS4033-1 | — | — | no_question: 资源0为 GitHub Kobe972/ustc_course_plus 仓库“网络系统实验”实验项目目录（1093个文件：RIP 与 exp1–exp7 实验源码、测试、实验 README、学生实验报告与综合实验讲解 PPT），无完整可独立作答的题目，未创建课程目录 |
| EE3007 | 机器人创新实践 | skipped | 0 | author-EE3007-1 | — | — | no_question: 两个附件均为 RoboPRO 软件中文手册与慧鱼小车拼装手册，无完整可独立作答的题目；不创建课程目录 |
| EE3502 | 机器学习B | verified | 334 | author-EE3502-1 | verifier-EE3502-2,verifier-EE3502-3,verifier-EE3502-4,verifier-EE3502-5 | xh_projects | verified |
| EE4501 | 脑机接口 | skipped | 0 | author-EE4501-1 | — | — | no_question |
| FS1001 | “科学与社会”研讨课 | blocked | 0 | author-FS1001-1 | — | — | blocked_download: 资源0为梁永祺《怎样写一篇(学位)论文》（2021-05-11）公开写作指南 HTML，仅含写作规范建议，无可独立作答的题目；资源1为 GitHub 项目仓库链接，当前返回 404（API 404、Wayback 无快照、GitHub 搜索无同名仓库），无法访问且未发现题目。两资源均无题，未创建课程目录。 |
| IS3002 | 复杂系统分析 | skipped | 0 | author-IS3002-1 | — | — | no_question：书架资源为课程实验报告、项目代码与演示 PPT，核查仓库 2900 个条目后未发现完整可独立作答的题目，不建课程目录。 |
| PHYS1009B | 大学物理-综合实验B | verified | 227 | author-PHYS1009B-1 | verifier-PHYS1009B-3 | xh_study | verified |
