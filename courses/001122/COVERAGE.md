# 001122 偏微分方程：来源覆盖账

2025 秋两班分别发布课堂小测材料，并非同一卷。合计 5 个原题组：4 条为新记录，1 个原题组由既有条目完整覆盖。

### 001122 · 2025 秋偏微分方程课堂小测：章俊彦班

[也西课程索引](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/001122.json)直接指向此件（索引 blob aa8194cf682bf63e0d0091824aee5eee9c827201）。[章班公开题块来源](https://ustcmathexam.github.io/USTC/2025PDE1midA.pdf)为 2025-12-18、课堂号 001122.01 的课堂测验参考答案册，816,630 B、5 物理页，SHA-256 fbd03bf6b5ca4641c0aac6689a723aa2daaa3f9575f04aad9db523c84ee2e37c。有题块的是 p.1–3，p.4–5 继续解析，不额外算题；与赵班独立一页小测不合成同卷。真主 2334383705eb148296602106ca6a92af282f6d0f 的 001122 有 103 条正常记录（61 作业、42 期末，无小测）。本片覆盖原 #1 的四项、#2、第 #3 的三项，计 3 原组、8 个明示问位：2 行新、#2 整复 1 原位。

| 原位／页 | 真题任务 | 覆盖、旧证与处理 |
|---|---|---|
| [#1(1)，p.1](https://ustcmathexam.github.io/USTC/2025PDE1midA.pdf#page=1) | 任意维径向拉普拉斯 | 001122-exam-2025f-q-01-zhang 第1项；分 r>0 与原点连续延拓。001122-exam-2025-f-12 仅使用 d=3，不当成一般公式完整复。 |
| [#1(2)，p.1](https://ustcmathexam.github.io/USTC/2025PDE1midA.pdf#page=1) | 特征曲线及分区通解，特定初始高斯 | 同新行第2项。001122-hw1-01 是相同特征几何、不同初指数且旧课题含整平面；新解明确正时内区的自由度以及与外区的 C¹ 拼接条件。不能报成只此一个全域解。 |
| [#1(3)，p.1](https://ustcmathexam.github.io/USTC/2025PDE1midA.pdf#page=1) | 无粘 Burgers 仿射初值的爆破时刻及此前解 | 同新行第3项，从特征映射的线性系数在 1/2025 消失求得。与粘性方程或其它输入分开。 |
| [#1(4)，p.1](https://ustcmathexam.github.io/USTC/2025PDE1midA.pdf#page=1) | 半轴输运角点上的数值与一阶相容性 | 同新行第4项；从接缝两边各自表达式得到 g(0)=14,g′(0)=495，给充分性。 |
| [#2，p.2](https://ustcmathexam.github.io/USTC/2025PDE1midA.pdf#page=2) | 用 Fourier 法求上半平面、Schwartz Dirichlet 数据的有界调和解 | **完全复用 001122-hw2-02**：同上半平面、同 $\varphi\in\mathcal S(\mathbb R)$、同有界条件；旧解实际沿水平 Fourier 化为 $\widehat u_{yy}-\xi^2\widehat u=0$，以衰减乘子 $e^{-\lvert\xi\rvert y}$ 乘 $\widehat\varphi$ 后逆变换，得到 $u(x,y)=\pi^{-1}\int_\mathbb R\frac{y\varphi(s)}{(x-s)^2+y^2}\,ds$。该核非负且质量1，给有界性，近似单位给边值；可直接从选定乘子构造解，无须把任意有界函数的 Fourier 变换先当成普通函数。若需说明唯一性，零边值差解作下半平面奇延拓，再用有界全平面调和函数定理。 |
| [#3(1)，p.3](https://ustcmathexam.github.io/USTC/2025PDE1midA.pdf#page=3) | 给定初值的固定端阻尼弦，求所有模态 | 001122-exam-2025f-q-03-zhang 第1项；原要求 d=2 也覆盖，第一临界模态另列。001122-hw3-01 单模且 d<2，只部分同法。 |
| [#3(2)，p.3](https://ustcmathexam.github.io/USTC/2025PDE1midA.pdf#page=3) | 检验原称仅依赖初值的衰减常数 | 同新行第2项，若固定 d，给 C(φ,d)；若要求对所有 d 共用 C(φ)，φ=sin x 的第一模态严格反例。这是两种量词口径，不静默移除原限定。 |
| [#3(3)，p.3](https://ustcmathexam.github.io/USTC/2025PDE1midA.pdf#page=3) | 临界时每个内点的加权解是否可都无界 | 同新行第3项；以相容初值 φ=sin x 构造，同时覆盖每个固定内点且保 limsup 的原范围。 |

### 2025 秋偏微分方程小测验 · 赵立丰班（B）

[试卷索引](https://ustcmathexam.github.io/APDE/)与[赵班题卷，物理 p.1](https://ustcmathexam.github.io/USTC/2025PDE1midB.pdf#page=1)：1 个物理页、70,336 字节，SHA-256 为 d5db57e7f9fcad8eccbcc837a246a1322110447abfdad35018710a5f3dab767b。可见题卷标为 2025 秋赵立丰班，页内没有测验日期；不借用章班卷日期，不和章班题合并。只保题号、原条件和独立中文证明，未转存试卷、排版或参考答案。

| 原位 | 原有目标和落点 | 既有题与实际缺额 |
| --- | --- | --- |
| [赵班第 1 题（20 分），p.1](https://ustcmathexam.github.io/USTC/2025PDE1midB.pdf#page=1) | 分离变量求波动方程解、证明唯一性，两项均录为 `001122-exam-2025f-q-01-zhao`。保左斜率 $A\sin(\omega t)$、右位移与初位移为 1、初速度为 0。 | `001122-exam-2025-f-04` 实际处理双 Dirichlet 的两模态内力共振；`001122-exam-2025-f-05` 实际处理双 Dirichlet 的线性位移提升；`001122-exam-2020-f-01` 实际处理双 Dirichlet 的有阻尼弦。三者不是混合斜率边界。新题给提升 $g=A(x-\ell)\sin(\omega t)$、半整数余弦频率 $k_n=(n+\tfrac12)\pi/\ell$、零初值模态的正弦卷积与 $\omega^2=k_n^2$ 时的有限共振式，并以完备性证明能量解唯一。若 $A\omega\ne0$，$u_{xt}(0,0)$ 从初速度和边界斜率会给两个不同值；因此不声称严格闭角 $C^2$。 |
| [赵班第 2 题（10 分），p.1](https://ustcmathexam.github.io/USTC/2025PDE1midB.pdf#page=1) | 原题一项：证明一个球心梯度估计。卷面右端是 $\frac3R\max u$，无绝对值、无非负假设。新 `001122-exam-2025f-q-02-zhao` 以 $u\equiv-1$ 反驳原不等式，并独立标注、证明修正版。 | 真旧 `001122-exam-2022-f-05` 已证一般维数、闭球 $C^1$ 的绝对值版本。取任一 $r<R$，原函数在 $\overline{B_r}$ 光滑，施旧平均值及散度证明得 $\lvert\nabla u(0)\rvert\le(3/r)\max_{\overline{B_R}}\lvert u\rvert$，再令 $r\uparrow R$，不需要原球面的导数。旧题没有缺绝对值的字面断言，不能将原号整体标为旧题。 |

本卷 **2 个原题、3 个原标作答目标、2 条新记录**。共振、闭角相容性及第 2 题修正版不另计原题数。去重实读主分支 `2334383705eb148296602106ca6a92af282f6d0f` 的本课正常旧文件 blob `e3adaea7404b107c986b14d54447b899dd6711b2` 中的实际题面与独立解；具体旧题见上。

## 2026 秋章俊彦班作业 3

9 个原题组，18 个明示问位：新增第 1、8、9 题，其余 6 组以既有题完成覆盖。两段账分别记录编号和适用条件。

### 2026 秋章俊彦班作业三 · 前段：原第 1–5 题

- 溯源：001122 的也西课程实体直索引 2025 章班主页；从该页沿「返回教学页面」到教师教学目录，再进入 2026 秋微分方程1课程主页。2026 页明示偏微分方程课号 001122，并公开链接作业 PDF。此件 601,417 字节、3 个物理页，SHA-256 5a0158d1af9dee759f11f24ad71b386c18baf348e276f8c153afc26c8702d350；此片为 p.1 第 1–3 题、p.2 第 4–5 题。全册原编号 1–9，第 9 题为选做，并入后段；本册为教学作业，交件日 2026-12-14。
- 目标按可区别的要求计：#1 求解；#2 求解；#3 求解、判别一致有界；#4 三小问；#5 求解、取长期极限。合计 5 原号、9 作答目标；1 新条、4 全位复用。以远端 main 1ce981d7e028880f72f3864958730d95208859c7 查重（该提交已含 #4 所复用的小测解）。
- **p.1 #1／习题 3.1.1**：`001122-hw-2026f-03-01`。零斜率下以 $\cos x$ 为唯一初位移模，保一般 $c>0$；旧课的非齐次斜率波动题或热方程余弦谱都不是相同的条件与目标。
- **p.1 #2／习题 3.1.5**：复用 `001122-hw3-02`，同区间、两端斜率 $At,Bt$、零初位移和零初速度。旧条已给辅助函数 $g(t,x)=t h(x)$，$h(x)=Ax+(B-A)x^2/(2\pi)$。取 $w=u-g$，则两端斜率为零，波源为 $(B-A)t/\pi$，初位移为零、初速度为 $-h$；只有零模有强迫。写 $h=h_0+\sum_{n\ge1}h_n\cos(nx)$，其中 $h_0=\pi(B+2A)/6$，$h_n=2[B(-1)^n-A]/(\pi n^2)$；于是
  $$
  u(t,x)=t h(x)+\frac{B-A}{6\pi}t^3-h_0t-\sum_{n\ge1}\frac{h_n}{n}\sin(nt)\cos(nx).
  $$
  余弦和的一阶导一致收敛，非齐次斜率由 $g$ 给出。该式给出能量解；若要求包括两个初始角在内的 $C^2$ 解，初速度沿 $x$ 的导数在角点为零，但端点斜率对 $t$ 的导数分别是 $A,B$，因此须 $A=B=0$。不把一般 $A,B$ 的公式当作闭域 $C^2$ 解。
- **p.1 #3／沿用 2025 期末第 3 题（讲义习题 3.1.6 改编）**：复用 `001122-exam-2025-f-04`。该条实际给出空间力项 $\sin x+\sin 3x$ 乘以 $\cos(\omega t)$。两模 $n=1,3$ 的时间系数在 $\omega\ne n$ 时为 $(\cos(\omega t)-\cos(nt))/(n^2-\omega^2)$，在 $\omega=n$ 时为 $t\sin(nt)/(2n)$；其他模为零，乘 $\sin(nx)$ 求和即位移。原作业另明确要求一致有界判别：两个频率都失谐时，两余弦式全时有界；若 $\omega=1$ 或 $3$，在 $x=\pi/2$ 共振模非零，沿 $nt=\pi/2+2\pi k$ 无界，另一模始终有界，不能抵消。因此一致有界当且仅当 $\omega\notin\{1,3\}$。
- **p.2 #4／沿用 2025 课堂小测第 3 题**：三款均复用 `001122-exam-2025f-q-03-zhang`。两端固定、零初速度，$\varphi\in C^3$ 且 $\varphi$ 和 $\varphi''$ 在两个端点均为零，阻尼 $0<d\le2$。(1) $n$ 阶正弦系数为 $a_n e^{-dt/2}[\cos(\nu_nt)+(d/(2\nu_n))\sin(\nu_nt)]$，其中 $a_n$ 为初位形的正弦系数，$\nu_n=\sqrt{n^2-d^2/4}$；$d=2,n=1$ 时换成 $a_1(1+t)e^{-t}$。旧条还给出了逐项求导的依据。(2) 固定 $0<d<2$ 时按系数求和得 $C(\varphi,d)$；若要求仅依初位形而跨所有阻尼统一，该断言不成立：取 $\varphi=\sin x$，在 $x=\pi/2,\ t=\pi/(2\nu_1)$ 有 $e^{dt/2}\lvert u\rvert=d/(2\nu_1)\to\infty$（$d\uparrow2$）。(3) 同一初位形在 $d=2$ 时，对内部每个固定点均有 $e^t\lvert u(t,x)\rvert=(1+t)\sin x\to\infty$。
- **p.2 #5／习题 3.2.3**：复用 `001122-hw3-04`，原方程是双 Neumann 的 $u_t-u_{xx}=k(1-u)$、$k\ge0$。以均值 $\bar\varphi$ 和非恒定余弦系数 $a_n$ 展开初值；$u-1$ 的模式衰减率为 $n^2+k$，故
  $$
  u(t,x)=1+e^{-kt}\left(\bar\varphi-1+\sum_{n\ge1}a_n e^{-n^2t}\cos(nx)\right).
  $$
  当 $k=0$ 极限为 $\bar\varphi$，当 $k>0$ 极限为 $1$。例如从 $t\ge1$ 起用高斯衰减统一控制余弦尾。源题未另列高阶端角相容性，不把它假装为原条件。

### 2026 秋偏微分方程作业三 · 第 6–9 题

[章俊彦授课页](https://www.zhangjy9610.me/2026F-PDE1.html)的“PDE作业三”直接链接[作业题卷](https://www.zhangjy9610.me/USTC/2026F-PDE-HW3.pdf)。从该链接取得并核实：3 个物理页、601,417 字节，SHA-256 为 5a0158d1af9dee759f11f24ad71b386c18baf348e276f8c153afc26c8702d350。该同课更新来自教师页，不是也西目录直接列出这份 2026 题卷。通常截止日为 2026-12-14，纸质为下课前，电子为当日 23:59:59；这里保存历史题位和独立数学解，不是课程代交内容。原题、原图及教师答案未转存或使用。

| 原位 | 原有目标和去重落位 |
| --- | --- |
| [#6（习题3.2.5），物理 p.2](https://www.zhangjy9610.me/USTC/2026F-PDE-HW3.pdf#page=2) | (1) 热方程平方 $L^2$ 范数的 $e^{-2t}$ 估计，准确复用 `001122-hw3-05` 的正弦展开与 Parseval；(2) 空间一致的 $Ce^{-t}$ 衰减，准确复用 `001122-hw3-06` 对相容数据的两次分部积分和绝对求和。题卷只明写初值 $C^2$，又把零边值写到 $t=0$，故补下文区分相容的闭角连续解与不相容的 $L^2$ 初值解。仅用本账补齐，不另抄同题。 |
| [#7（习题3.3.2），物理 p.2](https://www.zhangjy9610.me/USTC/2026F-PDE-HW3.pdf#page=2) | 唯一原目标为求解圆环上的 $\Delta u=2$ 及所给两圆 Dirichlet 边值，原区域 $1<r^2<4$ 即 $1<r<2$，边界值分别为 $1,3$。完整专用 `001122-hw3-07` 的径向特解和 `001549-hw-2020s-15` 第 (6) 款的环域调和函数，两条件拼接、验值和唯一性见下，不新增条目。 |
| [#8，物理 p.2–3](https://www.zhangjy9610.me/USTC/2026F-PDE-HW3.pdf#page=2) | 三款分别证明算子平方、对称非负加核、光滑右端的可解充要条件。新 `001122-hw-2026f-03-08`，从实值光滑边值的调和延拓推得外法向乘子 $\lvert n\rvert$，明确零模态和自由常数。旧 `001122-hw3-07`、`001122-hw2-01` 的圆盘单模态或半平面 Fourier 方法、`001549-hw-2020s-15` 第 (5) 款的圆盘 Robin 模态求导是部分工具，不含这些算子结论。 |
| [#9（习题3.3.6，选做），物理 p.3](https://www.zhangjy9610.me/USTC/2026F-PDE-HW3.pdf#page=3) | 三款是调和与两直边的连续零迹、梯度模的明确公式、三种角度的顶点行为并说明凹角反例，新 `001122-hw-2026f-03-09`。`001549-hw-2020s-15` 第 (7) 款证明一般零侧边扇区展开，首模例给第一款的调和与侧边零值，但不涉及梯度公式和三种顶点行为。`001506-supp-12` 则是没有顶点的环形扇区定解。 |

**#6 的完整专用与端点说明。** 对 $\varphi$ 取 Fourier 正弦系数 $a_n=(2/\pi)\int_0^\pi\varphi(x)\sin(nx)\,dx$，则 $u(t,x)=\sum_{n\ge1}a_n e^{-n^2t}\sin(nx)$。第 (1) 款由
$$
\lVert u(t)\rVert_2^2=\frac{\pi}{2}\sum_{n\ge1}\lvert a_n\rvert^2e^{-2n^2t}
\le e^{-2t}\frac{\pi}{2}\sum_{n\ge1}\lvert a_n\rvert^2=e^{-2t}\lVert\varphi\rVert_2^2
$$
立即成立。第 (2) 款，若要求同时在闭角满足初边值，就必须有 $\varphi(0)=\varphi(\pi)=0$。此时先按 $\sin(nx)$ 的原函数分部，首个端点项因 $\varphi$ 的端值为零；再按 $\cos(nx)$ 的原函数分部，第二个端点项因正弦为零。因此
$$
a_n=-\frac{2}{\pi n^2}\int_0^\pi\varphi''(x)\sin(nx)\,dx,\qquad
\sup_x\lvert u(t,x)\rvert\le e^{-t}\sum_{n\ge1}\lvert a_n\rvert.
$$
这也解释题面为何给 $C^2$：在上述相容前提下直接给绝对可和的 $O(n^{-2})$。若端值不相容，就没有在闭角连续且同时取两组值的解；不应声称正弦系数仍为 $O(n^{-2})$。若采用 $L^2$ 初值解释，则这两条估计仍成立：(1) 同上；短时 $0<t\le1$ 将 $\varphi$ 奇延拓为有界的 $2\pi$ 周期函数，周期热核非负且质量为一，与之卷积恰给上面的正弦解，故 $\lVert u(t)\rVert_\infty\le\lVert\varphi\rVert_\infty\le e\lVert\varphi\rVert_\infty e^{-t}$；$t\ge1$ 时
$$
e^t\lvert u(t,x)\rvert\le
\Bigl(\sum_{n\ge1}\lvert a_n\rvert^2\Bigr)^{1/2}
\Bigl(\sum_{n\ge1}e^{-2(n^2-1)}\Bigr)^{1/2}<\infty
$$
给出统一常数。短时卷积中的角点跳跃不改变 $L^2$ 初值。

**#7 的完整专用。** 令 $r=\sqrt{x_1^2+x_2^2}\in(1,2)$。取实际旧题 `001122-hw3-07` 里的 $v(r)=(r^2-1)/2$；它虽原用于单位圆盘，但计算 $\Delta v=v''+v'/r=2$ 在本圆环同样成立，且 $v(1)=0$、$v(2)=3/2$。再把实际旧题 `001549-hw-2020s-15` 第 (6) 款中的内外半径取为 $1,2$，得调和函数
$$
h(r)=\frac{\log(r/2)}{\log(1/2)}=1-\frac{\log r}{\log2},
\qquad h(1)=1,\quad h(2)=0.
$$
因此令 $u=v+3/2-h/2=(r^2+1)/2+\log r/(2\log2)$。线性性给 $\Delta u=2$；内圆 $u(1)=0+3/2-1/2=1$，外圆 $u(2)=3/2+3/2=3$，正合 $2r-1$。任意另一解与它的差在圆环调和，且两圈均为零；对差及其负值用最大值原理即知恒零。这是两条旧证明的完整专用，不声称旧题有相同圆环强迫与边值。

计数：4 个原号、按原小题编号 9 项（#6 两项、#7 一项、#8 三项、#9 三项），其中 #8(2) 的对称、非负与核为同一原款下三个输出；2 条新记录（#8、#9），#6 的两款与 #7 的一款分别完整复用并补账。实读去重基线为远端主分支 `1ce981d7e028880f72f3864958730d95208859c7`，本课问题文件 blob `084d392821c16f78a24c444562256a08167117ee`。

## 2026 秋章俊彦班作业 1

10 个原题组，16 个明示问位：新增第 3、4、8 题，其余 7 组以既有题完成覆盖。两段账分别记录编号和适用条件。

### 2026 秋章俊彦班作业一 · 前段：原第 1–5 题

- [教师题目 PDF](https://www.zhangjy9610.me/USTC/2026F-PDE-HW1.pdf) 可由也西 001122 所列 [2025 秋同课主页](https://www.zhangjy9610.me/2025F-PDE1.html) → [教师教学目录](https://www.zhangjy9610.me/teaching-cn.html) → [2026 秋课程主页](https://www.zhangjy9610.me/2026F-PDE1.html) 的 PDE 作业表到达。文件 593,288 字节、3 物理页，SHA-256 40cc6fc1ef417e0f3a27c2bc555d3d9df24cce07ea88edcd69fab56e4d3f968b。原 #1–4 在物理 p.1，#5–9 起于 p.2，#9 续至 p.3、#10 在 p.3；全 10 个原号，#4 和 #9 为选做，均不漏。交件日 2026-11-23；此处是课程作业而非考试。
- 本片 5 原号，按明示括号小问拆分为 9 槽（1、2、1、3、2；#1 的解与唯一区域、#3 的存在与斜率界分别解释，不另设原号）。2 新条、3 原号全位复用。旧项实际核到含 2025 同课小测的远端 main 1ce981d7e028880f72f3864958730d95208859c7；无同输入的新条件不伪作重复。

- **p.1 #1／习题 1.1.2**：复用 `001122-hw1-01`。两件都在全 $(t,x)$ 平面解 $xu_t+tu_x=0$，初位形恰为 $e^{-x^2}$（2025 课堂小测另用 $e^{-2x^2}$、仅正时间，不作本题主复用）。令 $c=x^2-t^2$，沿 $\dot t=x,\ \dot x=t$ 有 $\dot c=0$。在 $c>0$ 的左右两支各追到 $t=0$，该处 $x^2=c$，故 $u=e^{-c}$；在 $c=0$ 的两条直线上，连续性固定 $u=1$，原点也由初值给定。初值唯一确定的正是 $\lvert x\rvert\ge\lvert t\rvert$。这里补清旧证明的连通分支：$c<0$ 的上、下两支互不连通，可以分别用函数 $F_+(c),F_-(c)$；整体取 $C^1$ 时二者在 $c=0$ 都须接到值 $1$ 和斜率 $-1$。例如只改上锥的 $F_+(c)=e^{-c}+\varepsilon c^2$，下锥不改，仍给整体 $C^1$ 解。这说明内锥不由初值固定；不能把全平面的一般解限制为同一个 $F$。
- **p.1 #2／习题 1.1.3**：(1) 复用 `001122-hw1-02`，$3u_y+u_{xy}=0$，设 $v=u_y$，则 $v_x+3v=0$；先在 $x$ 上解，再对 $y$ 积分，得通解 $u=e^{-3x}F(y)+G(x)$。(2) 复用 `001122-hw1-03`，初值 $u(x,0)=e^{-3x}$、$u_y(x,0)=0$ 使上式化为 $u=e^{-3x}P(y)$、$P(0)=1,P'(0)=0$；例如 $P=1$ 或 $1+y^2$ 都符合，故存在而不唯一。两款都不是增录。
- **p.1 #3／习题 1.1.5**：新记录 `001122-hw-2026f-01-03`。题中 $\varphi\in C^1$ 且只给 $\varphi'\ge-C$，需要证 $[0,1/C)$ 上全实轴存在及斜率下界；与 2025 小测特定直线初值不同。用 $X_t'(\xi)\ge1-Ct$ 推到全轴可逆，后比较 $u_x=\varphi'/(1+t\varphi')$，不对 $C^1$ 解强行求二阶导。PDF 的下界分母为 $t-C^{-1}$，在所给时间内是负数。
- **p.1 #4／习题 1.2.2（选做）**：新记录 `001122-hw-2026f-01-04`，保留三款：(1) 唯一 $C^1$、整圈关系；(2) 带端点 $x=1$ 的能量流；(3) 三类反馈与 $\kappa=0$ 单列。原两条相容条件分别控制值和一阶导，不能用普通半轴已知端口信号或只讨论周期边界来整条替代。
- **p.2 #5／习题 2.1.2**：(1) 复用 `001122-hw1-05`：$20D_t^2-D_tD_x-D_x^2=20(D_t-\tfrac14D_x)(D_t+\tfrac15D_x)$，两族行波给一般解 $F(x+t/4)+G(x-t/5)$。(2) 复用 `001122-hw1-06`：$F(x)+G(x)=x$，$\tfrac14F'(x)-\tfrac15G'(x)=e^{-x}+\tfrac14$，故 $F'=1+(20/9)e^{-x}$、$G'=-(20/9)e^{-x}$，得
  $$
  u=x+\frac{t}{4}+\frac{20}{9}e^{-x}(e^{t/5}-e^{-t/4}).
  $$
  原方程混合项为负，初速度常数为 $+1/4$；这两处及原全实轴数据均与旧解一致。

### 2026 秋偏微分方程作业一 · 第 6–10 题

[章俊彦授课页](https://www.zhangjy9610.me/2026F-PDE1.html)上的“PDE作业一”直达[题卷](https://www.zhangjy9610.me/USTC/2026F-PDE-HW1.pdf)。原件 3 个物理页、593,288 字节，SHA-256 为 40cc6fc1ef417e0f3a27c2bc555d3d9df24cce07ea88edcd69fab56e4d3f968b。通常截止日为 2026-11-23，纸质为下课前、电子为当日结束前。这是历史题型与原位的记录；不转存题卷、原文、原图或教师答案。2026 版本由公开教师页面直接给出，并非也西索引直接列出该年份作业。

| 原位 | 原有作答目标和去重落位 |
| --- | --- |
| [#6（习题2.1.3），物理 p.2](https://www.zhangjy9610.me/USTC/2026F-PDE-HW1.pdf#page=2) | 证明一维波方程的所有解均为两支行波之和。真旧 `001122-hw1-04` 的前两段已经完整推导该通解，可精确专用，原旧题后续平行四边形法则不移入此原号。 |
| [#7（习题2.1.5），物理 p.2](https://www.zhangjy9610.me/USTC/2026F-PDE-HW1.pdf#page=2) | (1) 全线能量守恒，并据此证明平方可积解唯一，真旧 `001122-hw1-09`；(2) 迟时动能与势能相等，真旧 `001122-hw1-10`。下面给精确限定下的完整推导，交叉项以行波导数核对，不照抄旧题展开的符号。 |
| [#8（习题2.2.2），物理 p.2](https://www.zhangjy9610.me/USTC/2026F-PDE-HW1.pdf#page=2) | 自由二维波、零初位移、有紧支初速度；证明全空间一致的 $t^{-1/2}$ 估计，右端仅用 $\lVert\psi\rVert_\infty$，常数只依 $R,c$。新 `001122-hw-2026f-01-08`。真实参照为课程页链接的 [20260826 版讲义定理 2.2.5，物理 p.63、印刷 p.55](https://www.zhangjy9610.me/USTC/PDE1LN-20260826.pdf#page=63)；它是三维定理，原作业指明改为二维并取零初位移，保源所指定的初速度正则性和支集假设。真旧 `001122-hw1-16` 仅覆盖二维 Poisson 表示；`001122-hw1-17` 的右端是 $W^{1,1}$ 型范数，不能据支集和最大模控制其梯度项。新解用极径区间和截弧长度统一涵盖传播圆盘包含及不包含支集这两种位置，不另增原号。 |
| [#9（问题2.2.1，选做），物理 p.2–3](https://www.zhangjy9610.me/USTC/2026F-PDE-HW1.pdf#page=2) | (1) 由二维 Poisson 公式写成极坐标积分，真旧 `001122-hw1-16`；(2) 对所有 $t>0$ 给不依赖输入的 $t^{-1/2}(\lVert\psi\rVert_1+\lVert\nabla\psi\rVert_1)$ 估计，真旧 `001122-hw1-17`。原初值行出现一般维数记号，但方程的空间域、初速函数域与极坐标积分均明确为二维；不把该问扩大为任意维定理。 |
| [#10（习题2.3.3），物理 p.3](https://www.zhangjy9610.me/USTC/2026F-PDE-HW1.pdf#page=3) | 在固定区间两端零位移、给定初值下，对任意**实**常数 $D$ 证明阻尼波方程至多一光滑解。真旧 `001122-hw1-15` 已证，包括 $D<0$ 也不需能量递减。 |

**#6。** 令 $\xi=x+ct,\eta=x-ct$，链式法则给波算子 $-4c^2\partial_\xi\partial_\eta$。混合导数为零，使每个固定 $\xi$ 上的 $u_\xi$ 不随 $\eta$ 变化；积分后得 $u=G(\xi)+F(\eta)$。反代两支都满足原方程。这就是旧证明中在应用平行四边形法则以前已经完整得到的结论。

**#7。** 令 $e=(\lvert u_t\rvert^2+c^2\lvert u_x\rvert^2)/2$。由方程求导得 $\partial_t e=\partial_x\{c^2\operatorname{Re}(u_t\overline{u_x})\}$；给定紧支初值时，达朗贝尔表示的一阶导数有有限传播，故在整条直线积分边界通量为零，得到 $K+P$ 守恒。对同一初值的两个有限能量解作差，初始能量零，故两导数都为零，初始位移决定这个常数为零。若只把「平方可积」理解为 $u$ 本身平方可积而未先假设导数全线平方可积，也可在经典解上使用同一能量恒等式的局部版本：对任意 $(T,x_0)$，在区间 $[x_0-c(T-t),x_0+c(T-t)]$ 上积分，边界以速度 $c$ 内移，因通量绝对值不大于 $ce$，差解的局部能量非增；从零初值推出锥内都为零，沿中线连续得到 $u_1(T,x_0)=u_2(T,x_0)$。

再写达朗贝尔解为 $F(x-ct)+G(x+ct)$，其中 $F'=(\varphi'-\psi/c)/2$、$G'=(\varphi'+\psi/c)/2$。于是
$$
\lvert u_t\rvert^2-c^2\lvert u_x\rvert^2
=-4c^2\operatorname{Re}\!\left(F'(x-ct)\overline{G'(x+ct)}\right).
$$
若初值的两个导数脉冲的原始支集均在 $[-R,R]$，当 $t>R/c$ 时平移后的两支不相交，所以右端逐点为零，积分得到 $K=P$。所用的是实际导数支集，而不是假设行波本身在两端都趋零。

**#9（选做）。** 第 (1) 款由速度为 1 的二维 Poisson 公式，写 $y=x+r\omega$ 后 $dy=r\,dr\,dS_\omega$，得
$$
u(t,x)=\frac1{2\pi}\int_0^t
 \frac{r}{\sqrt{t^2-r^2}}\int_{S^1}\psi(x+r\omega)\,dS_\omega\,dr .
$$
第 (2) 款保留旧证的两项控制。写 $A(r)=\int_{S^1}\psi(x+r\omega)\,dS_\omega$，极坐标给 $\int_0^\infty r\lvert A(r)\rvert\,dr\le\lVert\psi\rVert_1$；沿各射线从 $r$ 积分到无穷并用紧支及 $\rho\ge r$，给 $r\lvert A(r)\rvert\le\lVert\nabla\psi\rVert_1$。取 $\delta=\min(1,t)$：若 $[0,t-\delta]$ 非空，则 $t\ge1$，在此段 $\sqrt{t^2-r^2}\ge\sqrt t$，用第一项；其余用第二项与
$$
\int_{t-\delta}^t\frac{dr}{\sqrt{t^2-r^2}}
\le\frac{2\sqrt{\delta}}{\sqrt t}\le\frac2{\sqrt t}.
$$
因此可取绝对常数 $C=1/\pi$，对大、小正时间都成立。这里无需预设支集的统一半径，范数也与第 8 题不同。

**#10。** 对两光滑解之差 $w$，初值全零且两端 $w=w_t=0$。令 $E=(1/2)\int_0^1(\lvert w_t\rvert^2+\lvert w_x\rvert^2)\,dx$。分部积分后边界通量消失，得到
$$E'=-D\int_0^1\lvert w_t\rvert^2\,dx\le2\max(0,-D)E.$$
由 $E(0)=0$ 得 $E=0$，再由零初值知 $w=0$。这只证唯一性，不声称任意不相容初值都有光滑解。

计数：5 个原题号，按原编号或明示小题分 **7 个作答位置**，其中 #7(1) 在同一个小题内同时要求守恒与唯一性，若按独立结论细拆则 8 个目标。只有 #8 为新条，其他各原位均真实复用并自足核对。非题面的提示、定义与交件说明不增题。初检真实远端主分支 `1ce981d7e028880f72f3864958730d95208859c7`，本课程问题文件 blob `084d392821c16f78a24c444562256a08167117ee`。

## 2026 秋章俊彦班作业 2

9 个原题组，16 个明示问位：新增第 5(2)；其余 15 个问位映射既有解答并逐题补足适用条件。两段账分别记录编号和适用条件。

### 2026 秋章俊彦班作业二 · 前段：原第 1–5 题

- 来源：由也西 001122 所列的 [2025 秋同课主页](https://www.zhangjy9610.me/2025F-PDE1.html) 沿[教师教学目录](https://www.zhangjy9610.me/teaching-cn.html)到达[明示 PDE 课号 001122 的 2026 秋课程主页](https://www.zhangjy9610.me/2026F-PDE1.html)，其作业表公开链接[作业二题目 PDF](https://www.zhangjy9610.me/USTC/2026F-PDE-HW2.pdf)。固定本 630,766 字节、物理 3 页、SHA-256 aea602b0655f7066187f29151227a2a09aa6f5d2d8db5475183153bebbd67eb7。交件日 2026-12-07，非考试。物理页定位：p.1 #1–3 起，p.2 #3 尾及 #4–6，p.3 #7–9；#8(3)及 #9 选做。此片不代后半 #6–9。
- 前 5 个原号，9 个明示小问槽（2、1、1、2、3）；仅 #5(2) 新增，其他 8 槽用实核旧条和下列补核结果。复用已与远端主线 1ce981d7e028880f72f3864958730d95208859c7 中的课程题行对照，没有把旧题的附加目标或假定带入新源。讲义引用限[教师 2026-08-26 版](https://www.zhangjy9610.me/USTC/PDE1LN-20260826.pdf)（3,798,514 字节、240 个物理页，SHA-256 aa2652f45ca5e050bd8a3c232811291b24bd6e49d6cb39964a91caaed40e21d5）；物理 p.80 的式 (2.4.3) 给正扩散系数 $k$ 的高斯核，物理 p.86 习题 2.4.8 与此册 #5 三款同位，不当另一新题。

- **p.1 #1／习题 2.4.2，恰两款**：(1) 对应 `001122-hw2-01`，酉归一化下把 $e^{-y|\xi|}$ 的逆变换按正负频率拆开，有 $(2\pi)^{-1/2}[(y-ix)^{-1}+(y+ix)^{-1}]=\sqrt{2/\pi}\,y/(x^2+y^2)$。(2) 对应 `001122-hw2-02`。2026 源条件是对每个频率 $\xi$，$\hat u(\xi,y)$ 随 $y\ge0$ 有界。在该傅里叶变换类别中，$\hat u_{yy}-\xi^2\hat u=0$：$\xi\ne0$ 时排除增长指数，$\xi=0$ 时排除线性项；初值 $\hat\varphi$ 因此唯一给 $\hat u=e^{-y|\xi|}\hat\varphi$。还原为 $u=P_y*\varphi$，$P_y(x)=y/[\pi(x^2+y^2)]$；归一非负核也使此表达式在实空间有界。这不是把实空间有界偷作逐频假设。本次没有 2025 原 #1 的第三款 $L^1$ 收缩，不多计。
- **p.1 #2／习题 2.4.3**：对应 `001122-hw2-04`，$u_t-a^2\Delta u+b|\nabla u|^2=0$，$a>0,\ b\in\mathbb R$。记 $H_s^{(d)}$ 是方差每坐标 $2s$ 的归一高斯核。$b=0$ 直接有 $u=H_{a^2t}^{(d)}*\varphi$；$b\ne0$ 置 $w=e^{-(b/a^2)u}$，链式法则给 $w_t-a^2\Delta w=0$，因此
  $$
  u=-\frac{a^2}{b}\log\!\left[H_{a^2t}^{(d)}*e^{-b\varphi/a^2}\right].
  $$
  这些热核式在对应初值的卷积收敛、可求导且取回原初值的类别成立，例如有界连续 $\varphi$ 足够。原题没有写任意增长下的解类，不声称无条件全时适定；也不依旧条默认而漏 $b=0$。
- **p.1–2 #3／习题 2.4.4**：同输入原位对应 `001122-hw2-05`；原印 $a\in\mathbb R$，不是 $a>0$。旧题的积分加 Cole–Hopf 机制照用，但指数初值与退化情形补全如下。若 $a\ne0$，令 $\nu=a^2>0$、$V_0(x)=\int_0^x\varphi(s)\,\mathrm ds$、$W_0=e^{-V_0/(2\nu)}$。在卷积收敛且能取回初值的情形，令 $W=H_{\nu t}^{(1)}*W_0>0$、$V=-2\nu\log W$，则
  $$
  V_t-\nu V_{xx}+\tfrac12 V_x^2=0,\qquad
  u=V_x=-2\nu\frac{W_x}{W}.
  $$
  由热式取对数再对 $x$ 求导即得原 PDE；$V(0,\cdot)=V_0$，相应导数取回 $\varphi$。例如有界连续 $\varphi$ 使 $W_0,W_0'$ 至多指数增长，故高斯卷积和初值极限可用。原提示以 $-\infty$ 为积分下限，那条路线要另外有原函数收敛、左端通量消失；这里用有限基点构造，不暗假原题给出这些条件。若 $a=0$，求解变为 $u_t+u u_x=0$，给定 $C^1$ 数据时局部由 $x=\xi+t\varphi(\xi)$ 的可逆分支构造 $u=\varphi(\xi)$；若 $\varphi'\ge-C$，则 $0\le t<1/C$ 时特征映射严格增且覆盖全实轴，可统一选取该分支。仅凭原印条件不能断言全局经典解，例如 $\varphi(x)=-x$ 时该解为 $-x/(1-t)$，在 $t=1$ 失去经典延续。此处是完整的原位补解，不另复制这道旧题。
- **p.2 #4／2025 期末第 5 题**：(1) 对应 `001122-exam-2025-f-10`，$a>0$、区间 $(0,1)$、零边值及原端点相容条件。乘方程以 $u$ 积分，非线性项是 $\tfrac13[u^3]_0^1=0$，使 $\tfrac12(\int u^2)'=-a\int u_x^2$；零初位形即给零解。(2) 对应 `001122-exam-2025-f-11`，同初边值的两个古典解 $u,v$ 都满足原梯度上限 2026。设 $w=u-v$、$E=\tfrac12\int w^2$，用差方程分部积分得 $E'=-a\int w_x^2-\tfrac14\int(u_x+v_x)w^2\le2026E$；零差初值由 Grönwall 给 $E=0$。该结论不另断言满足该界的解总存在。
- **p.2 #5／习题 2.4.8**：同一 Schwartz 初值的全空间齐次热方程，$u=H_{kt}^{(d)}*\varphi$。(1) 对应 `001122-hw2-06`，一阶差不超过 $\|\nabla\varphi\|_\infty |y|$，热核一阶绝对矩不超过 $\sqrt{2dkt}$，得原 $\sqrt{kt}$ 一致估计。(2) 新增 `001122-hw-2026f-02-05b`：偶核抵消 Taylor 一次项，二阶矩为 $2dkt$，得到所有时空点的 $kt$ 界。(3) 对应 `001122-hw2-07`，按卷积 Cauchy–Schwarz 得 $\|u(t)\|_\infty\le\|H_{kt}^{(d)}\|_2\|\varphi\|_2=C_d(kt)^{-d/4}\|\varphi\|_2$；固定 $k>0$ 即为源 $C t^{-d/4}$ 的写法。

### 2026 秋偏微分方程作业二 · 第 6–9 题

[章俊彦公开授课页](https://www.zhangjy9610.me/2026F-PDE1.html)的“PDE作业二”直达[作业](https://www.zhangjy9610.me/USTC/2026F-PDE-HW2.pdf)。实取公开链接核验得 3 个物理页、630,766 字节，SHA-256 为 aea602b0655f7066187f29151227a2a09aa6f5d2d8db5475183153bebbd67eb7。通常截止日为 2026-12-07，纸质为当日下课前，电子到当日结束前。这一 2026 版本系同课教师页公布，非也西索引直接列出。只记录历史题位和独立推导，不转存原件、版面、原文或教师答案。

| 真实原位 | 原有目标及落点 |
| --- | --- |
| [#6（问题2.4.2），物理 p.2](https://www.zhangjy9610.me/USTC/2026F-PDE-HW2.pdf#page=2) | 对有界光滑区域上的零边值热方程，证明有只依赖区域的指数衰减常数。精确专用 `001122-hw2-09` 的能量与 Poincaré 论证；下方补齐题目提示的一维基本定理证明及仅内域可微时的边界处理。 |
| [#7（问题C.1.2），物理 p.3](https://www.zhangjy9610.me/USTC/2026F-PDE-HW2.pdf#page=3) | 对任意 $\mathbb R^d$ 中的位置中心、频率中心及 Schwartz 函数，证明常数为 $d^2/4$ 的不确定性不等式。真旧 `001122-hw2-08` 的中心化与散度思路全覆盖，账中明确两次酉等距、复值共轭和实部。 |
| [#8（习题2.5.1），物理 p.3](https://www.zhangjy9610.me/USTC/2026F-PDE-HW2.pdf#page=3) | Klein–Gordon 初值问题：(1) 能量守恒用 `001122-hw2-10`；(2) 频域解用 `001122-hw2-11`；(3) **选做**，求未乘 $1/2$ 的势能积分极限，再推两半能量均分，用 `001122-hw2-12` 的极径换元思路，补振荡的倍频、复系数及零质量情形。 |
| [#9（问题C.1.7，整题选做），物理 p.3](https://www.zhangjy9610.me/USTC/2026F-PDE-HW2.pdf#page=3) | 对 $s>d/2$ 与 Schwartz 函数：(1) 所给 Sobolev 型范数控制最大模，真旧 `001122-hw2-13`；(2) 同一范数下乘积估计，真旧 `001122-hw2-14`，补对 $0<s<1$ 也有效的权比较。随后的 Moser 不等式是背景，不是第三子问。 |

**#6。** 按题设，$u$ 在内部具备热方程所需的时空导数，且在 $[0,\infty)\times\overline\Omega$ 上连续、边值恒零。先证明沿一个坐标方向的 Poincaré 估计：将内域中紧支的函数 $v$ 向外零延拓到包含 $\Omega$ 的长方体，取第一坐标的边长为 $L$。固定其余坐标，从该区间左端积分 $\partial_1 v$，由 Cauchy–Schwarz 得
$$
\lvert v(x_1,x')\rvert^2\le L\int_{\text{第一坐标区间}}\lvert\partial_1 v(s,x')\rvert^2\,ds .
$$
再对所有坐标积分，得 $\int_\Omega\lvert v\rvert^2\le L^2\int_\Omega\lvert\nabla v\rvert^2$。这无需把任意区域的每条截线当作单一区间。

固定 $0<\tau<t$，令 $v_\varepsilon=(\lvert u\rvert-\varepsilon)_+$。边界上的一致连续性和零值使 $v_\varepsilon$ 在 $[\tau,t]$ 上一致地空间紧支。用 $\operatorname{sgn}(u)v_\varepsilon$ 乘热方程并分部积分（或以光滑截断逼近），得到
$$
\frac{d}{ds}\int_\Omega v_\varepsilon(s)^2
=-2\int_\Omega\lvert\nabla v_\varepsilon(s)\rvert^2
\le -\frac{2}{L^2}\int_\Omega v_\varepsilon(s)^2 .
$$
这里分部积分只在内域发生，不要求 $u$ 的一阶导连续到边界。积分该微分不等式，先令 $\varepsilon\downarrow0$，再由闭域连续令 $\tau\downarrow0$，得到
$$
\int_\Omega u(t)^2\le e^{-at}\int_\Omega u_0^2,\qquad a=2/L^2>0.
$$
$a$ 只由包含给定区域的长方体决定，与初值无关。

**#7。** 取酉 Fourier 变换，令 $g(y)=e^{-iy\cdot\xi_0}f(y+x_0)$。这时 $\widehat g(\eta)=e^{ix_0\cdot(\eta+\xi_0)}\widehat f(\eta+\xi_0)$，所以 $\lVert g\rVert_2=\lVert f\rVert_2$，$\lVert y g\rVert_2=\lVert(x-x_0)f\rVert_2$，且 $\lVert\eta\widehat g\rVert_2=\lVert(\xi-\xi_0)\widehat f\rVert_2$。再由 Plancherel 和 $\widehat{\partial_jg}=i\eta_j\widehat g$，有 $\lVert\eta\widehat g\rVert_2=\lVert\nabla g\rVert_2$。Schwartz 衰减使 $\operatorname{div}(y\lvert g\rvert^2)$ 的积分为零，因此
$$
d\lVert g\rVert_2^2=-2\operatorname{Re}\int_{\mathbb R^d}(y\cdot\nabla g)\overline g
\le2\lVert y g\rVert_2\lVert\nabla g\rVert_2 .
$$
平方后还原平移与调制，就是两中心下方差型积分乘积不小于 $(d^2/4)(\int\lvert f\rvert^2)^2$。此处复值数据不能把绝对值平方换成 $g^2$，也不需不明的额外 Fourier 常数。

**#8。** 对原实值能量取
$$
E(t)=\tfrac12\int_{\mathbb R^d}\bigl(u_t^2+\lvert\nabla u\rvert^2+m^2u^2\bigr).
$$
(1) 每一频率满足 $z''+\omega^2z=0$，$\omega(\xi)=(\lvert\xi\rvert^2+m^2)^{1/2}$、$m$ 为实常量，因此 $\frac{d}{dt}(\lvert z'\rvert^2+\omega^2\lvert z\rvert^2)=0$。用 Plancherel 积分得总能量守恒；等价地，在空间分部积分时通量为 $\operatorname{div}(u_t\nabla u)$，其积分为零。

(2) 由该频域常微分方程及两项初值，
$$
\widehat u(t,\xi)=\widehat\varphi(\xi)\cos(t\omega)+\widehat\psi(\xi)\frac{\sin(t\omega)}{\omega},
$$
$\omega=0$ 时最后一个因子按极限取 $t$。这同时适用于 $m=0$；由 Schwartz 初值和上述平滑乘子，有限时刻的 Fourier 运算均有意义。

(3) **选做。** 未乘 $1/2$ 的势能积分等于 $\int\omega^2\lvert\widehat u\rvert^2$。将频域式代入，得到
$$
\int \omega^2\lvert\widehat u\rvert^2
=E(0)+\int A(\xi)\cos(2t\omega)\,d\xi
       +\int B(\xi)\sin(2t\omega)\,d\xi ,
$$
其中 $A=(\omega^2\lvert\widehat\varphi\rvert^2-\lvert\widehat\psi\rvert^2)/2$，$B=\omega\operatorname{Re}(\widehat\varphi\,\overline{\widehat\psi})$，二者都是 $L^1$ 函数。对任一这样的 $F$，令 $r=\lvert\xi\rvert$、$\rho=\sqrt{r^2+m^2}$，则
$$
\int_{\mathbb R^d}F(\xi)e^{2it\omega(\xi)}\,d\xi
=\int_{\lvert m\rvert}^{\infty}e^{2it\rho}
\left[
 \rho(\rho^2-m^2)^{(d-2)/2}
 \int_{S^{d-1}}F\bigl(\sqrt{\rho^2-m^2}\,\theta\bigr)\,dS_\theta
\right]\,d\rho .
$$
方括号内函数的 $L^1$ 范数不超过 $\int_{\mathbb R^d}\lvert F\rvert$，这由同一个极坐标与正变量换元直接得出。因而不必猜测低维或 $m=0$ 时端点奇性的等级；$d=1$ 的 $S^0$ 用两点计数积分，零质量情形直接为 $r=\rho$。把该 $L^1$ 函数零延拓至整个实轴，Riemann–Lebesgue 引理使振荡两项都消失。故未乘 $1/2$ 的势能积分趋于 $E(0)$；总能量守恒再给
$$
\lim_{t\to\infty}\tfrac12\int(\lvert\nabla u\rvert^2+m^2u^2)
=\lim_{t\to\infty}\tfrac12\int u_t^2=E(0)/2.
$$

**#9（整题选做）。** 记 $w(\xi)=\langle\xi\rangle^s=(1+\lvert\xi\rvert^2)^{s/2}$，$\lVert f\rVert_s=\lVert w\widehat f\rVert_2$，并保原设 $s>d/2$。(1) Fourier 反演给 $\lVert f\rVert_\infty\le(2\pi)^{-d/2}\lVert\widehat f\rVert_1$；Cauchy–Schwarz 给 $\lVert\widehat f\rVert_1\le\lVert w^{-1}\rVert_2\lVert f\rVert_s$。极坐标在无穷处需 $\int_1^\infty r^{d-1-2s}\,dr<\infty$，正是给定条件。

(2) 把 $(1,\xi)$ 写为 $(1,\eta)+(0,\xi-\eta)$，欧氏三角式给 $\langle\xi\rangle\le\langle\eta\rangle+\langle\xi-\eta\rangle$。用 $\max$ 控制和再取 $s>0$ 次方，得
$$
w(\xi)\le2^s\bigl(w(\eta)+w(\xi-\eta)\bigr).
$$
不需假设 $t^s$ 凸。由积的 Fourier 变换是 $(2\pi)^{-d/2}(\widehat f*\widehat g)$，乘入该权并用 Young 的 $L^2*L^1\to L^2$ 不等式，
$$
\lVert fg\rVert_s\le C\bigl(\lVert f\rVert_s\lVert\widehat g\rVert_1+
                    \lVert\widehat f\rVert_1\lVert g\rVert_s\bigr)
\le C'\lVert f\rVert_s\lVert g\rVert_s .
$$
两个常数只依赖 $d,s$ 与所用 Fourier 归一。

计数：4 个原号、7 个原标作答位置，其中 #8 第 (3) 款和 #9 两款为选做。以上各位置由实际旧记录的证明完全专用、必要数学细节在此补足；无新增题，不制作空问题片。实读去重基线为远端主分支 `aa7d32af30949abaf42610e9675e6f499157c1b8`，本课问题文件 blob `89efd22f51af9749163ab6f6c1c50fd06803f8f2`。
