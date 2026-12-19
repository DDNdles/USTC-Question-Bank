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

## 2025 秋《理论力学A》朱界杰班公开档案

[学生运营档案目录](https://ustcphyexam.github.io/SeniorPhy/)以 2025 秋期末朱界杰班列出[本 PDF](https://ustcphyexam.github.io/USTC/25FaTMAFinalZJJ.pdf)，也西固定 [022392 索引](https://github.com/TwinJades/USTC_Study_Materials_Navigation/blob/4772d26e129a0656fe280e37d90239ca7acc7c0d/data/agent/courses/022392.json)项 `mp-uexam-022392-2025-final-9aa0ea`，索引 blob `fc440d791aa4c88869240dd0793293f22620598c`。[固定档案](https://raw.githubusercontent.com/ustcphyexam/ustcphyexam.github.io/030019d0127dde40bbcd20215cc107313f092877/USTC/25FaTMAFinalZJJ.pdf)为 145,881 字节、7 个物理页，SHA-256 `81d93032834730d0b7b3ba91d61d4f4a9c76bc2f0021126b9eeb744bcefcc63a`，Git blob `f9fb994e9097ca9572e347b70aaf03ac77544d82`。归档首页印 2026 年 1 月 17 日，与索引的 2025 秋教学学期分开记录；首页为参考公式，不算考试题。课程班次有[同期 02239208 课程社区记录](https://icourse.club/course/4523/)支持；不把这份公开排版文件当作已认证官方原卷，也不据此确认具体命题人。以下以实际主线 `ed07208fcf487e0a3385aad2eb548c2a19ccd5ca` 的正常记录逐项核对，题解独立写作，不转载原版题文、图或排版。

| 位置 | 覆盖结论 |
| --- | --- |
| p.2 I(1)–(2) | `022392-exam-2025f-f-zhu-01`。明确采用题给二次耦合角度势；一个杆长未完整列印，以参数给出全解，两个长度分支都只是有明示假设的解释。 |
| p.3 II(1)–(3) | `022392-exam-2025f-f-zhu-02`。已知随时间移动的悬点、实验室坐标与二阶近似是同一新模型的三个连续输出。 |
| p.4 III(1) | 正常 `022392-exam-2020-f2-03`(1) 的球坐标角块勒让德变换；加入独立径向块及本题势能得完整式，见下。 |
| p.4 III(2)–(3) | `022392-exam-2025f-f-zhu-03`。核算角动量平方的守恒，给出它生成的相空间准对称及边界变化；旧题 `022392-exam-2020-f2-01`(2) 只有通用生成元公式与另一模型。 |
| p.5 IV(1) | 正常 `022392-exam-2025-f-07`(1)，基础正则括号照字面即成立。 |
| p.5 IV(2)–(3) | 正常 `022392-exam-2025-f-07`(2)–(3) 的公共题数学内容，及 `022392-exam-2019-f-01` 中机械角动量的实际证明。公开文件的径向矢量印法有问题；按下述标准修复时才称覆盖。 |
| p.6 V(1)–(3) | 正常 `022392-exam-2025-f-13`，同一对称重陀螺。明确本纸第 (3) 问指定从主函数 $S$ 导出求积。 |
| p.7 VI(1)–(3) | 正常 `022392-exam-2025-f-10`，也见正常 `022392-exam-2021f-f-01`。该页下方非数学附语不计。 |

I 的刚度来自明确给出的弹簧能，不能以按连点微位移重新假设的弹性势替换。正常 `022392-exam-2021f-m-09` 是滑块与串联双摆，`022392-exam-2026-f-01` 为同质量带电双摆，均没有本题的惯性和恢复矩阵。图中弹簧连接左杆中点与右杆末端；图不是刻度尺，若额外采用竖直平衡、同高悬点、弹簧处于自然长度的解释才得到右杆长 $\ell$。II 对照的正常 `022392-exam-2020-f2-03`(1) 悬点固定；移动支座环境中的 $x-x_s(t)$ 不能直接删除。该两页的求解条件可用文字完整给出，无需重放原图。

**III(1) 的完整适配。** 球坐标角动能在固定 $r$ 的每一速度纤维正是旧题把杆长 $l$ 换成 $r$ 的二次型，即 $mr^2(\dot\theta^2+\sin^2\theta\,\dot\phi^2)/2$。因此 $p_\theta=mr^2\dot\theta,\ p_\phi=mr^2\sin^2\theta\,\dot\phi$；径向速度是独立的一块，$p_r=m\dot r$。对三项作勒让德变换，原振子势能取正号，得
$$
H=\frac{p_r^2}{2m}+\frac{p_\theta^2+p_\phi^2/\sin^2\theta}{2mr^2}+\frac{kr^2}{2}.
$$
这里只在球坐标非奇异区作逐纤维变换，不假定 $r$ 随时间固定。

**IV 的字面限度及公共题。** 正则量总有 $\{x_i,p_j\}=\delta_{ij},\ \{p_i,p_j\}=0$。本页动能已写成模平方，不同于冯班回忆稿的漏平方；但场式仍排成 $g\mathbf r/r^2$（粗箭头位置矢量，下一式又专门定义了带帽单位矢量）。按字面，常量 $g\ne0$ 时 $r>0$ 处的散度为 $g/r^2$，不能是向量势的旋度。只有按公共题正常旧解的 $\mathbf B=g\hat{\mathbf r}/r^2$ 才验证后两项。记 $\boldsymbol\pi=\mathbf p-e\mathbf A/c,\ \kappa=eg/c,\ \mathbf L=\mathbf r\times\boldsymbol\pi$；有 $\{\pi_i,\pi_j\}=\kappa\epsilon_{ijk}x_k/r^3$。计算 $\{L_i,\pi_j\}$ 得 $\epsilon_{ijk}\pi_k+\kappa(\delta_{ij}/r-x_ix_j/r^3)$；后半段正为 $\kappa\{\hat r_i,\pi_j\}$。所以 $J_i=L_i-\kappa\hat r_i$ 满足 $\{J_i,\pi_j\}=\epsilon_{ijk}\pi_k$、$\{J_i,x_j\}=\epsilon_{ijk}x_k$。前式对 $H=|\boldsymbol\pi|^2/(2m)$ 给守恒，两式再以 Leibniz 法则作用到 $\mathbf L$ 和 $\hat{\mathbf r}$，得 $\{J_i,J_j\}=\epsilon_{ijk}J_k$。这是离原点的局部规范计算，不声称字面场的后两项成立。

**V(3) 的主函数路径。** 取 $\theta$ 自竖直向上，$A=p_\phi,\ B=p_\psi$。旧哈密顿量为 $H=p_\theta^2/(2I_1)+U_{\rm eff}(\theta;A,B)$，其中
$$
U_{\rm eff}(s;A,B)=\frac{(A-B\cos s)^2}{2I_1\sin^2s}+\frac{B^2}{2I_3}+mgl\cos s.
$$
在 $0<\theta<\pi$、$E>U_{\rm eff}$ 的一支上，令 $P(s)=\sigma\sqrt{2I_1(E-U_{\rm eff}(s;A,B))}$，主函数
$$
S=A\phi+B\psi-Et+\int_{\theta_0}^{\theta}P(s)\,ds.
$$
对 $E,A,B$ 微分并把各偏导设为常数，于是 $t-t_0=\int I_1/P\,ds$，$\phi-\phi_0=\int(\partial_A U_{\rm eff}) I_1/P\,ds$，$\psi-\psi_0=\int(\partial_B U_{\rm eff}) I_1/P\,ds$，每个积分上下限均为 $\theta_0,\theta$，不求实际积分值。转折处换支，恒定倾角或极点分别用相应正则方程或非奇异坐标。

**VI 的三个输出。** 按题给 $\omega>0$ 的谐振约定，非奇异支上 $p=\omega q\cot(2\pi Q)$、$P=\pi\omega q^2/\sin^2(2\pi Q)$，且 $K=\omega P/(2\pi)$。因此 $P=P_0,\ Q=Q_0+\omega(t-t_0)/(2\pi)$，再令 $q=\pm\sqrt{P_0/(\pi\omega)}\sin(2\pi Q)$、$p=\pm\sqrt{\omega P_0/\pi}\cos(2\pi Q)$（同一符号）；图的极点外使用连续的原变量解，$P_0=0$ 给平衡点。

总计六大题、十七个印有编号的小问；七个由三条新记录承担，十个归入本覆盖账，其中 IV(2)–(3) 明示只涵盖修复后的定式，I 的杆长保持条件而非冒认唯一原始数据。
