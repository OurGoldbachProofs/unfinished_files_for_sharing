# 从中央粗筛到充分大偶数的 $1+1$｜可分发的拆题稿

2026 年 12 月 3 日（美国东部）　适用对象为解析数论、计算验证和 Lean 证明组。

**目标**　证明存在 $N_0$，使每个偶数 $N\ge N_0$ 都有 $N=p+q$，其中 $p,q$ 为素数。本文给出几套充分条件，完成任意一套即可。配对反射矩路线的主要缺口是 §2 的带符号小弧下界 C。文献中已有明确的条件性 $1+1$，见 §4。要得到无条件结论，必须对每个充分大偶数兑现所选路线的全部输入。

先按[仓库查重表](#existing-tasks)核对归属，再从[可独立交付的小弧子题](#minor-arc-task)入手。使用 Lean 时可直接查[工具与定理签名](#toolkit-inputs)。

| 入口 | 已有结果 | 能推出 $1+1$ 的新增输入 |
|---|---|---|
| 配对反射矩，同一中央区间 | 三因子逐项消去。已有四因子比例上界，A、B 另有纸面推导 | 比例路线证明 $\Delta+B_2>M/40$ 即足够。圆法路线证明 §2 的 C 即足够 |
| 主仓库深小弧 | 狄利克雷 GRH 有独立形式核验。仓库已给出从 GRH 与深小弧下界到双素数的定理 | 对仓库指定的深小弧证明逐偶数单侧估计，见 §3 |
| Huang–Li 的 Möbius 扭曲分布 | 原论文推论 1 用扭曲分布假设推出每个充分大偶数的双素数表示 | 对某个固定 $\theta'>1/2$ 证明 $\mathrm{EH}_\mu(N^{\theta'})$，或采用 §4 的双水平组合 |
| 李嘉旻、刘建亚的谱方法 | 原论文以狄利克雷 GRH 加谱假设推出中央双素数 | 研究假设 S 的范数判据。假设 R 已有公开的形式化反证，见 §4 |

<a id="existing-tasks"></a>

## 仓库里已经有哪些相近题

查重时间为 2026 年 12 月 3 日美国东部晚间。公开题库快照有 5,022 项，其中 1,312 项是固定题、3,710 项是动态切题。逐一核对固定题面哈希后，按粗筛阈值、计数恒等式、阻尼参数、常数和模数范围检索动态题，并逐条筛查 `rough-fifth` 命中的 77 项。另查了主仓库的 Lean 源文件、PR 及 Discussions。下表将“原题”理解为支持集、量词、权重、方向和常数均相符。领取状态只反映查询时点。[主仓库本次查询版本](https://github.com/CGandGameEngineLearner/goldbach-proofs/tree/0036fd16b98e7dd3b7e709da2a49c3930996fa83) · [公开题库](https://www.goldbach.tech/)

| 想拆的估计 | 已有题及其状态 | 对拆题的影响 |
|---|---|---|
| 中央五次根粗筛的总量与奇偶恒等式 | `rough-fifth-mass`、`rough-fifth-bridge` 均已证。总量、三因子和 Liouville 符号和都在 §1 的同一批数上定义。[总量](https://www.goldbach.tech/api/task?lemma=L-goldbach-rough-fifth-mass) · [恒等式](https://www.goldbach.tech/api/task?lemma=L-goldbach-rough-fifth-bridge) | 直接作为后续证明的输入。 |
| 四因子尾 $B_4$ | `cut-8d07a28158b09287eb165feb` 已证 $B_4\le M/20$，允许重复素因子，适用于每个充分大偶数。[冻结题面及证明](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/0036fd16b98e7dd3b7e709da2a49c3930996fa83/lean/Conjectures/Cuts/Task8d07a28158b09287eb165feb.lean) | 比例路线直接代入 $B_4/2\le M/40$。§2 另有以 $G_N$ 为单位的上界，两者的分母不同。 |
| 三因子尾、奇偶偏差、二因子上界 | `rough-fifth-triples`、`rough-fifth-liouville` 和 `cut-8a774267dac296d72df153ce` 均待证、已有人领取。第三题求 $B_2\le11M/20$。[三因子题及切题 PR](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/5805) · [奇偶题讨论](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/5448) · [二因子原题与已有归约](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/7157) | 三因子与奇偶偏差沿用原题号。在 §2 的 $+B_2$ 处使用抵扣需要下界。第三题给的是上界。 |
| 另一种三因子题面 | `cut-cf31ee0035dd0c15996af01a` 要求 $2M\le5L+10P$，`cut-146df0e8a4a6d892f34d6ed5` 要求 $3M\le5L+10P$。均待证、已有人领取。[第一题](https://www.goldbach.tech/api/task?lemma=L-goldbach-cut-cf31ee0035dd0c15996af01a) · [第二题](https://www.goldbach.tech/api/task?lemma=L-goldbach-cut-146df0e8a4a6d892f34d6ed5) | §1 给出 $5L+10P=5M-10B_3$。两题分别就是 $B_3\le3M/10$、$B_3\le M/5$。换符号重新出题会重复。 |
| 阻尼反射矩 | `liouville-reflected-moments` 已核验。`blue-dyadic-rough-damped-margin` 待证，只取 $N=2^k,\ t=1/4$。[反射矩及题面讨论](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8001) · [二幂阻尼原题](https://www.goldbach.tech/api/task?lemma=L-goldbach-blue-dyadic-rough-damped-margin) | §2 的配对矩取 $t=1,1/2$，需覆盖所有充分大偶数并在同一候选集控制误差。§2 给出与已核验矩的尺度比较。 |
| 深小弧的 Type II 估计 | 主仓库已有 §3 的转移定理。`frontier-type2-b2-b2`、`frontier-type2-b3-b3-parity` 两个分块待证、已有人领取。[第一分块](https://www.goldbach.tech/api/task?lemma=L-goldbach-frontier-type2-b2-b2) · [第二分块](https://www.goldbach.tech/api/task?lemma=L-goldbach-frontier-type2-b3-b3-parity) · [相关深小弧切题讨论](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/7259) | 引用既有分块。移用到 §2 的带符号权 $AW$ 时，须给出两套积分的转换。 |
| Huang–Li 与谱假设 | `red-team-a-huang-li-twisted-shadow` 已证，是修改权重的模型。`li-liu-spectral-norm-region` 的全 $L^2$ 范数命题已有反证。`li-liu-hypothesis-s-refutation` 处理指定的 $h$。[扭曲权模型](https://www.goldbach.tech/api/task?lemma=L-goldbach-red-team-a-huang-li-twisted-shadow) · [全空间题及反证](https://www.goldbach.tech/api/task?lemma=L-goldbach-li-liu-spectral-norm-region) · [指定函数题](https://www.goldbach.tech/api/task?lemma=L-goldbach-li-liu-hypothesis-s-refutation) | §4 只研究真实的 $\Lambda(n)\mu(N-n)$，或原作者规定的 Hardy 迹空间上“存在 $h$”的假设 S。 |
| 中央陈氏筛 | §5 的三题已有编号。`central-rough-chen-mass` 与 `blue-central-chen-small-factor-cap` 待证、已有人领取，`blue-central-chen-large-factor-cap` 查询时待证、无人领取。[总量](https://www.goldbach.tech/api/task?lemma=L-goldbach-central-rough-chen-mass) · [小因子](https://www.goldbach.tech/api/task?lemma=L-goldbach-blue-central-chen-small-factor-cap) · [大因子](https://www.goldbach.tech/api/task?lemma=L-goldbach-blue-central-chen-large-factor-cap) | 复用原题及分界，先核对各项归一化。 |

**可以继续拆的一项。** 对 §2 的同一个 $N$、同一对弧及指定的 $W=3U_1-U_2+U_4/2$，本次公开检索未找到与 $R_N+B_2\ge-79G_N/50$ 完全同题的记录。它仍是一项足以推出双素数的研究假设。优先拆其中能单独检验的一段，给出分母范围、使用的算术抵消和该段可承担的损失。只有合计覆盖全小弧才回到父题。未公开草稿不在本次查重范围。

## 1. 先固定究竟在数什么

取 $I_N=(N/3,2N/3)$、$z=N^{1/5}$。记 $P^-(m)$ 为最小素因子，$\Omega(m)$ 按重数计因子。取
$$
 C_N=\{p\in I_N:p\text{ 为素数},\ P^-(N-p)>z\},\quad
 B_k=\#\{p\in C_N:\Omega(N-p)=k\},\quad M=|C_N|,\quad P=B_1.
$$
这里 $P$ 按素数加数 $p$ 计数，$P>0$ 就达到目标。因 $N-p<N$，而 $z^5=N$，只有 $k=1,2,3,4$。同一偶数的所有误差统一折算到
$$
 \mathfrak S(N)=2\prod_{\ell>2}\bigl(1-(\ell-1)^{-2}\bigr)
 \prod_{\substack{\ell\mid N\\\ell>2}}\frac{\ell-1}{\ell-2},
 \qquad G_N=\frac{\mathfrak S(N)N}{3\log^2N}
$$
（乘积取素数，$\log$ 为自然对数）。仓库已证明 $M\gg N/\log^2N$。令 $L=\sum_{p\in C_N}(-1)^{\Omega(N-p)}$，仓库还证明了 $2P=M-L-2B_3$。因此已有两道可以配合使用的题，分别要求 $L\le(2/5-\eta)M$ 与 $B_3\le3M/10$，其中 $0<\eta<2/5$ 固定。两者合起来给出 $P\ge\eta M/2$。查询时这两道题均待证、已有人领取。[总量定理](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/6ad06656270dc2c9752ade9dfa3a2c980b6ab15c/lean/Conjectures/Goldbach/RoughFifthMass.lean) · [恒等式](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/6ad06656270dc2c9752ade9dfa3a2c980b6ab15c/lean/Conjectures/Goldbach/RoughFifthBridge.lean) · [两个待证题面](https://github.com/CGandGameEngineLearner/goldbach-proofs/tree/6ad06656270dc2c9752ade9dfa3a2c980b6ab15c/research/problems/goldbach/routes/rough-fifth-parity/tasks)

## 2. 配对反射矩怎样提取素数

沿用《在同一批反射补数上消去三因子尾》的构造。设 $S_z(t)=\sum_{p\in C_N}(-t)^{\Omega(N-p)}$，取
$$
 \Delta=S_z(1)-8S_z(1/2),\qquad
 \Gamma=-128S_z(1/4)+24S_z(1/2)-S_z(1).
$$

| 每个补数的贡献 | 一因子 | 二因子 | 三因子 | 四因子 |
|---|---:|---:|---:|---:|
| $\Delta$ | $3$ | $-1$ | $0$ | $1/2$ |
| $\Gamma$ | $21$ | $-3$ | $0$ | $0$ |

直接相加得 $3P=\Delta+B_2-B_4/2,\quad21P=\Gamma+3B_2$。包括平方因子的三因子补数也逐项消失。仓库的比例上界可直接代入，$B_4\le M/20$ 给出 $3P\ge\Delta+B_2-M/40$。所以只需对每个充分大偶数证明 $\Delta+B_2>M/40$，就有 $P>0$。严格大于很重要，取等号只能得到 $P\ge0$。附件还给出一个更强的组合，若同时有 $B_4\le37M/1000$ 和 $\Delta\ge M/50$，则 $P\ge B_2/3+M/2000$。其中 $37/1000<1/20$，不能将两个四因子上界混用。

写 $e(x)=\exp(2\pi i x)$，定义
$$
 A(\alpha)=\sum_{\substack{p\in I_N\\p\ {\rm prime}}}e(p\alpha),\qquad
 U_k(\alpha)=\sum_{\substack{x\in I_N\cap\mathbb N\\P^-(x)>z,\ \Omega(x)=k}}e(x\alpha),
 \qquad W=3U_1-U_2+\tfrac12 U_4 .
$$
取 $Q=(\log N)^{1000}$。在单位圆上，以所有既约 $a/q,\ q\le Q$ 为中心、半宽 $Q/N$ 的弧之并为 $\mathfrak M$，余下为 $\mathfrak m$。记 $J_N,R_N$ 分别为 $A(\alpha)W(\alpha)e(-N\alpha)$ 在这两个集合上的积分实部。正交性和 $I_N=N-I_N$ 给出 $\Delta=J_N+R_N$。下列三项是**同一条路线**的验收规格。

| 任务 | 每个充分大偶数要得到的结论 | 当前依据 |
|---|---|---|
| A．四因子上界 | $B_4/2\le149G_N/5000$ | 文末附记用四素因子上界筛推得 $B_4\le(4c_4(5)+o(1))G_N$，常数用有理数复算 |
| B．大弧下界 | $J_N\ge161G_N/100$ | 文末附记逐项处理粗乘积和与奇异级数尾部，所得一致下界严格超过所需常数 |
| C．小弧下界 | $R_N+B_2\ge-79G_N/50$ | 核心开放估计。也可证明较强的 $R_N\ge-79G_N/50$ |

三项合并只需一行
$$
 3P=J_N+(R_N+B_2)-B_4/2
 \ \ge\ (161/100-79/50-149/5000)G_N=G_N/5000>0.
$$
等价地，在 A、B 成立的范围，一个漏掉的偶数必须满足 $R_N+B_2\le-7901G_N/5000$。这给反例搜索规定了方向和幅度。任务 C 可以按有理近似分母分段，保留各段真实相位与符号。用 $B_2$ 抵扣时须给出同一批半素数的独立估计。只在几乎所有偶数上成立的界仍允许漏点。单独从 $J_N+R_N\ge0.03G_N$ 也推不出 $\Delta\ge0.02M$，所以绝对计数路线直接使用 A。

<a id="minor-arc-task"></a>

### 可交给下一位拆题人的小弧子题

可以把半素数抵扣精确移到大弧上。设 $J_2=\Re\int_{\mathfrak M}AU_2 e(-N\alpha)\,d\alpha$。由正交性，$B_2$ 是同一被积函数在**全圆**的积分实部，故

$$
 R_N+B_2
 =\Re\int_{\mathfrak m} A(3U_1+U_4/2)e(-N\alpha)\,d\alpha+J_2 .
$$

文末附记 B 的同一推导取 $W=U_2$，连续系数为 $\log4$。因此 $J_2/G_N\ge(1-e/1000)\log4-o(1)>69/50$ 对充分大偶数成立。于是有一道可独立交付的**充分子题**，证明

$$
 \Re\int_{\mathfrak m} A(3U_1+U_4/2)e(-N\alpha)\,d\alpha
 \ \ge -\frac{74}{25}\,G_N
 \qquad\text{对每个充分大的偶数 }N .
$$

两式合起来给出 $R_N+B_2\ge(-74/25+69/50)G_N=-79G_N/50$。这里用完整正交性结清了半素数项，仍然保留 $3AU_1$ 的逐点素数相关。这是 C 的一种充分分法，两种题面只选其一。

**可单独交出的第一份答卷。** 取 $H=\lfloor\sqrt N\rfloor$，把圆周上的既约分数 $a/q,\ 1\le q\le H$ 排序，按相邻两点中点形成半开单元，端点按同一方向归属。将每个单元与 $\mathfrak m$ 相交。这样 $2^j\le q<2^{j+1}$ 的各组 $E_j$ 互不重叠，合并覆盖整个小弧。先选一组，给出适用于全部充分大偶数的单侧损失 $c_jG_N$，写出使用哪个带符号的算术和、它的估计，以及哪些其他组有望共享这部分抵消。整合时各组须有共同适用范围，且 $\sum_jc_j\le74/25$；分组误差也要先求和再与 $G_N$ 比较。只拆分区间并不提供损失界。

**四因子常数可以独立复算。** 有序对数因子体积写成 $c_4(5)=\frac1{4!}\int_{x_i\ge1/5,\ \sum x_i=1}\prod_i x_i^{-1}\,dx_1dx_2dx_3$。换元 $x_i=(1+t_i)/5$，得到 $\frac5{24}\int_{\sum t_i=1,\ t_i\ge0}\prod_i(1+t_i)^{-1}dt_1dt_2dt_3$。令 $P_h(t)=\sum_{m=0}^h(1-t)^m/2^{m+1}$，则 $0\le(1+t)^{-1}-P_h(t)\le2^{-(h+1)}$。展开四个 $P_h$，逐项用单纯形积分 $\int\prod t_i^{a_i}=\prod a_i!/(3+\sum a_i)!$。取 $h=48$，误差至多 $5/(36\cdot2^{49})$。有理数计算给出
$$
 0.014886346727370<c_4(5)<0.014886346727372,\quad
 0.0367142484<c_4(5)/\log(3/2)<0.0367142485 .
$$
所以 $2c_4(5)<149/5000$ 留有严格余量。文末附记给出 A 中上界筛系数 $4$ 的来源。B 的连续系数为 $3-\log4+c_4(5)/2>1.62114881223$，附记将截断奇异级数的相对损失统一控制在 $e/1000+o(1)$。

**已有反射矩到 C 还差什么。** 主仓库的 $\mathrm{LiouvilleReflectedMoments}$ 控制根据平方因子、子区间和小模数分层的反射和。即使取 $d=1$，它逐项给出的误差预算仍为 $E_N=\pi(<N)/\log\log(N+16)$。在 $N=2^j$ 上，$9E_N/G_N$ 随 $\log N/\log\log N$ 增长。要转入 $C_N$，可以按最小素因子 $r$ 写 $N-p=rm,\ P^-(m)\ge r$，保留 $r\mid m$ 的项，再估计保持原系数和符号的双线性组合。现有误差的数量级，以及新出现的 $N-rm$ 素性，是这一步必须处理的两个问题。[反射矩原定理](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/6ad06656270dc2c9752ade9dfa3a2c980b6ab15c/lean/Conjectures/Goldbach/LiouvilleReflectedMoments.lean)

## 3. 黎曼定理可以在哪些地方接入

普通 RH 的正式命题采用 Mathlib 的 ζ 函数定义。Lean FRO 与 Mathlib Initiative 已发布联合核验。狄利克雷 $L$ 函数另有独立核验，覆盖每个模数的全部特征，并有“$\Re s>1/2$ 无零点、排除主特征在 $s=1$ 的点”这一版本。Sutherland 的记录还包括从 RH 推出的 Schoenfeld 显式界 $|\psi(x)-x|<\sqrt{x}\log^2(x)/(8\pi)$，适用 $x\ge73.2$。因此拆题时可直接援引这些已核数学输入。短版核验用 Lean 4.35。在另一工具链拼接时仍要核对实际导入的命题。[Lean 与 Mathlib 联合声明](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) · [Dirichlet GRH 与显式素数界的独立核验](https://math.mit.edu/~drew/shortgrh/)

**给任务 B 的输入。** 工具包的 $\mathrm{TwistedGRH.sharp\_twisted\_bound\_explicit}$ 控制非主特征 $\chi(n)\Lambda(n)e(n\eta)$ 的部分和。本项目已在 Lean 4.36 核验其 $\eta=0$ 消费端，以及主特征的单独处理。该本地包装保留显式 GRHH 参数。用上述狄利克雷半平面定理可在纸面兑现参数。对既约 $a/q,\ q\le Q,\ |\beta|\le Q/N$，把单位剩余类上的 $e(an/q)$ 展开为特征，再去掉素数幂、分部求和，可得
$$
 A(a/q+\beta)=\frac{\mu(q)}{\varphi(q)}\int_{N/3}^{2N/3}
       \frac{e(\beta u)}{\log u}\,du
   +O\!\left(\sqrt{qN}(1+N|\beta|)\log^2(qN)\right).
$$
特征系数的绝对值和至多 $\sqrt{\varphi(q)}$，主特征系数为 $\mu(q)/\varphi(q)$。取 $N$ 充分大即有 $q<N/3$。总大弧长度 $O(Q^3/N)$，而 $|W|\ll N$，故只替换这个素数因子的积分误差为 $O(\sqrt N\,Q^{9/2}\log^2N)=o(G_N)$。**附记另外处理 $W$ 的粗乘积和及截断奇异级数。** 对 $x=mr$ 的最后一个素因子应用同一公式，此时模数仍为 $q$，实频率变为 $m\beta$，截点则缩为 $N/m$。[特征和源文件](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/blob/b4716680af9967d35c43fd2c4a7c54ee5be62c5a/lean/TwistedPrimeSumGRH/TwistedPrimeSumGRH.lean)

**另一个现成的终点。** 主仓库的 $\mathrm{FrontierGrhGoldbachTransfer}$ 已经把狄利克雷 GRH 与以下单个估计接到双素数结论。这里 $S_N(t)=\sum_{p\le N}\log p\,e(pt)$，$Q_0=\lfloor\log_2(N+2)\rfloor^2$，$Q_1=\lfloor N^{1/3}\rfloor$，$H=256Q_1Q_0$。在 $[0,1]$ 去掉所有 $1\le q\le Q_1,\ 0\le a\le q,\ (a,q)=1,\ |t-a/q|\le H/(qN)$ 的弧，剩下的集合记为 $D_N$。待证为
$$
 \forall\varepsilon>0\ \exists N_0(\varepsilon)\ \forall N\ge N_0(\varepsilon)
 \quad N\text{ 偶}\ \Longrightarrow\
 \Re\int_{D_N}S_N(t)^2e(-Nt)\,dt\ge-\varepsilon N .
$$
仓库已处理两段中间弧。注意这里是复数平方 $S_N^2$，权重为 $\log p$，尺度为 $N$。§2 的 C 使用 $AW$，尺度为 $G_N$。两个积分须分别估计。工具包另有 $\sum_{k=0}^N\Lambda(k)\Lambda(N-k)>4\sqrt N(\log N)^2\Rightarrow N=p+q$ 的末步提取定理，可用于采用 von Mangoldt 权的证明。[深小弧归约及精确定义](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/6ad06656270dc2c9752ade9dfa3a2c980b6ab15c/lean/Conjectures/Goldbach/FrontierGrhGoldbachTransfer.lean) · [素数幂剔除工具](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/blob/b4716680af9967d35c43fd2c4a7c54ee5be62c5a/lean/GoldbachCircleToolkit/PlancherelMellinPrimeKit.lean)

<a id="toolkit-inputs"></a>

### 工具包能接入哪一步

查询时 toolkit 主分支为 `80697a88`。已在本项目做过 Lean 消费端检查的旧版本为 `b4716680`。下表把两者分别固定在源码链接中。新版条目核对到定理签名和证明源码，本文没有重跑该版本的整库构建。[工具包版本对比](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/compare/b4716680af9967d35c43fd2c4a7c54ee5be62c5a...80697a88dd2491f8ef8d46f434b67a2e638abf54)

| 工具及可直接调用的事实 | 如何用于拆题 | 要由拆题人提供的输入 |
|---|---|---|
| `TwistedGRH.sharp_twisted_bound_explicit`。在 GRHH、$16\le X,\ 1\le q\le X,\ \lvert\eta\rvert\le1,\ \chi\ne1$ 下控制单个 $\chi(n)\Lambda(n)e(n\eta)$ 的部分和。[已核版本的源码](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/blob/b4716680af9967d35c43fd2c4a7c54ee5be62c5a/lean/TwistedPrimeSumGRH/TwistedPrimeSumGRH.lean#L6192) | 取 $\eta=0$，与主特征分开，在 §2 的大弧先替换 $A$，再固定其余因子替换 $U_k$ 的最后一个素因子。 | 复原主项、处理重复因子和截断。A、B 的独立推导还给出了只用 Siegel–Walfisz 的版本，见文末附记。 |
| `farey_integral_split`。给定 $Q'\ge2$ 和连续函数，整周期积分精确拆成相邻 Farey 端点间的积分之和。[定理源码](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/blob/b4716680af9967d35c43fd2c4a7c54ee5be62c5a/lean/GoldbachCircleToolkit/FareySobolevKit.lean#L876) | 对 §2 连续的 $AW e(-N\alpha)$ 先拆整个周期，再在每个单元剪去大弧。这能固定小弧分工的边界，避免重复计数。 | 给每组单元真正的带符号下界。剪弧产生的指示函数有跳点，需用区间可加性处理端点。 |
| `ramare_marked_pointwise`、`pan_double_moebius_goldbach_identity`、`pan_divisor_region_split`。前者按标记因子的个数平均。后两条在有限 $\Lambda*\Lambda$ 中精确展开两侧的 Möbius 除数，再按阈值 $D$ 分区。[新版奇偶恒等式模块](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/blob/80697a88dd2491f8ef8d46f434b67a2e638abf54/lean/GoldbachCircleToolkit/RamareParityIdentityKit.lean) | §2 按标记素因子拆粗乘积时，如同一个 $v$ 有 $m\ge1$ 个不同的标记除数，每次取 $1/m$ 才恰好计一次。§4 的 Pan 路线可精确分出“两个除数都大于 $D$”的余项。 | 标记数为零的补数另计。平方的 $\Omega$ 仍按重数计。大除数余项须对真实 Möbius 系数证明抵消。 |
| `window_correction_le`、`window_correction_le_sharp`。对 $N\ge4$ 和任意 $\mathcal I\subseteq\{0,\ldots,N\}$，把两侧 von Mangoldt 权换成素数对数权，损失至多 $4\sqrt N\log^2N$，另有更小的显式上界。[新版窗口修正](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/blob/80697a88dd2491f8ef8d46f434b67a2e638abf54/lean/GoldbachCircleToolkit/WindowCorrectionKit.lean) | 取 $\mathcal I=I_N\cap\mathbb N$。只需证明**同一窗口**的 Mangoldt 卷积严格大于该误差，就得到一个中央双素数表示。全区间版本亦有本地已核的 `exists_prime_pair_of_mangoldtConv_gt`。 | 按每个充分大偶数给卷积下界。单素数的 GRH 界和上述有限恒等式只提供这个证明的部分输入。 |

## 4. 两种有文献依据的条件性 $1+1$

**Huang–Li 的单一分布假设。** 设 $u_N(n)=\Lambda(n)\mu(N-n)$。对某个固定 $\theta'>1/2$，若对每个 $A>0$ 有
$$
 \sum_{q\le N^{\theta'}}\ 
 \max_{y<N}\max_{(a,q)=1}
 \left|\sum_{\substack{n\le y\\n\equiv a\pmod q}}u_N(n)
             -\frac1{\varphi(q)}\sum_{n\le y}u_N(n)\right|
 \ll_A N/(\log N)^A ,
$$
一致适用于充分大的偶数 $N$，则原论文推论 1 配合 Bombieri–Vinogradov 给出 $1+1$。其更一般的版本需要同一个 $0<\theta<1$ 上的普通 $\mathrm{EH}(N^\theta\log^{12+\epsilon}N)$ 和扭曲 $\mathrm{EH}_\mu(N^{1-\theta})$。作者还指出证明只用到互素时的 $a=N\bmod q$。可先拆这一移动剩余类的双线性项，逐项保留 $\mu(N-n)$ 和对 $y$ 的一致性。GRH 的普通特征素数界针对 $\Lambda(n)$，未给出这个反射扭曲的分布水平。[Huang–Li 原文，第 4–5 页，推论 1 及随后说明](https://arxiv.org/pdf/2005.03811)

**谱假设 S。** 李嘉旻、刘建亚给出一个不同的条件定理。对每个目标 $N$，模 $N$ 的奇特征提取中央光滑素数相关，并产生一个余项算子 $T_N$。原文在 Dirichlet GRH 加一项谱假设时推出中央双素数。Leiming Fu 的后续工作给出原假设 R 的形式化反证，并把“存在一个可行的 S”归约为在指定偶模数上 $\|T_N\|/\mathfrak S(N)\to0$。可分派的工作是给实际算术核建立分尺度的**带符号**范数界。仅在抽象 Hardy 空间构造一个小范数算子，仍须证明它就是原文由素数生成的 $T_N$。本稿核对了公开声明和原命题，未在本机重跑 Fu 的整套证明。[作者原文](https://mrc.sdu.edu.cn/english/info/1018/1514.htm) · [Fu 的定理、反证和 S 判据](https://github.com/RaymondVoldemortFu/li-liu-spectral-hypotheses-lean/tree/56090686f4dcc16147ea74548d52184b2cfa89cb)

## 5. 仓库中另一套可合并到双素数的陈氏筛任务

这里换用 $J=[N/4,3N/4]$，$H_N=\mathfrak S(N)N/(2\log^2N)=3G_N/2$。计数 $T$ 包含 $p\in J$ 为素数且 $N-p$ 为素数，或为 $rs$ 且 $N^{1/6}<r\le s$ 均为素数。用 $r^4\le N$ 和 $r^4>N$ 将这些半素数分成 $C_s,C_l$，平方只计一次。仓库有三个开放题目要分别证明
$$
 T\ge(99/50)H_N,\qquad C_s\le(5/8)H_N,\qquad C_l\le(13/10)H_N.
$$
若三项成立，则这个窗口的双素数计数 $T-C_s-C_l\ge(11/200)H_N>0$。这里的 $T$ 要求中央区间、指定粗度和常数 $99/50$，一般的全区间陈氏下界没有同时提供这三项。[三个任务的冻结题面](https://github.com/CGandGameEngineLearner/goldbach-proofs/tree/6ad06656270dc2c9752ade9dfa3a2c980b6ab15c/research/problems/goldbach/routes/farey-inverse-sieve/tasks)

## 6. 给拆题人的工作包

| 工作包 | 主责 | 交付标准 |
|---|---|---|
| 原题查重与 A、B 复用 | Gold Task 对照冻结题面。M4 核对复用条件 | 已有题写原编号、领取状态、适用的支持集。形式化 A、B 时分别交格子余项与奇异级数截断的独立导入记录。 |
| C 的分段与损失预算 | M4 按互不重叠的分母段推导，各有一名不同作者交叉检查 | 给出单元端点、分组和覆盖。若各段满足 $R_j\ge-c_jG_N-b_j$，要证明 $\sum_jc_j\le79/50$、$\sum_jb_j\le B_2$。每个半素数最多计入一次抵扣。 |
| 仓库深小弧、扭曲分布、谱 S | M4 各跟一条文献或现有题。Astra 主控决定哪些值得深入 | 写出原题号或定理、已满足的前提和剩下的一项估计。先交一段对真实算术系数有效的推导。 |
| 陈氏中央区间 | 沿用已有三题及其归属，整合者按 §5 检查 | 在同一窗口、同一归一化下组合 $T,C_s,C_l$，给出三个起始点的最大值。 |
| 自查、互查、整合 | 作者 M4 自查，另一名 M4 按冻结目标交叉检查。Gold Team 整合 | 有可行新机制才唤醒推理 Astra。只有关键接口闭合、足以否决整条路线的反例或最终 $1+1$，才交独立 Astra 复核 |

每份答卷写明精确命题和量词、所用原定理及版本、含符号和常数的推导，以及结论可代入上文的哪一式。数值实验同时交脚本和误差方向。准备形式化时再做冻结类型、独立导入和公理核对。

**核验范围。** §2 的两条有限恒等式对所有目标 $N$ 逐项成立，另枚举了 $12\le N\le1200$ 的 595 个偶数，并用有理数核对各箱系数与常数余量。原附件提及的技术附录和源文件未随附件提供。下面是根据标准定理独立重建的 A、B 纸面推导，另有两份 M4 分项检查。其完整 Lean 验证尚待完成。C 及 §3 的深小弧下界均待证。

## 附记　A、B 的纸面推导

两项均使用 §1 的 $I_N,z,\mathfrak S(N),G_N$。下文的 $o(1)$ 只随 $N$ 变化。所用解析输入是素数定理、Siegel–Walfisz、Mertens 公式、乘法大筛及一维上界线性筛。

**共同的连续密度。** 取 $k=1,2,4$。把有序素因子换成测度 $\prod dx_i/\log x_i$，限于 $x_i>z,\ \prod x_i=x\in I_N$，并除以 $k!$。乘积变量的密度是 $f_k(x)=c_k(\log x/\log z)/\log x$，其中
$$
 c_1(v)=1,\qquad
 c_k(v)=\frac1{k!}\int_{\substack{t_i\ge1/v\\\sum t_i=1}}
              \frac{dt_1\cdots dt_{k-1}}{t_1\cdots t_k}\quad(k\ge2).
$$
这由取 $t_i=\log x_i/\log x$ 得出。$c_k$ 在 $5$ 附近单调、有界且连续。$c_2(5)=\log4$，$c_4(5)$ 的有理数区间见 §2。有重复因子的整数总数至多 $\sum_{p>z}N/p^2\ll N/z$，可以将无序计数换成除以 $k!$ 的有序计数，每个这样的整数误差至多一。

**A．从四素因子密度到上界。** 对四个有序素因子取公比 $1+1/\log N$ 的格，保留乘积可与 $I_N$ 相交的格子。格子并集为上覆盖，两端扩张至多一个因子 $(1+1/\log N)^4$。格子数 $O(\log^8N)$。逐坐标用带任意固定对数节省的素数定理，四元组总量除以 $24$ 后为 $X\le(c_4(5)+o(1))N/(3\log N)$。

对 $N-x_1x_2x_3x_4$ 用筛素数 $\ell<z,\ \ell>2,\ \ell\nmid N$。取 $D=N^{1/2}/\log^{120}N$。对这些素数组成的无平方因子模数 $d\le D$，主特征贡献 $X/\varphi(d)$，因为每个输入因子均大于 $z$。在每个格子里把四因子按两两分组，两个序列的长度上界为 $U,V$，有 $UV\asymp N,\ N^{2/5}\ll U,V\ll N^{3/5}$，每个整数的重数至多二。按特征导数 $f\mid d$ 归组时，所有输入对 $d$ 互素，提升只付出 $\sum_{k\le D}1/\varphi(k)\ll\log D$。在 $1<f\le\log^{120}N$ 用 Siegel–Walfisz。其余按 $f\asymp F$ 分块。柯西不等式和原始特征的乘法大筛给出每格每块的余项上界
$$
 \frac{\sqrt{UV}}{F}\sqrt{(U+4F^2)(V+4F^2)}
 \ll \frac NF+N^{4/5}+F\sqrt N .
$$
乘上格子数、导数分块数和提升代价后，余项总和 $\ll N/\log^{30}N$。一维上界筛的 $s=\log D/\log z\to5/2$，上界函数为 $F_{\rm sieve}(s)=2e^\gamma/s$。局部筛积至多 $(1+o(1))e^{-\gamma}\mathfrak S(N)/\log z$，这是将整除 $N$ 的奇素数因子从乘积删除后用 Mertens 公式所得的一致上界。筛得
$$
 B_4\le (4c_4(5)+o(1))G_N,\qquad
 2c_4(5)<0.029772693455<149/5000.
$$
因而对每个充分大偶数有 A。上界筛留下的合数只会使上界变大。[乘法大筛的精确形式](https://kskedlaya.org/ant/chap-largesieve2.html) · [一维线性筛及上界函数](https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/weighted-sieves-with-switching/986429394BA969687D48224E177E2F1C)

**B．在同一个 $N$ 上估计大弧。** 写 $V_k(\beta)=\int_{I_N}e(\beta x)f_k(x)\,dx$。对 $q\le Q=(\log N)^{1000},\ \lvert\beta\rvert\le Q/N$，固定除最后一个素因子以外的乘积 $m$，有 $(m,q)=1$。在最后一素数所在区间用 Siegel–Walfisz，再分部求和，主项系数为 $c_q(am)/\varphi(q)=\mu(q)/\varphi(q)$，这里 $c_q(\cdot)$ 是 Ramanujan 和。相位总变差为 $O(1+Q)$，其余变量的调和质量至多 $O_k((1+\log\log N)^{k-1})$。移去有理相位后，其余素数可逐一用素数定理替换。任意固定对数损失可预先吸收，故
$$
 U_k(a/q+\beta)=\frac{\mu(q)}{\varphi(q)}V_k(\beta)
        +O\!\left(N/\log^{10000}N+N/z\right).
$$
充分大时 $2Q^3<N$，各大弧互不相交，总长度 $O(Q^3/N)$。另一因子的绝对值 $O(N)$，上述替换给积分造成的误差为 $o(G_N)$。函数 $\mathbf1_{I_N}f_k$ 的总变差 $O(1/\log N)$，故 $\lvert V_k(\beta)\rvert\ll\min(N,\lvert\beta\rvert^{-1})/\log N$。把实频率积分扩到全实线，尾部误差 $O(N/(Q\log^2N))$。卷积公式与 $N-I_N=I_N$ 给出连续主项 $(3-\log4+c_4(5)/2+o(1))N/(3\log^2N)$。

最后控制截断奇异级数。设 $a_q=\mu(q)^2c_q(N)/\varphi(q)^2$，则 $\sum_q a_q=\mathfrak S(N)$。当素数 $p\mid N$ 时 $a_p=1/(p-1)$，其余素数上 $a_p=-1/(p-1)^2$。欧拉积给出
$$
 \frac{\sum_q\lvert a_q\rvert}{\mathfrak S(N)}
 \le\prod_{p>2}\Bigl(1+\frac2{p(p-2)}\Bigr)\le e .
$$
最后一步可用奇数 $n\ge3$ 上 $1/(n-2)-1/n$ 的望远镜求和。绝对系数的一阶对数矩除以 $\sum_q\lvert a_q\rvert$ 等于 $\sum_{p\mid N}\log p/p+O(1)\le\log\log N+O(1)$。在 $\log N$ 处分段，较大素因子的贡献至多一。因此所有 $q>Q$ 的相对尾部至多 $e/1000+o(1)$，对含多个小素因子的偶数同样成立。结合连续主项得到
$$
 J_N/G_N\ \ge\ (1-e/1000)(3-\log4+c_4(5)/2)-o(1)>1.616
$$
对所有充分大偶数成立，足以给出 B。A、B 的纸面推导各有 M4 独立检查记录。尚未将两条完整解析证明接入 Lean。C 仍为逐偶数的开放估计。
