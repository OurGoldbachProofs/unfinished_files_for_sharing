# 从狄利克雷广义黎曼定理到充分大偶数的 $1+1$，还缺哪个估计？

**对象。** 对偶数 $N$，令 $e(x)=\exp(2\pi i x)$，$S_N(t)=\sum_{p\le N}\log p\,e(pt)$，其中 $p$ 遍历素数。由傅里叶正交性，

$$
 R(N):=\sum_{\substack{p+q=N\\p,q\ {\rm prime}}}\log p\,\log q
      =\Re\int_0^1 S_N(t)^2 e(-Nt)\,dt. \tag{1}
$$

左边对有序素数对计数，每一项都严格为正。因此对每个充分大偶数证明 $R(N)>0$，就得到所求的 $1+1$。沿主仓库的圆法路线，**现在只需补一个逐偶数的单侧估计**。下文给出其常数，并把它拆到实际的除数和上。[仓库中的计数恒等式与正性提取](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/0036fd16b98e7dd3b7e709da2a49c3930996fa83/lean/Conjectures/Goldbach/ArcBudgetTransfer.lean#L108)

## 1. 仓库和黎曼定理已经给出多少正余量？

沿用仓库的弧。取 $Q=\lfloor\log_2(N+2)\rfloor^2$，$Q_1=\lfloor N^{1/3}\rfloor$，$H=256Q_1Q$。对整数 $B$ 和实数 $h$，令

$$
 \mathcal A_N(B,h)=[0,1]\cap
 \bigcup_{\substack{1\le q\le B,\ 0\le a\le q\\(a,q)=1}}
 \left[\frac aq-\frac{h}{qN},\,\frac aq+\frac{h}{qN}\right].
$$

主弧为 $\mathcal M_N=\mathcal A_N(Q,Q)$，宽弧为 $\mathcal W_N=\mathcal A_N(Q_1,H)$。充分大时两者嵌套。中间弧为 $\mathcal W_N\setminus\mathcal M_N$，深小弧为 $\mathcal D_N=[0,1]\setminus\mathcal W_N$。把式 (1) 的被积函数在三区的积分实部分别写成 $J_{\rm maj},J_{\rm mid},J_{\rm deep}$。[仓库的精确分区](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/0036fd16b98e7dd3b7e709da2a49c3930996fa83/lean/Conjectures/Goldbach/FrontierThreeZoneSplit.lean#L152)

- **主弧已证。** 对每个充分大偶数有 $J_{\rm maj}\ge N/144$。公开定理的表述是“存在正常数”，源码在证明中明确取了 $1/144$。[主弧下界及其常数](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/0036fd16b98e7dd3b7e709da2a49c3930996fa83/lean/Conjectures/Goldbach/ArcMajorFloor.lean#L5534)
- **中间弧已证。** 对每个固定 $\varepsilon>0$，每个充分大偶数都满足 $J_{\rm mid}\ge-\varepsilon N$。这里用到的是所有狄利克雷 $L$ 函数在临界带内的零点都在 $\Re s=1/2$ 上。普通黎曼定理针对 $\zeta(s)$。此处所需的狄利克雷版本也已有独立核验，仓库的 `New.zeros_on_line` 正好给出这个前提。[黎曼定理核验](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) · [狄利克雷广义黎曼定理独立核验](https://math.mit.edu/~drew/shortgrh/) · [仓库零点定理](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/0036fd16b98e7dd3b7e709da2a49c3930996fa83/lean/Migrated/lsernau/grh-lean/grh_show_term/src/New/Main.lean#L28) · [中间弧定理](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/0036fd16b98e7dd3b7e709da2a49c3930996fa83/lean/Conjectures/Goldbach/FrontierGrhMediumZones.lean#L10440)

## 2. 交给拆题人的主问题

**待证。** 对每个充分大的偶数 $N$，证明

$$
 \boxed{\displaystyle
 J_{\rm deep}(N)=\Re\int_{\mathcal D_N} S_N(t)^2 e(-Nt)\,dt
 \ \ge\ -\frac{N}{288}.} \tag{2}
$$

**为什么够？** 在已证的中间弧估计中取 $\varepsilon=1/576$，则

$$
 R(N)\ge \frac{N}{144}-\frac{N}{576}-\frac{N}{288}
       =\frac{N}{576}>0. \tag{3}
$$

这甚至给出至少 $N/(576\log^2 N)$ 个有序表示。反过来，若某个足够大的偶数漏掉，式 (1) 就强迫 $J_{\rm deep}\le-N/192$。因此要排除的是指定频率 $N$ 上足够大的**负**偏差。$1/288$ 是易于分配的充分预算。更一般地，只要对某个固定 $0<\delta<1/144$ 证明 $J_{\rm deep}\ge-(1/144-\delta)N$，取中间弧误差为 $\delta N/2$ 即可。

把式 (2) 作为假设，式 (3) 就是条件性的 $1+1$。若能无条件证明式 (2)，这里所用的其他输入都已有证明，就能得到无条件的 $1+1$。只在密度一的偶数集上证明式 (2)，结论也只覆盖这个集合。

**仓库已有近题。** 切题 `598fb96fc5c6a885fcb810bb` 要求对**任意** $\varepsilon>0$ 都有 $J_{\rm deep}\ge-\varepsilon N/2$。查询时该题待证、已有人领取。式 (2) 是从已证主弧常数提取的一个固定容许损失。仓库还已证明 $\int_{\mathcal D_N}|S_N(t)|^2\,dt\gg N\log N$，故直接把被积函数取绝对值会失去所需的抵消。估计必须保留复数平方与相位 $e(-Nt)$。[已有切题](https://www.goldbach.tech/api/task?lemma=L-goldbach-cut-598fb96fc5c6a885fcb810bb) · [原转移定理](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/0036fd16b98e7dd3b7e709da2a49c3930996fa83/lean/Conjectures/Goldbach/FrontierGrhGoldbachTransfer.lean#L7) · [深小弧二阶矩下界](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/0036fd16b98e7dd3b7e709da2a49c3930996fa83/lean/Conjectures/Goldbach/DeepArcSecondMomentFloor.lean#L1023)

## 3. 把待证条件落实到六个已有分块

令 $U=\lfloor N^{1/16}\rfloor$。依次以 $U,\lfloor N^{1/4}\rfloor,\lfloor N^{1/3}\rfloor,\lfloor N^{2/3}\rfloor,+\infty$ 为端点，把除数 $a>U$ 分进四个左开右闭区间 $I_1,\dots,I_4$。对 $1\le m\le N$ 定义

$$
 \tau_i(m)=
 \sum_{\substack{a\mid m,\ a\in I_i\\m/a>U}}
   \Lambda(m/a)\!\!\sum_{\substack{d\mid a\\ d>U}}\!\mu(d),\qquad
 T_i(t)=\sum_{m\le N,\ m\ge1}\tau_i(m)e(mt),\qquad
 K_{ij}=\Re\int_{\mathcal D_N}T_i(t)T_j(t)e(-Nt)\,dt .
$$

这里 $\mu$ 为 Möbius 函数，$\Lambda$ 为 von Mangoldt 函数。仓库已把素数权换成 $\Lambda$、再消去 Vaughan 分解中的 Type I 项，两次替换在深小弧上的积分误差都是 $o(N)$。剩余权为 $\sum_i\tau_i$，展开平方得到十块。含第 4 区间的四块 $(1,4),(2,4),(3,4),(4,4)$ 已各有 $o(N)$ 界。因此沿充分大偶数有下列纸面归约。[素数权替换](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/0036fd16b98e7dd3b7e709da2a49c3930996fa83/lean/Conjectures/Goldbach/FrontierDeepMangoldtSwap.lean#L296) · [Type I 消去](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/0036fd16b98e7dd3b7e709da2a49c3930996fa83/lean/Conjectures/Goldbach/FrontierVaughanType1Elimination.lean#L1492) · [十块的定义与系数](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/0036fd16b98e7dd3b7e709da2a49c3930996fa83/lean/Conjectures/Goldbach/FrontierType2MatrixBridge.lean#L3) · [14](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/0036fd16b98e7dd3b7e709da2a49c3930996fa83/lean/Conjectures/Goldbach/FrontierType2B1B4.lean) · [24](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/0036fd16b98e7dd3b7e709da2a49c3930996fa83/lean/Conjectures/Goldbach/FrontierType2B2B4.lean) · [34](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/0036fd16b98e7dd3b7e709da2a49c3930996fa83/lean/Conjectures/Goldbach/FrontierType2B3B4.lean) · [44](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/0036fd16b98e7dd3b7e709da2a49c3930996fa83/lean/Conjectures/Goldbach/FrontierType2B4B4.lean)

$$
 J_{\rm deep}=K_N+o(N),\qquad
 K_N=K_{11}+K_{22}+K_{33}+2K_{12}+2K_{13}+2K_{23}. \tag{4}
$$

**可并行的充分条件。** 证明这六项的**带符号合计** $K_N\ge-N/288$ 就够。取 $|J_{\rm deep}-K_N|\le N/1152$ 以及 $J_{\rm mid}\ge-N/1152$，同样得到 $R(N)\ge N/576$。若按块分题，可以各自证明 $K_{ij}\ge-c_{ij}N$，其中 $c_{ij}\ge0$，最后核对

$$
 c_{11}+c_{22}+c_{33}+2c_{12}+2c_{13}+2c_{23}\le 1/288. \tag{5}
$$

例如每块各取 $c_{ij}=1/2592$ 即可，三个交叉项各计两次。也可先把两块合并保留相互抵消。六块在题库均已有父题，查询时均待证、已有人领取。拆题人可以把局部估计交回对应父题，并报告能承担的 $c_{ij}$。[11](https://www.goldbach.tech/api/task?lemma=L-goldbach-frontier-type2-b1-b1) · [22](https://www.goldbach.tech/api/task?lemma=L-goldbach-frontier-type2-b2-b2) · [33](https://www.goldbach.tech/api/task?lemma=L-goldbach-frontier-type2-b3-b3-parity) · [12](https://www.goldbach.tech/api/task?lemma=L-goldbach-frontier-type2-b1-b2) · [13](https://www.goldbach.tech/api/task?lemma=L-goldbach-frontier-type2-b1-b3) · [23](https://www.goldbach.tech/api/task?lemma=L-goldbach-frontier-type2-b2-b3)

toolkit 的 `sharp_twisted_bound_explicit` 可从狄利克雷 GRH 控制单个带非主特征的素数和。`farey_integral_split` 可把连续被积函数的整周期积分精确拆入 Farey 区间，再沿 $\mathcal D_N$ 的边界截取。要用它们证明式 (5)，还须估计同一偶数 $N$ 上 $T_iT_j e(-Nt)$ 的积分实部。[特征素数和工具](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/blob/65277b9762b4f47c36ada9d645938b8c1e031b70/lean/TwistedPrimeSumGRH/TwistedPrimeSumGRH.lean#L6192) · [Farey 积分分段](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/blob/65277b9762b4f47c36ada9d645938b8c1e031b70/lean/GoldbachCircleToolkit/FareySobolevKit.lean#L876)

## 4. 若从样板的中央粗筛出发，要补什么？

取 $C_N=\{p\text{ 素数}:N/3<p<2N/3,\ P^-(N-p)>N^{1/5}\}$。令 $M=|C_N|$，$B_k$ 为其中 $\Omega(N-p)=k$ 的个数，素因子按重数计。只有 $k=1,2,3,4$，中央双素数计数是 $P=B_1$。定义 $S_z(t)=\sum_{p\in C_N}(-t)^{\Omega(N-p)}$，$\Delta=S_z(1)-8S_z(1/2)$。四箱在 $\Delta$ 中的系数依次为 $3,-1,0,1/2$。仓库已证同一集合的 $B_4\le M/20$，所以

$$
 3P=\Delta+B_2-\tfrac12B_4
 \quad\Longrightarrow\quad
 \boxed{\Delta+B_2>M/40\ \Longrightarrow\ P>0.} \tag{6}
$$

式 (6) 是另一条完整的充分条件，证明它可以直接得到中央窗口里的 $1+1$。该矩下界仍待证。[仓库的四因子上界](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/0036fd16b98e7dd3b7e709da2a49c3930996fa83/lean/Conjectures/Cuts/Task8d07a28158b09287eb165feb.lean#L1671)

还有一条已发表的条件性结论可供比较。Huang–Li 的推论 1 配合 Bombieri–Vinogradov 定理表明，若真实序列 $\Lambda(n)\mu(N-n)$ 对算术级数具有论文所定义的分布水平 $1/2+\delta$，其中 $0<\delta<1/2$ 固定且估计对充分大偶数 $N$ 一致，也能推出 $1+1$。这项反射扭曲的分布估计仍待证明。[Huang–Li 的定义与推论 1，第 4–5 页](https://arxiv.org/pdf/2005.03811)

**核验范围。** 本稿对照了主仓库版本 `0036fd16` 的定理源码、公开题面及 toolkit 版本 `65277b97`。式 (3)–(6) 的推导与有理数预算可逐项复算。式 (2)、式 (5) 所需的分块估计和式 (6) 方框内的前提都是开放条件。本文的固定预算推论尚未整条编译为 Lean 定理。
