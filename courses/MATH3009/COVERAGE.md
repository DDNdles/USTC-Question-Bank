# MATH3009 微分几何：来源与逐题对照

## 2023 秋期中下午场（张永兵班，2023-11-12）

5 道原题、10 个原列任务，细分 15 项作答要求。15 项均有完整旧证，本批仅补来源和逐问对照，不新增题目。

## MATH3009 微分几何 · 张永兵班 · 2023 秋期中下午场 · #1–3

- [固定也西目录](https://github.com/TwinJades/USTC_Study_Materials_Navigation/blob/4772d26e129a0656fe280e37d90239ca7acc7c0d/data/agent/courses/MATH3009.json) 的 `mp-uexam-math3009-2023-midterm-c809b4` 指向[公开扫描题页](https://ustcmathexam.github.io/USTC/2023DGmid.pdf)，其索引 Git blob 为 `4989a0f55cf125f80987321e18e5bef2a570c447`。公开直链与[固定归档](https://github.com/ustcmathexam/ustcmathexam.github.io/blob/f4764712d77a76461a8ee3815c2fd1254973e63b/USTC/2023DGmid.pdf) 的实测文件一致：530,955 B、1 物理页、SHA-256 `6e19dd3cb1557854d3f4a8ddace9dd7387af532fcddc22d69af19741e68c96da`、Git blob `e818f6b0618bef337d0aa9c4c03b2cf3c898f58d`。扫描页标题是微分几何测试题，印记为 2023-11-12 14:30–16:30，没有印刷教师或课号。[考试归档目录](https://ustcmathexam.github.io/GeoTopo/)将该精确链接列为 2023 张永兵班期中；结合[数学学院课程表](https://math.ustc.edu.cn/_t1477/2024/1010/c37186a656181/pagem.htm)的普通课 MATH3009 和[2023 秋公开班级记录](https://www.icourse.club/course/21912/?rating=5&sort_by=pubtime&term=20231)的 MATH300902，归普通班 MATH3009，不归 001705 微分几何(H)。同日[许小卫班晚场卷](https://ustcmathexam.github.io/USTC/2023DGmid2.pdf)印 19:30–21:30，有不同题面、课班和固定文件哈希；本档不是该卷的镜像，也不把归档扫描认证为由学校直接签发的原卷。
- 真主 `3a581c3517456e4aa40e523678282db5799ff63d` 的 2023 秋 MATH3009 期中 8 条考试记录均指向许小卫班晚场题，非此档；另有一个晚场题的习题课交叉来源。前半物理 p.1 的 3 原号有 4 原标叶任务、6 细输出，全部从已发布解完整专用；不增题。标架的三条联立运动方程作为一个输出，#2(2) 的曲率／挠率与 #3 的两种基本形式各自分计。

| 原位（物理 p.1） | 处理 | 完整适用与数学输出 |
|---|---|---|
| #1，椭圆 $(a\cos t,b\sin t)$ 的曲率，$a>b>0$ | 完整专用 `MATH3009-drill-lec-03`(1)，另 `001705-25f-spliu-hw02-q4` 实际算该椭圆的有向曲率 | 速度平方 $a^2\sin^2t+b^2\cos^2t>0$，与加速度的行列式为 $ab$；故 $\kappa=ab/(a^2\sin^2t+b^2\cos^2t)^{3/2}$。已有题允许 $a,b>0$，现取 $a>b$；有向与无向在这里同值。原题不另问弧长。 |
| #2(1)，球面单位速曲线的 $(a,b,c)$ 标架运动方程 | 完整专用 `MATH3009-drill-lec-17` | 取 $a=r,b=r',c=a\times b,\lambda=\langle b',c\rangle$。由 $\langle a,b\rangle=0$、$\langle b,b\rangle=1$ 求导，$b'$ 在 $a,b$ 方向的系数依次为 $-1,0$，在 $c$ 方向为 $\lambda$。故 $a'=b,\ b'=-a+\lambda c$；叉积求导给 $c'=b\times b+a\times(-a+\lambda c)=-\lambda b$。 |
| #2(2)，以 $\lambda$ 表示曲率及挠率 | 完整专用 `MATH3009-drill-lec-17` | $r''=-a+\lambda c$ 给单位速曲率 $\kappa=\sqrt{1+\lambda^2}>0$。再微分得 $r'''=-(1+\lambda^2)b+\lambda'c$，并有 $r'\times r''=c+\lambda a$。按标准右手定向 $\langle r'\times r'',r'''\rangle=\lambda'$、叉积模方 $1+\lambda^2$，故 $\tau=\lambda'/(1+\lambda^2)$。 |
| #3，任意图形曲面的第一与第二基本形式 | 完整专项 `MATH3009-drill-lec-52`、`MATH3009-drill-lec-57`；`MATH3009-exam-2019f-m-01` 实解亦同时得到两式 | 对 $r(x,y)=(x,y,f(x,y))$，由 $r_x=(1,0,f_x)$、$r_y=(0,1,f_y)$ 的内积得 $I=(1+f_x^2)dx^2+2f_xf_y\,dx\,dy+(1+f_y^2)dy^2$。取向上的单位法向 $n=(-f_x,-f_y,1)/\sqrt{1+f_x^2+f_y^2}$，$\langle r_{ij},n\rangle=f_{ij}/\sqrt{1+f_x^2+f_y^2}$，所以 $II=(f_{xx}dx^2+2f_{xy}dx\,dy+f_{yy}dy^2)/\sqrt{1+f_x^2+f_y^2}$；若取反向法向只改变第二形式的符号。 |

## 2023 秋张永兵班下午卷：第 4–5 题覆盖

批次 `dg_2023f_mid_zhang`。对象是 [公开扫描](https://ustcmathexam.github.io/USTC/2023DGmid.pdf) 的物理 p.1（全卷一页，530,955 B），[固定归档](https://github.com/ustcmathexam/ustcmathexam.github.io/blob/f4764712d77a76461a8ee3815c2fd1254973e63b/USTC/2023DGmid.pdf) Git blob `e818f6b0618bef337d0aa9c4c03b2cf3c898f58d`，SHA-256 `6e19dd3cb1557854d3f4a8ddace9dd7387af532fcddc22d69af19741e68c96da`。[也西索引](https://github.com/TwinJades/USTC_Study_Materials_Navigation/blob/4772d26e129a0656fe280e37d90239ca7acc7c0d/data/agent/courses/MATH3009.json) 条目 `mp-uexam-math3009-2023-midterm-c809b4`。卷首只据印出的科目与 2023-11-12 14:30–16:30 定位；据[往年材料目录](https://ustcmathexam.github.io/GeoTopo/)与[同期班次登记](https://www.icourse.club/course/21912/?rating=5&sort_by=pubtime&term=20231)判为张永兵的普通班，与[科大数学学院执行计划](https://math.ustc.edu.cn/_t1477/2024/1010/c37186a656181/pagem.htm)的 MATH3009 对应；不把教师姓名或班次代码当作卷首印文，也不与同日 19:30 的许小卫班试卷或 001705 高阶班合并。

晚段两个大题、六个明确括号位。分开计 4(1) 的两曲率、4(2) 的两曲率及 4(3) 的两项判定，共九项细结果；全部是现有正常题证明的同题或完整专用，本段不新增题库记录。与本卷不同来源的旧题保留其原来 ID 和归属。

| 物理 p.1 原小问 | 目标 | 现有证据及处置 |
|---|---|---|
| 4(1) | 由第一、第二基本形式推导 $H$ 与 $K$ | `MATH3009-exam-2023f-m-05` 已从形算子矩阵推导两式；同日另一班的完整旧证，非同原卷。 |
| 4(2) | 导程参数为 2 的直螺面，求 $H$、$K$ | `MATH3009-drill-lec-55`(1) 已在同一坐标顺序计算任意导程参数的第二基本形式；取参数 2 后合 4(1) 的曲率公式，覆盖两个数值结果。`MATH3009-drill-lec-89` 和 `MATH3009-exam-2017f-f-07` 也分别提供极小性与度量曲率备证。 |
| 4(3) | 判断该面是否直纹、是否可展 | `MATH3009-drill-lec-89` 的直纹表示与 `MATH3009-drill-hyt-76` 的正则直纹面可展判据；以下把固定参数的直线及严格负曲率同时落实。 |
| 5(1) | 无脐点时，两族坐标曲线皆为曲率线的判据 | `MATH3009-drill-lec-64` 同条件同双向结论。 |
| 5(2) | 曲率线法线直纹面整个正则部分的高斯曲率 | `MATH3009-exam-2024f-f2-06` 在正则部分完成同一法线直纹面的可展性判据；`MATH3009-drill-lec-84` 显示其高斯曲率局部公式。以下直接覆盖所有正则点。 |
| 5(3) | 曲率线的 Frenet 副法向与曲面法向夹角恒定时，判定是否平面曲线 | `MATH3009-drill-lec-79` 给出曲率线的测地挠率为零以及相对转角导数。以下完整专用到原指定副法向，并处理夹角为 $0$、$\pi$。 |

**4(1)。** 在参数切基下取 $g=\begin{pmatrix}E&F\\ F&G\end{pmatrix}$、$b=\begin{pmatrix}L&M\\ M&N\end{pmatrix}$。按形算子 $S=-dn$ 的符号，$b(v,w)=g(Sv,w)$，其列向量矩阵为 $g^{-1}b$。分别取半迹及行列式，得
$$
H=\frac{GL-2FM+EN}{2(EG-F^2)},\qquad
K=\frac{LN-M^2}{EG-F^2}.
$$

**4(2)。** 对 $X(u,v)=(u\cos v,u\sin v,2v)$，令 $d=\sqrt{u^2+4}$。取单位法向 $X_u\times X_v/d=(2\sin v,-2\cos v,u)/d$。内积给 $(E,F,G)=(1,0,d^2)$；$X_{uu}=0$，$X_{uv}=(-\sin v,\cos v,0)$，$X_{vv}=(-u\cos v,-u\sin v,0)$，故 $(L,M,N)=(0,-2/d,0)$。因此 $H=0$、$K=-4/(u^2+4)^2$。也可把旧度量曲率公式 $K=-h''/h$ 用于 $du^2+h(u)^2dv^2$，取 $h=d$，直接得同一数值；$d>0$ 保证包括轴线点的正则性。

**4(3)。** 固定 $v$，$X=(0,0,2v)+u(\cos v,\sin v,0)$ 是直线，因此该面直纹。所有正则点 $K<0$，按旧可展判据无可展正则片；亦可直接检查同一条母线上单位法向随 $u$ 变化。这里“是直纹”和“不可展”是两项分别证明的结论。

**5(1)。** 无脐点时，两主曲率不同。若两族曲线均为曲率线，则两个独立参数切向量分别是不同特征值的特征向量；因 $S$ 自伴而正交，所以 $F=0$，且 $M=\langle SX_u,X_v\rangle=0$。若 $F=M=0$，则 $g,b$ 皆对角，$g^{-1}b$ 的两个参数方向均为主方向。

**5(2)。** 沿弧长曲率线 $C(s)$ 记 $T=C'$、$n$ 为曲面单位法向、$\kappa_n$ 为 $T$ 对应的主曲率。曲率线条件给 $n'=-\kappa_n T$。以 $Y(s,t)=C(s)+tn(s)$ 参数化，则 $Y_s=(1-t\kappa_n)T$，$Y_t=n$，正则恰在 $1-t\kappa_n\ne0$。在那里 $Y_{st}=-\kappa_n T$ 切于该直纹面，$Y_{tt}=0$，第二基本形式的混合项和 $tt$ 项均为零。由行列式公式得整个正则部分 $K_Y=0$，未把失去正则的位置计作零曲率点。

**5(3)。** 在原副法向有定义的连通参数区间取 Frenet 三标架 $(T,N_f,B)$。曲面单位法向可写 $n=\alpha N_f+\beta B$；夹角恒定给 $\beta=\langle n,B\rangle$ 为常数，$\alpha^2=1-\beta^2$ 和连续性给 $\alpha$ 也恒定，含 $\alpha=0$。因而 $n$ 与 $N_f$ 绕 $T$ 的相对角局部恒定。旧式给该角速度 $\tau+\tau_g$，而曲率线有 $\tau_g=0$，所以 $\tau=0$。等价地，用 Frenet 公式直接求得 $n'=-\alpha\kappa T+\tau(\alpha B-\beta N_f)$；曲率线要求 $n'\parallel T$，而括号中为单位向量，故同样得 $\tau=0$，不需要除以夹角的正弦。于是 $B'=-\tau N_f=0$，固定的 $B$ 满足 $(C\cdot B)'=0$，故 $C$ 位于平面中。
