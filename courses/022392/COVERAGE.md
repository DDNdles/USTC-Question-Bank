## 2025 秋《理论力学A》冯畅班归档回忆

[题面 p.1](https://ustcphyexam.github.io/USTC/25FaTMAFinalFC.pdf#page=1)来自也西固定索引 `mp-uexam-022392-2025-final-9da66c`（[022392 索引文件](https://github.com/TwinJades/USTC_Study_Materials_Navigation/blob/4772d26e129a0656fe280e37d90239ca7acc7c0d/data/agent/courses/022392.json)，Git blob `fc440d791aa4c88869240dd0793293f22620598c`）。[物理档案目录](https://ustcphyexam.github.io/SeniorPhy/)列作 2025 秋冯畅班；[固定档案原件](https://raw.githubusercontent.com/ustcphyexam/ustcphyexam.github.io/030019d0127dde40bbcd20215cc107313f092877/USTC/25FaTMAFinalFC.pdf)与公开 URL 字节相同，为 398,817 字节、2 个物理页，SHA-256 `d3c109538dea6e2ceb888eb400868855a327fb9f464a87bd89faae3f7f475259`，Git blob `e30643de5fc5e04958011ccdc7a33a841fcbf6f3`。

p.1 印有 `022392.02`、冯畅及 2026 年 1 月（未列确日）；原件自称回忆版。p.2 仅说明整理经过及考场公式范围：I 参考同题的袁班稿，II 的具体量可能与实考略异，III–V 为参照朱班稿的公共题。此处不把档案说成认证原卷，也不据整理稿推定具体命题或考试日。按实际 main `317f2295fdc81571330e8d70522844747987660f` 对照未隔离的题干与完整旧解；只独立重述和验证数学，不转存原件、原版文字或图。

| p.1 原位 | 归属与边界 |
| --- | --- |
| I(1)–(3) | 正常 `022392-exam-2025-f-01`。同一稳定平面弹簧模型、拉氏量／方程、椭圆和退化判别。下补零解、坐标轴方向及 $k\le 0$ 的字面边界。 |
| II(1) | `022392-exam-2021f-f-04`(1) 实际证明一般各向同性振子的二次守恒条件，明确包含相同分量。沿用 I 的振子动力学时完全专用；孤立依字面只有“平面运动”则不足，见下。 |
| II(2) | `022392-exam-2025f-f-feng-02`，一条新记录核算两个带原归一化的经典泊松括号；前述守恒条件不提供这两个代数关系。 |
| III(1) | 正常 `022392-exam-2025-f-07`(1) 同一正则变量括号。其计算与字面场、哈密顿量的缺陷无关。 |
| III(2)–(3) | 正常 `022392-exam-2025-f-07`(2)–(3) 解决共同题的自洽版本；`022392-exam-2019-f-01` 的旧证也明确导出机械角动量与径向单位矢的导数关系。回忆页的字面模型不自洽，见下；只有在写明标准修复后复用守恒与闭合计算。 |
| IV(1)–(3) | 正常 `022392-exam-2025-f-10`（亦见正常 `022392-exam-2021f-f-01`）：同样的生成函数、$2\pi$ 系数和局部解。 |
| V(1)–(3) | 正常 `022392-exam-2025-f-13`：同一重对称陀螺，写明欧拉角正向、主函数分离和各角的求积；不用求积分值。 |

**I：稳定振子的完整适配。** 在弹簧约定 $m,k>0$ 下，$L=m|\dot q|^2/2-k|q|^2/2$，从而 $m\ddot q=-kq$。记 $\nu=\sqrt{k/m}$，$q(t)=a\cos(\nu t)+b\sin(\nu t)$，其中 $a=q(0), b=\dot q(0)/\nu$。轨迹是单位圆在线性映射 $[a\ b]$ 下的像：秩二为椭圆（圆含在内）；秩一为过力心的一条直线上的线段（包括沿任一坐标轴）；秩零则始终在力心。原文只称 $k$ 为常量：$k=0$ 时惯性运动一般是直线，$k<0$ 时取 $q(t)=(e^{\sqrt{-k/m}t},e^{-\sqrt{-k/m}t})$ 得双曲线的一支，不应无条件说是椭圆。

**II(1)：明确需要运动方程。** 将旧三维振子限制在 $q_3=p_3=0$ 并取 $k=m\omega^2$，其二次型守恒族包含 $A_{ij}=p_i p_j+m^2\omega^2q_i q_j$。直接看，$\dot q_i=p_i/m,\dot p_i=-m\omega^2q_i$ 让 $\frac d{dt}(p_i p_j)=-m\omega^2(q_i p_j+p_i q_j)$，与第二项导数相消。回忆稿的 $x_i$ 与 $q_i$ 在这里看作同一位置坐标。若不沿用 I，平面自由运动 $q_1=t,\ p_1=m,\ q_2=p_2=0$ 已使 $A_{11}=m^2(1+\omega^2t^2)$ 非恒定（$\omega\ne0$）；不把守恒当作任意运动的结论。

**III：把可成立的结论与字面错误分开。** 正则变量独立给 $\{x_i,p_j\}=\delta_{ij}$、$\{p_i,p_j\}=0$。p.1 的场式右端是位置矢量 $\mathbf r$ 而非单位矢 $\hat{\mathbf r}$；若照读为 $g\mathbf r/r^2$，$r>0$ 时散度为 $g/r^2$，故 $g\ne0$ 时不能是局部向量势的旋度。同时式中 $H$ 是未取平方范数的矢量，不是标量 Hamilton 函数。仅在公共题的标准修复 $\mathbf B=g\hat{\mathbf r}/r^2,\ H=|\boldsymbol\pi|^2/(2m)$ 下讨论 III(2)–(3)。令 $\boldsymbol\pi=\mathbf p-e\mathbf A/c,\ \varkappa=eg/c$ 并在 $r>0$ 的局部规范计算。基本括号给
$$
\{\pi_i,\pi_j\}=\varkappa\epsilon_{ijk}x_k/r^3,\quad
\{L_i,\pi_j\}=\epsilon_{ijk}\pi_k+\varkappa(\delta_{ij}/r-x_i x_j/r^3),\quad
\{\hat r_i,\pi_j\}=\delta_{ij}/r-x_i x_j/r^3,
$$
其中 $L_i=\epsilon_{iab}x_a\pi_b$。因此 $J_i=L_i-\varkappa\hat r_i$ 满足 $\{J_i,\pi_j\}=\epsilon_{ijk}\pi_k$，故 $\{J_i,H\}=0$。同理 $\{J_i,x_j\}=\epsilon_{ijk}x_k$；它在位置、动量上都是同时转动的生成元。用 Leibniz 法则及 $\{J_i,r\}=0$ 得 $\{J_i,L_j\}=\epsilon_{ijk}L_k$、$\{J_i,\hat r_j\}=\epsilon_{ijk}\hat r_k$，从而 $\{J_i,J_j\}=\epsilon_{ijk}J_k$。无须也未假定存在跨越原点的全局规范。

**IV：生成函数与分支。** 对 $\omega>0$ 且 $\sin(2\pi Q)\ne0$ 的局部坐标，$p=\omega q\cot(2\pi Q)$、$P=\pi\omega q^2\csc^2(2\pi Q)$。取一支（记 $\eta=\pm1$），$q=\eta\sqrt{P/(\pi\omega)}\sin(2\pi Q)$、$p=\eta\sqrt{\omega P/\pi}\cos(2\pi Q)$；$\eta$ 也可吸收到相位。新函数 $K=\omega P/(2\pi)$，故 $P=P_0,\ Q=Q_0+\omega(t-t_0)/(2\pi)$。代入就是两项运动；显式正弦余弦越过局部生成函数的极点时仍给原振子解，平衡点 $P=0$ 单列。

**V：重对称陀螺求积。** 取欧拉角中 $\theta$ 从竖直向上量，$0<\theta<\pi$，用 $U=mgl\cos\theta$，并按旧解勒让德变换得到
$$
H=\frac{p_\theta^2}{2I_1}+\frac{(p_\phi-p_\psi\cos\theta)^2}{2I_1\sin^2\theta}+\frac{p_\psi^2}{2I_3}+mgl\cos\theta.
$$
取守恒的 $c_\phi=p_\phi,\ c_\psi=p_\psi,\ E=H$，设 $D(s)=2I_1(E-mgl\cos s-c_\psi^2/(2I_3))-(c_\phi-c_\psi\cos s)^2/\sin^2s$。在 $D>0$ 的单调支，令 $\sigma=\operatorname{sgn}p_\theta$，主函数
$$
S=c_\phi\phi+c_\psi\psi-Et+\sigma\int_{\theta_0}^{\theta}\sqrt{D(s)}\,ds.
$$
置 $dT(s)=I_1\,ds/(\sigma\sqrt{D(s)})$。时间差为 $\int_{\theta_0}^{\theta}dT$，$\phi-\phi_0=\int_{\theta_0}^{\theta}(c_\phi-c_\psi\cos s)/(I_1\sin^2s)\,dT$，$\psi-\psi_0=\int_{\theta_0}^{\theta}[c_\psi/I_3-\cos s(c_\phi-c_\psi\cos s)/(I_1\sin^2s)]\,dT$。转折点按相应支拼接；若 $\theta$ 恒定，则用正则方程在该角度直接积分其余两角；极点另用非奇异坐标。

**计数。** 五个大组，十四个有编号小问。II(2) 的两个明确括号共用一条新增；其余十三小问在本账覆盖（III(2)–(3) 只在明确标准修复后复用，不称字面成立）。
