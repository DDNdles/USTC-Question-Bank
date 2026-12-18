# CS4014 计算机体系结构：来源与逐项覆盖

## 2019 夏季 Lab1 CPU 设计报告（15/15）

- **入口与身份。** [也西书架 CS4014](https://github.com/TwinJades/USTC_Study_Materials_Navigation/blob/main/data/agent/courses/CS4014.json)，资源编号 **intake-CS4014-cbf781e5033030c3**，链接回课程发布者。发布者 [Summer-Summer/ComputerArchitectureLab 的 README](https://github.com/Summer-Summer/ComputerArchitectureLab/blob/8ad310416c1909d1e3bc42500b2dd870a675c592/README.md) 自称中国科大 2019 年夏季学期；保留这一称呼。资料是课程实验设计要求，不是考试、回忆试卷或已完成的学员报告。2018 年[中国科大教务处课程对应表 p.2](https://www.teach.ustc.edu.cn/wp-content/uploads/2018/12/C9%E9%AB%98%E6%A0%A1%E8%AF%BE%E7%A8%8B%E5%AF%B9%E5%BA%9320181214.pdf#page=2) 曾在中国科大栏列同名课 011135，这是历史对照；不把 011135 注入没有课码的 2019 原 PDF，入库码按当前书架 CS4014。
- **固定原件。** [Lab1 PDF](https://github.com/Summer-Summer/ComputerArchitectureLab/blob/8ad310416c1909d1e3bc42500b2dd870a675c592/5_DetailDocuments/Lab1-CPU%E8%AE%BE%E8%AE%A1%E6%8A%A5%E5%91%8A.pdf) 物理 p.1，125,562 字节，Git blob 570cbda96f32f155b7f907fd54bc2f5cb047600a，SHA-256 99c5076ea4662bdc934bb5f0c470b3c70019bd9aea8599d43f555e58e3df70d2。同一目录的 [DOCX](https://github.com/Summer-Summer/ComputerArchitectureLab/blob/8ad310416c1909d1e3bc42500b2dd870a675c592/5_DetailDocuments/Lab1-CPU%E8%AE%BE%E8%AE%A1%E6%8A%A5%E5%91%8A.docx) 是同报告的文字版本，原号同为 1–15，不计成两份。固定[接口目录](https://github.com/Summer-Summer/ComputerArchitectureLab/tree/8ad310416c1909d1e3bc42500b2dd870a675c592/1_VerilogSourceCode/1_CPUCore_src)与[CPU 设计图](https://github.com/Summer-Summer/ComputerArchitectureLab/blob/8ad310416c1909d1e3bc42500b2dd870a675c592/4_ProjectDesignFiles/CPU%E8%AE%BE%E8%AE%A1%E5%9B%BE.pdf)只用于核对原作者的连线、阶段、位宽和端口。设计图 Git blob 28b856bea565b57d738800dc15cb45dc24d0d233。
- **署名与版权。** Copyright (c) 2019 HaojunXia；发布者仓库 [固定 MIT LICENSE](https://github.com/Summer-Summer/ComputerArchitectureLab/blob/8ad310416c1909d1e3bc42500b2dd870a675c592/LICENSE) 原样保存在 [SOURCE-LICENSE-MIT.txt](SOURCE-LICENSE-MIT.txt)。MIT 在此是发布者对其软件及配套文档给出的许可，不覆盖其另引的手册、工具链、SDK、第三方测试、图片或模拟器，也不是本题库的 MIT 重新授权来源题。只保存原位、独立中文重述与独立推导，不转载实验原件、设计图、原始实现、测试、截图或联系方式。
- **标准与推导口径。** ISA 语义对照 [RISC-V International RV32I](https://docs.riscv.org/reference/isa/v20260120/unpriv/rv32.html)；Verilog 默认符号依 IEEE Std 1364-2005 第 4.3 与 5.5.1 节。#6、#8、#9、#10、#12–14 涉及教学骨架：核端口语义、实际接线，按明确假设推导正确设计，不虚报作者给出完整译码或已运行。
- **已有题核对。** 本批查同名/同课号、固定来源和计算机组成原理（011145）的 RAM、寄存器、RISC-V 与流水线题。011145-tb-193 是一般存储芯片地址划分；011145-exam-2025s-x-07 涉及分离式存储端口；011145-exam-2025s-f-08 为特定 load-use 示例；011145-exam-2025s-x-26 为不同七级流水线的冲刷情形。均是局部重合，不可整代五级同步接口和逐原号要求，不改已入库旧题。

| 原号（PDF p.1） | 新题 ID | 原任务及已解决内容 | 固定配套证据 |
| --- | --- | --- | --- |
| 1 | CS4014-ca2019-lab01-01-sync-stage-memory | 两块同步存储器兼任阶段边界；同步读再登记多一拍；与 PC、WB 控制同拍。 | IDSegReg、WBSegReg、两同步 RAM |
| 2 | CS4014-ca2019-lab01-02-word-address | 字索引 A[31:2]（整除 4）；低位选通道、顺序 PC 按字节。 | InstructionRam、DataRam 的字地址端口 |
| 3 | CS4014-ca2019-lab01-03-subword-load | 小端字内选择、符号/零扩展；自然对齐与跨字区别。 | DataExt 只接一字，接收写回类型 |
| 4 | CS4014-ca2019-lab01-04-subword-store | SB/SH 移数据与掩码，保留其它字节；不虚称跨字支持。 | ControlUnit、WBSegReg、DataRam 的四路写使能 |
| 5 | CS4014-ca2019-lab01-05-register-clock | 原时钟下降沿写、组合读；ID/EX 用下一上升沿采样。 | RegisterFile 实际过程与顶层时钟 |
| 6 | CS4014-ca2019-lab01-06-npc-priority | 最老有效重定向优先，EX 压 ID；EX JALR 与分支互斥。 | NPC_Generator 的端口阶段与顶层连线 |
| 7 | CS4014-ca2019-lab01-07-verilog-signedness | 向量网线默认无符号，区分 SLT/SLTU 及两侧解释。 | ALU 输入类型与 IEEE 规范 |
| 8 | CS4014-ca2019-lab01-08-alu-src1-pc | 置 1 取本指令 PC，AUIPC 用它与 U 立即数相加。 | 顶层 Operand1、跳转与链接分路 |
| 9 | CS4014-ca2019-lab01-09-alu-src2-shamt | 01 是原五位字段，直接用于三个立即数移位；空译码不支持唯一编码断言。 | 顶层 Operand2、ControlUnit |
| 10 | CS4014-ca2019-lab01-10-link-pc-select | JAL、JALR 取 PC+4 链接，区别跳转目标。 | ControlUnit、EXSegReg、MEMSegReg、顶层 ResultM |
| 11 | CS4014-ca2019-lab01-11-loaded-byte-lane | 低两位与有效地址、RAM 返回字及保存类型对齐。 | WBSegReg 与 DataExt |
| 12 | CS4014-ca2019-lab01-12-pipeline-bubbles | 真实近邻 load-use 暂停，普通 ALU RAW 可前递，重定向冲刷；本题不启用后续缓存等待。 | HarzardUnit 端口与五级通路 |
| 13 | CS4014-ca2019-lab01-13-not-taken-flush | EX 已取分支更新 PC、清 D/E，不误清 PC；不取继续顺序执行。 | IFSegReg、IDSegReg、EXSegReg 使能／清零 |
| 14 | CS4014-ca2019-lab01-14-forward-source-mask | RegReadE 高低位表示 EX 源一/二真读，未用字段不会误触发前递。 | ControlUnit、EXSegReg、HarzardUnit |
| 15 | CS4014-ca2019-lab01-15-x0-forwarding | x0 恒零，不能成为前递写者或 load-use 目的匹配，不删除其它架构行为。 | RegisterFile 与 RV32I |

Lab1 另要求了解指令范围、按路径设计模块、选是否改图并说明理由，是报告范围/自由设计说明，不是有独立原号的额外题；课前工具、引用网站、设计图和课堂讲解不另计题。**15 编号原位，15 新题，0 整复，0 题待补输入**；共同上下文并入题目，不重复计数。

## 2019 夏季 Lab2 实现验收（核完 2 页，0 个固定独立题）

[原 PDF](https://github.com/Summer-Summer/ComputerArchitectureLab/blob/8ad310416c1909d1e3bc42500b2dd870a675c592/5_DetailDocuments/Lab2-CPU%E4%BB%A3%E7%A0%81%E5%AE%9E%E7%8E%B0%E9%AA%8C%E6%94%B6%E6%A0%87%E5%87%86%E5%92%8C%E5%AE%9E%E9%AA%8C%E6%8A%A5%E5%91%8A%E8%A6%81%E6%B1%82.pdf) 135,464 字节，Git blob dec3689fbc249b688163a57f808949f547505f98，SHA-256 e59b561e3ed700f7569813d055f73fa9d661223c698755222530a6977a5d3159。配套讲解的 Lab2 内容为工具、导入、仿真和测试演示，不新增固定独立问。

| 原位置 | 课程目标或要求 | 录入处置 |
| --- | --- | --- |
| p.1 开头 | 三阶段验收、工具与报告时限 | 行政／实验说明，不生成题或成绩。 |
| p.1 阶段一（30%） | 测试整型运算、移位、LUI、AUIPC 等；说明自选测试为何可验证正确性及其期望寄存器值；可隔空指令以暂时避开相关。 | 测试设计与现场陈述：序列和初值自选，没有固定寄存器题，不编输入或输出。 |
| p.1 阶段二（30%） | 测试跳转、分支与读写存储，说明自选用例和期望状态，仍按本阶段要求规避数据相关。 | 实现验收，不虚构选定路径、存储器初值或波形。 |
| pp.1–2 阶段三（20%） | 用所给测试验证设计，完成相关处理；课程说明以 x3 递增表示其测试进度，以结束时 x3=1 为该测试的判定。 | 原文已有的验收标准，不是独立问或通用 ISA 保证；未运行或转存第三方测试，也不当作实测。 |
| p.2 报告（20%） | 写个人环境、实现经过、各阶段工作、耗时、收获与改进意见。 | 个人报告，不代编结果或体验。 |

Lab2 无固定题干和数据，不创建空题批，也不把验收百分比、工具动作或个人观察当成固定问题。

## 2019 夏季 Lab3–5：设计与概念问答

- 也西发布索引：https://github.com/TwinJades/USTC_Study_Materials_Navigation/blob/4772d26e129a0656fe280e37d90239ca7acc7c0d/data/agent/courses/CS4014.json，条目 `intake-CS4014-cbf781e5033030c3`，现代课码 CS4014。原作者仓库的 README 只印 USTC 体系结构课与2019夏季，没印现代码，勿冒称2019卷面编码；原README列Lab5而索引摘要少写。固定提交 `8ad310416c1909d1e3bc42500b2dd870a675c592`。
- 原仓库MIT直证 [LICENSE](https://github.com/Summer-Summer/ComputerArchitectureLab/blob/8ad310416c1909d1e3bc42500b2dd870a675c592/LICENSE)；blob `359b73b0a575341ba7f43c3b1673aa91168c9f05`，SHA256 `fb74782ea8cd448ddf146e9f3304932c06c1042afc986af61a241fec85549ea8`。仅独立重述作者自有任务，不假定对第三方模拟器、测试、课本图或素材有转载权。不复制源图、代码、测试、报告或评分。
- Lab3 [要求](https://github.com/Summer-Summer/ComputerArchitectureLab/blob/8ad310416c1909d1e3bc42500b2dd870a675c592/5_DetailDocuments/Lab3-Cache%E5%AE%9E%E9%AA%8C-%E5%AE%9E%E9%AA%8C%E8%A6%81%E6%B1%82.docx) Git blob `e19a9b1df57aad333730316a3aaebca96b7d59e3`，SHA256 `06a6c2a84cf1f407779041d038b1c2169a195a6cc91750b644d22b54d982bdde`，主标题/阶段写Lab3，时间说明误称Lab4，索引按Lab3。阶段一给可核一组架构设计；原文配置为缓存命中1周期、模拟DDR访问延迟50周期，非测得端到端整块耗时。阶段二是把它接到CPU并验证程序，第三阶段是比较实际程序周期、缺失率、综合报告资源，无独立固定观测值。三份补充附件是指导及已有答FAQ，不计新增练习。作者指导注明快排序列规模可调，以及用无乘法CPU的访存模拟型矩阵测试，均不冒称固定性能或真实矩阵结果。
- Lab4 [正式说明](https://github.com/Summer-Summer/ComputerArchitectureLab/blob/8ad310416c1909d1e3bc42500b2dd870a675c592/5_DetailDocuments/lab4-%E5%88%86%E6%94%AF%E9%A2%84%E6%B5%8B.pdf) Git blob `243c5f6a08396e16d4c6f5bbd470c3af923b973d`，SHA256 `dac8e384e7e64a16593984df0ee9c10b669905ccd2642ec999a8f6f65df0fdd5`；[真实图表PPT](https://github.com/Summer-Summer/ComputerArchitectureLab/blob/8ad310416c1909d1e3bc42500b2dd870a675c592/5_DetailDocuments/%E8%AF%BE%E5%A0%82ppt/lab4-%E5%88%86%E6%94%AF%E9%A2%84%E6%B5%8B-%E5%AE%9E%E9%AA%8C%E6%8C%87%E5%AF%BC.pptx) Git blob `25a8d6c5a545dc2f235024b92732a64043ba94a7`，SHA256 `91ab1cf697ab191564681f498db4971ef7d2b8baa476d7232b0e17319fc0199e`。分支目录README的同名PPT路径不在固定树中，以 `5_DetailDocuments/课堂ppt` 的同名真本为准。p.1两阶段分别必做，阶段1在结算时重新匹配当前目标表项的标记；阶段2包含PPT slide9的八行补表以及slide10解释；slide 6/8是已解演示示例，不当原题；末页12只有运行前后统计、策略比较、CPI与加速比报告，未给足可独立作答的数据。slide7状态图未复刻且不宣称已验证全部原编码。绝不运行或复制实验测试。
- Lab5 [任务](https://github.com/Summer-Summer/ComputerArchitectureLab/blob/8ad310416c1909d1e3bc42500b2dd870a675c592/5_DetailDocuments/Lab5-%E5%A4%9ACache%E4%B8%80%E8%87%B4%E6%80%A7%E4%B8%8ETomasulo%E6%A8%A1%E6%8B%9F%E5%99%A8%E4%BD%BF%E7%94%A8.docx) Git blob `97a30266e04e6b0479e89d48dbd2d2337af31729`，SHA256 `3adc9c8c903a8fb581a40f2989e8b9e63bf98480b21aa00b94055a0deb0d9055`。原分组及处置：
  - Tomasulo第1、2、4、5问，即正文段19、20、22、23：分别是2/3周期加载状态、乘法开始前后状态、15/16周期差异和结束时钟。这里无模拟器版本/配置、功能单元/站数、派发与广播时序、同周期旁通规定、初始状态等，不报唯一时钟或视觉输出。题末的“CBD”应指通行 CDB；完成全部指令时不等于最后一条按程序顺序的指令首先写回。可确定的不变量：等F2加载结果后乘法方可执行，除法又等乘法读F0；具体时钟需定义上述规则。Tomasulo第3问正文段21可自足作答并已录入；相关生产者是第二条浮点加载 L.D、目标F2，不是Lab3的32位整字读写。
  - 监听法原表10访问行（正文段31、35、39、43、47、51、55、59、63、67）；目录法9访问行（段77、79、81、83、85、87、89、91、93）。原位问替换、写回、协议状态或最后快照。固定仓库树没有绑定的两套模拟器配置，主DOCX没有嵌入媒体或外链，README明说自行获取第三方软件；只凭访问顺序和无效/共享/独占用语，不足以确定索引映射、路数、初态、精确状态协议及传送/写回规则。不得猜逐行替换和写回；保留已给原访问号的覆盖账，不转载图或工具。
  - 综合3个独立问题为正文段98–100，均已有独立试稿。截图、报告、操作流程和评分不列题。
- 最新正常库检查：课程 CS4014 与历史码 011135 均无目录。不找到具体原任务整复；EE2003-tb-hw-2.16 只是BTB术语，011145-tb-825 是不同指令的RAW/WAR/WAW辨别，011145常规Cache做单独实例，不覆盖本题可调N路、FIFO/LRU、写回写分配和控制设计。七个可答组：Lab3 1／Lab4 2（阶段2含八正式补行）／Lab5 4。以下是七条记录的稳定ID；只提供独立推导，没有运行第三方模拟器、测试、仿真或综合。

| 实际原位 | 题库ID及批次 |
| --- | --- |
| Lab3阶段一；主文段25、42–44 | `CS4014-ca2019-lab03-nway-dcache`；`ca2019_lab3` |
| Lab4阶段一；PDF p.1 | `CS4014-ca2019-lab04-btb-stage`；`ca2019_lab4` |
| Lab4阶段二及独立八行；PDF p.1、PPT slides 9–10 | `CS4014-ca2019-lab04-bht-truth-table`；`ca2019_lab4` |
| Lab5 Tomasulo第三问；正文段21 | `CS4014-ca2019-lab05-mul-raw`；`ca2019_lab5` |
| Lab5综合第一问；正文段98 | `CS4014-ca2019-lab05-coherence-directory-snoop`；`ca2019_lab5` |
| Lab5综合第二问；正文段99 | `CS4014-ca2019-lab05-tomasulo-scoreboard`；`ca2019_lab5` |
| Lab5综合第三问；正文段100 | `CS4014-ca2019-lab05-tomasulo-hazards`；`ca2019_lab5` |

### 非固定结果或不另成题的原位
| 原位 | 状态 |
| --- | --- |
| Lab3阶段二（主文段28–32） | CPU联调与原程序验证，依实际代码运行，不作一个定值题、不猜结果。 |
| Lab3阶段三/报告（主文段35–37） | 不同参数/程序的周期、缺失统计与资源面积属实测，原料不够给固定数；操作和报告不另成题。 |
| Lab4 PDF p.1–2检查与报告、PPT slide12 | 基于运行比较总周期、分支动态数、正确/错误计数、CPI及加速比，未给实测参数；不另作数值题，不报告“已运行”。 |
| Lab4 PPT slides 4–8 | 示图、两段已解例及状态定义；不另成题、不搬原图。第7张嵌图不用于冒认作者4个状态的具体位编码。 |
| Lab5 T1 段19 | 第2/3周期加载部件变化：缺发射/事件次序和缓冲配置。 |
| Lab5 T2 段20 | 乘法开始前后状态：可知F2须就绪，具体同周期的寄存器、站与加载缓冲状态缺规则。 |
| Lab5 T4 段22 | 第15/16周期变化：同样缺运行模型。 |
| Lab5 T5 段23 | 最终完成周期缺配置、结果通道争用和同周期更新规则；CDB勘误见上。 |
| Lab5 监听 S1–S10（段31、35、39、43、47、51、55、59、63、67），末快照段71 | 原10次访问均有定位；不会把替换/写回/状态假定为固定唯一解。 |
| Lab5 目录 D1–D9（段77、79、81、83、85、87、89、91、93），末快照段95 | 原9次访问均有定位；同样缺绑定缓存和消息规则。 |

## 2020 春期末原卷（前段第 1–5 题）

- **索引。** [也西 CS4014](https://github.com/TwinJades/USTC_Study_Materials_Navigation/blob/main/data/agent/courses/CS4014.json)，条目 computing-exam-guch-cs4014-computerarchitecture-2020-spring-pdf。它指向社区镜像，导航和公链都不授予再发布权。
- **实际原卷。** [固定 PDF](https://github.com/guch8017/USTC_CS_EXAM/blob/57645848ed8749cdbb8fc693aa32d344d05325cc/Exams/ComputerArchitecture%202020%20Spring.pdf)，509,144 字节，4 物理页，Git blob 6310e457afafc34eae44ae40b1c82799cec87b21，SHA-256 e5751613cbce728ddcd515a13eb1b078aa8dacd2de155f869cf8e8a5f7ff4173。首面题头标中国科学技术大学、2020 春季学期期末、计算机科学与技术学院、闭卷、课程名称《计算机体系结构》、历史课程代码 011135；保持书架现索引代码 CS4014，不据社区题源擅改院系或推断同名课等价。
- **来源区别。** 本文不是 2019 夏实验、2020 校 GitLab 实验或 2023 春课后作业；也不是 2019 春同名编辑整理卷的答案。原卷素材只读核验，不存原 PDF、题图、原题全文、答卷或第三方附解。题目用必要输入数字、指令语义和拓扑条件独立重述、独立推导，来源权利仍归权利人，按 third_party_exam 分类，绝不把 2019 实验仓 MIT 延伸到原卷。ISA 语义核对 [RISC-V International RV32I](https://docs.riscv.org/reference/isa/v20260120/unpriv/rv32.html) 与[编码框架](https://docs.riscv.org/reference/isa/v20250508/unpriv/intro.html)；动态调度对照 [Tomasulo 1967](https://ieeexplore.ieee.org/abstract/document/5392028) 与 [Smith、Pleszkun 精确中断论文](https://american.cs.ucdavis.edu/academic/readings/papers/smithpleszkun.pdf)，不复制文章原表图。

| 原位／页 | 答案记录 | 目标数／复用 | 条件及覆盖 |
| --- | --- | --- | --- |
| 1／1 | CS4014-exam-2020s-f-01 | 1／0 | 动态类别加权，访存 36.8%、ALU 53.1%、跳转 0.8%、条件分支 9.3%；按原要求完整列式，不把时钟频率乘入 CPI。与旧 2019 实验设计不同，也非 2019 春卷矩阵 Amdahl题。 |
| 2／2 | CS4014-exam-2020s-f-02 | 4／0 | RISC-V 允许多长度、RV32I 固定 32 位；绝对地址反例、相对 PC 改法各保。2019 Lab1 #8只支持 AUIPC 的 PC 语义，不包含本问。 |
| 3／2 | CS4014-exam-2020s-f-03 | 6／0 | 三个子问各给总周期及 CPI；P2同时给独立罚拍估算与依赖顺序不足的反例，P3写明真正 EX load-use。2019 Lab1 #12仅覆盖冒险机制。 |
| 4／2 | CS4014-exam-2020s-f-04 | 5／3（同号局部整复） | 1 小题的 RAW/WAR/WAW 复已有完整 CS4014-ca2019-lab05-tomasulo-hazards，包含真实生产者标签等待、WAR/WAW 改名。此号答卡保简要结论、不另造三条复用题；第 2 小题独立给精确边界、经典实现不足及 ROB 按序提交／存储控制。旧 011145-drill-rev-33 只是在五级顺序流水中选中断提交点，不取代本题ROB要求。 |
| 5／2–3 | CS4014-exam-2020s-f-05 | 24／0 | p.2 数据、p.3 填时序要求，只答六条指令 × 四拍号，不多填临时功能部件表。写明发射宽度、阶段边界、资源释放、无另加访存时间的经典约定；解释最后 F6 的 WAR。2019 Lab5 #动态相关仅近同一类运算流，问乘法 RAW/仿真观察而非给定参数下的完整记分牌时序，不整复。 |

计数：**5 编号原位，40 答题目标；37 新解目标、3 真旧目标；5 独立复合记录，全号整复 0。** 只到第 5 题，后五原位另账。

## 2020 春期末原卷（后段第 6–10 题）

出处：也西公开索引 [CS4014](https://github.com/TwinJades/USTC_Study_Materials_Navigation/blob/4772d26e129a0656fe280e37d90239ca7acc7c0d/data/agent/courses/CS4014.json)，条目 computing-exam-guch-cs4014-computerarchitecture-2020-spring-pdf；[固定试卷出处](https://github.com/guch8017/USTC_CS_EXAM/blob/57645848ed8749cdbb8fc693aa32d344d05325cc/Exams/ComputerArchitecture%202020%20Spring.pdf)。固定提交 57645848ed8749cdbb8fc693aa32d344d05325cc，Git blob 6310e457afafc34eae44ae40b1c82799cec87b21，509144 字节、4 物理页，SHA-256 e5751613cbce728ddcd515a13eb1b078aa8dacd2de155f869cf8e8a5f7ff4173。卷面是 2020 春季闭卷期末《计算机体系结构》，院系为计算机科学与技术学院，历史卷面课程码 011135；本库依也西 CS4014 资源索引归档。后半是同一卷的一部分，不是 2019 实验，也不把索引或源仓公开状态解作重发许可。只记录可独立表达的技术事实、数学问题及独立解；不收录试卷、图像、原句、原版表格或参考答案，也不沿用实验资料 MIT 许可。专项起点为原 #6，p3 上缘续接 #5 的内容交同卷前半，不另算一题。

| 原题／物理页 | 实际覆盖 | 独立条目 |
| --- | --- | --- |
| #6／3 | 2 项：两方案的平均访存时间、用实际 CPI 和时钟比较 CPU 性能；所列五项为已知条件。每机分别取整到整数罚拍，同一动态指令数。 | CS4014-exam-2020s-f-06 |
| #7／3 | 3 问：每个 SM 分到的 warp 总数、同 warp 双就绪指令的并行层次、同指令多线程的并行层次；不把总数当成驻留数。 | CS4014-exam-2020s-f-07 |
| #8／3 | 3 问：无链接 chime 数、单访存流水链接平均耗时、三访存流水链接平均耗时。逐项启动费的教材口径与额外允许启动重叠的示例分列；无精确发射时序、未做仿真实测。 | CS4014-exam-2020s-f-08 |
| #9／4 | 2 问：给定首读后三次访问的总线、Cache、内存状态；写失效与写更新的取舍。原图的有效/无效和写直达语义以独立表述保存。 | CS4014-exam-2020s-f-09 |
| #10／4 | 2 问：分别给顺序一致性与 TSO 的全部可能输出。严格保留原图将 B 写为 0、第三线程只在 B 非零时等待，故两个模型都不唯一。 | CS4014-exam-2020s-f-10 |

后半合计 5 个原号、12 个成组任务（#6 为两类输出；其余按卷面小题分组）。若单计明确填表格：#6 的两种 AMAT 和定量性能比较 3 项，#7、#8 各 3 项，#9 的后三行各四格及两种协议的比较共 14 项，#10 两模型 2 项，即 25 个细目标；不把中间推导重复作目标。均独立解答，新增 5 条，无完整旧题复用。2019 Lab5 的共享协议问答是近题，缺 #9 的具体两态跟踪；Cache、并行等同概念不等于同原问。无题因原图缺失而悬置，未录入任何源图或官方答案。

## 2016 春期末扫描卷（前段第 1–5 题）

- [也西 CS4014](https://github.com/TwinJades/USTC_Study_Materials_Navigation/blob/main/data/agent/courses/CS4014.json) 条目 computing-exam-guch-cs4014-exams-computerarchitecture2016-pdf；[固定扫描 PDF](https://github.com/guch8017/USTC_CS_EXAM/blob/57645848ed8749cdbb8fc693aa32d344d05325cc/Exams/ComputerArchitecture2016.pdf) 为 6,639,351 字节，Git blob a8ac35d63f582126d04dad7cbca246debb135da7，SHA-256 5661318ee9805023e849e221d26337ded768a0fcea3ea06464d6a304ca706d6f。核实际印刷 p.1–2，整卷第 1–9 号，#6 跨页；本段只收 p.1 的 #1–5。物理 p.3–5 是同文件的非印刷手写解答附页，不作为题源或标准答案，不转载。封面印中国科学技术大学《计算机体系结构》2016 学年春季学期期末、历史码 011135、计算机科学与技术学院、闭卷。题库采用书架现行索引 CS4014，不混作 2019 夏实验、2020 春真卷或 2023 作业。
- 同一扫描在 JackieZ1412 2023 仓“往年试题”中属于历史卷镜像，不是 2023 卷。无扫描再分发许可；保留必要事实与数值，独立表述、独立作答，不转存原卷、原图、附解、联系方式。#3 正常方向预测路径另核 [Kessler 1999 的原设计论文](https://www.engineering.iastate.edu/~zzhang/courses/cpre585-f03/reading/imicro99-kessler-21264.pdf)，不复制其图；#5 按试题给出的抽象延迟模型，不冒称运行真实硬件。
- **去重。** 检查主库 main 真提交 3657d254e6922c1a264839261fba793c995fbb97（包括相对 b75b897… 的全部新题目 blob）与课分支真提交 d4fbef151dffe7548888cdbd804d1072826120a9，另核 2020 并行批实际候选的相关题。绝不以 ID 无匹配代替条件比对，也不从其他学科隔离题整复。#2 的完全旧解来自已发布的 2019 实验课分支；2020 #4 只比较其中 Tomasulo 的相关部分并新增精确中断，#5 是数值时序，均非另一个等同来源。2020 #8 是给定另组运算和带宽的 VMIPS 多配置数题，不能代替 2016 #4 性能定义或 #5 CRAY-1 单链。

| 原位 | 记录或准确旧复 | 目标数／旧复 | 逐题处置 |
| --- | --- | --- | --- |
| p.1 #1 | CS4014-exam-2016s-f-01 | 2／0 | 两条独立理由：展开代码增长导致取指压力，活跃值共存增多导致寄存器压力和溢出。真依赖和资源瓶颈仅补充。 |
| p.1 #2 | CS4014-ca2019-lab05-tomasulo-scoreboard；补 CS4014-ca2019-lab05-tomasulo-hazards | 3／3 | 已有真题解按三种相关完整比较。RAW：记分牌等生产者，Tomasulo 等指定结果标签，两者不能消除真依赖；WAR：前者暂停年轻写回直至较老读者取数，后者保旧源版本；WAW：前者阻塞年轻发射直至目的空闲，后者为每次写入分派不同标签，旧生产者仍可传给对应消费者。不复制新题。 |
| p.1 #3 | CS4014-exam-2016s-f-03 | 2／0 | 独立信号路径表和容量；四表为 29,696 位，独立 12 位历史是否计入在解释中区分，不增加一个原问。未涉及攻击或微架构漏洞。 |
| p.1 #4 | CS4014-exam-2016s-f-04 | 6／0 | (1) 三个指标定义；(2) 给 250 MFLOPS 与 13 个元素，标量基线缺失故第三指标只能写一般判定式，不虚给值。 |
| p.1 #5 | CS4014-exam-2016s-f-05 | 3／0 | 分段链示意、首结果和长度64三问均在。四段 7/3/4/2 拍、寄存器边界 1 拍；首结果按所声明的边界 23 或 22 拍，尾元素再晚 63 拍，不借手写解确定未写边界。 |

**本段 5 个编号、16 个细目标：4 新记录／13 新解目标，1 全号真复／3 旧解目标。** 不是整卷验收；#6–9 另外记账。

## 2016 春期末原卷（后段第 6–9 题）

[也西 CS4014 固定索引](https://github.com/TwinJades/USTC_Study_Materials_Navigation/blob/4772d26e129a0656fe280e37d90239ca7acc7c0d/data/agent/courses/CS4014.json) 的 computing-exam-guch-cs4014-exams-computerarchitecture2016-pdf 条目指向[固定原件](https://github.com/guch8017/USTC_CS_EXAM/blob/57645848ed8749cdbb8fc693aa32d344d05325cc/Exams/ComputerArchitecture2016.pdf)。guch 固定提交 57645848ed8749cdbb8fc693aa32d344d05325cc，Git blob a8ac35d63f582126d04dad7cbca246debb135da7，6,639,351 字节、5 物理页，SHA-256 5661318ee9805023e849e221d26337ded768a0fcea3ea06464d6a304ca706d6f。p.1 题头确为中国科学技术大学 2016 春季期末、计算机科学与技术学院、闭卷，历史卷面号 011135，依公开索引归 CS4014。原题在 pp.1–2，附 pp.3–5 手写材料不是另套题，不以其为参考答案；p.2 的后加涂写亦不采用。同 blob 镜像不重复计算。仅独立表达可还原的事实与解法，不收录原卷、题图、原表或原题全文；不把公开链接或 2019 实验项目的许可延伸给本卷。

| 物理页／原号 | 新增条目 | 实际答题覆盖与真复情况 |
| --- | --- | --- |
| 1–2／6 | CS4014-exam-2016s-f-06 | 六次访问的两 Cache 状态、总线、失效分类和数据提供者，合 30 个填写位。两次升级的共享成因与实际取块未命中分开；写明替换、冷块和总线实现约定。2020 #9 的两态写直达和 2019 Lab5 目录/监听不整复。 |
| 2／7 | CS4014-exam-2016s-f-07 | SC 及 TSO 各判断双零并证明。2020 #10 的三线程和恒零 B 条件不同。 |
| 2／8 | CS4014-exam-2016s-f-08 | 用三核轨迹解释弱传播下为何见 B=1 却打印 A=0，并给 SC 排除证明。原表只有打印 A。与 2020 #10 程序及目标均不同。 |
| 2／9 | CS4014-exam-2016s-f-09 | 一般屏障作用在 EE2003-tb-hw-6.44／EE2003-tb-hw-5.35，原子读改写在 011174-exam-2025s-x-04，CAS 配合屏障的实际分工在 011705-exam-2022-f-34：只在账复用这些通用原理。新条限 SPARC V9 的按类型排序、比较后条件写与两者不能互替，不重复给通用题另建记录。 |

后段 4 原号、4 条新增记录，整号复用 0；#9 有真局部。按普通题库的实际题干与解对账：远端 main 254f918eb3f2e4d051ab1181c9471b47714b35db，含 2020 期末的工作基线 a8e64d880dcea9fa0fd6cefffb00986de0a24431。各原号均无需复刻来源图即可作答。

## CS4014 来源索引核查

[也西 CS4014 课程索引](https://github.com/TwinJades/USTC_Study_Materials_Navigation/blob/main/data/agent/courses/CS4014.json) 不授予转载权；下列每行是入口或来源类型，不等于每行各有一套原题。

| 索引所列来源 | 实际可达、原题或去重及权利 |
| --- | --- |
| [guch 2016 春](https://github.com/guch8017/USTC_CS_EXAM/blob/57645848ed8749cdbb8fc693aa32d344d05325cc/Exams/ComputerArchitecture2016.pdf) | 公开扫描；前 2 页九道，后 3 页仅非官方手写附解。JackieZ 历史卷、Lyncien 镜像同一 Git blob；无明示转载许可。 |
| [guch 2019 春](https://github.com/guch8017/USTC_CS_EXAM/blob/57645848ed8749cdbb8fc693aa32d344d05325cc/Exams/ComputerArchitecture2019.pdf) | 可读五页十号，编辑整理与解答混排，非认证标答；JackieZ 历史卷、Lyncien 镜像同 blob；无明示转载许可。 |
| [guch 2020 春](https://github.com/guch8017/USTC_CS_EXAM/blob/57645848ed8749cdbb8fc693aa32d344d05325cc/Exams/ComputerArchitecture%202020%20Spring.pdf) | 可读四页十号闭卷；JackieZ 历史卷同 blob。无明示转载许可，只据事实独立重述。 |
| [JackieZ 2023 春](https://github.com/JackieZ1412/USTC-ComputerArchitecture-2023Spring/tree/17bdb7f79ce19faa89c9a80ab2e4d03d80c36104) | 公开五份作业；个人实验报告和解册不作题，无转载许可。HW3 与 Oyyko 两个同名文件同 blob；HW2 大部同，JackieZ 多写一个分支阶段假设；“往年试题”三镜像不当 2023 真题。 |
| [Oyyko 作业归档](https://github.com/Oyyko/USTC-Computer-Architecture/tree/2e9d8f6bc223f5fedb9a8a2f95af7c3fd27bc147) | 公开两目录及解答；HW2、HW3 重复，有两版 HW1，部分题在图片、编号不都对应文件名；不能据目录宣称两套完全不同的题。无明示转载许可。 |
| [教师 2020 课程页](http://staff.ustc.edu.cn/~xhzhou/CA-Spring2020/CA.html) | 原站 HTTP 页面可读，26 个不同课件路径，另链 RISC-V 手册。页面本身未发现独立题，不从课件标题推题数；无明示转载许可。 |
| [评课社区附件](https://icourse.club/course/6099/#review-66592) | 原帖公开可定位，索引的五附件须登录，未取，不推测题数或许可。 |
| [2020 校 GitLab 实验](https://git.ustc.edu.cn/ray-lei/ustc_ca2020_lab) | 此次访查匿名 401，不绕过访问限制；无法核题数、许可或与 2019 同题。 |
| [2019 夏实验](https://github.com/Summer-Summer/ComputerArchitectureLab/tree/8ad310416c1909d1e3bc42500b2dd870a675c592) | 课程发布者原件可读、作者原创材料有 MIT；本账 22 个独立记录，不含验收、个人结果或第三方素材，不等于历年试卷。 |

## 2019 春期末社区整理卷（前段 #1–5）

- **入口与版本。** [也西 CS4014](https://github.com/TwinJades/USTC_Study_Materials_Navigation/blob/main/data/agent/courses/CS4014.json) 条目 computing-exam-guch-cs4014-computerarchitecture2019-pdf；[固定社区整理 PDF](https://github.com/guch8017/USTC_CS_EXAM/blob/57645848ed8749cdbb8fc693aa32d344d05325cc/Exams/ComputerArchitecture2019.pdf) 496,350 字节、5 物理页、10 个编号，Git blob 0bc26c8eee9eec706df33474900b35cd8730618b，SHA-256 b082467695d658f6d6d656e6ae93d2f3cacec2a9e8f60d7fbe80d48612a1ab8a。首页标为 2019 春《计算机体系结构》期末，署社区编辑 Lyncien，2019-06-26；页面另标附解是个人做法，不是校方认证原卷或标答。JackieZ 2023 仓的该历史卷与 Lyncien 入口均同一 Git blob，不增原号，也不按 2023 计。与 2019 夏季 MIT 实验不是同一项目。
- **权利与答法。** 来源是无已核逐文件再分发许可的社区镜像；只引用固定入口，保留必要数值和依赖条件，独立重述并独立推导，不复写原文、代码、时空图、扫描或个人答案。课堂模型如缺真实实现条件，交付条件式及可核示例，不把个人解中的时序当作给定条件。
- **实际去重。** 对 main 真提交 b5c1329bfeccdb3340e0412eccf09714d4e3299a、课程分支真提交 2436fdfddbd29ebfadb1acbed4dc8439419c07bd 分别读取正常题目的 Git blob（前轮检查后的全部变化亦复扫）；已发布的 2019 Lab、2020 真卷和 2016 真卷逐近题核数据。011145-exam-2020f-x-02 讨论另有频率条件的 CPI 比较；011145-tb-824 是四级、十条独立指令且无归约依赖；CS4025-exam-2026s-f-02 是三种并行加速理论比较；这些相似方法均非本批原题。下表 2020/2016 的缓存或向量题只能提供方法，不足以替换本问。

| 社区原号／物理页 | 新记录 | 细目标 | 核对与答案范围 |
| --- | --- | ---: | --- |
| 1／1 | CS4014-exam-2019s-f-01 | 5 | 两组三类条数及单条周期给甲10拍/CPI2、乙9拍/CPI1.5，选乙。2020 #1不同指令分布，只同加权方法。 |
| 2／1 | CS4014-exam-2019s-f-02 | 4 | 21秒、100/21、矩阵部件性能4/9、占比改为50%后上限2；性能减半不是时间增加50%。 |
| 3／1 | CS4014-exam-2019s-f-03 | 4 | 实际渲染 p.1 原矢量确认每级 Δt；p.2上缘是未采用的续答，而非题面。给五级时空安排、21Δt最短证明、吞吐9/(21Δt)、加速15/7、效率3/7；若需保浮点左结合顺序则45Δt。原版未要求引入错误路预测或资源猜测。 |
| 4／2 | CS4014-exam-2019s-f-04 | 2 | 两容量比较，填全直映、真两路、伪两路。后者原表没有实测首探未中与最终未中，也未写全失效是否已含第二查找成本；各口径给可核结果及条件。2020 #6 参数不同且没有伪两路，不整复。 |
| 5／2–3 | CS4014-exam-2019s-f-05 | 2 | 按 p.3 程序条件抽象出8+64+64+64及每段一读一乘一写；不能链接784拍，链接共享访存584拍、独立访存全链384拍（标量每段15）；另标标量只收一次的条件。2016 #4 DAXPY 向量指标与 #5 Cray 四段链、2020 #8 VMIPS 五条向量指令均非本题。 |

**本段 5 个编号、17 个可答细目标，5 新纪录，0 全号整复。** #4 数目按两容量的综合比较计，#5 按有链和无链计，其它口径为同问限定，不额外计原号。

## 2019 春期末社区整理件（后段第 6–10 题）

[也西 CS4014 固定索引](https://github.com/TwinJades/USTC_Study_Materials_Navigation/blob/4772d26e129a0656fe280e37d90239ca7acc7c0d/data/agent/courses/CS4014.json)：computing-exam-guch-cs4014-computerarchitecture2019-pdf → [固定整理件](https://github.com/guch8017/USTC_CS_EXAM/blob/57645848ed8749cdbb8fc693aa32d344d05325cc/Exams/ComputerArchitecture2019.pdf)。guch 固定提交 57645848ed8749cdbb8fc693aa32d344d05325cc、Git blob 0bc26c8eee9eec706df33474900b35cd8730618b、496350 字节、5 物理页，SHA-256 b082467695d658f6d6d656e6ae93d2f3cacec2a9e8f60d7fbe80d48612a1ab8a。首面标「2019年春季学期」及 2019-06-26，并注明个人参考解；不是已经认证的正式原卷，也不是官方参考答案。题与个人附解交错：第 6 题在 p.3，第 7、8 题在 p.4，第 9 题题头在 p.4、条件与小问在 p.5，第 10 题在 p.5。只取原有问题所需的事实，独立运算与改述，未收原文、源图、附解、署名细节或个人信息。其他同 blob 镜像只视作同一整理件。

| 原号／物理页 | 条目或真实复用 | 覆盖与定界 |
| --- | --- | --- |
| 6／3 | CS4014-exam-2019s-f-06 | 5个目标：计算与访存有效速率各一、三个独立加速比。20% 访存数据量按每活动通道4字节估算，延迟改变量不在发射改变之外重复乘。与 2020 第7题的 warp 计数不同。 |
| 7／4 | CS4014-exam-2019s-f-07 | 五步均列三处状态、总线和数据源（25个填位）。写回 MSI 的 P3 脏响应和允许干净转发的不同假设分开；2016 第6题是两核及真/假共享，2020 第9题是两态写直达，本轨迹不整复。 |
| 8／4 | CS4014-exam-2019s-f-08 | 两问：SC编列全部二十种且保图注双零的条件读法；TSO能否四零。同本核地址读取必须转发或看到自己已可见的写。2016 第7题完整解释跨核双零，只复用该组成不另立同问；带同址读及全序枚举整体新。 |
| 9／4–5 | CS4014-ca2019-lab05-tomasulo-scoreboard；CS4014-ca2019-lab05-tomasulo-hazards | 两问全部复用，账内专用：I7 的乘法尚未写 F2，I9 的减法也写 F2，记分牌因 WAW 阻止发射，与它们谁先算完无关；若 I8 已占用唯一共用的加减功能单元，也有结构冲突，原题未给数量，不能说它必然成立。经典 Tomasulo 若该条已轮到发射且有空的加减保留站即可分派，F2 的写重命名，F12/F0 未就绪也可记标签等结果，执行要等操作数和功能单元。上述一般检查及重命名等待都已由两条真旧解证明，不为实例另开一条。 |
| 10／5 | CS4014-exam-2019s-f-10 | 2016 第3题的两条实际路径作为局部旧解；本题保独立预算比较及两类不同规律的反例，不能泛称全局一定准或套用固定板卡的硬件表规模。 |

后段原 #6–10 共 5 个原位，4 个新条目、1 个整号复用（#9 两项）。细数时，#6 有 5 个目标、#7 有 25 个填位、#8 有 2 个任务、#9 有 2 个真复用任务、#10 为两种路径及成本和准确率比较 4 个目标；“20 个交错”是 #8 原第一问的答案集合，不增设 20 个原问。按远端普通 main 3657d254e6922c1a264839261fba793c995fbb97 与覆盖 2016/2020 的课分支 c3dc9f82e5aab1203ef331f922a9c170713637f0 区分具体条件、任务及答案。

## 2023 春作业 HW01（前段 EX1、EX2）

- **索引与题源。** [也西 CS4014](https://github.com/TwinJades/USTC_Study_Materials_Navigation/blob/main/data/agent/courses/CS4014.json) 的 intake-CS4014-fff1096a7b2c609c 指到 JackieZ1412 的 2023 春课程资料归档。[固定 HW01](https://github.com/JackieZ1412/USTC-ComputerArchitecture-2023Spring/blob/17bdb7f79ce19faa89c9a80ab2e4d03d80c36104/homework/hw01.pdf) 是该版本作业原题文件，单页、EX1–3 共三组。107,039 字节，Git blob 69b2b69392f1193e737e8d0a48f681a176ba4b49，SHA-256 ce178ab9008f3247b69d8f2978f23c331106f3ff1c01a8fa4a8729dc98fbeee7。学期和课程码由[归档 README](https://github.com/JackieZ1412/USTC-ComputerArchitecture-2023Spring/blob/17bdb7f79ce19faa89c9a80ab2e4d03d80c36104/README.md)给出，不推断单页印有校方认证、考试编号、成绩或标准答案。
- **权利与答源。** 公开归档没有已核的作业再分发许可；书架条目不是授权。只保来源及求解所需事实，独立改组题意、推导，不搬运原 PDF、答案、课件、学生报告或个人资料，也不把 2019 实验 MIT 归到此归档。此批是作业，不是 2023 真题。
- **实际去重。** main 真提交 b5c1329bfeccdb3340e0412eccf09714d4e3299a 的 148 课正常题 33,132 条已按 Git blob 逐内容查。课程分支真提交 3db9821da46022ebf8e4f9166be3eed10a8fe192 的全部 49 道课题已核；相对前版新增的九题全部是 2019 春整理原卷，和以下两组不是同条件。Oyyko 两个 HW1 文件也实际对比，数据和提问均不是该固定版，不能拿近似题替换。HW3 的旧镜像判重与本作业无关。

| 固定页与原小问 | 新题 ID | 小问数 | 解答范围 |
| --- | --- | ---: | --- |
| p.1 EX1.1–1.2 | CS4014-hw-2023s-01-01 | 2 | 六类原数量占比与 CPI 分别合成 2.65；时钟周期乘0.9 与 U/B 每条少一拍，比较时间 2.385 原周期/条 vs 2.45 原周期/条，前者更快。2019整理 #1是两个序列，2020原卷 #1是另一分布及一次加权，没有这两项优化对比。 |
| p.1 EX2.1–2.3 | CS4014-hw-2023s-01-02 | 3 | α 是新时间中份额，逆推 S=1+19α，填 2/19、40/57、9/19。2019整理 #2 矩阵原份额已知且倍数80，计算目标不同；库内 Amdahl/Gustafson 理论比较不构成整复。 |

本段 **2 原号、5 原小问、2 新题、0 全复**。第三组 EX3 另有同批覆盖，不在本段重复。

### 作业 HW01 后段：原 EX3／物理第 1 页

[也西 CS4014 固定索引](https://github.com/TwinJades/USTC_Study_Materials_Navigation/blob/4772d26e129a0656fe280e37d90239ca7acc7c0d/data/agent/courses/CS4014.json) 中 intake-CS4014-fff1096a7b2c609c 指向 JackieZ1412 的 2023 春 CS4014 公开学生归档；取该归档问题目录中的[固定 HW01](https://github.com/JackieZ1412/USTC-ComputerArchitecture-2023Spring/blob/17bdb7f79ce19faa89c9a80ab2e4d03d80c36104/homework/hw01.pdf)，提交 17bdb7f79ce19faa89c9a80ab2e4d03d80c36104、Git blob 69b2b69392f1193e737e8d0a48f681a176ba4b49、107039 字节、1 物理页，SHA-256 ce178ab9008f3247b69d8f2978f23c331106f3ff1c01a8fa4a8729dc98fbeee7。作业题归档与带答案目录、学生实验报告分开，不读取或收录后两者，不把公开位置称官方授权。

| 原位 | 完成情况 | 条目 |
| --- | --- | --- |
| EX3 3.1 | 快档算毕关闭；比较同一最低合格速度基线，以有功功率比表达节能率。分别说明等有功功率的条件结论、理想关机与非零剩余功耗，避免从速度直接推能量比例。 | CS4014-hw-2023s-01-03 |
| EX3 3.2 | 半频半电压模型；比较同一最低合格速度基线。模型须说明执行速率与频率关系和基线电压，纯动态近似按两种基线电压分别导出 0%/75% 或 −300%/0% 两问组合结果，不把数值当成题面唯一。 | 同条 |

后段 1 原组、2 小问、1 条独立重述和解答。与普通 main b5c1329bfeccdb3340e0412eccf09714d4e3299a 及本课工作基线 c01b52314b2bbeb28957d4d89e5d5cbe852035cc 的真题干和解答实义比对，无整复。本说明仅覆盖这一原组，EX1/2 在同批前段。

## 2023 春作业 HW02（第 1 组）

- **索引与固定原件。** [也西 CS4014](https://github.com/TwinJades/USTC_Study_Materials_Navigation/blob/main/data/agent/courses/CS4014.json) 的 intake-CS4014-fff1096a7b2c609c 指向 2023 春学生课程归档。[固定版本 HW02](https://github.com/JackieZ1412/USTC-ComputerArchitecture-2023Spring/blob/17bdb7f79ce19faa89c9a80ab2e4d03d80c36104/homework/hw02.pdf) 288,001 字节、两页、三组；Git blob 9a85dbc3f1d9fd2314d9f76116f19b08f50e5294，SHA-256 111a18d37fcdd4787e6ef0381f93cb3586d4525a241d3b8aed22c3d5e24647ad。物理 p.1 整页第 1 题 a–d，p.2 第 2–3 组不在本段。
- **实义去重。** 实读 main b5c1329bfeccdb3340e0412eccf09714d4e3299a 的 148 课 33,132 条正常题、课程分支 3db9821da46022ebf8e4f9166be3eed10a8fe192（该课程 49 题），追加的 HW01 候选 524841e8f1a62dca4660f4df5dc5764b40f76d56 也不含此组。检索真正指令条件、396、相同分支和前递口径，2019 Lab1 的前递/冲刷和 2020 春 #3 的流水罚拍比例只提供原理，不能替代该六指令循环的相关和调度表。课内 HW02 只记一次：[Oyyko 固定归档](https://github.com/Oyyko/USTC-Computer-Architecture/tree/2e9d8f6bc223f5fedb9a8a2f95af7c3fd27bc147) 有同组复件（如 1/HW2.pdf 与 2/HW2.pdf 同 blob 774616648655ae439de464c68b355541ece3f785），实质差异是 Jackie 固定版补明 ID 算分支目标、EX 判条件；引用此明确版，不给近镜像增加 ID。
- **归档边界。** 这是课程资料归档中的作业，不是考试、成绩单或正式标准答案；未见这些作业有再分发许可。题库只保独立重述、必要指令效果和独立时序，未转存原件、原汇编排版、课件、题图、学生答案，未运行代码。真实 MIPS 存储访问的额外对齐、共享单口存储器的结构相关或分支硬件时序如另行改条件，不能假装在题中已指定。

| p.1 原位 | 入库记录 | 保留的原问／条件 |
| --- | --- | --- |
| #1(a) | CS4014-hw-2023s-02-01 | 按寄存器实际版本列同一轮 RAW/WAR/WAW 七条，补最近版本跨迭代边，明确不是数所有同名或传递边。 |
| #1(b) | 同上 | 无前递、允许 WB 同拍给 ID，完整五级表；首轮无前递八个数据停拍，前 98 轮取跳，稳态首取间隔 16，末分支 EX 1584／名义 WB 1586。 |
| #1(c) | 同上 | 完整前递但默认不跳，首轮五级表与一拍 load-use，EX 再冲错路，间隔 9、末 EX 891／名义 WB 893。 |
| #1(d) | 同上 | 默认跳还要等 ID 给目标，下拍取正确地址，间隔 8、末 EX 793／名义 WB 795；只有额外 IF 命中 BTB 才改为 7／695／697。区分末轮实际未跳、错路冲刷与下一条的取指。 |

本段 **1 原号，4 原小问，1 新题，0 全复**；不与 HW02 第 2–3 组或 HW01 混计。循环共 99 轮均由原差值和指针步长推导，不是模拟器观测值。

### 作业 HW02 后段：原 #2–3／物理第 2 页

[也西 CS4014 固定索引](https://github.com/TwinJades/USTC_Study_Materials_Navigation/blob/4772d26e129a0656fe280e37d90239ca7acc7c0d/data/agent/courses/CS4014.json) 中 intake-CS4014-fff1096a7b2c609c 指向 JackieZ1412 的 2023 春 CS4014 公开学生归档；本批取问题目录的[固定 HW02](https://github.com/JackieZ1412/USTC-ComputerArchitecture-2023Spring/blob/17bdb7f79ce19faa89c9a80ab2e4d03d80c36104/homework/hw02.pdf)。提交 17bdb7f79ce19faa89c9a80ab2e4d03d80c36104、Git blob 9a85dbc3f1d9fd2314d9f76116f19b08f50e5294、288001 字节、2 物理页，SHA-256 111a18d37fcdd4787e6ef0381f93cb3586d4525a241d3b8aed22c3d5e24647ad。学生归档非官方授权，未采用答案目录或实验报告，不重发题图、原题或原 PDF。

[Oyyko 替代版](https://github.com/Oyyko/USTC-Computer-Architecture/blob/2e9d8f6bc223f5fedb9a8a2f95af7c3fd27bc147/HW2.pdf) 的根目录、1/、2/ 三个 HW2.pdf 共享 Git blob 774616648655ae439de464c68b355541ece3f785，155255 字节，SHA-256 48e92ad3141ec9f904ee0a47e5c4b9d624bc8dab7a514916af6e0979275f8497。与 Jackie 文件整体不同，但第 2 页 #2、#3 去除排版空白后逐字相同，问题和数学输入没有差别，各只计一次。相对 Oyyko，Jackie 的第 1 页给 #1 添了 ID 算目标、EX 比较的注释，不能回填到 Oyyko 的字面出处；第 1 题由同批前段单独对账。

| 原位 | 实际覆盖 | 新条目 |
| --- | --- | --- |
| #2／2 | 逐阶段时空表、吞吐、加速、效率，4 个要求。主解用原异长段和静态功能换相排空；统一最长段时钟作为独立假设。列算术操作与完整表达式两种吞吐单位，效率以段-时间槽定义。 | CS4014-hw-2023s-02-02 |
| #3(a,b)／2 | 两种机器的数据阶段加速比、加入预测损失的两机 CPI；注明每个数据停顿一拍、稳态基线以及罚拍可加。 | CS4014-hw-2023s-02-03 |

比对远端正常主库 b5c1329bfeccdb3340e0412eccf09714d4e3299a 和含 HW01 的课程分支 524841e8f1a62dca4660f4df5dc5764b40f76d56：#2 与 2019 春 #3 等长单功能加法不是同一调度；#3 与 2020 春 #3 的单机前递问题并不同条件或结论。后段 2 原组、6 个原要求，2 新条目，既有真整复 0；来源镜像不增题。

## 2023 春作业 HW03（#1–2）

- **定版与权利。** [也西 CS4014](https://github.com/TwinJades/USTC_Study_Materials_Navigation/blob/main/data/agent/courses/CS4014.json) 的 JackieZ 2023 春归档条目 intake-CS4014-fff1096a7b2c609c；[固定 HW03](https://github.com/JackieZ1412/USTC-ComputerArchitecture-2023Spring/blob/17bdb7f79ce19faa89c9a80ab2e4d03d80c36104/homework/hw03.pdf) 两页、79,816 字节、三组；Git blob 404f8975f1412e7f7d2c5a64b076b38f8cced56c，SHA-256 1704744ee80e753598dcbf5147354bde1a653164bd0537070fb2103dc718b1f5。与固定 [Oyyko 归档](https://github.com/Oyyko/USTC-Computer-Architecture/tree/2e9d8f6bc223f5fedb9a8a2f95af7c3fd27bc147) 的 1/HW3.pdf、2/HW3.pdf 共三条归档路径实际同一 Git blob，仅列镜像一次。课程归档无已核作业再分发许可；仅独立重述及推导，未转存原 PDF、课件或解卷，不能据公开下载或本库代码 MIT 断言作业可复制。
- **主库去重。** 对 main 真提交 2fb1297441c999325344b842c763999471cd4bcf（已入库 CS4014 的 55 道也在此）、课分支真提交 782fee600911022050111c50d6d85a0c71b4dd82 的实际正常题库 Git blob 逐内容核；尤核 HW01 休眠前快慢档功耗模型、Lab3 L1 组相联与写回、2020 春 #6 两种物理 Cache 的 AMAT，都不是本段。包含/排他组合替换动作和 8GB DRAM 全量读写阈值分别保新。没有以“镜像也能打开”为理由重收整份。

| 原组（物理 p.1） | 新 ID | 细问数 | 原位覆盖与条件 |
| --- | --- | ---: | --- |
| #1(a–c) | CS4014-hw-2023s-03-01 | 3 | 包含式、排他式的 L1 缺失流程；两级分别遇干净或脏牺牲块，处理 L2 反向失效及 L1 新版本。原只给写命中是写回，不臆定写缺失分配。 |
| #2 | CS4014-hw-2023s-03-02 | 1 | DRAM 活动空闲与保存/休眠阈值；8 GiB 完整往返约429.58秒、只计入睡214.79秒；GB十进制约400.08/200.04秒。区分逐次读写计费和成对费率，也区分原题只明述保存与恢复运行的完整周期。 |

本段两原组、四原小问、两新题、零全复。#3 另段，不在本片重复。

### 作业 HW03 后段：原 #3(a)–(d)／物理 pp.1–2

[也西 CS4014 固定索引](https://github.com/TwinJades/USTC_Study_Materials_Navigation/blob/4772d26e129a0656fe280e37d90239ca7acc7c0d/data/agent/courses/CS4014.json) 的 intake-CS4014-fff1096a7b2c609c 指向 JackieZ1412 的 2023 春 CS4014 学生公开归档；取问题目录的[固定 HW03](https://github.com/JackieZ1412/USTC-ComputerArchitecture-2023Spring/blob/17bdb7f79ce19faa89c9a80ab2e4d03d80c36104/homework/hw03.pdf)，提交 17bdb7f79ce19faa89c9a80ab2e4d03d80c36104，Git blob 404f8975f1412e7f7d2c5a64b076b38f8cced56c，79816 字节，2 物理页，SHA-256 1704744ee80e753598dcbf5147354bde1a653164bd0537070fb2103dc718b1f5。第 3 题前置信息从 p.1 起，L2、主存条件和四小问在 p.2。公开归档不是官方再发许可；不收录另存参考解、原题句或原文件。

[Oyyko 的 HW3](https://github.com/Oyyko/USTC-Computer-Architecture/blob/2e9d8f6bc223f5fedb9a8a2f95af7c3fd27bc147/HW3.pdf) 根目录、1/、2/ 三份题 PDF 的 Git blob 与 Jackie 这一公开题文件完全相同，均为 404f8975f1412e7f7d2c5a64b076b38f8cced56c；发放中的另名文件不据题名归入。相同题文件全程只记一次。

| 物理原位 | 答题覆盖 | 真记录 |
| --- | --- | --- |
| #3(a) | I 取指平均额外时间：32B 回填须 2 个 L1—L2 数据拍。 | CS4014-hw-2023s-03-03 |
| #3(b) | D 读平均额外时间：16B 回填 1 拍，并区分总 D 缺失率和按读采用的条件率。 | 同条 |
| #3(c) | 写直达事务服务时间与写缓冲后的 CPU 等待另计。95% 被隐藏的写仍会产生下级事务；等待部分的服务分布需另定。 | 同条 |
| #3(d) | 指令分布加权 CPI；L2 总 80% 唯一给分类权重和，不足以确定各分量。给同一串行写回及整块传输模型下两组满足汇总的数值，展示结论不唯一。 | 同条 |

后段 1 原组、4 小问、1 新记录；对比远端正常主库 b5c1329bfeccdb3340e0412eccf09714d4e3299a 和课程工作基线 524841e8f1a62dca4660f4df5dc5764b40f76d56，2020 春 #6 单级缓存 AMAT 与 2019 春 #4 组织比较不构成整复。前两组另见同批前段。

## 2023 春作业 HW04（#1–2）

- **定版。** [也西 CS4014](https://github.com/TwinJades/USTC_Study_Materials_Navigation/blob/main/data/agent/courses/CS4014.json) 条目 intake-CS4014-fff1096a7b2c609c → [JackieZ 归档固定 HW04](https://github.com/JackieZ1412/USTC-ComputerArchitecture-2023Spring/blob/17bdb7f79ce19faa89c9a80ab2e4d03d80c36104/homework/hw04.pdf)，两页共四组，332,850 字节，Git blob 72f386f6986236137baf6a0b16d2372418018c90，SHA-256 6042b5ae82de68e66e28bcb8987fd741b87f80d30dde825bad4854f8cbcb4321。第1组的教材 3.14(a,b) 嵌在物理 p.1；第2组编号在 p.1 底，实际图是 p.2 上方的 3.15(a)。看过两张图，题面有效，不把 OCR 抽不到的部分当缺图；底文截在 (a) 下，不从教材另加未分配的分问。
- **版权与作法。** 嵌图为 Hennessy、Patterson 教材习题，不止是学生归档自己的材料。原站无已核转载许可；只读取题目必要事实、写自有简记和调度表，不转存 PDF、原嵌图、题文、原汇编逐行写法或附解。[Oyyko 的 HW4 目录](https://github.com/Oyyko/USTC-Computer-Architecture/tree/2e9d8f6bc223f5fedb9a8a2f95af7c3fd27bc147) 也有相同教材同号题（部分版本顺序、截取方式不同），同问不重复录入；本段只处理固定课件实际选入的两项，不按镜像另增题号。
- **实际去重。** 核 main 2fb1297441c999325344b842c763999471cd4bcf 的 149 课 33,187 道正常题（其中 CS4014 55 道）、课分支 782fee600911022050111c50d6d85a0c71b4dd82 的真实 Git blob。2016 春 #1 循环展开限度、#4 VMIPS 向量指标、2020 春 #4 Tomasulo/精确中断、#5 记分牌算时序、2019 春 #9 动态调度与 2023 HW02 #1 同属相近方法，均不覆盖本题九条 DAXPY 循环、给定延迟/保留站与三轮时序，不能整复。2016 春 #4 的 DAXPY 是向量条带，不是处理单元素的标量发射问题。

| 原位 | 新 ID | 覆盖与必要口径 |
| --- | --- | --- |
| p.1 #1（教材 3.14a,b） | CS4014-hw-2023s-04-01 | 九条独立语义转写，按表延迟为消费者前的中间空隔。无调度24、调度16拍/元素，1.5 倍频率；完全消除开销的四元素组20拍且最小，若只是合并四条控制的三元素组19拍且最小，两种安排逐依赖核。单轮和三元组合法利用延迟槽，保地址修订。 |
| pp.1–2 #2（教材 3.15a） | CS4014-hw-2023s-04-02 | 27 行逐轮逐指令表含规定各列及等待原因，时间按有前端缓冲且无提前发射、独立单访存EX口与最老优先CDB的明确模型推。另说明原未定的纯无预取前端模型及结果边界，三轮首IS与B判定时刻、末次写存储区别；未把另版教材(b)抄入。 |

本段 **2 原号、3 个原字母小问、2 新题、0 整复**，三轮 27 行是 #2 同一小问的详细要求，不虚增原号。HW04 #3–4 另封在后段。

### 作业 HW04 后段：原 #3–4／物理第 2 页

[也西 CS4014 固定索引](https://github.com/TwinJades/USTC_Study_Materials_Navigation/blob/4772d26e129a0656fe280e37d90239ca7acc7c0d/data/agent/courses/CS4014.json) 的 intake-CS4014-fff1096a7b2c609c 所列学生公开课程归档，[问题目录固定文件](https://github.com/JackieZ1412/USTC-ComputerArchitecture-2023Spring/blob/17bdb7f79ce19faa89c9a80ab2e4d03d80c36104/homework/hw04.pdf)，提交 17bdb7f79ce19faa89c9a80ab2e4d03d80c36104，Git blob 72f386f6986236137baf6a0b16d2372418018c90、332850 字节、2 物理页，SHA-256 6042b5ae82de68e66e28bcb8987fd741b87f80d30dde825bad4854f8cbcb4321。公开归档不等于正式重发授权：仅按问题所需事实独立改述与解释，不收原图、原句、附解或实验报告。已比对远端正常 main 1047df7d8e17dd2f81cd9af5caf858fe36cc2b40 与课程基线 d8112f0cb5328ebd016a32ea86df32623cd02d33，同一份 CS4014 题目 blob 的 55 条记录。

| 原位 | 必答目标与新范围 | 实际记录 |
| --- | --- | --- |
| #3(1)(2)／2 | 按命中后的条件预测准确率算 CPI，再与固定每分支 2 拍比较；另说明预测准确率只给总体边际且罚拍互斥时的判定区间。2019 Lab4 的 BTB/BHT 流程与八状态表无该概率与定量比较。 | CS4014-hw-2023s-04-03 |
| #4／2 | 由旧 CPI 反推每个无条件分支两拍，按命中即取目标指令、未中退旧法算新 CPI；给实际代价未知的条件式。旧实验仅取固定目标条件分支，不是本题。 | CS4014-hw-2023s-04-04 |

后段 2 原组、3 原任务，2 条新增，无整号复用。#1–2 另由同批前段覆盖。

## 作业 HW05：原 #1–2／物理第 1 页

[也西 CS4014 固定索引](https://github.com/TwinJades/USTC_Study_Materials_Navigation/blob/4772d26e129a0656fe280e37d90239ca7acc7c0d/data/agent/courses/CS4014.json) 的 intake-CS4014-fff1096a7b2c609c 所列学生公开课程归档，[问题目录固定文件](https://github.com/JackieZ1412/USTC-ComputerArchitecture-2023Spring/blob/17bdb7f79ce19faa89c9a80ab2e4d03d80c36104/homework/hw05.pdf)，提交 17bdb7f79ce19faa89c9a80ab2e4d03d80c36104，Git blob 1e18440e3432225092bc47d957a672fe52187ec0、100301 字节、1 物理页，SHA-256 85eb57a87d6065d99de204f9a8354da6357565638687093f7e516ef92802c616。公开归档不等于正式重发授权：仅按问题所需事实独立改述与解释，不收原图、原句、附解或实验报告。已比对远端正常 main 1047df7d8e17dd2f81cd9af5caf858fe36cc2b40 与课程基线 d8112f0cb5328ebd016a32ea86df32623cd02d33，同一份 CS4014 题目 blob 的 55 条记录。

| 原位 | 新增或精确复用 | 完整覆盖与计算 |
| --- | --- | --- |
| #1(1)–(3)／1 | **完整复用 CS4014-exam-2020s-f-08**；不再另录。 | 同为两条独立向量读、乘、加、写。用独立文字通路表示原(3)的链：两次读分别向乘法供值，第二次读还向加法提供另一输入；乘出到加，再送写回。两次读与一次写用三条独立访存流水时，可以让逐元素链全部在一个编队内进行。单流水无链接每段 5 chime；单流水有链接每段 3 chime（先第一读，然后第二读→乘→加，最后写）；三流水有链接每段 1 chime。旧解逐项启动及分段总时长的计费证明均已完整，只代新数：128 个结果为两段各 64，循环附加开销 0，启动总计每段 $3(10)+8+4=42$ 拍。因此(2) 总拍 $3(128)+2(42)=468$，(3) $128+2(42)=212$。原新增要求是对同一条已有链给示意并求总拍，上述完整文本链及旧证明、代值已覆盖，不重复建题或摹画来源。如果再假定两读可恰同刻起动、各功能部件的启动可以理想地按关键路径重叠，三流水方案可改用 $10+8+4+10=32$ 拍每段，估为 $192$ 拍；不是题给确定的逐拍发射，更非课本逐项记账。 |
| #2(1)(2)／1 | CS4014-hw-2023s-05-02 | 单精度峰值与给定片外带宽的可持续性分别作答；缺实际算术强度只能条件判断。2019 春 #6 的实效/改速套题无此带宽门槛。 |

2 原组、5 原任务：第 1 整组 3 项真复用，第 2 新增 1 条覆盖 2 项。

### Oyyko 未标年课程归档：根目录 HW1.pdf 原 #1–3

[也西 CS4014 固定索引](https://github.com/TwinJades/USTC_Study_Materials_Navigation/blob/4772d26e129a0656fe280e37d90239ca7acc7c0d/data/agent/courses/CS4014.json) 条目 `intake-CS4014-0cf32ce0b2ac8c13` → [Oyyko 公开归档的固定根文件](https://github.com/Oyyko/USTC-Computer-Architecture/blob/2e9d8f6bc223f5fedb9a8a2f95af7c3fd27bc147/HW1.pdf)。提交 `2e9d8f6bc223f5fedb9a8a2f95af7c3fd27bc147`，Git blob `aa6055f63bc12a1b21c5c71327a4008e13ab0fcc`，95729 字节，两个物理页，SHA-256 `ecc09efa8a66e4128e58bec7aa485ee403782ae133f9c77424ead35bd5b1f4ec`。课码沿导航的 CS4014，文件未标年份、学期或考试类型，不合并到 Jackie 2023 春作业。公开可阅不等于分发授权；仅据可核数学条件中文独立改写，不转存原文件、题面、图、学生答案和个人内容。

三个原题组、十二个原小问，建三条新母记录。#1 的两条历史性能外推缺参数，保各自条件式；#2 的两个系统估计也明示其时间占比模型，不能由核心资源占比唯一给数。原 #3 的四类指令比重和拍数来自物理 p.1 的嵌表，校核数据后只用独立文本给出。

| 原题位置 | 可核目标 | 纳入或查缺做法 |
|---|---|---|
| p.1 #1.1 | 20 年晶体管数量倍率 | `CS4014-oyyko-hw01-root-01`；退出“默认固定时期”假设，列 18 月、24 月的不同值。 |
| p.1 #1.2 | 维持旧增长率的 2025 年性能 | 保 22 年模型；2003 基准和旧年率均未给。 |
| p.1 #1.3 | 用原题所称当前年增速的 2025 年性能 | 保同一 2003 基准和另一年率的条件式；不按别的教材版次补图。 |
| p.1 #1.4 | 提频约束和额外晶体管用途 | 作功耗、时序、工作负载依赖的定性证明。 |
| p.1 #1.5 | 四年 DRAM 容量复合增率 | 以 8 到 16 Gbit 的四年翻倍求年率。 |
| p.1 #2.1 | A 独占任务加速 | `CS4014-oyyko-hw01-root-02`；以原时间比例应用两倍局部提速。 |
| p.1 #2.2 | B 独占任务加速 | 同条独立数值。 |
| p.1 #2.3 | 只优化 A 的系统加速 | 同条写明 80% 若是可加时间份额才得到条件数值。 |
| p.1 #2.4 | 只优化 B 的系统加速 | 同条写明 20% 的相同条件；仅资源份额不够。 |
| p.1 表 / p.2 #3.1 | 旧 CPI | `CS4014-oyyko-hw01-root-03`；加权得 1.90。 |
| p.1 表 / p.2 #3.2 | 融合后的 CPI | 分别改动动态条数、融合周期与分支周期。 |
| p.1 表 / p.2 #3.3 | 慢时钟的新版本与旧版总运行时间 | 比较 2.586 与 1.90 个旧周期时间尺度乘原动态条数，旧版更快。 |

与 [同提交 1/HW1.pdf](https://github.com/Oyyko/USTC-Computer-Architecture/blob/2e9d8f6bc223f5fedb9a8a2f95af7c3fd27bc147/1/HW1.pdf) 原 #1 的四组频率/延迟、35% ALU 融合、新分支五拍和周期长倍率 1.2、三个求解完全相同；次版本相应覆盖账链接 `CS4014-oyyko-hw01-root-03`，不另录。真主 `c5a940562ee6346a97dbaa1dc64e7a7c6a0442c9` 的 33,827 条非隔离记录查重；摩尔定律旧解释和更早 CPI 题是局部概念相似，没有以上三组的同条件全解。

## Oyyko 未标学期作业：替代版 HW1（`1/HW1.pdf`，#1–3）

- [也西 CS4014 固定索引](https://github.com/TwinJades/USTC_Study_Materials_Navigation/blob/4772d26e129a0656fe280e37d90239ca7acc7c0d/data/agent/courses/CS4014.json) `intake-CS4014-0cf32ce0b2ac8c13` → [Oyyko 固定题卷](https://github.com/Oyyko/USTC-Computer-Architecture/blob/2e9d8f6bc223f5fedb9a8a2f95af7c3fd27bc147/1/HW1.pdf)。固定版本 `2e9d8f6bc223f5fedb9a8a2f95af7c3fd27bc147`，Git blob `a10eccfd9a187aa2b55c2418a7b9b150f37c1ef9`，88,285 字节、1 物理页，SHA-256 `805485a3b9bd81ffa76826c9541f9b840c7c3f260cb128e0ef63f9d91af01356`。题首未标年份或学期，按学生公开归档、非正式卷标记。逐页渲染确认 #1 的表完整可读，文本层漏字或顺序乱不表示原表缺数。
- 对照同版本的[根题卷](https://github.com/Oyyko/USTC-Computer-Architecture/blob/2e9d8f6bc223f5fedb9a8a2f95af7c3fd27bc147/HW1.pdf)（blob `aa6055f63bc12a1b21c5c71327a4008e13ab0fcc`，SHA-256 `ecc09efa8a66e4128e58bec7aa485ee403782ae133f9c77424ead35bd5b1f4ec`）：两文件不同，但本版 #1 和根版 #3 的真实表和三问完全等价。母记录由根版同批段提供；此处不第二次建题。
- 真主 `c5a940562ee6346a97dbaa1dc64e7a7c6a0442c9` 已核 149 科、33,827 条正常题，与前一基线 `9c701c2dc75b36f4a5780347ead38ddaa31d6b13` 的 CS4014 文件同 blob `ae3f05412d87362faafacda3589d8f7cb40eebe3`，63 条。#2 的两应用时份与并行比例非 2019 春 #2 的加速上限或 Jackie HW01 #2 的加速后反推。#3 服务器负载/停机/待机组合非 Jackie HW01 #3 的实时截止模型或 HW03 的 DRAM 能耗模型。没有主库全同项；本版 #1 仅为上面同批真实重复。
- 固定树没有已核仓库级或逐题再发布许可。仅使用可独立表达的数值、工程条件和自主推导；未打开或采用个人答案、报告、学号命名附件，不转载 PDF、原题措辞、表图或答案，不作为校方标答。

| 本版原位 | 原小问数 | 处理 | 对应条件及答解 |
| --- | ---: | --- | --- |
| p.1 #1.1–1.3 | 3 | 根版 #3 完整同题，见 `CS4014-oyyko-hw01-root-03` | 亲核两表：ALU/Load/Store/Branch 占 35%/25%/15%/25%，各需 1/2/2/3 拍。两卷均为 35% 的 ALU 和各自一条 Load 融合为 1 拍的新指令，分支改为 5 拍，时钟周期为旧的 1.2 倍。旧 CPI $=1.90$。按互不重叠的一对一融合，原 $N$ 条有 $0.1225N$ 对，新指令数 $0.8775N$、总拍 $2.155N$，故新 CPI $862/351$。旧耗时 $1.90N\tau$、新耗时 $2.586N\tau$，于是旧更快。没有将文字层噪声误判缺参数。 |
| p.1 #2.1–2.4 | 4 | 新 `CS4014-oyyko-hw01-alt-02` | 四核不改原题给的局部加速 2 倍。孤立运行分别以 80%、30% 可并行得到 $5/3,20/17$。若 60%/40% 表示可相加的原耗时贡献，仅优化一/二分别整体加速 $25/19,50/47$；如果只是并发时资源需求比例，系统耗时还依赖调度与指标。根版 #2 明给双核、80%/20% 和 40%/99%，不误当镜像。 |
| p.1 #3.1–3.2 | 2 | 新 `CS4014-oyyko-hw01-alt-03` | 原需求为峰值能力 60%，原功率 $0.9NP_{\max}$。30% 待机与 30% 关停只留 40% 容量，等服务量不可行；在活动机全载、理想零关态的功率读数可算 $0.43NP_{\max}$（下降约 52.2%），不是同吞吐节能。降压 30%、降频 50% 的常用固定活动因子纯动态模型给功率比 $0.245$（下降75.5%）；若容量随频率线性则只余50%同样不足，静态/整机以及同服务能耗未给。 |

本片 3 原号／9 原小问：新 2 组，完整同批复用 1 组。根版母题须随正式组合入，替代版只记原位。

### Oyyko 未标年课程归档：根目录 HW5.pdf 原 #1–3

由[也西 CS4014 固定索引](https://github.com/TwinJades/USTC_Study_Materials_Navigation/blob/4772d26e129a0656fe280e37d90239ca7acc7c0d/data/agent/courses/CS4014.json) 条目 `intake-CS4014-0cf32ce0b2ac8c13` 到 [Oyyko 的固定根文件](https://github.com/Oyyko/USTC-Computer-Architecture/blob/2e9d8f6bc223f5fedb9a8a2f95af7c3fd27bc147/HW5.pdf)；提交 `2e9d8f6bc223f5fedb9a8a2f95af7c3fd27bc147`，Git blob `75915baa7ebbb48a50a3c0aa27b1d53dd797a685`，75008 字节、单一物理 p.1、SHA-256 `20323c12fa620fde91af0f21fd0bf64ac6ee038ce21259e6b0b9fb641591359a`。根文件未标学年、学期与考试类型，亦没有嵌图。公开可读不等于分发许可。仅对独立可答的课程数学和架构模型作独立中文重述，不转存源文件、图、原题措辞、报告或学生答案。

前两组逐位实核 [JackieZ 2023 春 HW04 固定题 PDF](https://github.com/JackieZ1412/USTC-ComputerArchitecture-2023Spring/blob/17bdb7f79ce19faa89c9a80ab2e4d03d80c36104/homework/hw04.pdf) 物理 p.2 原 #3/#4，非同一 blob，但条件与所求等价；该文件 SHA-256 `6042b5ae82de68e66e28bcb8987fd741b87f80d30dde825bad4854f8cbcb4321`。查真远端主 `c5a940562ee6346a97dbaa1dc64e7a7c6a0442c9` 全部正常问答，并对集成候选 `633dd31f811ade28bf5f5c6ab1e1ddfc36a316b6` 单独核 CS4014 新增 HW1 记录，不宣称候选已发布。旧 `011145-tb-881` 为五级标量反求次数，`011145-tb-854` 等为分类，均不能覆盖 #3。

三原组、八个可区分的目标：#1(a,b) 两、#2 一、#3 三张时空加两相对速度；仅 #3 新建一条，#1/#2 在下表完整专用。

| 原位置 | 明确目标 | 实际覆盖 |
| --- | --- | --- |
| p.1 #1(a) | 只有条件分支使用目标缓冲，求 CPI | 复用 `CS4014-hw-2023s-04-03`。基本 1、条件分支份额 0.15、目标命中率 0.9、准确率 0.9、未中罚 3、误判罚 4。若正确率是命中后的条件率，平均每条分支罚 $0.1(3)+0.9(0.1)(4)=0.66$，CPI 为 $1+0.15(0.66)=1.099$。若给的是全部分支的边际正确率，互斥罚法下命中且误判份额 $x$ 只知 $0\le x\le0.1$，CPI 在 $[1.045,1.105]$，不暗作独立。 |
| p.1 #1(b) | 对比每个分支固定罚两拍 | 同一旧解给固定 CPI 为 $1+0.15(2)=1.30$。同时钟、同动态指令数时，通常条件读法下目标缓冲为原固定做法的约 $1.183$ 倍；边际率互斥范围也整体比 $1.30$ 小。 |
| p.1 #2 | 含目标指令的缓冲如何影响无条件跳转 CPI | 复用 `CS4014-hw-2023s-04-04`。无条件跳转 5%、基础 1、旧 CPI 1.1，反推旧每跳平均加 $0.1/0.05=2$ 拍。90% 命中且可立即取目标指令时费 0，10% 未命中回旧流程费 2，故新 CPI $1+0.05(0.1\cdot2)=1.01$。若命中和未中实际代价分别是 $h$ 与 $m$，则条件式为 $1+0.05(0.9h+0.1m)$；资料未另给代价。 |
| p.1 #3 | 标量/四路超标量/VLIW 的时空排程、两个相对加速 | 新 `CS4014-oyyko-hw05-root-03`。三段各一拍，按 12 条标量或 3 个四操作组，三表完整；理想全宽无停顿时 14/5/5 拍及两比 2.8，实际实现另需宽度、依赖与编组参数。 |

## Oyyko 替代题卷 `1/HW5.pdf`（页眉 Homework 6；教材 3.18–3.19）

- [也西 CS4014 固定索引](https://github.com/TwinJades/USTC_Study_Materials_Navigation/blob/4772d26e129a0656fe280e37d90239ca7acc7c0d/data/agent/courses/CS4014.json) `intake-CS4014-0cf32ce0b2ac8c13` → [Oyyko 固定题页](https://github.com/Oyyko/USTC-Computer-Architecture/blob/2e9d8f6bc223f5fedb9a8a2f95af7c3fd27bc147/1/HW5.pdf)，Git blob `3bbd606a3020d0a0334d38d4bababf983c89b96e`，223,468 字节，1 物理页，SHA-256 `bbe8591f36010c73353c89357cff270af4995a6cfff7f01731fd343a071a7372`。文件名 HW5、实际页眉 Homework 6，分别保留，不据此推断年份或混入根 HW6。两个嵌图完整可视，为教材 3.18 和 3.19(a)(b)。
- Hennessy 与 Patterson, *Computer Architecture: A Quantitative Approach*, 5e，[章节 DOI](https://doi.org/10.1016/B978-0-12-383872-8.00004-5)；[同版作者正文 §3.9，印 p.206／物理 p.235](https://www.cse.iitd.ac.in/~rijurekha/col216_2025/quantitative_approach.pdf#page=235) 明确目标指令在折合命中时接替跳转本身。只核对正文定义和必要源题条件，不打开教材解册或任何个人答案；没找到题文/题图重发许可证，仅作独立重述与数学推导。
- 真主 `c5a940562ee6346a97dbaa1dc64e7a7c6a0442c9`，CS4014 真题文件 blob `ae3f05412d87362faafacda3589d8f7cb40eebe3`。跨科正常题扫 branch folding/命中率阈值，无同一计槽和收益问题。Jackie HW04 #3 已完全给同号3.18的计算；#4 只给 0 额外停顿而不减原跳转槽，是 3.19 的局部背景。逐原位只补真正未覆盖的收益和阈值，不将相近题重新入库。

| 原位（物理 p.1） | 处理 | 实际条件和答解对应 |
| --- | --- | --- |
| 第一嵌图，3.18 | 完整专用真旧 `CS4014-hw-2023s-04-03`；说明缩略文字 | 条件分支率 15%，BTB命中率 90%，按命中条件解释的预测准确率 90%，误判和未中额外 4、3 拍。缩略中文图末没有清楚给基础 CPI 的数字，故用共同基础 $c$，现有解的加权得到 $c+0.15(0.9\cdot0.1\cdot4+0.1\cdot3)=c+0.099$，固定两拍为 $c+0.30$，同任务同频加速比 $(c+0.30)/(c+0.099)$。同版英文 3.18（印 p.259）及根 HW5 #1 明定 $c=1$，作为对照得 $1.30/1.099\approx1.183$，不把这项条件说成替代页清楚印出。若准确率仅为总体边际，旧解已经有对应的不确定处理。 |
| 第二嵌图，3.19(a) | 账内完整回答，不另立行；局部共用 `CS4014-hw-2023s-04-04` | 跳转命中预测折合缓冲区时，因存的是目标指令而非只存地址，目标占原发射位置，原跳转本身 0 个发射槽且无额外停顿。若相对仍包含跳转那一拍的原动态指令计数归一，则命中是 $-1$ 拍增量，而不是物理执行负一拍。旧题 0 停顿的设定没有扣这一个槽，故旧 $1.01$ 不是这里真实折合后的同一 CPI。条件分支的 0、2、2 拍条件并未自动给出旧无条件分支的比较基准。 |
| 第二嵌图，3.19(b) | 新 `CS4014-oyyko-hw05-alt-02` | 原无条件跳转份额 5%，示例命中率 90%、未中罚 2 拍。原动态指令数 $N$、基础按原 $N$ 计为 $C_b$，折合按原数的周期率 $C_b+0.05[2(1-h)-h]$，90% 时为 $C_b-0.035$。同命中率、同未中罚但不省槽的BTB是 $C_b+0.010$，所以少 $0.045N$ 拍；$C_b=1$ 时折合加速比 $202/193$。模型中实际发射槽计数为 $0.955N$，所以这个示例每新槽 CPI 为 $193/191$，不是每原指令的 $0.965$。相对共同基础严格盈利的阈值 $h>2/3$；相对同命中率的地址型BTB则 $h>0$；相对旧每跳固定额外 $p$ 拍的基线则 $h>(2-p)/3$。题给90%不是阈值。 |

2 原号／3 原编号或字母位／4 正式作答目标（3.18速度比较、3.19(a)命中开销、(b)收益及阈值）；1 原号真旧专用、1 原子位在账独立完整作答、1 新记录。不重做根 HW6。

### Oyyko 未标年课程归档：HW6 两版 I、II

[也西 CS4014 固定索引](https://github.com/TwinJades/USTC_Study_Materials_Navigation/blob/4772d26e129a0656fe280e37d90239ca7acc7c0d/data/agent/courses/CS4014.json) 条目 `intake-CS4014-0cf32ce0b2ac8c13` 指向 Oyyko 学生归档，取固定提交 `2e9d8f6bc223f5fedb9a8a2f95af7c3fd27bc147`。[根 HW6.pdf](https://github.com/Oyyko/USTC-Computer-Architecture/blob/2e9d8f6bc223f5fedb9a8a2f95af7c3fd27bc147/HW6.pdf) 与 [2/HW6.pdf](https://github.com/Oyyko/USTC-Computer-Architecture/blob/2e9d8f6bc223f5fedb9a8a2f95af7c3fd27bc147/2/HW6.pdf) 从 GitHub 取完整原字节，逐字节相同：188709 B、2物理页，blob `9022264a1259df271696baa5bbf96931f33addb2`，SHA-256 `c24876759042452bb9f5bb5daed105260ca447f7753e7409d40af7b158c53342`。[1/HW6.pdf](https://github.com/Oyyko/USTC-Computer-Architecture/blob/2e9d8f6bc223f5fedb9a8a2f95af7c3fd27bc147/1/HW6.pdf) 为异版：167307 B、1物理页，blob `3526ad9cba6d2b147776aa739694dd5d83219eed`，SHA-256 `933f292d693c127124087a8299e57732d28f2bbf14895a788870a9831eaa38b8`。两实际问题版本的嵌图区都核得 300 个单精度复结果和六个分量数组；仅独立表述事实和解法，不转存原文字图、PDF、学生解、报告或个人字段。

I 根五款与另版四款已全对照，合一新母；II 两款均直接专用真旧。根版 III 从 p.1 到 p.2，另片记录；另版无 III。真主基线 `d553b6a7801fa267250b490f4856a53a148a4b74`，另交叉核已组装的 HW5 候选 `3cb3e1a568e7e7c92062428fe2e6119081fa9d5f`；不把候选当已远端发布。

| 根及 2/ 原位 | 1/ 原位 | 目标 | 覆盖 |
|---|---|---|---|
| p.1 I(1) | p.1 I(1) | 算术强度 | 新母 `CS4014-oyyko-hw06-01`，理想主存四读二写，6 FLOP/24 B。 |
| p.1 I(2) | p.1 I(2) | VMIPS 条带化 | 同母，五条带保留尾44；四读、两写指针按当前长度移动。 |
| p.1 I(3) | p.1 I(3) | 一访存流水且可链接：钟鸣数及含启动周期 | 同母，明确模型及六钟鸣，计入尾条带和启动。 |
| p.1 I(4) | 无独立项 | 再问链接后的含开销周期 | 同母；不支持私改前款为“不链接”。相同条件同答案，另给充分重叠的可行条件例。 |
| p.1 I(5) | p.1 I(4) | 三访存流水与无存储组冲突 | 同母，在一条乘流水的约定下至少四钟鸣，给车队表和另一允许重叠的示例。 |
| p.1 II(1) | p.1 II(1) | 理论单精度峰值 | 完整专用 `CS4014-hw-2023s-05-02`，1.5 GHz、16 个 SIMD ×16 单元，按每拍一次运算即384 GFLOP/s；只有另加每拍一次FMA并按2 FLOP计才为768。 |
| p.1 II(2) | p.1 II(2) | 100 GB/s 能否维持峰值 | 同真旧，算术强度 $I$ 时受 $\min(384,100I)$ GFLOP/s 限制；普通口径的带宽门槛为3.84 FLOP/B，FMA替代口径7.68。没有该 GPU 任务的片外算术强度，带宽只能排除或许可，不能保证实际持续；不用题I不同机器的0.25代入。 |

### Oyyko 根版 HW6／2/ 同卷：原 III（物理 pp.1–2；真旧完整覆盖）

- [也西 CS4014 固定索引](https://github.com/TwinJades/USTC_Study_Materials_Navigation/blob/4772d26e129a0656fe280e37d90239ca7acc7c0d/data/agent/courses/CS4014.json) 的 `intake-CS4014-0cf32ce0b2ac8c13` → Oyyko 固定归档 `2e9d8f6bc223f5fedb9a8a2f95af7c3fd27bc147`： [根 HW6.pdf，物理 p.2](https://github.com/Oyyko/USTC-Computer-Architecture/blob/2e9d8f6bc223f5fedb9a8a2f95af7c3fd27bc147/HW6.pdf#page=2) 与 [2/HW6.pdf](https://github.com/Oyyko/USTC-Computer-Architecture/blob/2e9d8f6bc223f5fedb9a8a2f95af7c3fd27bc147/2/HW6.pdf#page=2) 是同一 Git blob `9022264a1259df271696baa5bbf96931f33addb2`，两页、188,709 字节，SHA-256 `c24876759042452bb9f5bb5daed105260ca447f7753e7409d40af7b158c53342`。第 III 组从物理 p.1 下段起，p.2 继续给利用率、时钟和各问。另版 `1/HW6.pdf` 一页在 II 结束，根本没有第 III 组，应标不适用而非缺题。
- 本组按真主 `d553b6a7801fa267250b490f4856a53a148a4b74`（CS4014 正常题源文件 blob `52e375539d1438501e5bc362d1fdae503b130e07`）核验。`CS4014-exam-2019s-f-06` 的真实题面与答解，对第 III 组的 GPU 设定和三种单独改进都相同。仅据实质双向可解作完整专用；不据此主张两卷来源关系或认定其官方年份。旧记录另问访存数据率，本组不问，不计入新源目标。未读取/保存个人解、附件或题页副本，不将公共归档视为题卷再发布许可。

| 原位 | 本卷要求 | 对应旧解与可直接复核的数值 |
| --- | --- | --- |
| 第 III(1)，p.1 下段至 p.2 | 基线有效单精度吞吐率 | 10 个 SIMD，1.5 GHz，每条 32 个位置由 8 个通道在 4 拍处理，平均有效掩码 80%，指令发射利用因子 0.85。每处理器满额 $32/4=8$ 个位置/拍，有效总位置率 $10\cdot1.5\cdot8\cdot0.8\cdot0.85=81.6$ G位置/s；单精度计算占全部指令 70%，所以按旧证同一“每个有效计算位置计一次浮点操作”的口径得 $81.6\cdot0.70=57.12$ GFLOP/s。20% 加载/存储在源数据中，但不能把 70% 再除以 90%，也不单独加做旧题访存率。 |
| 第 III(2)①，p.2 | 仅将单精度通道从 8 增到 16 | 用旧题相同的稳态估算，32 个位置由 4 拍变为 2 拍，在未给利用率改变或新增瓶颈的条件下，吞吐量增为 $114.24$ GFLOP/s，加速 $2$ 倍。 |
| 第 III(2)②，p.2 | 仅加到 15 个 SIMD，原说明可扩展且其余度量不受影响 | 乘 $15/10=1.5$，得到 $85.68$ GFLOP/s；不是在 16 通道改动上再叠加。 |
| 第 III(2)③，p.2 | 单独加缓存；延迟少 40%，发射利用率由 0.85 增至 0.95 | 延迟改进的作用已反映在发射利用率，将原值单独换为 $0.95$ 即得 $57.12(0.95/0.85)=63.84$ GFLOP/s，独立加速 $19/17\approx1.11765$；不能再乘一次延迟改善因子。 |

本片为 **1 个原组、2 个原小问（第二问拆成三项共4个细目标）、0 条新题行、1 个真实完整专用**。根目录与 2/ 镜像同卷，共计一次。I 和 II 的覆盖与共享 NOTICE 由同批前片提供。

## Oyyko HW4：根／2/ 与 1/ 的逐原位真复用（不增题行）

- [也西 CS4014 固定索引](https://github.com/TwinJades/USTC_Study_Materials_Navigation/blob/4772d26e129a0656fe280e37d90239ca7acc7c0d/data/agent/courses/CS4014.json) `intake-CS4014-0cf32ce0b2ac8c13` → Oyyko 固定版本 `2e9d8f6bc223f5fedb9a8a2f95af7c3fd27bc147`。两个不同的题文件均实际渲染过，文字层缺字不等于原图缺失；不转载 Hennessy/Patterson 原嵌图、排印题文、源汇编或原 PDF，不查附答。
- [根 HW4.pdf](https://github.com/Oyyko/USTC-Computer-Architecture/blob/2e9d8f6bc223f5fedb9a8a2f95af7c3fd27bc147/HW4.pdf) 与 [2/HW4.pdf](https://github.com/Oyyko/USTC-Computer-Architecture/blob/2e9d8f6bc223f5fedb9a8a2f95af7c3fd27bc147/2/HW4.pdf) 字节完全相同，Git blob `94da9bc9acb960cb5889915616eafaacac59e6a9`、157,752 字节、1 页，SHA-256 `5d88fef04fa2520bb7ec6298c344d6ab1030bc00c3794a6ab643207d21ed3d5c`。页底明标 2020 春，只用于此卷，不外推到其他未标题卷。[1/HW4.pdf](https://github.com/Oyyko/USTC-Computer-Architecture/blob/2e9d8f6bc223f5fedb9a8a2f95af7c3fd27bc147/1/HW4.pdf) 是另一个文件，Git blob `e6c751f119de5a55441ef2494fd9a4e278fcfb07`、1,206,736 字节、2 页，SHA-256 `6191589002f7ae603f45f914516d72cf8ad01c662ecfc7a892beb160f0572950`；两页分别嵌 3.14(a)(b) 和 3.15(a)，未见单独学期。
- 既有两题取 [JackieZ 固定 HW04](https://github.com/JackieZ1412/USTC-ComputerArchitecture-2023Spring/blob/17bdb7f79ce19faa89c9a80ab2e4d03d80c36104/homework/hw04.pdf)，原 PDF blob `72f386f6986236137baf6a0b16d2372418018c90`。在真主 `6b2860db742477b8fb76ee09c4551cf15e91d2f9`、CS4014 文件 blob `fd8952063cf9bdf2d93c992153368cb74d7ef397` 上核实两解均非隔离。以下为实义复用，不称与 Jackie 逐字同卷。两独立文件中共三组题面出现、四个原作答单元（3.15(a) 出现两次），归并为两语义组、三独立要求，0 新题行。

| 固定卷原位 | 真复用题 ID | 原要求及实义／字面差异 |
| --- | --- | --- |
| 根／2/ HW4，物理 p.1，Exercise 1＝教材 3.15(a) | `CS4014-hw-2023s-04-02` | DAXPY 九操作循环的首三轮单发射 Tomasulo：整数／浮加／浮乘各一非流水单元，时延 1／10／15、保留站 5／3／2；加载、存储缓冲各 5，无直接旁路，走 CDB。要求逐指令发射、EX、访存、写总线、等待与轮长，真旧 27 行具备这些栏目。其所选约定轮头发射为 3、14、26 拍，分支判定 13、25、36，写存储 33、48、63；若不用原前端供给约定，旧解也说明相应变化。根／2/ 的附表比较助记为 SGTIU，回跳为 BEQZ；另一卷的 DSLTU/BNEZ 不同。按附表表意，都从更新后的 X 指针和上界生成分支标志，依赖与首三轮的回跳结果相同；首三轮均远离恰到上界。若机械按大于／小于读到相等位置，可能有不同终止边界；源只要求核这三轮，不能扩称完整循环边界等价，也不认证该助记/操作数的 ISA 编码。 |
| 1/HW4，物理 p.1，教材 3.14(a)(b) | `CS4014-hw-2023s-04-01` | 100 个双精度元素、步长 8 字节、同九操作及同依赖间隔，单发射、完全旁路、ID 判断且一个分支延迟槽，要求未调度/重排、频率换算及展开无空槽。旧解给 24→16 拍、频率需乘 1.5；依原中文“消除”循环开销之口径最小展开 4，20/4=5 拍每元素；另列仅合并、未全删除控制的最小 3、19/3 拍每元素，未混两读法。此页图为 DSLTU/BNEZ。 |
| 1/HW4，物理 p.2，教材 3.15(a) | `CS4014-hw-2023s-04-02` | 原图停在 (a)，不包含教材 (b)。该图的单发射 Tomasulo、1／10／15、5／3／2、两个缓冲各 5 与首三轮逐指令计时都由旧 27 行表完整覆盖。p.1 循环依赖及跳回表意保留，未见新增时序或原问。 |

**只索引，不列入题源。** [根目录《计算机体系结构作业3.pdf》](https://github.com/Oyyko/USTC-Computer-Architecture/blob/2e9d8f6bc223f5fedb9a8a2f95af7c3fd27bc147/%E8%AE%A1%E7%AE%97%E6%9C%BA%E4%BD%93%E7%B3%BB%E7%BB%93%E6%9E%84%E4%BD%9C%E4%B8%9A3.pdf) 在公开树确有 blob `01ae0a3655b036d9ad30cca55ba5202d6a68629e`、728,859 字节，无同 blob 卷镜像，单一文件历史也不说明资料角色。已核公开题卷 HW3 三镜像均为另一 blob `404f8975f1412e7f7d2c5a64b076b38f8cced56c`、79,816 字节。前者的标题和公开可见性不足以核为只含题面，亦无法排除是学生答卷或混合文件；未开启或下载正文，不纳入题源、题数或许可判断。
