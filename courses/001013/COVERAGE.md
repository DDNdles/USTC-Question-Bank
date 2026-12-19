# 001013 普通微分几何：来源与逐题对照

## 2020 秋刘世平班七份公开作业

七份公开题页，按 26 个正式位置逐项核对。新增四条缺项记录；复用和逐步计算见下。普通班课号与 001705 荣誉班区分。

## 2020 秋 001013 普通微分几何：刘世平公开手写作业 HW3、HW4、HW12

来源是[刘世平教师 2020 秋普通微分几何网页](http://staff.ustc.edu.cn/~spliu/Teach_DG2020.html)的三个直接作业文件；同一[教师教学总页](http://staff.ustc.edu.cn/~spliu/Teaching.html)为也西条目 `intake-001705-d83b1fd07d85af63` 的直接入口。该入口由也西置在 001705，但同页 2020 秋旧班不是 H 班：课程原网页题头为普通 Differential Geometry，公开历史班次列 00101302，科大教务课程表列普通 001013。数学查重按实际主线 `5516fd3095478fbb1ec5d31c2de2d2f92889061e`；不迁移任何旧课记录。

| 物理第 1 页的来源 | 大小 / SHA-256 |
| --- | --- |
| [HW3](http://staff.ustc.edu.cn/~spliu/2020DG/hw3.pdf) | 169,374 B；`d22ac285280ddbc73f2a7ed56c5af1e634bdbc4ea4e386ebfd02905a2da7e7d4` |
| [HW4](http://staff.ustc.edu.cn/~spliu/2020DG/hw4.pdf) | 163,984 B；`94061cc9989cb7e1eceb436feb0ea9951597c34d233f6192191420a289070174` |
| [HW12](http://staff.ustc.edu.cn/~spliu/2020DG/hw12.pdf) | 151,548 B；`673e498cf993bfcf43ef0f2804ff906f83c312d32e3b3700cd47b983fb177bb3` |

| 原位置 | 对应 |
| --- | --- |
| HW3 第 1 题 (1)–(3) | `001013-hw-2020f-03-01`。三个乘法式连续给证，保留两一形式相乘后出现的负号。已有逐例系数求导（如 `MATH1007-tb-9.7.2`）不替一般乘积式。 |
| HW3 第 2 题 | 完整使用 `MATH1007-tb-9.comp.17` 的纯多线性证明。每一点把一般一形式写为 $\alpha_i=\sum_j f_{ij}dx^j$；直接用旧证明的系数排列展开，只有三指标构成排列的项保留，排序符号生成 $\det(f_{ij})$，从而 $\alpha_1\wedge\alpha_2\wedge\alpha_3=\det(f_{ij})\,dx^1\wedge dx^2\wedge dx^3$。旧证明的 $dy_i$ 仅提供系数；不在此假定一般 $\alpha_i$ 是全微分。 |
| HW3 第 3 题 | 完整专用 `001705-25f-spliu-hw02-q2`。将 $\alpha=\sum_i a_i dx^i$ 逐项求两次外微分；二阶偏导对两个求导指标对称，$dx^k\wedge dx^j$ 反对称，每对相消，所以 $d(d\alpha)=0$。 |
| HW4 (a)、(b)、(c)，各按 (i)–(iv) | 完整专用 `001705-25f-spliu-hw02-q4` 的三种速度及曲率计算，按原题顺序把双曲线移在圆之前，圆从其椭圆同取半径。下面写足原问 $dt/ds$、定向单位切向及无符号的弧长二阶导长度，另按 2020 未写非零假设处理参数边界。 |
| HW12 唯一题 | `001013-hw-2020f-12`。要求在指定点让两新坐标导向量精确等于指定线性无关切向量；`001705-25f-spliu-hw07-q3` 所求为存在某个正交坐标网，不能替本题的指定向量与尺度。 |

**HW4 原四要求按每条曲线直接对应。** 设弧长 $s(t)$ 随 $t$ 递增，逐点 $w=r'(t)$，$q=\lVert w\rVert$。在 $q>0$ 处，所求三量依次为 $dt/ds=q^{-1}$、$T=w/q$、$\lVert d^2r/ds^2\rVert=\lvert\det(w,w')\rvert/q^3$。三行的速度与行列式如下：

| 2020 的曲线次序 | $w$；$\det(w,w')$ | 在整个实轴上的正则性 |
| --- | --- | --- |
| (a) $(t,at^2)$ | $(1,2at)$；$2a$ | 任意实 $a$ 均正则。$a=0$ 为直线，曲率 $0$。 |
| (b) $(a\cosh t,b\sinh t)$ | $(a\sinh t,b\cosh t)$；$-ab$ | 当且仅当 $b\ne0$ 全域正则。若 $b=0,a\ne0$，只在 $t=0$ 失去正则性，其余点公式给曲率 $0$；若 $a=b=0$ 是常值曲线。$a=0,b\ne0$ 仍正则，为直线。 |
| (c) $(a\cos t,a\sin t)$ | $(-a\sin t,a\cos t)$；$a^2$ | 当且仅当 $a\ne0$ 正则，$q=|a|$，故 $dt/ds=1/|a|$、$T=(a/|a|)(-\sin t,\cos t)$、曲率 $1/|a|$；$a=0$ 无单位切向、局部逆弧长或曲率。 |

若选择反向弧长参数，则 $dt/ds$ 与 $T$ 反号，曲率不变；不在速度为零处用正规曲线公式。旧题明列 $a,b\ne0$，这里的补充是旧速度式的原参数边界，并非把旧限制搬到 2020 手稿。

前片三件、五个原题组。每条曲线的四项共十二个输出，与 HW3 的五项、HW12 的一项合计 18 个细目标：4 个由两个新记录完整覆盖，14 个在本账按原要求专用旧证明。

## 刘世平 001013 微分几何 2020 秋历史公开作业：14、18、19、21

这些是[教师 2020 年课程页](http://staff.ustc.edu.cn/~spliu/Teach_DG2020.html) 列出的公开题面单页，匿名直取且各自核对字节；教师总主页由也西固定索引关联，不能按导航存放位置改成 001705(H)。本段按共同来源说明归历史普通班，不从无日期单页推具体作业日。这里只保留题位、独立计算和复用指向，没有转载手写原件、图或现成答案。

| 题面 | 字节与 SHA-256 | 物理页及明确任务 |
|---|---|---|
| [HW14](http://staff.ustc.edu.cn/~spliu/2020DG/hw14.pdf) | 202,815；c6d48c4dc9a2bf560face83cfb42cb62564c6a8ac4d443f0d691a77bc7c82c66 | p.1 A–E，共三种曲面；D 的主曲率与高斯曲率都答，E 的全方向相等与某方向为零分别答。 |
| [HW18](http://staff.ustc.edu.cn/~spliu/2020DG/hw18.pdf) | 155,248；eac9b16f83feba9b767ae9ccbd3b951e726d0297e94c396a7a497e8e3ab523f9 | p.1 (1) 的两个等价判据及 (2) 切线曲面。 |
| [HW19](http://staff.ustc.edu.cn/~spliu/2020DG/hw19.pdf) | 256,507；46d62cca6c326d4f967d292f6f4333bd62ce950b6b6bb2103e198683a66828f9 | p.1 (1)、(2)、(3a)、(3b)，另有 (3) 共同映射定义；按有效域保全三面全部计算与两映射三个测试。 |
| [HW21](http://staff.ustc.edu.cn/~spliu/2020DG/hw21.pdf) | 245,500；7ccfd817e01d2529a01f83bc299c7bb1e84c4aa128e1510d2462351abe573b04 | p.1 (1)–(4)，按原指标顺序、度量偏导号和两条 Codazzi 关系。 |

以实际主线 cf558cb9fe2783c70c324089754465487b95b036 的正常解作比较。此段四张作业，按共享题目而不乘以各个曲面实例，有 16 个印明位置（5+3+4+4）；表内所有实例均实答。仅新增 001013-hw-2020f-14（一般柱面）和 001013-hw-2020f-19（原印定义域、角缝、交换映射缺口），其余用真旧的证明完整专用。

### HW14：环面和球面；一般柱面另录

**环面。** 正常 MATH3009-exam-2023f-m-06 实际逐式计算出同一参数环面的两基本形式和主曲率；001705-22f-spliu-hw28-q1 也实际给同一外法向与 $K$。令小半径为 $\rho$、大半径 $R>\rho>0$，$A=R+\rho\cos u$，外单位法向为 $(\cos u\cos v,\cos u\sin v,\sin u)$。于是
\[
I=\rho^2du^2+A^2dv^2,\qquad II=-\rho\,du^2-A\cos u\,dv^2.
\]
在 $(X_u,X_v)$ 下用第一形式逆矩阵乘第二形式矩阵得形算子 $\operatorname{diag}(-1/\rho,-\cos u/A)$，即两主曲率；其积 $K=\cos u/(\rho A)$。两主曲率若相等将推出 $R=0$，与题设相反，所以没有一点所有方向法曲率相同。对在单位主基中夹角为 $\theta$ 的单位向量，法曲率是 $k_1\cos^2\theta+k_2\sin^2\theta$。故有零法曲率方向当且仅当 $\cos u\le0$：小于零时有两条无向渐近方向，等于零时只有 $v$ 坐标方向；大于零时没有。

**球面。** 正常 MATH3009-drill-lec-126 的实际解在相同经纬坐标取内法向并算出 $II=I/a$，这里换为外法向 $X/a$，只翻 $II$ 与形算子一阶符号。半径 $a>0$，则
\[
I=a^2(d\theta^2+\cos^2\theta\,d\varphi^2),\qquad
II=-a(d\theta^2+\cos^2\theta\,d\varphi^2).
\]
在坐标切底下 $S=-\operatorname{id}/a$，两主曲率同为 $-1/a$，$K=1/a^2$。处处所有方向法曲率相同；没有一点有零法曲率方向。原题不是只要圆柱特例；一般弧长准线柱面的两类判定在新记录独立计算。

### HW18：三个已覆盖的直纹面结论

正常 MATH3009-drill-hyt-76 实证沿母线法向不变的判据，MATH3009-exam-2024f-f2-06 实际用可展直纹面的三重积判据。按原曲面 $X(u,v)=a(u)+v b(u)$，在正则点取 $n=(X_u\times X_v)/\|X_u\times X_v\|$。因为 $X_{vv}=0$、$X_{uv}=b'$，第二形式的第 $(2,2)$ 项为零，混合项
\[
M=\langle b',n\rangle=\frac{\det(a',b,b')}{\|X_u\times X_v\|},\qquad
K=-\frac{M^2}{EG-F^2}.
\]
这里 $\det(a'+v b',b,b')=\det(a',b,b')$，所以 $K$ 恒零（即正则部分可展）当且仅当沿这些母线参数的三重积恒零。又 $n_v$ 是切向，并满足 $\langle X_v,n_v\rangle=-\langle X_{vv},n\rangle=0$ 及 $\langle X_u,n_v\rangle=-M$。因此 $K=0$ 当且仅当 $n_v=0$，即法向在每条连通正则母线段上不变；不把定向单位法向跨过奇点或不相连片后的同向当成同一结论。对切线曲面取 $b=a'$（用非零倍切向只重标母线），三重积有重复方向，正则部分因而 $K=0$；沿原曲线等处可能失去正则性，不在那里定义曲面高斯曲率。

### HW19：在有效坐标内专用三种曲面的计算

全域实对数和角缝缺口由 001013-hw-2020f-19 处理。下文只在合法参数中计算，按原交换规则把旋转面的径向参数 $s$ 取为螺面坐标 $v>0$，角度 $t$ 取 $u$；例如限制共同 $(0,2\pi)^2$ 即可。MATH3009-drill-lec-147 已实证三面同样的度量、$K$ 和等距关系，MATH3009-drill-lec-55(1) 取螺距系数 $1$ 后交换坐标并相应翻正常向，MATH3009-drill-lec-131 实际给任意旋转面 $r(s,t)=(f(s)\cos t,f(s)\sin t,g(s))$ 的全部第二形式数据：
\[
q=\sqrt{f'^2+g'^2},\qquad
I=q^2\,ds^2+f^2\,dt^2,\quad L=(f'g''-f''g')/q,\quad M=0,\quad N=fg'/q .
\]
这是在 $n=(-g'\cos t,-g'\sin t,f')/q$ 下的式子；各 $L,N$ 分别除以相应 $I$ 系数便给带号主曲率。

**(1) 与 (2)。** 对螺面 $X$，写 $Q_v=\sqrt{1+v^2}$，用图的坐标法向 $(-\sin u,\cos u,-v)/Q_v$；直接取一阶偏导内积及二阶偏导的法向分量（或专用旧螺面式），得
\[
I_X=Q_v^2du^2+dv^2,\qquad II_X=2Q_v^{-1}du\,dv,\qquad
k_\pm=\pm Q_v^{-2},\quad K_X=-Q_v^{-4},\quad H_X=0 .
\]
混合系数为 $1/Q_v$，解 $\det(II-\kappa I)=0$ 得所示主曲率。

对 $Y_1$，设 $Q_s=\sqrt{1+s^2}$、$s>0$，在通式内取 $f=s,g=\log s$，有 $q=Q_s/s$、$g'=1/s$、$g''=-1/s^2$，故
\[
I_1=Q_s^2s^{-2}ds^2+s^2dt^2,\qquad II_1=-(sQ_s)^{-1}ds^2+(s/Q_s)dt^2,
\]
\[
k_s=-s/Q_s^3,\quad k_t=1/(sQ_s),\quad K_1=-Q_s^{-4},\quad H_1=1/(2sQ_s^3).
\]
对 $Y_2$ 取 $f=Q_s,g=\operatorname{arsinh}s$，此时 $f'=s/Q_s,g'=1/Q_s,q=1$，$f''=Q_s^{-3}, g''=-sQ_s^{-3}$；因此
\[
I_2=ds^2+Q_s^2dt^2,\qquad II_2=-Q_s^{-2}ds^2+dt^2,
\]
\[
k_s=-Q_s^{-2},\quad k_t=Q_s^{-2},\quad K_2=-Q_s^{-4},\quad H_2=0.
\]
两旋转面的上述法向都化为 $(-\cos t,-\sin t,s)/Q_s$。反向会翻转各 $II,k,H$ 的符号，不改变三个 $K$ 或长度比较。

**(3a) 与 (3b)。** 对两个映射，代 $s=v$ 即 $K_X(u,v)=K_i(v,u)$。而 $(s,t)=(v,u)$ 给两个不同的拉回：
\[
F_1^*I_1=v^2du^2+(1+v^2)v^{-2}dv^2,\qquad F_2^*I_2=(1+v^2)du^2+dv^2 .
\]
因此在原题的两条坐标曲线切向上，原来的长度与内积为 $(Q_v,1,0)$；$F_1$ 映后为 $(v,Q_v/v,0)$，两项长度分别不相等（$v>0$），内积相等；$F_2$ 映后仍为 $(Q_v,1,0)$，两项长度及内积都相等。等式是合法局部参数上的结论，不把 $F_2$ 说成扩角后的全局双射。

### HW21：四处指标关系完全专用

原书写号与 001705-22f-spliu-hw16-q1、q2、q3 的实际题解一致；最后两条是 MATH3009-drill-lec-99 的实际正交坐标 Codazzi 计算。记 $\Gamma_{i,jk}=g_{i\ell}\Gamma^\ell_{jk}$（重复指标求和）。

**(1)** 先在印刷定义内把 $-g_{\delta\ell}\partial_\gamma\Gamma^\ell_{\alpha\beta}$ 写为 $-\partial_\gamma\Gamma_{\delta,\alpha\beta}+(\partial_\gamma g_{\delta\ell})\Gamma^\ell_{\alpha\beta}$，另一项以 $\beta,\gamma$ 互换同理。相容性 $\partial_\gamma g_{\delta\ell}=\Gamma_{\delta,\ell\gamma}+\Gamma_{\ell,\delta\gamma}$ 消去两个原乘积的一半，余下 $\Gamma^\eta_{\alpha\beta}\Gamma_{\eta,\delta\gamma}-\Gamma^\eta_{\alpha\gamma}\Gamma_{\eta,\delta\beta}$。把剩下的 $\partial_\beta\Gamma_{\delta,\alpha\gamma}-\partial_\gamma\Gamma_{\delta,\alpha\beta}$ 展开，得到
\[
R_{\delta\alpha\beta\gamma}
=\tfrac12(-g_{\delta\beta,\gamma\alpha}+g_{\alpha\beta,\gamma\delta}
+g_{\delta\gamma,\beta\alpha}-g_{\alpha\gamma,\beta\delta})
+\Gamma^\eta_{\alpha\beta}\Gamma_{\eta,\delta\gamma}
-\Gamma^\eta_{\alpha\gamma}\Gamma_{\eta,\delta\beta}.
\]

**(2)** 令 $\Delta=EG-F^2$ 且 $g^{-1}=\Delta^{-1}\begin{pmatrix}G&-F\\-F&E\end{pmatrix}$，第一类符号三列为
\[
A=\binom{E_u/2}{F_u-E_v/2},\quad
B=\binom{E_v/2}{G_u/2},\quad
C=\binom{F_v-G_u/2}{G_v/2}.
\]
$(\Gamma^1_{11},\Gamma^2_{11})^T=g^{-1}A$、$(\Gamma^1_{12},\Gamma^2_{12})^T=g^{-1}B$、$(\Gamma^1_{22},\Gamma^2_{22})^T=g^{-1}C$，下指标交换不变。例如 $\Gamma^1_{11}=(GE_u/2+FE_v/2-FF_u)/\Delta$，同原号。

**(3)** 用 (1) 及这三列，$R_{1212}=(-E_{vv}+2F_{uv}-G_{uu})/2+B^Tg^{-1}B-C^Tg^{-1}A$，也即本题约定的 $K\Delta$。令 $a=2A,b=2B,c=2C$，乘 $4\Delta$ 后二次项正是 $b^T(\Delta g^{-1})b-c^T(\Delta g^{-1})a$；将三列分量代入、按 $E,F,G$ 收集得到原要求：
\[
\begin{aligned}
4\Delta R_{1212}={}&E(E_vG_v-2F_uG_v+G_u^2)
+F(E_uG_v-E_vG_u-2E_vF_v+4F_uF_v-2F_uG_u)\\
&+G(E_uG_u-2E_uF_v+E_v^2)-2\Delta(E_{vv}-2F_{uv}+G_{uu}).
\end{aligned}
\]

**(4)** 当 $F=M=0$，第一条 Codazzi 左边是 $L_v$，右边 $\Gamma^1_{12}L-\Gamma^2_{11}N$；用 (2) 为 $(E_v/2)(L/E+N/G)=HE_v$。第二条左边是 $-N_u$，右边 $\Gamma^1_{22}L-\Gamma^2_{21}N=-(G_u/2)(L/E+N/G)=-HG_u$。故所求为 $L_v=HE_v,\ N_u=HG_u$，$H=(L/E+N/G)/2$。
