# MATH5006P 图论：来源与逐题对照

## 2023 秋期末回忆卷（2024-01-10）

全卷 6 道原题，9 个原列问组，细分 10 项作答要求。新录 4 条覆盖 5 项；其余 5 项复用题库内已有证明，未重复录入。

## MATH5006P 图论 · 陈峻（Tuan Tran）· 2023 秋期末回忆卷前半

- [也西固定索引](https://github.com/TwinJades/USTC_Study_Materials_Navigation/blob/4772d26e129a0656fe280e37d90239ca7acc7c0d/data/agent/courses/011040.json) 的 `mp-uexam-011040-2023-final-2023gtfinal` 位于 011040 下，从该条目识别[公开归档](https://ustcmathexam.github.io/USTC/2023GTfinal.pdf)，但不把它当实际课程归属证据。[学校研究生培养方案](https://gradschool.ustc.edu.cn/static/upload/article/ueditor/6d976814eab843f0baf22d7b036f99f0.pdf#page=3) 列数学科学学院课程 MATH5006P《图论》，[011040 校级课程页](https://mooc.course.ustc.edu.cn/course/419670000000812.html) 列独立的计算机学院图论。[相关班次记录](https://icourse.club/course/23936/?rating=5&sort_by=pubtime&term=20231) 将同教师、学期和教学页连到 MATH5006P 课程的 P01 班；题册不印课号，题库使用校方课程目录的课程码 MATH5006P，不对正式班次后缀另立断言。不改变原 011040 课程。
- [该班公开评课](https://icourse.club/course/23936/?rating=5&sort_by=pubtime&term=20231) 把[同一附件](https://icourse.club/uploads/files/4216d50979431a1d3d1dc91c95fda649daaa315c.pdf) 标为期末回忆卷。其公开附件与[固定归档](https://github.com/ustcmathexam/ustcmathexam.github.io/blob/f4764712d77a76461a8ee3815c2fd1254973e63b/USTC/2023GTfinal.pdf) 实际同 28,028 B、1 物理页、SHA-256 64e50d19cc6144744d8bbdfc40a5c88b1ec6cde11e6c62397e97e482d7f93e29（Git blob efeff8f7fb35b25c6ee1b24516c8138d26c2d3bf）。页首署陈峻（Tuan Tran）并标 2024-01-10，[教师课程页](https://ustc-comb.github.io/teaching/GT2023.html) 核对同一实际考试日；不把这一天当成回忆材料编排日，也不据排版认证原卷。
- 真主 `5178983477b6c77f80e250da5fbde346edf24421` 尚无 MATH5006P；保留 011040 的 216 条正常记录不动，对正常库逐题作跨课复用。前片 3 原号、4 题位、4 项细输出：#1 复用跨课完整同证明，#2 两款合一行、#3 独立一行，共两条新记录。

| 原位（物理 p.1） | 处理 | 完整适用与答证 |
|---|---|---|
| #1，完全图去掉一条边后的生成树数 | 真同 `011040-hwp-pr-l1-2-13`（亦见 `MATH3010-exam-2024f-m-10`） | 对 $n\ge2$，计院旧题的实际解答用 Cayley 公式得 $n^{n-2}$ 棵树。双计 $(T,e)$，其中 $e$ 是 $T$ 的树边，总数 $(n-1)n^{n-2}$。完全图置换对所有 $\binom n2$ 条边传递，所以任一固定边恰出现 $(n-1)n^{n-2}/\binom n2=2n^{n-3}$ 次。删边后保留下来的树为 $(n-2)n^{n-3}$ 棵，$n=2$ 时确为零。 |
| #2(a)，用最小度保证指定树出现 | 新 `MATH5006P-exam-2023f-f-02` 第一款 | 给树选根，按父在子之前的顺序嵌入。新顶点的父亲已被嵌入；父像至少有 $m-1$ 个邻点，其中至多 $m-2$ 个已被其他顶点占据。因此每步都能选未用邻点，直至整棵树嵌成普通子图。 |
| #2(b)，树–完全图 Ramsey 数的精确值 | 新 `MATH5006P-exam-2023f-f-02` 第二款 | 红图若无 $T$，其任何非空子图最小度至多 $m-2$，故逆删点顺序可用 $m-1$ 色着色。在 $(m-1)(n-1)+1$ 点时，至少一色类有 $n$ 点，构成蓝团。少一点时红色只连 $n-1$ 个各 $m-1$ 点的分组内部，两色均无目标。若 $m=1$ 或 $n=1$，Ramsey 数为 $1$。`229001-sol-combi-09` 的团–团界、`MA05447-2020s-hw2-08` 的有界度渐近界不是该精准目标。 |
| #3，二部两侧按互补门槛扩张推出完美匹配 | 新 `MATH5006P-exam-2023f-f-03` | 若左集 $S$ 违反 Hall，则 $\lvert S\rvert>p$，令 $d=n-\lvert S\rvert$；右部未邻接 $S$ 的点多于 $d$。又 $q=n-p\ge d+1$，可从这些右点取 $d+1$ 个，而它们的左邻只可能在大小 $d$ 的 $L\setminus S$，违背右侧门槛。故全左 Hall 成立且两侧等长。旧 `011040-eastwind-5-12` 真证 Hall，但没有本题的双门槛；`011040-cs-2018f-final-6-1` 用的是最小度的另一充分条件。 |

## MATH5006P 图论 · 陈峻（Tuan Tran）· 2023 秋期末回忆卷后半

- [公开归档 PDF](https://ustcmathexam.github.io/USTC/2023GTfinal.pdf)、[课程点评附件](https://icourse.club/uploads/files/4216d50979431a1d3d1dc91c95fda649daaa315c.pdf) 两处字节相同：1 物理页，28,028 B，SHA-256 `64e50d19cc6144744d8bbdfc40a5c88b1ec6cde11e6c62397e97e482d7f93e29`；[固定 Git 归档](https://github.com/ustcmathexam/ustcmathexam.github.io/blob/f4764712d77a76461a8ee3815c2fd1254973e63b/USTC/2023GTfinal.pdf) 的 blob 为 `efeff8f7fb35b25c6ee1b24516c8138d26c2d3bf`。[该班 2023 秋公开点评](https://icourse.club/course/23936/?rating=5&sort_by=pubtime&term=20231) 明示这件英文排版材料是学生回忆卷；不因为页首署教师姓名就将其认证为学校原卷。2024-01-10 为卷面所列、也与[教师课程页](https://ustc-comb.github.io/teaching/GT2023.html)相符的考试日期，并非编排或上传日期。
- 归属核对：[研究生院培养方案](https://gradschool.ustc.edu.cn/static/upload/article/ueditor/1758537079093-719334.pdf#page=4) 列四学分的数院课程 MATH5006P；[该班信息](https://icourse.club/course/23936/?rating=5&sort_by=pubtime&term=20231) 列 MATH5006P01，对应同一教师、学期及课程页。也西旧索引 `mp-uexam-011040-2023-final-2023gtfinal` 将原归档链接放在 011040 下；[学校 011040 课程页](https://mooc.course.ustc.edu.cn/course/419670000000812.html) 列的是三学分的计院课，故此批不并入它。正常旧解若可复用，仍保留其实际跨课 ID。
- 取 p.1 所列 #4–6：3 原号、5 明示组；#4(b) 普适上界和逐阶达界拆为两项，共 6 细目标。2 新记录覆盖 2 细目标；另 4 个细目标用正常主线的已有证明完整专用。基线为实际远端 `5178983477b6c77f80e250da5fbde346edf24421`，该树尚无 MATH5006P。本批仅记可核的数学条件和独立重述与证明，不转载回忆卷、试卷排版或字图，不认证原卷或参考解。

| 原位 | 数学目标 | 覆盖方式 |
| --- | --- | --- |
| 4(a) | 图与其补图的色数和至多 $n+1$ | `011040-hwp-pr-l3-7-6` 完整同结论，删点专用见下 |
| 4(b)，上界 | 色数乘积至多 $\lfloor(n+1)^2/4\rfloor$ | 以上一原位的旧证作完全专用，取整数乘积界见下 |
| 4(b)，达界 | 每个正整数阶的达界例 | 新 `MATH5006P-exam-2023f-f-04`，验原、补图两色数并处理 $n=1$ |
| 5(a) | 禁完全二部子图时，保题给非对称规模和准确常数 | `MA05447-2020s-hw5-06` 完全专用，行列和指标对应见下 |
| 5(b) | 一般 $k$ 重交的取整下界 | 将同一真旧 `MA05447-2020s-hw5-06` 专用于集合与元素的关联图；处理零阈值及严格不等式见下 |
| 6 | $K_{k,m}$ 的 $k$ 列表可染色充要阈值 | 新 `MATH5006P-exam-2023f-f-06`，两分支可染与临界点清单反例 |

### 4(a) 和 4(b) 的上界：对现有证明的专项应用

令 $n$ 为图的顶点数。真旧 `011040-hwp-pr-l3-7-6` 对同一和式作如下归纳。单点图与其补图各用一色；若允许空图，色数和为零。删除 $v$ 后，剩下图和补图的色数 $p,q$ 满足 $p+q\le n$。当 $p+q<n$，各增一色，总数至多 $n+1$；若等号成立，因为两侧的 $v$ 度数和是 $n-1<p+q$，至少一侧的颜色数超过该侧 $v$ 的邻点数。该侧一定有一种已用颜色在 $v$ 的邻点中没出现，所以可将 $v$ 同色添回而不添新色；另一侧至多加一色。因而 $\chi(G)+\chi(\overline G)\le n+1$，这里两个符号的第二个确是补图。

令 $A=\chi(G), B=\chi(\overline G)$。由 $(A-B)^2\ge0$ 得 $4AB\le(A+B)^2\le(n+1)^2$；$AB$ 为整数，所以向下取整即原 4(b) 的上界。这个计算没有构造达界图，达界另由新行证明，不将两目标一并归为旧。

### 5(a)：真旧零一矩阵上界的双部专项

将原二部图左边的 $m$ 个点置于邻接矩阵的列，右边的 $n$ 个点置于行。按卷面公式方向，所用禁形为左 $s$、右 $t$ 的全邻接矩形，即禁 $t$ 行 $s$ 列的全一子矩阵；若 $H$-free 的定义同时禁止交换两部，也仍然禁止这一方向。因此在旧 `MA05447-2020s-hw5-06` 中取行禁数为 $t$、列禁数为 $s$，不交换 $m,n$。其实际论证可按原记号重写如下。

记各右点的左邻点数为 $d_i$，总边数为 $e=\sum_i d_i$。任意固定的 $s$ 个左点至多有 $t-1$ 个共同的右邻点，故 $\sum_i\binom{d_i}{s}\le(t-1)\binom{m}{s}\le(t-1)m^s/s!$。对每项取正部，有 $\binom{d_i}{s}\ge ((d_i-s+1)_+)^s/s!$；幂均值（或 Jensen）给
$$
n^{1-s}\big((e-(s-1)n)_+\big)^s\le (t-1)m^s .
$$
开 $s$ 次方即 $e\le(t-1)^{1/s}m n^{1-1/s}+(s-1)n$，对所有允许的图适用，取最大值即所需。正部也覆盖 $d_i<s$ 与 $e\le(s-1)n$。

### 5(b)：由上述二部极值计数的成员关联图专用

固定原给的 $n$ 元集合、$m$ 个子集、平均基数 $n/\omega$ 与严格条件 $m>2k\omega$。由于平均基数不超过 $n$，$\omega\ge1$，从而 $m\ge k$。令 $L=\lfloor n/(2\omega)^k\rfloor$。若 $L=0$，任取 $k$ 个不同的索引即可。以下设 $L\ge1$。

做一个二部关联图：左边是 $m$ 个**索引**，右边是 $n$ 个元素，元素属于相应子集就连边。总边数严格按所给平均数为 $mn/\omega$，即便不同索引的子集相同也不变。若所有 $k$ 重交的大小都小于 $L$，则图中没有左 $k$、右 $L$ 的全邻接块。将 5(a) 所用的真旧 `MA05447-2020s-hw5-06` 按这个方向取 $s=k,t=L$，得到
$$
mn/\omega\le (L-1)^{1/k}m n^{1-1/k}+(k-1)n .
$$
移项并除以 $mn^{1-1/k}$ 后，
$$
(L-1)^{1/k}\ge n^{1/k}\left(\frac{1}{\omega}-\frac{k-1}{m}\right)>\frac{n^{1/k}}{2\omega}.
$$
最后一步由 $m>2k\omega$，且右端为正。于是 $L-1>n/(2\omega)^k$，与 $L=\lfloor n/(2\omega)^k\rfloor$ 矛盾。这就得到原题的任意 $k$ 和取整下界。真旧 `MATH3010-exam-2020f-f-02` 只处理两两交集且假设平均大小的下界，此处不靠其不等式。
