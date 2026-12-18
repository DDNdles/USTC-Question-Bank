## Axler《Linear Algebra Done Right》第四版：§1A Exercises

也西固定 [MATH1004 资源索引](https://github.com/TwinJades/USTC_Study_Materials_Navigation/blob/4772d26e129a0656fe280e37d90239ca7acc7c0d/data/agent/courses/MATH1004.json) 的 intake-MATH1004-e76e49416a37f96d 条目指向 [Sheldon Axler 作者发布页](https://linear.axler.net/) 与[官方英文 PDF](https://linear.axler.net/LADR4e.pdf)。本批核验 PDF 首面标第四版、13 December 2026、© 2024 Sheldon Axler；2,795,302 B、404 物理页、SHA-256 8a9db7fd315dabc0ec5b809e7c089e5b9525f52bdbc0c079c467198e9f53b2e2。索引 2026-11-19 的较早快照是 2,795,242 B，不能用旧 SHA 代本版。上游为 [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/)；本批署名、注明非商业中文独立改写与解答，不随仓库程序的 MIT 分发，不打包源 PDF、原句或图。教材索引不等同于考试或院方指定教材。

逐项核实的 PDF 命名目的地：1A #1–10 是 Item.1–10，物理 p.24／印 p.10；1A #11–15 是 Item.11–15，物理 p.25／印 p.11。§1B 是 Item.16–20（物理 p.30／印 p.16）及 Item.21–23（物理 p.31／印 p.17）共 8 题，另用同批独立后段记录。

| 原号／命名位 | 独立问题要求或真实复用 |
| --- | --- |
| 1A #1／Item.1 | MATH1004-axler4e-1a-01：从复数对加法验证交换律。旧 MATH1004-exam-2014s-m-12 是用抽象向量公理推出交换律，不同证明任务。 |
| 1A #2／Item.2 | MATH1004-axler4e-1a-02：从实坐标验证复加法结合律。 |
| 1A #3／Item.3 | MATH1004-axler4e-1a-03：两种三重乘积展开，避免先用正在证明的复乘法结合律。 |
| 1A #4／Item.4 | MATH1004-axler4e-1a-04：从成对运算验证乘法对复加法分配。 |
| 1A #5／Item.5 | MATH1004-axler4e-1a-05：复数加法逆元的存在与唯一。 |
| 1A #6／Item.6 | MATH1004-axler4e-1a-06：非零复数乘法逆元的存在与唯一。 |
| 1A #7／Item.7 | **全复** 001548-yan-c01-q03：旧解的直接验算从 $z^3=1$ 得三根 $z=e^{2k\pi i/3}$，并把非实根化为 $(-1\pm i\sqrt3)/2$；取 $k=1$ 正是本题所给的数，立方为 $e^{2\pi i}=1$。旧主问虽以已知三次根作前提，复用的是后段完整求根。 |
| 1A #8／Item.8 | **全复** 001548-exam-2006f-01：旧逐步展开已得 $(1+i)^2=2i$，除以 2 可见两不同根为 $\pm (1+i)/\sqrt2$。001548-exam-2025f-01(1) 也已确求 $-i$ 的两根，逐个共轭给同样结果。 |
| 1A #9／Item.9 | MATH1004-axler4e-1a-09：给定两点，逐坐标求一半位移向量。 |
| 1A #10／Item.10 | MATH1004-axler4e-1a-10：保留实际第三分量 $-32-9i$；同倍缩放不可能，该分量发生矛盾正是要证明的结论。 |
| 1A #11／Item.11 | MATH1004-axler4e-1a-11：用坐标验证向量加法结合律。 |
| 1A #12／Item.12 | MATH1004-axler4e-1a-12：向量数乘与数域乘法相容。 |
| 1A #13／Item.13 | MATH1004-axler4e-1a-13：数乘单位元为标量 1。 |
| 1A #14／Item.14 | MATH1004-axler4e-1a-14：数乘对向量加法的分配。 |
| 1A #15／Item.15 | MATH1004-axler4e-1a-15：数乘对标量加法的分配。 |

普通远端 main 1047df7d8e17dd2f81cd9af5caf858fe36cc2b40 共 149 科、33,504 非隔离记录，MATH1004 原有 130 条。实查跨科题干与答案，高斯整数旧解先援引复数法则作为前提，不可代本节从数对定义证明同一法则；其他对象的空间结构或将公理用于计算也不作等同题。§1A 共 15 原号，13 条新增、2 原位真复用；两节共核实 23 原号，实际合批数应结合 1B 的账。

## Axler《Linear Algebra Done Right》第4版 §1B（向量空间的定义）

- **固定作者版本与许可。** [也西 MATH1004 固定索引](https://github.com/TwinJades/USTC_Study_Materials_Navigation/blob/4772d26e129a0656fe280e37d90239ca7acc7c0d/data/agent/courses/MATH1004.json)，条目 intake-MATH1004-e76e49416a37f96d；由此使用 [Sheldon Axler 官方英文第4版 PDF](https://linear.axler.net/LADR4e.pdf) 与 [Springer 开放图书 DOI](https://link.springer.com/book/10.1007/978-3-031-41026-0)。作者快照题名页标 © 2024 Sheldon Axler 与 13 December 2026，2,795,302 字节、404 物理页，SHA-256 8a9db7fd315dabc0ec5b809e7c089e5b9525f52bdbc0c079c467198e9f53b2e2。出版社及作者 PDF 均明 [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/)；此处标明独立中文重述与独立解，不转存 PDF 或引用的第三方素材，不将本库 MIT 作用于上游教材内容。教材补充批次 ladr4e_ch01，不冒作中国科大考卷，年份和考试字段留空。
- **原位/查重。** Exercises 1B 纸页 16–17 = PDF 物理 30–31，共八原号。真 main 1047df7d8e17dd2f81cd9af5caf858fe36cc2b40 的正常库（33,504 行）按原目标和跨课证明核，不仅按标题。MATH1004 原有 130 行是考卷，未见 Axler 题源。精确复用 §1B #1 的普通旧题不另开新行。其它最近项仅局部：MATH1004-exam-2014s-m-12 由剩余公理推交换，不是 #5 指定逆元替换；MATH1005-exam-2023f-m2-04 以已有函数空间为背景，不证任意逐点空间；MATH1005-exam-2025f-f-12 与 MATH1010-exam-2023f-f-12 已假定复化再讨论算子，不证明复化空间公理。数值积分中的“复化”无关。

| 原号／物理页／PDF 锚 | 记录或完全复用 | 目标及处理 |
| --- | --- | --- |
| 1／p.30（书16）／Item.16 | 229001-drill-l11-02 精确专用 | 实际旧解证明一般群方程 a*x=b 唯一解 a 的逆元与 b 相乘。取 V 的加法群，a 取 −v、b 取 0：旧法给唯一解 −(−v)，而 v 也满足 (−v)+v=0，故两者相等。不再录等价正文。 |
| 2／p.30（书16）／Item.17 | MATH1004-axler4e-1b-02 | 非零标量可逆；标量乘零向量用分配律和消去独立证明。 |
| 3／p.30（书16）／Item.18 | MATH1004-axler4e-1b-03 | 按作者域 R/C 给出唯一解并代回，乘以三分之一，不能把群方程旧证当成已解决数乘。 |
| 4／p.30（书16）／Item.19 | MATH1004-axler4e-1b-04 | 空运算确存在；全称公理（包括逐元素存在逆元）真空成立，唯一失败是最外层存在零元。 |
| 5／p.30（书16）／Item.20 | MATH1004-axler4e-1b-05 | 两向：旧逆元允消零数乘；新等式下由标量负一显出向量逆元，反向不循环论证。 |
| 6／p.31（书17）／Item.21 | MATH1004-axler4e-1b-06 | 保留本题对无穷的特设运算，再用两种加法分组不同反例，不套用通常“无穷减无穷未定义”。 |
| 7／p.31（书17）／Item.22 | MATH1004-axler4e-1b-07 | 任意函数集合的逐点两运算，封闭与全公理逐类证；不扩大题设 S 非空。 |
| 8／p.31（书17）／Item.23 | MATH1004-axler4e-1b-08 | 保实向量对与复数作用，实矩阵验证标量和、积及单位，独立完成八条公理。 |

本段 **8 原号，7 新题，1 证明完整旧复**；#5 两向分别验证，但仍只记为同一原号。§1A 另片共用同一批次，非此片范围。
