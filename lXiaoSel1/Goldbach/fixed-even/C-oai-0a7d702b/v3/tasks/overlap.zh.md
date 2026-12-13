# V3 拆题查重，2026 年 12 月 12 日

**结论**　按[第 01 份的 4 项](01-单边频率估计.zh.md)、[算术外层 6 项](ratios.zh.md)和[H、R、M、T 各 3 项](slopes.zh.md)的现有纸面表述，合计 22 项中未确认一项被同假设、同结论或更强的现成题直接覆盖。有现成输入需要明确扣除。尤其 3.3 的本原奇偶投影已经有独立题，H2 的列度双计数也有可读源码。把这些输入单拎出来不能再计作新题。

本次是规划阶段的语义查重。没有最终 Lean 题面可供逐字碰撞，不能由此认定首发、可发布或平台验收。没有登录、调用令牌、领题、编译、写探测、预演或提交。只做匿名 GET 和本地检索。

## 1　查了什么

- 纽约时间 13:53:31–13:54:11，取[全状态题库](https://www.goldbach.tech/api/v1/tasks?status=all&limit=200&offset=0) 52 页。各页总数稳定，15 台共 10,244 个不同题号，题面非空，重算 UTF-8 SHA-256 全部吻合，10,241 个不同题面哈希。开放 1,298，已证 7,700，关闭 997，已反驳 249。哥猜台 7,106 题。按题号筛得 Ratios 228 题，其中集中权 43 题，含 li-liu- 的 70 题，KC shift 74 题。分页记录和读取程序保留在本地。
- 另读[公开路线](https://www.goldbach.tech/api/v1/routes) 119 条和[主台目录](https://www.goldbach.tech/api/catalogue-status?view=compact) 7,098 个不同题号，644 条分工状态。主台目录的题号全部见于全站表，后者另有 8 个哥猜 cut 题。两份目录中 exact-density-slow-exceptions 与 fixed-modulus-zero-class-square 的哈希字段不同，未把两个快照当成完全相同版本。此次以包含题面原文的全站表为准。主台 Li–Liu 的 hypothesis-c 和 miss-signed-tail 在该目录显示 working，未据此判断活动人或成果状态。
- 在[公开主仓 3f188efc](https://github.com/CGandGameEngineLearner/goldbach-proofs/tree/3f188efcddb7fa9a5d9a3537268d5eca10d017ca/lean/Conjectures/Goldbach)取未截断的 Goldbach 子树，路径清单 14,587 份 Lean，比此前 27e2eee7 加 151，旧路径未删改。按题库原文、中英文概述、题号、模块名和源码路径筛选，再读最近的定理。对 33 个候选源码复算 Git blob 均符合树记录。22 个主候选和11 个补充候选逐项列完整链接与行号。全文扫描覆盖题面，源码只精读入选部分。没有穷读各证明内部的私有引理、独立 Cuts 子树和未公开草稿。
- 检索程序以本地题面搜索。关键词含 outer function、Herglotz、Poisson integral、Cauchy transform、解析乘子、log⁺、clipping、单边傅里叶、half-line、Plancherel、adaptive residual、antidiagonal、principal pole、Mellin exterior、primitive parity、共同邻居、Zarankiewicz、common prime、KC tuple、rough squarefree、Bernoulli、Gram 对角、稀疏修改、stable rank、partition rank、三向差分、七角、Li–Liu、Liouville、parity model。宽词会命中无关领域。下表按结论而非词面判定。

## 2　C3 的重合点

下表的源码链接均为上述冻结提交的本地副本，远端地址见两份 TSV。

|编号|可复用或接近的题|判定依据|
|---|---|---|
|1.1.1|[Mathlib 圆盘 Poisson 公式](https://github.com/leanprover-community/mathlib4/blob/fc4f59e577feb1a4956671bc04ac18aaaf8cd842/Mathlib/Analysis/Complex/Poisson.lean#L276)|这里要实轴 Cauchy 核在每个 Lebesgue 点的模长收敛，圆盘平均公式不能直接交付。|
|1.1.2、1.2.1|自适应半径 145 行、正规化残差 84 行|原题按导子调 Cauchy 微分半径。新题按实测误差取指数，需正时间支撑的卷积级数和每个整数次幂 $j\ge2$ 的半平面消去。|
|1.2.2 及母题|[L² 等距](https://github.com/leanprover-community/mathlib4/blob/fc4f59e577feb1a4956671bc04ac18aaaf8cd842/Mathlib/Analysis/Fourier/LpSpace.lean#L88)、65 项全频矩、单侧实部|复用 Plancherel 时要换 $2\pi$ 归一。全频平方积分和导子总和的实部下界均不能给只需正时间能量且一致于 $\delta$ 的 $\|a_\delta\|_2^2\le b/\pi$。|
|3.1|最高二次幂层|特定选择权的非目标项预算。新题含双尺度差、所有倍数、随 $\tau$ 衰减及独立于大 $B$ 的零点常数。|
|3.2|诱导特征补偿|旧目标是固定权总费 $1/32$，需另证 $0\le\tau\le L/2$ 两尺度补导子、主特征和 $L^{-3+o(1)}$。|
|3.3|本原奇偶 Möbius 投影|**投影恒等式真重，应作前提**。外层仍需沿 $m+n=jd'$ 的 1.005 次衰减求和，以及 $L/2\le\tau\le L^2$ 上 $N^{-0.495+o(1)}$。|
|3.4|主极点算术|旧题对固定 sinc² 权估计网格误差。此处要 $e^\tau k,2e^\tau k$ 反演，在全段逐点消去导子一的 $-\tfrac12 e^{(\alpha-1)\tau}$。|
|3.5|独立平移反演、锚点盒外|旧题不含全正时间的一阶校正和 $L^2$ 以外的平方积分尾 $L^{O(1)}e^{-4L}$。|
|3.6|实际尾、缩窗 33–44 行、反对角包络|旧截点 $30\log(2q)+60$，总费 $2^{-90}/\eta^2$。代入 $\eta=1/L$ 不趋零。此处是 $B+\log(8\ell)$ 盒外绝对 $L^1$ 小量，需涵盖真实项、模型及校正。|

## 3　C4、C1、C2 与 C5

|编号|邻近题和源码|还要交付什么|
|---|---|---|
|H1–H3|KST 第 30–84 行有列度双计数与凸性。KC 1.15在指定的多对数乘数集上对固定移位做元组平均。|KST 顶层给禁完全二部图的边数上界。H2 需互异有序行的平均下界和 $\binom r2/(hp^r)$ 损失。H1 挑同一余类，H3 扣局部因子不典型的行组。KC 的移位量词和乘数范围不支持上述数据选行。|
|R1–R3|[五次根平方误差](https://www.goldbach.tech/api/v1/tasks/L-goldbach-rough-fifth-square-error)给 $z\#\mathrm{bad}\le N$。Corradi 剔除是 Liouville 换 Möbius，费用 $2h/z$。|须保留标记侧和全单位侧的不同重数、两侧局部不相容事件的 Bernoulli 上界、强制平方的额外 $1/\ell$ 及带符号 Gram 对角误差。仅无权平方剔除不应重出。|
|M1–M3|[LogRank 删除](https://www.goldbach.tech/api/v1/tasks/L-log-rank-survive-deletion)只保证删掉少量坏集后存在一个非邻点。|此处要求抽样避开稀疏修改、删列后的四阶迹估计及随机投影秩界。未见覆盖这三项的正式题。|
|T1–T3|查三向差分、张量分区、碰撞、秩与格点。|需要同类别八角消去、全换角系数及余角合并的 35 倍代价。未发现等价题。张量秩和一般分区秩的名称不足以说明重合。|
|C1|集中权零点窗、已有恒定门槛反验。集中权配对均方预算在题库标 refuted。|避免重出原权窗或把已反驳的均方条件作为输入。V2 的权、负尾和逐偶数符号门槛需另证。|
|C2|指定 S 反驳、例外集、有号尾归约。|这些现成题不应重列。中央压缩的 HS 和及同批 Fu 见证仍容许个别偶数例外。|
|C5|粗半素数均值在倍长区间取平均，首因子反模型使用替代支撑。|前者没有逐点控制，后者没有真实素数支持。均未给出一次除数核 $2B_N+E_N$ 的逐偶数严格余量。|

22 项只是当前三份计划中的候选。没有把近题计为已证子题，也没有把 C1、C2、C5 的开放缺口凑入题量。
