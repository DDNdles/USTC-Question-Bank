# 001108 数学实验：2023 秋 Notebook 覆盖核账

[也西 001108 索引](https://twinjades.github.io/USTC_Study_Materials_Navigation/data/agent/courses/001108.json)只有一项资源（intake-001108-7ed58bf3da728f5e），为 Tiankai Ma 的公开学生作业仓。仓内[课程首页](https://github.com/tiankaima/Notebooks/tree/efc03b2b6431d78b834daf1df04d7aba1928447d/2023Fall.001108.01)明确标出课程号、Week 1–4 及 Project 1。以下按其固定提交 efc03b2b6431d78b834daf1df04d7aba1928447d 的具体文件核对。记录的是学生 Notebook 中能独立确认的课程作业任务，不是官方卷面、教学大纲或其他学期的全部作业。

**可见原号16组：15组有足够数学条件（对应本课16条记录），1组只标 skipped；Project 1 两版无独立题面，不计入分母。** 既有5个 ID 全保留，其中3条加上实图或未作完的办法；新增11条。Q1.3 两任务由既有两个 ID 各自承接；同一原号内的多输出不额外算作“新原题”。课堂示范的可选参数、画幅、随机种子与档案实际原数明确区分。

| 周/原号 | 核对结果与记录 |
|---|---|
| W1 · Q1.1 | 001108-ma2023-l01-q01，按题面 k=1 至 n、n=3…7、近3；严格证该区无根并分析原迭代。档案的求解代码从 k=0 至 n+1，是不同多项式，不能替换。 |
| W1 · Q1.2 | 001108-ma2023-l01-q02，无穷点列的有限示意、全局最近点终止证明及有限窗口边线。窗口不是原设的截断。 |
| W1 · Q1.3 | Task 1 001108-ma2023-l01-q03-a，四层划分的上下和、均值和精确对照；Task 2 001108-ma2023-l01-q03-b 加画积分函数，标唯一零点及 e。 |
| W1 · Q2.1 | 001108-ma2023-l02-q01，三个任务的三张表：圆的上下界、Richardson 外推、Borwein 法。原题不限定轮数或 Borwein 变体；独立选四阶，学生脚本的二阶不是同一迭代。Borwein 不伪造“边数”。 |
| W1 · Q2.2 | 001108-ma2023-l02-q02，保留蒙特卡洛体积及精确积分核对。 |
| W2 · Q5.1 | 001108-ma2023-l05-q01，把已给95个素数的旧条目扩充为实际筛法、试除、费马到 Euler–Jacobi 和强概率检验四路可运行程序、效率和误判边界。 |
| W2 · Q5.2 | 001108-ma2023-l05-q02，补 Task 1 素数的有限实轴位置图，保留 Task 2 三阈值和三等长窗口计数，解释非逐段单调。 |
| W3 · Q6.1 | 001108-ma2023-l06-q01，以竖直截段半转扫掠得到 Möbius 带；有静态末帧和原创 WebP 动画（题面指定 GIF，题库资产格式用 WebP；帧亦可另导 GIF）。 |
| W3 · Q7.1 | 001108-ma2023-l07-q01，内/边/外随体点，定轴、公转和档案所演示的直线/圆内逐角翻滚。自转规律明确标选，两个原创动画加静态轨迹。 |
| W3 · Q7.2 | 001108-ma2023-l07-q02，三种正多边形各含着色嵌套层和对数螺旋，所用转角/缩放为自选可验证做法。 |
| W3 · Q8.1 | **不能恢复原题**。Question 只有 skipped。其后虽有作者关于某曲面的尝试或图示，不能凭计算结果反推原要求。 |
| W4 · Q9.1 | 001108-ma2023-l09-q01，归档原件，两类折线和一类分支的初串/规则/转角，逐例画0、2、4层。未搬作者调用的第三方图。 |
| W4 · Q9.2 | 001108-ma2023-l09-q02，归档五参数+局部放大。第四实部原题文字缺小数点，与同仓 Q9_2.m 及归档运行细节核对，明确保留证据支持的 -0.10281 为读法，图不冒充精确集合。 |
| W4 · Q9.3 | 001108-ma2023-l09-q03，归档原系数固定，随机迭代与收缩证明，另用自选参数对照。 |
| W4 · Q10.1 | 001108-ma2023-l10-q01，归档 Logistic 图；给截去瞬态算法、稳定性、倍周期及普通初值约定。 |
| W4 · Q12.1 | 001108-ma2023-l12-q01，归档页明确指向 [MLS 论文作者公开版](https://people.engr.tamu.edu/schaefer/research/mls.pdf)，现代版只有仿射、相似、刚性结果，合并对账不计两题。独立自造网格展示三种点控形变和实现限制；不复刻论文图、学生图片或整篇实验。 |
| Project 1 正文及 archive | 正文能见采样、三角网格、浮力与填充率的学生工作流，归档为代码；未见可确定的原任务分组、完整输入要求或评分条件。不根据工作流自行编项目来填缺。 |

## 可复核文件

表列同一固定提交下的相对路径、实际下载 SHA-256。仅用配套代码核对输入歧义和做法，不作为可转载答案。公开索引之外的相邻课程未用作题源。

| 文件（相对路径） | SHA-256 |
|---|---|
| [week_1/notebooks/lecture_01.ipynb](https://github.com/tiankaima/Notebooks/blob/efc03b2b6431d78b834daf1df04d7aba1928447d/2023Fall.001108.01/week_1/notebooks/lecture_01.ipynb) | 2c70a66696cc97c728fdba2b08b7fafb2785609ff980cb3aeef3769009de9dee |
| [week_1/notebooks/lecture_02.ipynb](https://github.com/tiankaima/Notebooks/blob/efc03b2b6431d78b834daf1df04d7aba1928447d/2023Fall.001108.01/week_1/notebooks/lecture_02.ipynb) | 2f2150aa52bed896b040a434685493523b3cb36b48e25601ff1a09d51099de82 |
| [week_2/notebooks/lecture_05.ipynb](https://github.com/tiankaima/Notebooks/blob/efc03b2b6431d78b834daf1df04d7aba1928447d/2023Fall.001108.01/week_2/notebooks/lecture_05.ipynb) | d483134420aa174c15fe71536a3704de0162545d0925081470d5a845590f39d9 |
| [week_3/notebooks/lecture_06.ipynb](https://github.com/tiankaima/Notebooks/blob/efc03b2b6431d78b834daf1df04d7aba1928447d/2023Fall.001108.01/week_3/notebooks/lecture_06.ipynb) | c8ac9970147e8708bb096cf774e48477545a793dda2abff7855e835eec5c219b |
| [week_3/notebooks/lecture_07.ipynb](https://github.com/tiankaima/Notebooks/blob/efc03b2b6431d78b834daf1df04d7aba1928447d/2023Fall.001108.01/week_3/notebooks/lecture_07.ipynb) | 94ff005636b0d893c3fbcf675b6a9f6792ccaf2533e832b0c4f9811bda708b1e |
| [week_3/notebooks/lecture_08.ipynb](https://github.com/tiankaima/Notebooks/blob/efc03b2b6431d78b834daf1df04d7aba1928447d/2023Fall.001108.01/week_3/notebooks/lecture_08.ipynb) | dc0f5a622ce8f537d305259953b3d32b848f6d146c0ec02b4e9951fe41468315 |
| [week_4/archive/notebooks/lecture_09py.ipynb](https://github.com/tiankaima/Notebooks/blob/efc03b2b6431d78b834daf1df04d7aba1928447d/2023Fall.001108.01/week_4/archive/notebooks/lecture_09py.ipynb) | 5b63e7fbfba68187ed98ab19f365d2f94acadf1f57f0bef036e454d29f2128c6 |
| [week_4/archive/notebooks/lecture_10py.ipynb](https://github.com/tiankaima/Notebooks/blob/efc03b2b6431d78b834daf1df04d7aba1928447d/2023Fall.001108.01/week_4/archive/notebooks/lecture_10py.ipynb) | d5d97b2532c37f2ea87b4b3f1991814530814c7f7c05a9c5ff9e7599977d4635 |
| [week_4/archive/notebooks/lecture_12py.ipynb](https://github.com/tiankaima/Notebooks/blob/efc03b2b6431d78b834daf1df04d7aba1928447d/2023Fall.001108.01/week_4/archive/notebooks/lecture_12py.ipynb) | 197576abeff2f13d6884e22e59dc387cfb8f11b62ea090fb212177eb580e8af5 |
| [week_4/notebooks/lecture_12.ipynb](https://github.com/tiankaima/Notebooks/blob/efc03b2b6431d78b834daf1df04d7aba1928447d/2023Fall.001108.01/week_4/notebooks/lecture_12.ipynb) | 8276a95d7770071f330220ff21b6fc2cc0f0b260a554c9ea3cba73c720aa0b89 |
| [project_1/project_1.ipynb](https://github.com/tiankaima/Notebooks/blob/efc03b2b6431d78b834daf1df04d7aba1928447d/2023Fall.001108.01/project_1/project_1.ipynb) | 5678da4365f0595b56ec611ba7bbdb41776585eecddf5d2bc5596332b28a4ebc |
| [project_1/archive/project_1py.ipynb](https://github.com/tiankaima/Notebooks/blob/efc03b2b6431d78b834daf1df04d7aba1928447d/2023Fall.001108.01/project_1/archive/project_1py.ipynb) | 6f3410e517dd98ad502991f978a812d72efe52367cadada1b822455f777d1b01 |
| [week_1/Q1_1.m](https://github.com/tiankaima/Notebooks/blob/efc03b2b6431d78b834daf1df04d7aba1928447d/2023Fall.001108.01/week_1/Q1_1.m)（补证） | 47b8af9d64d3de3a97724b978f31a0e37d43a761611124766b6fd2aab65b68f3 |
| [week_1/Q2_1.m](https://github.com/tiankaima/Notebooks/blob/efc03b2b6431d78b834daf1df04d7aba1928447d/2023Fall.001108.01/week_1/Q2_1.m)（补证） | 4f6410de614df040357d2b2bcd8c05a8eaf503272ab98301ce8b59ac079fc226 |
| [week_4/Q9_2.m](https://github.com/tiankaima/Notebooks/blob/efc03b2b6431d78b834daf1df04d7aba1928447d/2023Fall.001108.01/week_4/Q9_2.m)（补证） | a328a3773df4032c16867314c38722e85d011d48482ce604bf56e820c9b97fb3 |

## 署名与边界

固定提交的[仓库根 README 许可段](https://github.com/tiankaima/Notebooks/blob/efc03b2b6431d78b834daf1df04d7aba1928447d/README.md#license)声明 Tiankai Ma 自有作品 © 2023，CC BY-NC 4.0。它不改变题库本身的许可，也不自动授权第三方课程内容、论文、图片、外部代码或合作者素材。此处只发布独立数学重述、推导、自写演示和自造可视化，不转收 Notebook、原文件、题文、原图或现成代码。没有找到独立 Project 1 原件或其他应混入本课程的独立期末卷。
