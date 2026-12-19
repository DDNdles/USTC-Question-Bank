# MATH3014 数值分析进阶：来源与逐题对照

## 2026 春期末回忆卷

全卷 5 道原题，细分 16 项作答要求；5 条题解全部独立新增。

## MATH3014 数值分析进阶 · 2026 春期末回忆归档 · 原 #1–3

- [也西固定导航](https://github.com/TwinJades/USTC_Study_Materials_Navigation/blob/4772d26e129a0656fe280e37d90239ca7acc7c0d/data/agent/courses/001046.json) 条目 `mp-uexam-001046-2026-final-c4450f`（索引 blob de7b0056683fef0ecebc696be62be50164ae2ba1）指向[公开回忆档](https://ustcmathexam.github.io/USTC/2026NumAnalHfinal.pdf)；[固定归档](https://github.com/ustcmathexam/ustcmathexam.github.io/blob/f4764712d77a76461a8ee3815c2fd1254973e63b/USTC/2026NumAnalHfinal.pdf) Git blob 0a4bff946924a64573719b62743e66af57f14b31。直链/固定档校验 44,220 B、1 物理页、SHA-256 6071aee656d744bab568e45b2f51d4d5c321fa47343024facd197e8d2a8d54ee。
- 题页明确“2026 年数值分析进阶考试”，无具体日期、印刷课号或教师署名；合集标作进阶期末，也西标为回忆。[USTC 教师教学目录](https://faculty.ustc.edu.cn/yxu/en/zdylm/987557/list/index.htm)和[学校本科课程资料](https://zsb.ustc.edu.cn/_t4927/2025/0428/c35547a682294/page.htm)支持 001046 和 MATH3014 为不同课程；[2026 春公开开课目录](https://www.icourse.club/course/26409/)支持档案学期，不能据此确定命题人或认证档案。只保留来源和自主重述证明，不复制回忆稿原文字或版式。
- 真主 `f74e1415758285d5bf8412f0ee85e9170e675ede` 常规记录按任务及证明实扫，无本片完整复用。物理 p.1 前 3 原号均新，含 8 细输出：#1 一个；#2 写矩阵和求平滑最优共两个；#3 分两网格传递、循环、单次成本、达精度成本五个。第 #4–5 题由后片逐问覆盖。

| 原位（物理 p.1） | 处理 | 源条件与输出核对 |
|---|---|---|
| #1，混合端点问题的对称正定差分 | 新 `MATH3014-exam-2026s-f-01` | 保持 $-u''=f$、左 $u(0)=0$、右 $u'(1)=0$、$N$ 等分。中心虚点反射后末行及载荷一起半权，得到最后对角 $1/h^2$，用差分能量从左端零值证正定。旧 `004040-exam-2025s-f-06` 用给定双 Dirichlet 数据和步长 $1/2$ 求数值，不给本题混合端点或 SPD 构造。 |
| #2，加权 Jacobi 矩阵与最佳平滑选择 | 新 `MATH3014-exam-2026s-f-02` | 原给全部 $\mu_k=\cos((2k-1)\pi/(2N))$，矩阵 $I-\omega D^{-1}A$ 与高频权重分别答。没有指定高频切分，主解明示离散 $\theta_k\ge\pi/2$，并列常用连续高频频带的 $2/3$ 与 $1/3$；不会拿优化全谱的 $\omega=1$ 替换。 |
| #3，$I_h^{2h},I_{2h}^h$；V-cycle；单次与达精度成本 | 新 `MATH3014-exam-2026s-f-03` | 原未给末点残差的归一、粗化合法层或精度量。主解与 #1 一致：中点插值、$R=P^{\mathsf T}/2$ 的对应端权，给出未缩放残差的等价换算；完整前光滑、粗残差校正递归、后光滑、最粗直接法，逐层成本；给当前一维配置的独立统一能量收缩证明，区分 $O(N)$ 每轮与 $O(N[1+\log(E_0/\varepsilon)])$ 达精度。 |

## MATH3014 数值分析进阶 · 2026 年期末公开回忆后半

[公开档案](https://ustcmathexam.github.io/USTC/2026NumAnalHfinal.pdf)；[固定 Git 载体](https://github.com/ustcmathexam/ustcmathexam.github.io/blob/f4764712d77a76461a8ee3815c2fd1254973e63b/USTC/2026NumAnalHfinal.pdf)，44,220 B、1 物理页，SHA-256 `6071aee656d744bab568e45b2f51d4d5c321fa47343024facd197e8d2a8d54ee`，Git blob `0a4bff946924a64573719b62743e66af57f14b31`。页首只给 2026 年及进阶课程名称，无具体考试日、署名或授权。期末来自[归档课程目录](https://ustcmathexam.github.io/AMCM/)明确标作“进阶期末”；春季来自[对应班次的公开记录](https://www.icourse.club/course/26409/)与[官方培养方案](https://zsb.ustc.edu.cn/_t4927/2025/0428/c35547a682294/page.htm)，不是 PDF 明印字段。[官方教师教学目录](https://faculty.ustc.edu.cn/yxu/en/zdylm/987557/list/index.htm)两课分别列为 MATH3014 和 001046；[也西索引](https://github.com/TwinJades/USTC_Study_Materials_Navigation/blob/4772d26e129a0656fe280e37d90239ca7acc7c0d/data/agent/courses/001046.json)把附件置于普通课条目 `mp-uexam-001046-2026-final-c4450f` 下，并标类型 recollection。此处仅作为找文件的入口，归档材料标非认证排版回忆，不沿用混课程编号，也不作命题人推定。

本片 p.1 两个原号，8 细目标（4：算法、复杂度；5：两例的现象、原因、方案各一），均由两条新实体覆盖。实际主线对比 `f74e1415758285d5bf8412f0ee85e9170e675ede` 尚无 MATH3014；多语术语正常题全文对比未见 FMG 或上述多重网格失效分析的完整记录。

| 原位 | 数学覆盖 | 真旧边界 |
| --- | --- | --- |
| p.1 #4 | 新 `MATH3014-exam-2026s-f-04`。FMG 外层初值传递和内层递归残差校正分开写；通用正则、转移、线性功和一致收缩是假设；另为原混合边值的一维网格证明固定循环数足以维持能量精度，并给二次初始延拓达到中心差分的二阶节点精度，区分维数和误差口径 | `004040-drill-notes-54`/`004040-drill-rev-38` 的实解只有常规 Jacobi 或椭圆差分迭代基础，不含 FMG、层级复杂度或达到离散阶的论证 |
| p.1 #5 | 新 `MATH3014-exam-2026s-f-05`。强各向异性扩散和无定 Helmholtz 两例分别说明失败表现、频率机制、可用改法，按指定离散、转移及平滑检验 | 同上旧题仅邻近迭代名词，不能证明多重网格的失效及改法 |

只保独立数学与可核出处，不转载上游题文、排版、原件或参考解。
