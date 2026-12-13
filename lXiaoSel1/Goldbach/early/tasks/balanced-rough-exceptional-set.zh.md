# 平衡粗筛后，哪些偶数的半素数补项仍然过多？

**对象**　固定偶数 $N$。对每个素数 $p\le N-2$ 令 $m=N-p$。用 $P(N)$ 数其中的素数 $m$，用 $Q(N)$ 数其中形如 $m=rq$、$r\le q$ 均为素数且 $r\ge m^{\eta_*}$ 的补项，其中 $\eta_*=1/(1+\mathrm e)$，$\mathrm e=\exp(1)$。两者都按 $p$ 计数，平方 $r=q$ 计一次。取自然对数，并采用半奇异级数归一化
$$
 C_2=\prod_{\ell>2}\left(1-\frac1{(\ell-1)^2}\right),\qquad
 C_N=C_2\prod_{\substack{\ell\mid N\\\ell>2}}\frac{\ell-1}{\ell-2},
 \qquad H_N=\frac{C_N N}{\log^2 N},
$$
其中 $\ell$ 遍历素数。近期要证明的是式 (4) 的例外个数上界。若要得到每个充分大偶数的双素数表示，还须覆盖这些例外。

## 1. 同一批素数补项和半素数补项

由于 $r\ge(rq)^{1/(1+\mathrm e)}$ 等价于 $q\le r^{\mathrm e}$，实际要估计的半素数计数可以直接写成
$$
 Q(N)=\sum_{r\ {\rm prime}}
       \ \sum_{\substack{q\ {\rm prime}\\r\le q\le r^{\mathrm e}\\rq\le N-2}}
       {\bf1}_{\mathbb P}(N-rq).                                      \tag{1}
$$
固定 $N$ 时，每个被计入的 $p$ 唯一确定其补项及有序因子 $r\le q$。记总数 $M=P+Q$，带符号的差 $\Delta=Q-P$。

| 补项 $m$ | 对 $M$ 的贡献 | 对 $\Delta$ 的贡献 | 对 $M-\Delta$ 的贡献 |
|---|---:|---:|---:|
| 素数 | 1 | −1 | 2 |
| 式 (1) 保留的半素数 | 1 | 1 | 0 |

因此 $2P=M-\Delta$ 对每个偶数都严格成立。截点则来自素数定理。记 $u=\log r/\log m$，较小因子从 $m^\eta$ 到 $\sqrt m$ 的半素数主项，相对于素数主项的系数为
$$
 I(\eta)=\int_\eta^{1/2}\frac{du}{u(1-u)}
        =\log\frac{1-\eta}{\eta}.
$$
取 $\eta=\eta_*$ 恰有 $I(\eta_*)=1$。这解释了为什么两类补项的主项能相消，以及为什么式 (1) 必须保留因子范围。

## 2. 逐偶数可用的下界与充分条件

项目已独立复核以下纸面推论。沿用 Guo、Li、Luo、Shen、Yan 预印本及其补充材料的标记筛估计，对每个充分大偶数都有 $M(N)>0.014H_N$。推导从最小素因子至少为 $N^{0.152}$ 的候选出发。以 $H_N$ 为单位，起始下界为 $7.16626001$。按最小因子剔除低于新门槛的候选，损失上界取 $6.601491$，细分标记筛使这笔上界至少减少 $0.141312$。由于 $4\eta_*>1$，余下只须再剔除三因子补项，其损失上界取 $0.690858$。保守舍入并留出 $10^{-4}$ 的余量，有
$$
 7.16626001-6.601491+0.141312-0.690858-0.0001
 =0.01512301>0.014 .
$$
这笔预算用的门槛是 $N^{\eta_*}$。放宽为式 (1) 的 $m^{\eta_*}$ 只会增加候选。[原预印本 §2.1 及补充材料入口](https://arxiv.org/html/2612.04463v1#S2.SS1)

代入 $2P=M-\Delta$ 得到逐偶数的单侧充分条件
$$
 \boxed{\Delta(N)\le 0.013H_N\quad\Longrightarrow\quad
 P(N)>\frac{0.014-0.013}{2}H_N=\frac{H_N}{2000}>0.}                \tag{2}
$$
若 $P(N)=0$，则 $\Delta(N)=M(N)>0.014H_N$。反过来，即使 $\Delta(N)>0.013H_N$，该偶数仍可能有双素数表示。把式 (2) 左侧的上界作为假设，得到条件性的 $1+1$。若能对每个充分大偶数无条件证明这个上界，所得的双素数表示也无条件成立。

## 3. 交给拆题人的主问题

令 $\mathcal N_X=\{N\in[X/2,X]\cap\mathbb N:2\mid N\}$，只把**正偏差超限**的偶数收入
$$
 \mathcal E(X)=\{N\in\mathcal N_X:\Delta(N)>0.013H_N\}.
$$
Matomäki 的引理 3 估计同一目标 $N=p+rq$ 上的乘子加权均方误差。取乘子 $1$ 得到素数补项，取适当区间的素数乘子并从两侧夹住式 (1)，可得如下基准。对每个固定 $A>0$，在至多 $O_A(X/\log^A X)$ 个例外之外，
$$
 P(N)=2H_N+O\!\left(H_N\frac{\log\log X}{\log X}\right),\qquad
 Q(N)=2H_N+O\!\left(H_N\frac{\log\log X}{\log X}\right).          \tag{3}
$$
因而 $|\mathcal E(X)|\ll_A X/\log^A X$。这里 $A$ 先固定，隐含常数和起点均可依赖 $A$。[Matomäki 原文，引理 3](https://users.utu.fi/ksmato/wp-content/uploads/sites/1432/2025/04/Goldbach_k2pl2p1.pdf#page=4)

**待证的幂次改进**　找出固定 $\delta>0$、$C>0$ 和 $X_0$，证明
$$
 \boxed{\forall X\ge X_0,\qquad |\mathcal E(X)|\le C X^{1-\delta}.} \tag{4}
$$
对充分大的 $X$，真正的哥德巴赫漏点集 $\{N\in\mathcal N_X:P(N)=0\}$ 包含于 $\mathcal E(X)$。式 (4) 控制的是这个较大集合。即使式 (4) 得证，要得到逐偶数的 $1+1$，仍可选择证明式 (2) 的前提对所有充分大偶数成立，或在余下的 $\mathcal E(X)$ 上另证 $P(N)\ge1$。

## 4. 两段可并行的估计与同一个误差预算

给出一组可直接验算的参数。固定 $\kappa=27/50000$、$\tau=10^{-5}$、$R=X^{1/2-\kappa}$。把式 (1) 按 $r\le R$ 与 $r>R$ 分成 $Q_{\le R}$、$Q_{>R}$，等号归前段。令
$$
 J=\int_{1/2-\kappa}^{1/2}\frac{du}{u(1-u)}
   =\log\frac{25027}{24973}.
$$
$2JH_N$ 是末段的主项尺度。$R$ 按 $X$ 定义，而原截点按 $m=N-p$ 定义。下表要求证明的是这两个**实际计数**的上界。

| 可独立承接的部分 | 待证的单侧界 | 必须覆盖的偶数 |
|---|---|---|
| A．较小因子 $r\le R$ | $Q_{\le R}(N)-P(N)+2JH_N\le\tau H_N$ | $\mathcal N_X$ 中除至多 $O(X^{1-\delta})$ 个以外的全部偶数，$\delta>0$ 固定 |
| B．两因子接近的末段 $r>R$ | $Q_{>R}(N)\le(8J+\tau)H_N$ | $\mathcal N_X$ 中每个偶数，$X$ 充分大 |

在 A、B 同时适用的 $N$ 上，按同一个 $H_N$ 相加，有
$$
 \frac{\Delta(N)}{H_N}
 =\left(\frac{Q_{\le R}(N)-P(N)}{H_N}+2J\right)
  +\left(\frac{Q_{>R}(N)}{H_N}-2J\right)
 \le 6J+2\tau < 0.01298001 < 0.013.                              \tag{5}
$$
所以 $\mathcal E(X)$ 包含于 A 的例外集。若 B 也只能在幂次大小的例外集外成立，两组例外取并集，式 (4) 取两个节省指数中较小的一个。式 (5) 的数值可用 $w=2\kappa$、$J=2\sum_{j\ge0}w^{2j+1}/(2j+1)$ 复算。取前两项，余项至多 $2w^5/[5(1-w^2)]$，得到 $0.0129600050<6J<0.0129600051$。

**A 的解析切入口。** 取 $Y=X/\log^6 X$，把 $p<Y$ 或 $m<Y$ 的真实候选先以 $O(Y)$ 扣除。对 $r=1$ 或奇素数 $r\nmid N$，记
$$
 T_r(N)=\sum_{a+rb=N}\Lambda(a)\Lambda(b),\quad
 D_r(N)=T_r(N)-\frac{N}{r}\mathfrak S_N(r),\quad
 \mathfrak S_N(1)=2C_N,\quad
 \mathfrak S_N(r)=2C_N\frac{r-1}{r-2}\quad(r>1),
$$
其中 $a,b$ 为正整数，$\Lambda$ 为冯·曼戈尔特函数。令 $\mathcal R_N$ 包含 $1$ 和区间 $[Y^{\eta_*},R]$ 内不整除 $N$ 的奇素数。可单独研究这样一个**充分的均方估计**，对每个固定 $\epsilon>0$ 证明
$$
 \sum_{N\in\mathcal N_X}
 \left(\sum_{r\in\mathcal R_N}|D_r(N)|\right)^2
 \ll_\epsilon X^{5/2+\epsilon}R .                                  \tag{6}
$$
切比雪夫不等式使内和超过 $X/\log^4X$ 的偶数至多有 $O_\epsilon(X^{1-\kappa+\epsilon}\log^8X)$ 个。取 $\epsilon=\kappa/4$，充分大时可取 $\delta=\kappa/2$。这说明式 (6) 中的幂次为何够用。

把式 (6) 接回 A 时，$r=1$ 项给素数补项下界，去除真素数幂的带权损失为 $O(\sqrt X\log^3X)$。其余项用来给 $Q_{\le R}$ 作上界。在保留范围，$\log p=\log X+O(\log\log X)$，$\log q=\log(X/r)+O(\log\log X)$。对 $r$ 的主项作素数部分求和得到系数 $2\int_{\eta_*}^{1/2-\kappa}du/[u(1-u)]=2(1-J)$。用 $Y^{\eta_*}$ 放宽下端只移动 $O(\log\log X/\log X)$ 的指数长度。若 $r\mid N$，实际素数 $p=N-rq$ 只能等于 $r$，这类 $p$ 至多 $O(\log N)$ 个。这样主体上界与 $P(N)$ 下界共用同一例外集。

一种检验式 (6) 的办法是对素数指数和采用 Pintz–Althöfer 的主弧模型，让两个因子的频率分别为 $\alpha$ 和 $r\alpha$。其全导子狄利克雷零点前提可对照已公布的独立核验。已有项目作者稿只把这个方法接到 $r\le2\log X$，并在该范围得到 $O_\epsilon(X^{1/2+\epsilon})$ 个例外。式 (6) 需要把模型误差对**幂次大小的乘子**求和，且保留上式的局部因子。[主弧模型与均方估计，§4.3](https://arxiv.org/html/2610.15559v1#S4.SS3) · [全导子零点定理核验记录](https://math.mit.edu/~drew/grh/)

**B 的解析切入口。** 由 $r>R$ 和 $m\le X$，得 $\log r/\log m>1/2-\kappa$。可尝试对这个末段的素数乘积 $rq$ 用区间限制的分布定理，再对 $N-rq$ 用上界线性筛。在 $H_N$ 单位下，要兑现的系数是 $8$。处理两因子进入同一分段时，每个不同素数的无序乘积计一次，平方另以 $O(\sqrt X)$ 处理。交付时须给出一直覆盖到 $\log r/\log m=1/2$ 的上界，以及足以被 $\tau H_N$ 吸收的余项。[Liu–Park–Song，定理 3.2](https://doi.org/10.1007/s40993-017-0089-3)

## 5. 仓库近题与核验范围

- 主仓库的平方根例外集定理控制 $P(N)=0$ 的偶数个数。由 §3 的集合包含方向，这项上界不能直接用于 $\Delta(N)>0.013H_N$。仓库的中央陈氏筛题则限 $N/4\le p\le3N/4$，最小因子截点为 $N^{1/6}$。引用其中的估计时，须重新对齐式 (1) 的范围。[平方根例外集定理](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/31708a6907acebf2ef6eef7b02c177d6265ca982/lean/Conjectures/Goldbach/LiLiuSquareRootExceptionalSet.lean#L542) · [中央陈氏筛及其因子分段](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/7997)
- 主仓库的反射矩定理在小模数与平方因子层上控制阻尼和，误差预算为 $\pi(<N)/\log\log(N+16)$。本题需要式 (1) 的半素数支撑与 $H_N$ 尺度。toolkit 中的连续 Parseval 恒等式可用于有限三角多项式的系数均方，Ramanujan 和的互素乘法公式可用于检查 $\mathfrak S_N(r)$。应用到无穷平滑素数和时还须支付截断误差。[反射矩的实际声明](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/31708a6907acebf2ef6eef7b02c177d6265ca982/lean/Conjectures/Goldbach/LiouvilleReflectedMoments.lean#L35331) · [连续 Parseval](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/blob/287764794a1e700efcc035d14f5fa21c439feb9f/lean/GoldbachCircleToolkit/ContinuousParsevalTrigKit.lean#L261) · [Ramanujan 和互素乘法](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/blob/287764794a1e700efcc035d14f5fa21c439feb9f/lean/GoldbachCircleToolkit/CoprimeRamanujanExponentialKit.lean#L379)

**核验范围**　2026 年 12 月 4 日核对上述两个固定提交，并按截点、半素数和例外集查主仓库题目目录及命中的公开 PR 与 Discussions，未定位到与式 (4) 完全相同的声明。§2 的总数下界已作项目内独立纸面复核，式 (3) 是已知均方引理在本支撑上的推论。式 (2)、(5) 的常数已用有理数运算复算。另对 $4\le N\le600$ 的全部 299 个偶数，用最小素因子分解和素数对枚举核对了式 (1) 的计数以及 $M-\Delta=2P$。式 (4)、(6) 与表中 A、B 保留为待证任务，尚无本题的 Lean 证书。
