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
