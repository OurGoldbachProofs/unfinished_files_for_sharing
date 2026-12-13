# 哥德巴赫红二拆题单 · 题目 1 至 6

2026 年 12 月 5 日。父题为 **L-goldbach-liouville-red2-missed-target**。给定一个没有任何素数加素数表示的偶数，冻结命题要求在同一个偶数上找出一个超限的反射矩窗口。蓝组已证充分大时所有合法窗口都在上界以内。因而，只要红二对每个充分大的假设漏点成立，就得到充分大偶数的 $1+1$。[红二冻结原题](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bc079c289aeb68e72d51cefb41f71dac3a6fd677/research/problems/goldbach/routes/rough-fifth-parity/tasks/L-goldbach-liouville-red2-missed-target.json) · [蓝组定理](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/e6b4efa34a9ef792fc51b7735a47019b8856c593/lean/Conjectures/Goldbach/LiouvilleReflectedMoments.lean#L35331)

**独立 Astra 复核后的结论。** 在每个充分大偶数上，中央粗筛候选总量满足 $M\ge1.08\,\Theta$。结合题 3 的模型上界，原先要求真实三因子余项 $R\le0.001M$ 的一条路线，现在**只需证明 $R\le0.00560M$**。真实余项和逐个偶数的半素数上界仍开放，尚无新的无条件 $1+a$。另已修正题 5 的小模数适用范围。以下仍用同一套题号，经典推论、通过编译的条件式和开放命题分别注明。独立 Astra 六题审查 · 本轮核对记录

| 题号 | 问题 | 难度 / 100 | 复核后最值得交付的子题 |
|---|---|---:|---|
| [题目 1](#q1) | 两类合数的合计怎样留出正余量 | 100 | 1.5 用实际计数圈出可能漏点。至少 28.77% 的候选质量已在可保证正性的区域 |
| [题目 2](#q2) | 半素数的低、中、高段各能占多少 | 85–95 | 低段真实平均约 0.246911，三种旧全称预算已排除。2.5 补上 $1/4$ 薄带，三段内部的逐点上界待证 |
| [题目 3](#q3) | 三个互异因子的真实计数超过模型多少 | 85–90 | 3.4 的实际加权平均约 0.14366。3.5、3.7 给出模型和中央质量纸证，3.6 保留逐点余项 |
| [题目 4](#q4) | 两条 Möbius 有符号估计是否要分别攻 | 原 A 95、B 85 | 4.4 的恒等式表明，题 2 若得到 $B_2\le3M/5$，便能同时完成本题所需的合计上界 |
| [题目 5](#q5) | 固定 $N$ 的真实双线性误差还剩什么 | 85–95 | 收窄 BV 适用范围；5.7 用 Davenport 与 Parseval 剥去两档 Fourier 系数，剩下同一 $N$ 上的有符号内积 |
| [题目 6](#q6) | 假设漏点怎样产生同中心的超限窗口 | 100 | 6.7 用平方核归约到一族合法 Möbius 窗口，6.8 分开候选前缀和足以超限的总余量 |

分数是参考强哥德巴赫猜想为 100 的**主观难度**。已知引理标的是推导或形式化接入难度。题 2 与题 3 的适当逐点估计可共同完成题 1。题 4 可复用题 2 的结果，题 5 支持 2、3、4，题 6 是独立反证路线。各分数不相加。表内 28.77% 和 0.14366 分别是质量份额的渐近下界和比值极限，不是新的 $1+a$ 指数。[前版各命题索引](red2-proposition-index.zh.md)

<a id="q1"></a>

## 题目 1　两类合数合起来能否少于候选总量的九成？（100 分）

固定充分大的偶数 $N$，令 $n=N-p$。用 $C_j$ 表示满足 $N/3<p<2N/3$、$p$ 为素数、$n>1$、最小素因子 $P^-(n)>N^{1/j}$ 的候选。写 $M=\#C_5$，$B_i$ 为其中 $\Omega(n)=i$ 的数目，$\Omega$ 按重数计，$P=B_1$。因 $n<N$，在 $C_5$ 中只可能有一至四个素因子。

**1.1　精确分割与已证输入（接入 5 分）。** 三因子补数有重复素因子的计入 $D_3$。其余按 $n=uvw$、素数 $u<v<w$ 排列，$uv\le N^{5/12}$ 计入 $T_0$，$uv>N^{5/12}$ 计入 $T_h$。逐项有
$$
 P+B_2+B_4+D_3+T_0+T_h=M.
$$
仓库已证 $B_4\le M/20$、$T_0\le M/20$、$D_3=o(M)$。还已证 $M\ge cW_N>0$，其中 $W_N=ND(N)/\log^2 N$，$D(N)=\prod_{\ell\mid N,\,\ell>2}(\ell-1)/(\ell-2)$，积取素数，$c$ 为固定正常数。[四因子定理](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/55e72374e57f7f17b7fd947f481b090706a33344/lean/Conjectures/Cuts/Task8d07a28158b09287eb165feb.lean#L1671) · [小乘积三因子定理](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/493b5e81324800c57fce3a98d21293e1f85d5555/lean/Conjectures/Cuts/Task9a36d10665c8c73aa181120c.lean#L2366) · [非平方自由界](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/3522d472eb32db7bb29f019729cd91656ade0e77/lean/Conjectures/Cuts/Task8abdb25a2b9c6aa06ea8ab0c.lean#L37) · [质量下界](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b301a6be695a57617e46215bc647d2fffd60cf42/lean/Conjectures/Cuts/Task5c514d8d7d64531c61763ac6.lean#L407)

**1.2　只求 $P>0$ 的预算（联合估计 100 分，条件拼接 5 分）。** 若对某个固定 $\eta>0$，在每个充分大假设漏点上证
$$
 B_2+T_h\le(9/10-\eta)M,
$$
就可取 $D_3\le\eta M/2$，推出 $P\ge\eta M/2>0$。这排除了漏点。若输入对所有充分大偶数成立，则这个定量下界也逐点成立。恰好取 $9/10$ 会耗尽由上述两个 $M/20$ 上界留下的余量。

**1.3　可分派的四组条件。** 每行的两题要在同一 $N$ 上成立，四行任选。表中解析输入均待证。最后一行是本轮为“只求正性”增加的方案。

| 二因子条件（题 2） | 大乘积三因子条件（题 3） | 重复项份额 | 在该 $N$ 的结论 |
|---|---|---|---|
| $B_2\le19M/30$（90） | $T_h\le37M/150$（90） | $M/300$ | $P\ge M/60$ |
| $B_2\le11M/20$（95） | $T_h\le33M/100$（85） | $M/300$ | $P\ge M/60$ |
| $B_2\le19M/30$（90） | $T_h\le(1/4-\delta)M$，固定 $\delta>0$（90） | $\delta M/2$ | $P\ge(1/60+\delta/2)M$ |
| $B_2\le3M/5$（约 90–95） | $T_h\le59M/200$（约 85–90） | $M/400$ | $P\ge M/400$ |

前两行沿用联合目标 $B_2+T_h\le22M/25$。最后一行两项之和可以达到 $179M/200$。牺牲部分表示数下界，换来对两个子题重新分配余量的空间。原有六条条件推导 · 本轮条件推导

**1.4　按全部三因子计数的旧版选择。** 记 $B_3=D_3+T_0+T_h$。若分别将 $(B_2,B_3)/M$ 压在 $(11/20,3/10)$、$(19/30,3/10)$、$(11/20,23/60)$ 以内，则由 $B_4\le M/20$ 分别得到 $P/M\ge1/10,1/60,1/60$。二因子条件各为 95、90、95 分，三因子条件各为 90、90、约 85 分。也可只证 $B_2+B_3\le14M/15$（漏点版 100 分）。另一路已知恒等式 $2P=M-L-2B_3$，其中 $L=\sum_{C_5}\lambda(N-p)$。给定 $L\le M/2$ 后，严格的 $B_3<M/4$ 即足以给出正性。各项的解析工作由题 2 至 5 承担。[粗筛桥恒等式](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bc079c289aeb68e72d51cefb41f71dac3a6fd677/lean/Conjectures/Goldbach/RoughFifthBridge.lean)

**1.5　先圈出确实要攻的偶数。** 设 $Z_N=(B_2+T_h)/M$，$\mathcal H_X=\{X<N\le 2X,\ 2\mid N,\ Z_N>179/200\}$。这个集合可以仅用二、三因子补数和候选总数定义。

| 子题 | 可直接交付的命题 | 难度与答案 |
|---|---|---|
| 1.5a | 若 $N\notin\mathcal H_X$ 且 $D_3\le M/400$，则 $P\ge M/400$。反过来，若 $P=0$，必有 $Z_N\ge359/400$ | 10。由 1.1 相减，两条实数推论均已通过本机 Lean |
| 1.5b | 求 $\mathcal H_X$ 外所占的 $M$ 加权份额下界 | 35。由 2.1、3.4 的真实平均及 Markov 不等式，极限下界至少为 **0.2877261** |
| 1.5c | 对 $Z_N\ge359/400$ 区内的每一个假设漏点，排除其存在，或在同一 $N$ 构造题 6 的合法反证窗口 | 100，开放。沿计数路线交 2.5c、3.6，沿窗口路线交 6.7c |

对 1.5b，将 $\rho=\lim\sum(B_2+T_h)/\sum M$ 代入 $\liminf\sum_{N\notin\mathcal H_X}M(N)/\sum M(N)\ge1-\rho/(179/200)$ 即得。分子、分母都在该二进区间的偶数上求和。**28.77% 衡量的是候选质量，并非偶数个数，也不是新的哥猜例外集纪录。** 1.5c 允许使用中央区间以外的双素数表示来排除全局漏点。四条条件恒等式与不等式 · 有理数值包围

<a id="q2"></a>

## 题目 2　半素数按最小因子分开后，各段该给多少？（分段 85–95 分）

写 $N-p=rs$，其中 $r\le s$ 都是素数。数 $Q_L,Q_M,Q_H$ 时保留 $C_5$ 的全部条件，三个范围依次为 $r^3\le N$，$r^3>N$ 且 $r^8<N^3$，以及 $r^8\ge N^3$。三者之和恰等于 $B_2$。低段在 $N>27$ 自动有 $r<s$，因为 $r=s$ 会给 $n\le N^{2/3}<N/3$。高段的工单允许素数平方。[中段冻结工单](https://www.goldbach.tech/api/task?lemma=L-goldbach-cut-5ce05f31975318305a6ac258) · [高段冻结工单](https://www.goldbach.tech/api/task?lemma=L-goldbach-cut-7c5686ed315ecc9eea9db24c) · 已保存的完整题面

**2.1　先检验一项分配能否对所有大偶数成立（平均引理约 55 分，已有本地纸面推导）。** 设 $\omega$ 为 Buchstab 函数。对上述同一分母、三个完整区间，在偶数上有
$$
 \lim_{X\to\infty}
 \frac{\sum_{X<N\le2X,\ 2\mid N}(Q_L(N),Q_M(N),Q_H(N))}
      {\sum_{X<N\le2X,\ 2\mid N}M(N)}
 =\frac{(\log2,\ \log(6/5),\ \log(5/3))}{5\omega(5)}.
$$
这是**计数总和之比**，等价于以 $M(N)$ 加权的平均。三个分量的有理数值包围分别是 **[0.2469112, 0.2469113]、[0.0649461, 0.0649462]、[0.1819651, 0.1819652]**。[Fan，式 (1.3)](https://arxiv.org/html/2306.03347v4#S1.E3) · [Mertens 素数倒数和](https://terrytao.wordpress.com/2013/12/11/mertens-theorems/) · 有理区间与有限复算

**推导。** 把求和改成数有序对 $(p,n)$，其中 $N=p+n$，且 $X<N\le2X$、$n/2<p<2n$。这里 $p,n$ 都在 $[X/3,4X/3]$。粗筛已经排掉偶数 $n$，大素数 $p$ 也为奇数，故这些对全部给偶数 $N$。夹在 $X^\alpha$ 与 $(2X)^\alpha$ 之间的变动因子阈值可从两侧估计，两侧的首项相同。

1. 固定 $n$ 后，素数 $p$ 的允许区间长度为 $Xw(n/X)$，其中 $w(y)=[\min(2-y,2y)-\max(1-y,y/2)]_+$。素数定理给这个区间的计数为 $Xw(n/X)/\log X+o(X/\log X)$，误差对上述 $n$ 一致。几何面积给 $\int w(y)\,dy=1/2$。奇偶指示在每一对 $(p,n)$ 上都等于 1。分母首项为 $5\omega(5)X^2/(2\log^2 X)$，低段分子首项为 $(\log 2)X^2/(2\log^2 X)$。
2. 对固定宏观端点 $bX$，粗数定理 $\Phi(bX,z)=(bX/\log z)(\omega(\log(bX)/\log z)+O(1/\log z))$ 适用于 $z=X^{1/5}$ 及 $(2X)^{1/5}$。故分母中补数的密度首项是 $5\omega(5)/\log X$。这样的 $n$ 只有 $O(X/\log X)$ 个，上一步总误差是 $o(X^2/\log^2 X)$。
3. 若较小因子的对数指数属于 $(a,b]$，对素数 $r$ 加总 $\pi(yX/r)$，再用素数定理与素数倒数的分部求和，得到补数的密度首项 $\frac1{\log X}\int_a^b dt/[t(1-t)]$。低、中段的 $s<r$ 多计量至多 $O(X^{3/4})$。高段到平方根时至多 $O(\pi(\sqrt{2X})^2)=O(X/\log^2X)$。这些都是 $o(X/\log X)$。把这三个区间与分母分别对同一分段线性权 $w$ 求和，公共的面积和尺度抵消，即得上式。把筛限乘以固定常数只使对数指数改变 $O(1/\log X)$，所夹两侧的上述积分取同一极限。
4. 排除错误预算只需一个有理下界。取 $c=71/125$，由指数级数前五项得 $ce^c>1$，于是 $\log z\le cz-1-\log c$ 给出 $\omega(u)=(1+\log(u-1))/u\le c$（$2\le u\le3$）。由 $(u\omega(u))'=\omega(u-1)$ 逐段延拓到 $u=5$。又 $\log2>2(1/3+1/81)=56/81$，故低段极限大于 $1400/5751>73/300$。七位小数可独立重算。设 $f(v)=(1+\log(v-1))/v$，$g(v)=1+\log(4/(v+1))$。将延迟方程积分并换序得 $5\omega(5)=(1+\log2)(1+\log(4/3))+\int_2^3f(v)g(v)\,dv$。区间上 $|(fg)''|<3$，1024 等分的复合中点误差至多 $3/(24\cdot1024^2)$。程序用有理级数从两侧包围每一个对数，再向外舍入。区间算术程序

**2.2　应从全称题单划去的三道题。** 原中、高段分别有待证的 $13M/100$、$26M/100$ 工单。按这两项上限相加，若想使 $B_2/M\le11/20,\ 3/5,\ 19/30$，会依次给低段留下 $4/25,\ 21/100,\ 73/300$。**三者均小于 2.1 的加权平均，因此对每个充分大的 $X$，区间 $(X,2X]$ 里至少有一个偶数超过 $73/300$，也超过另外两个较小的份额。** 对只在假设漏点上要求的版本，2.1 无法判定。中段、高段的两道原工单也没有被这项结果否决。有限枚举在 $N=10^6$ 给 $Q_L/M=2276/8737$。证明使用的是上面的渐近式。样本与计数脚本

**2.3　两套通过平均检验的逐点题（均待证）。** 为题 1 的 $B_2\le3M/5$ 可选下面任意一行。每行保留一条仓库工单，另两道是本地候选。分数是对该不等式单独取证的估计。

| 分配 | 低段 $Q_L/M$ | 中段 $Q_M/M$ | 高段 $Q_H/M$ |
|---|---|---|---|
| 保留中段工单 | $\le27/100$（约 90） | $\le13/100$（约 85） | $\le1/5$（约 90–95） |
| 保留高段工单 | $\le13/50$（约 90–95） | $\le2/25$（约 90） | $\le13/50$（约 85–90） |

两行都恰好合计 $3/5$。每项的额度都高于本段的真实加权平均。要把任意一行用于父题，仍需证明**同一个目标 $N$** 上的三个上界，或者允许三段补偿并直接控制总数。真实素数的余项接到题 5。

**2.4　六片与可消去的边界（接入 5–35 分，主体 85–95 分）。** 平方项、$N^{1/3}<r<N^\alpha$ 的一条薄带以及 $r\ge N^\beta$ 的互异半素数端点各可给 $M/900$。这里可选择固定 $1/3<\alpha<3/8<\beta<1/2$。剩余均取 $r<s$。用 $x=\log r/\log N$，将 $(1/5,1/3]$ 在 $1/4$ 处分开，$[\alpha,3/8)$ 与 $[3/8,\beta)$ 各从中点分开，切点归左。对 $11/20,\ 3/5,\ 19/30$ 三档目标，六片**合计**分别可用 $164/300,\ 179/300,\ 189/300$ 倍 $M$。完整三段的分配已包含边界，只有使用这六个删边分片时才另留 $M/300$。[边界薄带](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/33d5356296412289e9c1a601c6636d5c3541e63a/lean/Conjectures/Cuts/Task1b1d7492874f3d9947e00bc7.lean#L579) · [陈氏切换](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/09857a7485b186bb8109a37c651a96613a3351cb/lean/Conjectures/Goldbach/ChenG3SwitchedUpper.lean#L9886)

更细一步，仓库已证固定 $1/3<a<b<1/2$ 的半素数条带上界为 $((16384/3)\log(b/a)+\epsilon)W_N$。对有限多个内部切点，先用 $M\ge cW_N$，再把每个邻域取得足够窄，便能以任意固定 $\rho M$ 的总成本剥离切点并改用平滑截断（约 35 分）。该仓库定理要求切点严格大于 $1/3$。低段的 $1/4$ 和分界 $1/3$ 由下文 2.5 的大筛推论处理。内部六片交题 5。[已证条带的原始声明](https://www.goldbach.tech/api/task?lemma=L-goldbach-cut-59f2e4c63a7e83617b0a8d0d)

**2.5　低段的两个切点也可以剥掉。** 以下固定偶数上的上筛同样适用于 $1/4$ 与 $1/3$，补上 2.4 中仓库条带定理未覆盖的范围。

| 子题 | 交付的命题 | 难度与答案 |
|---|---|---|
| 2.5a | 对固定 $0<a<b<1/2$，$N^a<r\le N^b$ 内的中央半素数数目 $\ll W_N(\log(b/a)+o_{a,b}(1))$ | 55，经典算术大筛的本地纸面推论。绝对隐常数对端点统一，趋于零的误差允许依赖固定端点 |
| 2.5b | 给定 $\rho_0>0$，在 $1/4,1/3,3/8$ 及有限多个内部切点附近选固定窄带，使同一 $N$ 上所删总量至多 $\rho_0M$ | 25。先选带宽，再统一取足够大的 $N$。删边后按原题保留排序与平方项 |
| 2.5c | 选 2.3 的一整行，对去边后的低、中、高区给出带符号余项，合计加上删边成本后 $\le 3M/5$ | 低 90、中 85–90、高 85–95，均开放。分别交 5.1 的小模数主项与 5.7 的剩余频率。各段分配允许补偿 |

**2.5a 的证明。** 固定素数 $r$，令 $Y=N/r$，写 $N=p+rs$。若 $r\mid N$，则 $p=r$ 与中央条件矛盾。其余情形，$Y/3<s<2Y/3$ 且 $p>N/3$。设 $Q=\lfloor\sqrt Y\rfloor,\ z=Q^{1/16}$，两素数都大于 $z$。在每个素数 $\ell\le z$ 上筛去 $s(N-rs)\equiv0\bmod\ell$ 的 $\nu_\ell$ 个剩余类。$\ell\mid 2rN$ 时 $\nu_\ell=1$，其余时 $\nu_\ell=2$。Montgomery 算术大筛的分子至多 $Y+Q^2$。为估计分母，只取由 $\ell\le z$ 组成的平方自由 $q\le Q$，其权为 $\prod_{\ell\mid q}\nu_\ell/(\ell-\nu_\ell)$。去掉 $q\le Q$ 得 Euler 积 $G=\prod_{\ell\le z}(1-\nu_\ell/\ell)^{-1}$。以这些权除以 $G$ 作概率，$\mathbb E\log q=\sum_{\ell\le z}\nu_\ell\log\ell/\ell\le2\log z+O(1)$，故 $q\le Q$ 至少保留 $G/2$。由 Mertens 乘积和逐素数相除，$G\gg(\log z)^2/D(rN)$，且 $D(rN)\le2D(N)$。于是每行 $\ll YD(N)/\log^2Y$。最后使用 $\log Y\ge(\log N)/2$ 和 $\sum_{N^a<r\le N^b}1/r=\log(b/a)+o(1)$。后式的和取素数，右边没有额外的 $1/\log N$。这个粗上界能支付任意窄带；整段的精确份额仍由 2.5c 负责。[Croot–Elsholtz 定理 1，Montgomery 算术大筛](https://www.math.tugraz.at/~elsholtz/WWW/papers/papers16actamathhungarica.pdf#page=2) · [Mertens 定理](https://terrytao.wordpress.com/2013/12/11/mertens-theorems/) · [仓库既有较窄范围的声明](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bc079c289aeb68e72d51cefb41f71dac3a6fd677/lean/Conjectures/Cuts/Task59f2e4c63a7e83617b0a8d0d.lean#L419)

<a id="q3"></a>

## 题目 3　大乘积三因子的真实计数能否落入预算？（85–90 分）

**3.1　先认清数哪三片。** 对 $n=uvw$、$N^{1/5}<u<v<w$，在下表各区数真实的素数 $N-uvw$，记为 $X_i$。对同区、同样的三个素因子、$(uv,N)=1$、$N/3<uvw<2N/3$，加总 $2C_{\rm twin}D(uvN)/\log(N-uvw)$ 得到局部模型 $H_i$，其中 $C_{\rm twin}=\prod_{\ell>2,\ \ell\ {\rm prime}}(1-1/(\ell-1)^2)$。定义 $\Theta=C_{\rm twin}W_N$。

| 子题 | 范围与下一层切点 | 旧 C 的交付条件 | 评分与已有答案 |
|---|---|---|---|
| 3.1a，旧 C① | $u^4\le N,\ uv\le N^{5/12}$ | $X_1-H_1\le\epsilon M$ | 80。已有 $X_1=T_0\le M/20$，任意精度的余项待证 |
| 3.1b，旧 C② | $u^4\le N,\ N^{5/12}<uv\le\sqrt N$，再切于 $uv=N^{11/24}$ | $X_2-H_2\le\epsilon M$ | 85。排序与端点约 25，真实余项接 3.3 与 5 |
| 3.1c，旧 C③ | $u^4\le N,\ uv>\sqrt N$，再切于 $uv=N^{9/16}$ | $X_3-\tfrac65H_3\le\epsilon M$ | 90。平滑主项约 50，真实余项接 3.3 与 5 |
| 3.1d，旧 C④ | $u^4>N$，再切于 $u=N^{7/24}$ | $X_4-\tfrac65H_4\le\epsilon M$ | 90。计数嵌入约 25，真实余项接 3.3 与 5 |

$\epsilon$ 为任意固定正数，新切点的等号归左。**新路线只用后三个大区**，有 $T_h=X_2+X_3+X_4$。旧 C 仍须把四区、重复因子及主项合起来，交付 $B_3\le3M/10$。[四区原题与模型](red2-abc-classical-lemmas.zh.md) · [小乘积已证计数](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/493b5e81324800c57fce3a98d21293e1f85d5555/lean/Conjectures/Cuts/Task9a36d10665c8c73aa181120c.lean#L2366)

**3.2　模型究竟值多少（积分证书 50 分，显式质量下界 70 分）。** 记 $H_*=H_2+\frac65H_3+\frac65H_4$。对数坐标积分 $I_i=\tfrac23\iint_{\mathcal D_i}dx\,dy/[xy(1-x-y)]$ 的已有整数程序，本次重算给出
$$
 I_2+\tfrac65 I_3+\tfrac65 I_4\le U=\frac{781287553553}{2500000000000}.
$$
3.5 给出 $H_*\le U\Theta+o(M)$ 的纸面证明。用 3.7 的 $M\ge16\Theta/15$，得到 $H_*/M\le0.292982832582375+o(1)$。前引仓库声明中 $c$ 是某个正常数。固定 $16/15$ 和 $27/25$ 的经典下筛推论见 3.7；$127/100$ 是更强的备选假设。整数积分程序 · [线性下筛定理 6](https://arxiv.org/html/2207.09452v6#Thmtheorem6) · [公开提案 #8236](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/8236)

**3.3　六片最后要交什么。** 令 $R=T_h-H_*$。每个新分片交真实计数减原模型的**有符号**余项。将六片相加即可，不要求每片单独达到任意精度。前三行保留前版预算，第四行是复核后得到的放宽。

| 所求上界 | 质量下界 | 允许的模型误差 $H_*-U\Theta$ | 六片真实余项 $R$ 合计 | 状态 |
|---|---|---|---|---|
| $T_h\le33M/100$ | $M\ge16\Theta/15$ | $\le M/200$ | $\le3M/100$ | 真实余项约 85，待证 |
| $T_h\le59M/200$ | $M\ge16\Theta/15$ | $\le M/2000$ | $\le M/1000$ | 约 85–90，待证 |
| $T_h\le37M/150$ | $M\ge127\Theta/100$ | $\le M/20000$ | $\le M/2000$ | 约 90，两项解析输入均待证。强化质量下界的精确常数也待证 |
| $T_h\le59M/200$ | $M\ge27\Theta/25$ | $\le M/50000$ | **$\le7M/1250$** | 3.5、3.7 已给出前两项纸证。余下的真实单边误差约 85–90 |

第三行扣完所列两项误差尚余约 $0.00004185M$，新第四行尚余约 $0.00001424M$。旧工单的 $(1/4-\delta)M$ 版本保留独立用途。四行的条件拼接均由 Lean 核对。真实计数仍需要独立的解析输入。[大乘积原工单](https://www.goldbach.tech/api/task?lemma=L-goldbach-cut-a44fe3d7814ead8dcf4dfb67) · 前三行条件推导 · 新第四行条件推导

**3.4　真实三因子在多大尺度上会出现（60 分，有纸面推导）。** 对 3.1 的原区域 $\mathcal D_i$ 和真实计数 $X_i(N)$，固定二进区间平均给出
$$
\lim_{X\to\infty}\frac{\sum_{X<N\le2X,\ 2\mid N}X_i(N)}{\sum_{X<N\le2X,\ 2\mid N}M(N)}
=\frac{1}{5\omega(5)}\iint_{\mathcal D_i}\frac{dx\,dy}{xy(1-x-y)}
=\frac{3I_i}{2\cdot5\omega(5)}.
$$
这里每个 $u<v<w$ 只数一次，真实三因子没有模型系数 $6/5$。四区的有理向外舍入区间依次为 **[0.0009946, 0.0009947]、[0.0300595, 0.0300596]、[0.0611601, 0.0611603]、[0.0524425, 0.0524427]**。用未舍入数相加得到 $T_h$ 的加权平均 **[0.1436622, 0.1436625]**。再加上题 2 的 $B_2$，得题 1 使用的 **[0.6374846, 0.6374851]**。有理证书及有限核对

推导沿用 2.1 的换序。先取补数的宏观区间 $t_1X<n\le t_2X$，其中 $0<t_1<t_2$ 固定且处于中央补数范围。对 $x=\log u/\log X,\ y=\log v/\log X$ 固定在区域内部时，末素数 $w$ 落在 $(t_1X/(uv),t_2X/(uv)]$。离排序边界固定距离后自动有 $w>v$。素数定理对这些端点一致，因为 $X/(uv)\gg X^{1/3}$ 于可行区域（常数倍端点只改变 $O(1/\log X)$）。再对 $u,v$ 用素数倒数和，得到核 $1/[xy(1-x-y)]$。严格不等号、$X$ 到 $2X$ 的筛限变化和排序只涉及多边形边界的任意小邻域。该处核有界，双素数倒数测度在固定多边形上收敛，可先取极限再把邻域缩到零。重复因子另计入 $D_3$。最后以 2.1 的同一分段线性权 $w(n/X)$ 分部求和，公共几何面积消去。[Fan 式 (1.3)](https://arxiv.org/html/2306.03347v4#S1.E3) · [Mertens 定理](https://terrytao.wordpress.com/2013/12/11/mertens-theorems/)

数值核对先对 $y$ 积分，余下被积函数为 $\log(y_+(1-x-y_-)/(y_-(1-x-y_+)))/[x(1-x)]$。各线性端点段有 $x,y_\pm,1-x-y_\pm\ge1/5$，对数内各线性项斜率的绝对值至多 2。写 $1/[x(1-x)]=1/x+1/(1-x)$，两次求导给被积函数二阶导数的绝对值小于 8000。每段用 1024 个中点、显式余项和有理数对数上下界；同时由独立复核者另算一维积分。可重跑程序

**3.5　固定同一偶数的离散模型上界（55 分，有纸面证明）。** 3.2 的 $H_*\le U\Theta+o(M)$ 成立。固定 $t=uv$ 后，实际可用的 $w$ 落在 $[N/(3t),2N/(3t)]$ 与 $w>v$ 的交集中。其素数数目至多 $(1/3+o(1))N/[t\log(N/t)]$，对 $N/t\gg N^{1/3}$ 一致。另有 $\log(N-tw)=\log N+O(1)$ 及 $D(uvN)/D(N)=1+O(N^{-1/5})$。正项上界可去掉 $(uv,N)=1$，按对应多边形对 $u,v$ 取素数倒数和。乘回 $2C_{\rm twin}$，得到每区 $H_i/\Theta\le I_i+o(1)$。因此 3.2 的有理上界给 $H_*\le U\Theta+o(\Theta)$。由 $M\gg W_N$ 可写为 $o(M)$。3.3 表中任何固定正的**模型误差配额**充分大时都可支付。下文 3.7 给出前两行所需的质量下界；真实余项须用另一个估计。模型及积分证书 · [Mertens 定理](https://terrytao.wordpress.com/2013/12/11/mertens-theorems/)

**3.6　剩余的真实余项怎样派。** 对固定前缀 $t=uv$ 重用 2.5a 的上筛，$D(tN)\ll D(N)$；若 $(t,N)>1$，中央素数 $p$ 会等于 $u$ 或 $v$，充分大时不可能。对 $x,y$ 的有限多条分界取宽 $\varepsilon$ 的邻域，以 $\sum1/(uv)$ 加总，得真实计数 $\ll(\varepsilon+o_\varepsilon(1))W_N$。同样的模型边界由 3.5 的逐行上界控制。于是排序线、$uv=N^{5/12},N^{1/2}$ 和内部切点均可在给定正预算内平滑处理（45 分）。取总预算时先预留边界成本。留下三项独立交付。

| 子题 | 同一个 $N$ 上须证明的内容 | 评分与状态 |
|---|---|---|
| 3.6a | 对所选 3.3 行证明 $M\ge16\Theta/15$ 或 $M\ge127\Theta/100$ | 前一常数约 65，3.7 给出经典定理的纸面推导。后一常数约 85–90，3.7 分出经典范围与开放的额外模数范围 |
| 3.6b | 在 $u\le N^{1/4},\ N^{5/12}<uv\le\sqrt N$ 的去边内部，交付真实计数减 $H_2$ 的单边余项 | 约 85，开放。按 3.1b 两片分别登记小模数主项与 5.7 的有符号余项 |
| 3.6c | 在 $uv>\sqrt N,\ u\le N^{1/4}$ 及 $u>N^{1/4}$ 的去边内部，交付真实计数减相应 $6H_i/5$ 的单边余项 | 约 90，开放。分别交 3.1c、3.1d 的两片；3.6b、c 的总和只须达到选定行的总预算 |

3.4 的约 14.366% 可用来检验全称预算是否过紧。3.6b、c 要求的是特定 $N$ 上两素数 $w$ 和 $N-uvw$ 的同时出现次数；用 3.4 的平均替换这里的次数会改变题目。[真实大乘积原题](https://www.goldbach.tech/api/task?lemma=L-goldbach-cut-a44fe3d7814ead8dcf4dfb67) · [Ford–Maynard 对 Type I、II 输入的要求](https://arxiv.org/abs/2407.14368)

**3.7　同一偶数的中央质量下界和更宽的真实余项预算。** 旧卡 3 提出的常数可以从一般形式的线性下筛逐项取出。对充分大偶数有
$$
 \liminf_{\substack{N\to\infty\\2\mid N}}\frac{M(N)}{\Theta(N)}
 \ \ge\ \frac83\log(3/2)=1.08124028\ldots .
$$
因此固定常数 **$27/25=1.08$** 以及题单原先需要的 **$16/15$** 都成立。这里的 $\Theta=C_{\rm twin}D(N)N/\log^2N$，结论只计算中央粗筛候选总量。[Wu，*Chen’s double sieve*，引理 2.2](https://www.impan.pl/shop/publication/transaction/download/product/82961#page=6) · [原质量题与参数](red2-abc-classical-lemmas.zh.md)

- **局部因子（40 分，已有纸证）。** 取 $z=\lfloor N^{1/5}\rfloor+1$，对 $\ell\nmid2N$ 置 $g(\ell)=1/(\ell-1)$，其余素数不筛。若某个中央素数 $p\mid N$，只能有 $N=2p$，其补数 $p$ 原本就是粗数。对未删素数的逆 Euler 积，Mertens 及收敛的 $O(1/\ell^2)$ 修正给出 Wu 式 (2.3) 所需的共同维数常数；删去 $\ell\mid2N$ 只会减小各段逆积。完整积为 $V(z)=(1+o(1))\,2e^{-\gamma} C_{\rm twin}D(N)/\log z$。大于等于 $z$ 而整除 $N$ 的素数至多五个，统一相对误差 $O(1/z)$。
- **余项和常数（65 分，已有纸证）。** 中央主质量为 $X_0=\operatorname{Li}(2N/3)-\operatorname{Li}(N/3)\sim N/(3\log N)$。对筛中平方自由 $d$，数 $p\equiv N\bmod d$，余类既约。取 $Q=\sqrt N/\log^B N$，最大端点 BV 控制至 $Q$ 的绝对误差和为 $O_A(N/\log^A N)$；严格端点的舍入至多再花 $O(Q)$。Wu 引理中每组一阶权绝对值至多 1。先固定筛参数 $\varepsilon$，所以权的组数固定，维数误差为 $O(\varepsilon+\varepsilon^{-8}e^{K_0}/(\log Q)^{1/3})$，$K_0$ 与 $N$ 无关。取 $N\to\infty$ 后再令 $\varepsilon\downarrow0$。在 $s=\log Q/\log z\to5/2$ 代入 $f(s)=2e^\gamma\log(s-1)/s$ 即得系数。用 $\log(3/2)>2(1/5+1/(3\cdot5^3))>81/200$ 便已足以得到 $27/25$。[Wu 的维数条件及下筛公式](https://www.impan.pl/shop/publication/transaction/download/product/82961#page=6) · [最大端点 BV](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bc079c289aeb68e72d51cefb41f71dac3a6fd677/lean/Migrated/lixiang90/AnalyticNumberTheory-Lean/AnalyticNumberTheory/PrimeDistribution/BombieriVinogradovPrimeCounting.lean#L138)
- **$127/100$ 的下一层（已知范围 50 分，新增范围约 85–90，开放）。** 一个充分条件是相同筛序列在 $Q'=N^{8/15}/\log^B N$ 仍有 $o(\Theta)$ 的下筛加权余项，量词须对中央的移动余类 $N\bmod d$ 一致。按 $d\le\sqrt N/\log^{B'}N$ 与其上的模数拆开。前一段用 BV；后一段是新增任务。这样 $s\to8/3$，系数变为 $(5/2)\log(5/3)=1.27706\ldots>1.27$。第 3.3 行的强常数仍属条件路线。Wu 引理 2.7 中对小剩余类代表的额外假设不能自动用于 $a=N$。[Wu，引理 2.2、2.7](https://www.impan.pl/shop/publication/transaction/download/product/82961#page=6)
- **3.3 第二行可以放宽（代数 10 分，真实余项约 85–90）。** 令 $R=T_h-H_*$。由 $M\ge27\Theta/25$ 和 3.5，有 $H_*\le(25U/27)M+M/50000$（充分大时）。因此原来给 $R$ 的 **$0.001M$** 可放宽到 **$7M/1250=0.00560M$**，仍能得到 $T_h\le59M/200$。验算为 $25U/27+1/50000+7/1250=0.294985760575\ldots<0.295$。这一行改进的是足以合回父题的误差额度，$R$ 本身的逐点上界仍待证。条件 Lean 推导 · 本机编译日志

<a id="q4"></a>

## 题目 4　Möbius 有符号和能否在收紧筛限时抵消？（A 95 分，B 85 分）

定义 $A_N=\sum_{p\in C_6}\mu(N-p)$、$B_N=-\sum_{p\in C_6\setminus C_5}\mu(N-p)$。旧一级题分别要求 $A_N,B_N\le M/6$。服务父题也可只证 $A_N+B_N\le M/3$。由于非平方自由候选至多可取 $M/30$，得到 $L\le11M/30$，再与旧 C 的 $B_3\le3M/10$ 合用，给 $P\ge M/60$。原始条件组合

**4.1　四道旧子题各自的状态。** $F_j,S_j$ 分别数 $C_6,C_6\setminus C_5$ 内平方自由的 $j$ 因子补数，$G_j=F_j-S_j$。$F_{\rm bal}$ 数其中较小因子 $\ge N^{499/1000}$ 的互异半素数。充分大时这些都属于 $C_5$。

| 子题 | 交付的不等式 | 评分与再拆 |
|---|---|---|
| 4.1a，A① | $F_2-F_{\rm bal}-F_3-F_1\le M/12$ | 95。剥离端点约 35，有限分层 15，中央有符号项交 4.2、5 |
| 4.1b，A② | $F_4-F_5\le M/24$ | 80。单题待证 |
| 4.1c，B① | $S_3-S_2\le M/8$ | 85。按最小因子 $s$ 在 $N^{1/6}<s\le N^{11/60}$、$N^{11/60}<s\le N^{1/5}$ 分两片，各保留三因子数减二因子数，两片共用 $M/8$。按 $n=sb$ 唯一重编号约 25，余项交 5 |
| 4.1d，B② | $S_5-S_4\le M/24$ | 70。单题待证，与 A② 合做已有答案 |

**4.2　两次合并后只剩什么（有限恒等式 15 分，逐点估计约 95 分）。** $F_5=S_5$，所以 4.1b 与 4.1d 合起来是 $G_4\le B_4\le M/20$，已被仓库定理覆盖。4.1a 与 4.1c 中的 $S_3-S_2$ 等量异号。令 $Y=G_2-F_{\rm bal}-G_3-P$，精确有
$$
 A_N+B_N=Y+F_{\rm bal}+G_4.
$$
由仓库的陈氏切换与 3.7 的 $M\ge16\Theta/15$，按旧卡 4 得 $F_{\rm bal}\le M/24$，于是只要 **$Y\le29M/120$**。逐项照用旧题时给 $Y$ 的预算只有 $5M/24$。更灵活的一版是选取靠近 $1/2$ 的固定 $\beta$，使 $F_{\ge\beta}\le M/900$，把 $Y$ 中的端点也换成 $F_{\ge\beta}$，这时充分条件是 **$Y_\beta\le127M/450$**。两个 $Y$ 的支撑随端点改变。中央二、三因子之间的逐点比较仍须新估计。[陈氏切换定理](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/09857a7485b186bb8109a37c651a96613a3351cb/lean/Conjectures/Goldbach/ChenG3SwitchedUpper.lean#L9886) · [固定端点推导](red2-abc-classical-lemmas.zh.md) · 预算核验

**4.3　经典引理分工。** 旧版六张卡的编号可以沿用。卡 1 是平方自由层的 Möbius 恒等式（15），卡 2 是带权 Buchstab 重编号（25），卡 3 是带显式常数的中央线性下筛（70），卡 4 是固定端点的陈氏切换（30），卡 5 是最大端点 Bombieri–Vinogradov 与 Abel（60），卡 6 是 Mertens 与四区积分（50）。卡 1、2、4 服务本题，卡 3、5、6 同时服务题 3。每张卡的源声明、参数和参考文献在原卡中。[六张经典引理卡](red2-abc-classical-lemmas.zh.md) · [toolkit 的 Buchstab 接口](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/blob/1958535655a8395b99eabe52f659283f05d7565f/lean/GoldbachCircleToolkit/BuchstabLevelKit.lean#L459)

**4.4　题 2 可以同时支付题 4。** 令 $D_i$ 是 $C_5$ 内有 $i$ 个素因子且有重复的补数个数。平方自由时 Möbius 的符号是 $(-1)^i$，有重复时为零。逐项相加并消去 $P$ 得
$$
 A_N+B_N=-P+(B_2-D_2)-(B_3-D_3)+(B_4-D_4)
        =2(B_2+B_4)-M+D_3-D_2-D_4 .
$$

| 子题 | 可以怎样交付 | 评分与答案 |
|---|---|---|
| 4.4a | 将平方自由分层与 1.1 的精确分割组合成上式 | 15。分层有纸面证明，消元已通过本机 Lean |
| 4.4b | 若题 2 在同一 $N$ 给 $B_2\le3M/5$，则 $A_N+B_N\le M/3$ | 10。已有 $B_4\le M/20,\ D_3=o(M)$，故右边最多 $3M/10+D_3$。取 $D_3\le M/30$ 即得；条件不等式已通过 Lean |
| 4.4c | 若单独攻题 4，可改求 $B_2+B_4\le (2/3-\varepsilon)M$，固定 $\varepsilon>0$ | 约 90，开放。分别计算去边后二因子和四因子主项、保留真实余项之和；由 $D_3=o(M)$ 可得所需上界。也可保持 4.2 的 $Y_\beta$ 路线 |

选取题 2 的 $3/5$ 路线时，原列为 95 分和 85 分的两个独立有符号上界可以从必需任务中划去。若走旧桥，仍须同一个 $N$ 的三因子界。若只取得 $19/30$，当前的 $B_4\le M/20$ 无法用 4.4b 完成拼接。[分层桥](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bc079c289aeb68e72d51cefb41f71dac3a6fd677/lean/Conjectures/Goldbach/RoughFifthBridge.lean) · 条件 Lean 源码

<a id="q5"></a>

## 题目 5　固定偶数的双线性和，还剩哪些移位项？（85–95 分）

**5.1　先确定 BV 能处理的真实支撑。** 先在原整数计数中剥去素数平方及其他已能支付的重复项；对题 4 先做 4.2 的四、五因子消去。取剩下的一至三个互异素因子的一个实际区域 $E$。令 $F_E(n)$ 保留中央端点、实际因子和排序，撤去 $m=N-n$ 为素数的要求。对 $m$ 用 $\Lambda(m)/\log m$ 代替素数指示，每区素数幂误差 $O(\sqrt N\log N)=o(M)$（25 分）。涉及漏点时可以先在原始计数中用 $P=0$；分解后的各个带符号项仍须按原系数相加。

Vaughan 分解取 $U_0=V_0=\lfloor N^{1/16}\rfloor$。小模数 $d\le U_0V_0\le N^{1/8}$；固定前缀 $t$，末素因子 $w$ 应满足 $tw\equiv N\bmod d$，BV 的尺度是 $Y\asymp N/t$。一至三因子给 $Y\gg N^{1/3}$，所以 $d\le\sqrt Y/\log^B Y$ 留有幂次余量。前缀中的素数大于 $d$，故 $(t,d)=1$；若 $(d,N)>1$，非既约类中没有 $w>d$。对两个端点取最大型 BV，再用 Abel 处理 $\log((N-tw)/d)/\log(N-tw)$ 或 $1/\log(N-tw)$ 的有界变差。另一种小模数系数至多 $\sum_{b\mid d}\Lambda(b)=\log d$，可由额外对数节省支付。在 $t\asymp T$ 上用相同上端点 $O(N/T)$ 的最大误差，再对前缀和二进盒求和。固定因子数使前缀倒数和至多为对数幂。逐区的有符号主项和与原模型的精确差额仍须计算（约 65 分）。[toolkit 的 Vaughan 恒等式](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/blob/1958535655a8395b99eabe52f659283f05d7565f/lean/GoldbachCircleToolkit/PrescribedResiduePacketsAC.lean#L422) · [最大端点 BV](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bc079c289aeb68e72d51cefb41f71dac3a6fd677/lean/Migrated/lixiang90/AnalyticNumberTheory-Lean/AnalyticNumberTheory/PrimeDistribution/BombieriVinogradovPrimeCounting.lean#L138) · [Abel](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bc079c289aeb68e72d51cefb41f71dac3a6fd677/lean/Conjectures/Goldbach/AbelTotalVariation.lean#L3)

**复核修正。** 原文把以上参数用于题 4 的所有原始区域。接近平衡的四因子给 $Y\asymp N^{1/4}$，不足以吸收 BV 的对数损失。五因子可有 $Y\asymp N^{1/5}$，连幂次都不足。若单独攻原四、五因子题，可重新取 $U_0=V_0=\lfloor N^{1/32}\rfloor$，在该参数下重新核对每一盒、原系数和余项。以下已审推导服务于先消去四、五因子的路线。独立复核第 5 节

**5.2　把最难的一项写全。** 写 $m=ah$，$a>U_0$，$c(h)=\sum_{b\mid h,\ b>V_0}\Lambda(b)$。在非空的二进盒 $a\asymp A,h\asymp H$ 有 $AH\asymp N$。设 $J_E(a,h)$ 是 $F_E(N-ah)$ 乘上本盒需要的长度和方向限制，取值为 0 或 1。最后一项为
$$
 \sum_a\mu(a)R_a,\qquad R_a=\sum_h \frac{c(h)}{\log(ah)}J_E(a,h).
$$
这个正号来自 $\mu_{>U_0}*\mathbf1*\Lambda_{>V_0}$。由 $\mu*\mathbf1=\mathbf1_{\{1\}}$ 展开即可与 toolkit 的截断系数对齐。按 $\min(a,h)\le N^{1/3}$ 与 $>N^{1/3}$ 分别约 **85、90–95 分**。两段都让 Möbius 权留在 $a$ 上。由于 $c(h)\le\log h$，每项不超过 1，故 $|R_a|\ll H$。这些界也适用于含截断的行。

**5.3　块均值和极小移位可剥去（约 45 分，纸面推导）。** 记 $L=\log N$。从 $a>U_0$ 的整段起按二进划盒，末端裁切通过令支撑在盒外为零处理。每个完整 $a$ 盒再分成 $\lceil L^4\rceil$ 个长度相差至多 1 的整数块 $I$，$n_I=\#I\asymp A/L^4$。置 $\bar R_I=n_I^{-1}\sum_I R_a$。定量 Mertens 定理在两个端点相减给 $|\sum_I\mu(a)|\ll A/L^{12}$，因为 $A\gg N^{1/16}$。乘 $|\bar R_I|\ll H$ 并加总，本盒块均值成本 $\ll AH/L^8$。这只使用了 $\bar R_I$ 的幅度。剩余有精确恒等式
$$
 \sum_{a\in I}\mu(a)(R_a-\bar R_I)=
 \frac1{n_I}\sum_{a<a',\ a,a'\in I}(\mu(a)-\mu(a'))(R_a-R_{a'}).
$$
删除 $s=a'-a\le n_I/L^8$ 的对，本盒再耗 $\ll AH/L^8$。将一对中的第二个对数分母换成 $\log(ah)$ 时，$|\log(a'h)-\log(ah)|\ll L^{-4}$，且 $\log(ah)\asymp L$。乘回 $c(h)$ 后，每个 $h$ 的差 $\ll L^{-5}$，故本盒的归一化总误差 $\ll AH/L^5$。连同至多 $O(L^2)$ 个盒，总成本 $O(N/L^3)=o(M)$。[Murty–Saha，定量 Mertens 估计](https://arxiv.org/pdf/1506.01945#page=4) · 有限求和恒等式复算

**5.4　大公因子与大平方可剥去（约 40 分，纸面推导）。** 取 $Z=L^8$，本盒最大块长记为 $D\asymp A/L^4$。若 $\gcd(a,a')>Z$，必有 $Z<d\le D$ 同时整除 $a,s$。相应对数 $\ll\sum_{d>Z}(2A/d)(D/d)\ll AD/Z$。除以 $n_I\asymp D$、计入行权后，成本 $\ll AH/Z$。若一端被某个素数平方 $v^2$ 整除、且 $v>Z$，这种端点至多 $\sum_{v>Z}2A/v^2\ll A/Z$ 个，配回块内各伙伴后的成本也是 $\ll AH/Z$。这两个结论均适用于任意有界的支撑指示。

**5.5　单端非平方自由的移位（非均衡约 85，均衡约 90）。** 在 $n_I/L^8<s<n_I$、$\gcd(a,a+s)\le Z$ 上，只保留 $J_E(a,h)\ne J_E(a+s,h)$。一端的 $\mu$ 为 0，另一端为 $\pm1$。按零端上满足 $v^2\mid a_{\rm zero}$ 的**最小**素数 $v\le Z$ 唯一分派，并将零端在左和在右分别记录。要估的量是这些项的带符号总和，每项的权为
$$
 \frac{c(h)}{n_I\log(ah)}\,
 [\mu(a)-\mu(a+s)]\,[J_E(a,h)-J_E(a+s,h)].
$$
这给出了可独立搜索的相关式。仍缺同一个 $N$ 上、足够代回原计数的单边上界。

**5.6　两端平方自由且符号相反的移位（非均衡约 85，均衡约 90–95）。** 用与 5.5 相同的权。按 $g=\gcd(a,a+s)=1$ 和 $2\le g\le Z$ 分两题。后者可写 $a=gb,\ a+s=gb'$，此时 $g,b,b'$ 均平方自由且两两互素，$\mu(a)-\mu(a+s)=\mu(g)(\mu(b)-\mu(b'))$。再按 $J_E$ 从 0 到 1 或从 1 到 0 分开，保留两个方向的符号。两端同号的项已由恒等式精确消失。区间入口若因长度方向而变化，计入 $J_E$ 的转变。此前的 Cauchy 路线还可剥掉对角、近距、大公因子（约 40 分），其剩余远距离对在另一变量上。这两种展开可以分别试，余项按各自的分解合回。[早先的二阶矩表达式](red2-merged-recursive-task-sheet.zh.md)

**怎样验收 5.5、5.6。** 给定原始区域与上层预算 $bM$，记 $S_E$ 为 5.1 的小模数主项，$V_{0,E},V_{\pm,E}$ 为上述两类移位的有号和。则实际计数在此展开中是 $S_E+V_{0,E}+V_{\pm,E}+o(M)$。对系数 $\gamma_E$ 的组合，若有模型项还要减去相同模型。交付时须给出足以使原有组合 $\le(b-\xi)M$ 的估计，固定 $\xi>0$ 可吸收 $o(M)$。对要求任意 $\epsilon M$ 的题按给定 $\epsilon$ 配额。两种长度段和两类符号能互相补偿。普通短移位或无权相关估计不能独立付清这里的常数。Ford–Maynard 需要实际 Type I、II 输入。Hooley 型反例的对象是一般筛序列。在本题，$J_E$ 必须保留真实的因子分解和固定反射 $n=N-ah$。[Ford–Maynard](https://arxiv.org/abs/2407.14368) · [Hexagon 的 Hooley 型反例](https://hexagonmath.org/2611.00798v1)

**5.7　同一相关量的另一种拆法。** 5.5、5.6 可以用来定位符号来源。若在一整块上重聚，它们含有同一个未知量。可改从这个量的有限 Fourier 展开下手。

1. **5.7a，全块代数（30 分，有答案）。** 固定 $I,h$，记 $n=\#I$，$n_\sigma=\#\{a\in I:\mu(a)=\sigma\}$，$A_\sigma=\sum_{\mu(a)=\sigma}J_E(a,h)$。先把对数分母冻结在块内代表点 $a_I$，权 $w_{Ih}=c(h)/\log(a_Ih)\ll1$。每个原始格点的误差 $O(L^{-5})$，$L=\log N$。两种符号 $\sigma>\tau$ 的完整无序对贡献恰为 $(\sigma-\tau)(n_\tau A_\sigma-n_\sigma A_\tau)/n$，其中方向交换同时改变两个差的符号。由区间 Mertens 和 $\sum_{m\le x}\mu^2(m)=6x/\pi^2+O(\sqrt{x})$，有 $n_+-n_-\ll A/L^{20}$、$n_++n_-=(6/\pi^2)n+O(\sqrt A)$。因此全部盒合计后，单零端与反号双非零端分别给 $(1-6/\pi^2)\mathcal V+o(M)$、$(6/\pi^2)\mathcal V+o(M)$，其中 $\mathcal V=\sum_{I,h}w_{Ih}(A_+-A_-)$，求和含相应二进盒。这一步在**完整块**实施，5.3–5.4 删去的对可以按原误差加回。它解释了为什么分别给两类移位重派同一抵消任务会重复用力。[先前的移位展开](red2-merged-recursive-task-sheet.zh.md) · [Mertens 估计](https://arxiv.org/pdf/1506.01945#page=4)
2. **5.7b，去掉可由经典定理控制的频率（55 分，有纸面答案）。** 用 $j=a-\min I=0,\ldots,n-1$，置 $\widehat f(k)=n^{-1}\sum_j f(j)e^{-2\pi i kj/n}$，$u(j)=\mu(a)$。每行原和等于 $n\sum_k\widehat u(k)\overline{\widehat J(k)}$。若 $|\widehat J(k)|\ge L^{-4}$，Parseval 给该部分 $\sum|\widehat J|\le L^4$。Davenport 定理在块两端相减，给所有 $k$ 一致的 $|n\widehat u(k)|\ll A/L^{20}$。每盒有 $O(L^4)$ 块、$O(H)$ 行，故这一档成本 $O(AH/L^{12})$。若 $|\widehat J(k)|\le L^{-8}/\sqrt n$，这些系数的平方和至多 $L^{-16}$，另有 $\sum|\widehat u|^2\le1$；Cauchy 给每行 $n/L^8$，每盒 $O(AH/L^8)$。两档均按系数**大小**定义，适用于每个 $h$ 的实际支撑。至多 $O(L^2)$ 个盒，加上冻结分母的总成本 $O(N/L^3)=o(M)$。[Green–Tao 所列 Davenport 一致估计，式 (1.1)](https://annals.math.princeton.edu/wp-content/uploads/annals-v175-n2-p03-p.pdf#page=2)
3. **5.7c，最后可指派的解析题。** 只保留 $L^{-8}/\sqrt n<|\widehat J(k)|<L^{-4}$。再令 $e=\sum_{\rm 中档}|\widehat u|^2,\ f=\sum_{\rm 中档}|\widehat J|^2$。$ef\le L^{-16}$ 的行由同一 Cauchy 估计覆盖（25 分）。其余行的任务是按给定原区域、相同 $N$ 和预算，估计 $n\sum_{\rm 中档}\operatorname{Re}(\widehat u\,\overline{\widehat J})$ 的 $w_{Ih}$ 加权总和，再与 5.1 的主项及原模型合并。按 $\min(a,h)\le N^{1/3}$ 与 $>N^{1/3}$ 分成两题，约 **85–90、90–95 分**，均开放。仅有系数绝对值或平均相位不能推出所需的逐点单边界。Zenodo 的固定移位研究也记录了重求和后独立移位平均消失的现象；其变量和支撑与这里不同。[Zenodo 原稿](https://zenodo.org/records/23011093) · [Ford–Maynard](https://arxiv.org/abs/2407.14368)

<a id="q6"></a>

## 题目 6　假设漏点怎样在自己的尺度上产生超限窗口？（100 分）

令 $\ell=\log\log(N+16)$、$\pi_{<N}=\#\{p<N:p\text{ 为素数}\}$、$S_N=\pi_{<N}/\ell$。合法窗口保留 $l<p\le u$、$p<N$、$p\equiv r\bmod q$、$d^2\mid N-p$，其中正整数 $q,d\le\log(N+2)$、$0\le r<q$、$0\le l\le u\le N$。写 $m=(N-p)/d^2$，权取 $(-t)^{\Omega(m)}$ 或 $\mu(m)t^{\Omega(m)}$，$0\le t\le1$。原题要求假设漏点有 $|W_N|>S_N$。下列有限化使用固定正余量。

**6.1　将信号定位到含小素因子的补数（约 60 分，有纸面推导）。** 取 $Y=\exp(\ell^4)$。令 $U_N$ 在同一窗口、同一权上只保留原补数 $N-p$ 含素因子 $\le Y$ 的项。原稿以 $\log\log N$ 定义 $Y$。这里的 $Y$ 稍大，删去的项只会更少。删去项数的统一上界 $E_N\ll N/(\log N(\log\log N)^2)=o(S_N)$ 给出 $|W_N-U_N|\le E_N$。一个充分条件是存在固定 $0<\delta\le1$，使每个充分大漏点有 $|U_N|\ge(1+\delta)S_N$。以下缩减适用于这个目标。[小因子定位推导](red2-missed-target-split.zh.md)

**6.2　缩小模数和区间（约 45 分，经典 BV 加初等推导）。** 置 $m_0=\operatorname{lcm}(q,d^2)$。当且仅当 $\gcd(q,d^2)\mid N-r$ 时，两个同余条件合成一类 $a\bmod m_0$。若 $(a,m_0)>1$，这类至多含一个素数。其余情形 $m_0\le\log^3(N+2)$，最大端点 BV 给每个既约类的区间误差 $o(S_N)$，对这些模数一致。全区间主项至多 $\operatorname{Li}(N)/\varphi(m_0)$。故超限时充分大后必有 $\varphi(m_0)\le2\ell$。由逐素幂相乘得 $m_0\le2\varphi(m_0)^2\le8\ell^2$，可合法改取 $q'=m_0,\ r'=a$，保留 $d$。

先剔除 $p\le N/\log^2N$，其项数为 $o(S_N)$。余下 $1/\log p=(1+o(1))/\log N$，故窗口支撑至多 $(1+o(1))(u-l)/(\varphi(m_0)\log N)+o(S_N)$。在假设漏点，$d=1$ 时除 $N-p=1$ 的至多一项外均有 $\Omega(m)\ge2$。$d>1$ 时除 $m=1$ 的至多一项外均有 $\Omega(m)\ge1$。因此超限还需要 $t^e(u-l)/N\ge(1-o(1))\varphi(m_0)/\ell$，前后两种情形分别取 $e=2,1$。[最大端点 BV 的原始声明](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bc079c289aeb68e72d51cefb41f71dac3a6fd677/lean/Migrated/lixiang90/AnalyticNumberTheory-Lean/AnalyticNumberTheory/PrimeDistribution/BombieriVinogradovPrimeCounting.lean#L138)

**6.3　所有阻尼共用一个次数截断（约 40 分，本轮纸面推导）。** 取 $K=\lceil12\ell\rceil$。对固定 $d$，映射 $p\mapsto m$ 单射，故删去 $\Omega(m)>K$ 的项所损失的绝对值一致至多
$$
 \#\{m\le N:\Omega(m)>K\}
 \le N(3/2)^{-K}\prod_{p\le N}(1-3/(2p))^{-1}
 \ll N(\log N)^{-5/2}=o(S_N).
$$
先用正权 $(3/2)^{\Omega(m)}$，再对 $m\le N$ 乘上 $N/m\ge1$。Euler 积的对数为 $\tfrac32\sum_{p\le N}1/p+O(1)$，而 $\log(3/2)>1/3$。这一上界适用于两种权、全部区间和 $t=1$。[Mertens 素数倒数估计](https://terrytao.wordpress.com/2013/12/11/mertens-theorems/)

**6.4　阻尼网格与素数序号网格（约 30 分，本轮纸面推导）。** 窗口的截断和是关于实变量 $t$ 的至多 $K$ 次多项式。每项的导数绝对值 $\le K$，故整个和在 **$t$ 方向**的 Lipschitz 常数 $\le K\pi_{<N}$。取 $t=j/J$、$J=\lceil8K\ell/\delta\rceil$，舍入使和改变至多 $\delta S_N/8$。另按全部 $p<N$ 的素数序号，每 $b=\lfloor\delta S_N/16\rfloor$ 项放一个区间端点，另含首尾。充分大时 $b\ge1$。两端各向前取整，总权改变量至多 $2b\le\delta S_N/8$。

令 $X_0=8\ell^2$。归一化三元组 $(m_0,d,a)$ 中 $d^2\mid m_0,\ a\equiv N\bmod d^2$，数目至多
$$
 \sum_{d\le\sqrt{X_0}}\ \sum_{k\le X_0/d^2} k
 \ll X_0^2\ll\ell^4 .
$$
每个三元组有 $O_\delta(\ell)$ 个前缀端点。每个端点存两组各 $K+1$ 个整数，分别数 $\Omega(m)=j$ 的全部项及平方自由项，并保留小素因子投影。故每个 $N$ 用 **$O_\delta(\ell^6)$ 个整数系数**即可描述这个检验。代入阻尼网格共需 $O_\delta(\ell^7)$ 个前缀值，代表 $O_\delta(\ell^8)$ 个区间测试。固定一组参数时，前缀最大值减最小值等于区间和的最大绝对值。上述数量衡量检验表的大小，生成真实素数计数本身仍有成本。

**6.5　还要证明的有限命题（约 95–100 分）。** 对每个充分大假设漏点，在上述表中证明至少一个区间的截断投影和绝对值 $\ge(1+\delta/2)S_N$。有余量 $(1+\delta)S_N$ 的原投影见证经 6.3、6.4 必留在表中。反过来，表中达到 $(1+\delta/2)S_N$ 时，加回次数尾项与 $W_N-U_N$ 的 $o(S_N)$ 就得到原题的严格超限。若只知道原窗口以任意小的量超过 $S_N$，固定网格未必保留这一超限。

可把 6.5 再分给两位研究者。记 $C_j,C_j^{\rm sf}$ 为同一网格区间的两种整数计数。**6.5a（候选覆盖约 95 分）** 研究哪些假设漏点由平方自由通道 $\sum_{j\le K}(-t)^j C_j^{\rm sf}$ 越界。**6.5b（约 95–100 分，取决于余下集合）** 对余下漏点研究 $\sum_{j\le K}(-t)^j(C_j-C_j^{\rm sf})$ 的有号修正，使两项在同一窗口相加后越界。令 $Z=(\log N)^2$，含某个素数平方 $v^2\mid m$、$v>Z$ 的项至多 $N\sum_{v>Z}v^{-2}=o(S_N)$（约 25 分）。其余可按平方整除 $m$ 的最小素数 $v\le Z$ 不重叠地分派。两种通道在所有假设漏点上的联合覆盖仍约 95–100 分。究竟哪个窗口、哪个符号必须产生信号，仍缺证明。[红二与蓝组](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bc079c289aeb68e72d51cefb41f71dac3a6fd677/research/problems/goldbach/routes/rough-fifth-parity/tasks/L-goldbach-liouville-red2-missed-target.json) · [已证的无配对子集模型](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/ff0a20b30cf096b65c2e39958b3993c171c71655/lean/Conjectures/Goldbach/RedARoughFactorFiberShadow.lean#L2018)

**6.6　有限覆盖（已有可导入证书时接入约 20 分）。** 只求充分大偶数可在渐近结论处结束。若要交从 $N=4$ 开始的原题，还要给出所用渐近阈值 $N_0$，并接上全部 $4\le N<N_0$ 的证据。已发表验证覆盖至 $4\cdot10^{18}$。两段能否接上取决于有效 $N_0$ 与证书形式。[Oliveira e Silva、Herzog、Pardi](https://sweet.ua.pt/tos/bib/4.12.html)

**6.7　将 Liouville 窗口拆为同中心的一族 Möbius 窗口。** 用 $U^\lambda_d(t),U^\mu_d(t)$ 表示 6.1 的投影，$q,r,l,u,N$ 在下式始终相同。取 $0^0=1$。

| 子题 | 交付的命题 | 难度与答案 |
|---|---|---|
| 6.7a | $U^\lambda_d(t)=\sum_{k\ge1}t^{2\Omega(k)}U^\mu_{dk}(t)$；等式先按算术定义，对所有 $dk$ 作有限求和 | 25。每个正整数都有唯一平方自由余核。仓库已有 $t=1$ 的精确平方除数恒等式，阻尼版有下列纸面推导 |
| 6.7b | 在 6.2 已归一化且可能超限的 $d$ 上，可统一截断至 $k\le\lceil\ell^2\rceil$，总误差 $o(S_N)$，每个保留的 $dk$ 也是合法参数 | 50。倒欧拉函数尾和、最大端点 BV 和下列绝对计数已给出纸面证明 |
| 6.7c | 对每个充分大的假设漏点，有某一组合法参数，使单个 $U^\mu_d(t)$，或截断家族 $\sum_{k\le\lceil\ell^2\rceil}t^{2\Omega(k)}U^\mu_{dk}(t)$ 的绝对值达到 $(1+\delta)S_N$，其中 $\delta>0$ 固定 | 两条备选通道的联合覆盖仍为 **100 分**。同一窗口、同一符号的低阶项与其余项如何配合，见 6.8 |

对 $m=(N-p)/d^2$ 逐点展开 $(-t)^{\Omega(m)}=\sum_{k^2\mid m}t^{2\Omega(k)}\mu(m/k^2)t^{\Omega(m/k^2)}$。右侧唯一的非零 Möbius 因子对应 $m/k^2$ 平方自由；其符号与 $\Omega(m)$ 的奇偶一致。投影检查的始终是原补数 $N-p$。形式求和时 $dk$ 可以暂大于合法上限；6.7b 只留下合法项。蓝组的 $t=1$ 恒等式可供形式化复用。[蓝组平方核恒等式](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/e6b4efa34a9ef792fc51b7735a47019b8856c593/lean/Conjectures/Goldbach/LiouvilleReflectedMoments.lean#L21277)

令 $K_s=\lceil\ell^2\rceil,\ Z=(\log N)^2$，沿用 6.2 的 $d\le\sqrt8\,\ell$。$k>Z$ 的删项总数至多 $\sum_{k>Z}N/k^2=O(N/Z)$。$K_s<k\le Z$ 时，只需上界所有 $p<N,\ p\equiv N\bmod k^2$。非既约类每个 $k$ 至多一个素数，合计 $O(Z)$。既约类使用最大端点 BV；$k^2$ 互不相同且至多 $\log^4N$，总误差 $O_A(N/\log^A N)$。主项至多 $\operatorname{Li}(N)\sum_{k>K_s}1/\varphi(k^2)\ll\operatorname{Li}(N)/K_s$。最后一个界来自 $k/\varphi(k)=\sum_{b\mid k}\mu^2(b)/\varphi(b)$，对 $k\le x$ 加总至多 $x\prod_p(1+1/[p(p-1)])\ll x$，再按二进区间求和。以上各项合计 $o(S_N)$，且 $dk\ll\ell^3<\log(N+2)$。由此把非平方自由通道的无穷参数尾部付清；多个合法窗口的**有符号加权和**仍须整体估计。[最大端点 BV](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bc079c289aeb68e72d51cefb41f71dac3a6fd677/lean/Migrated/lixiang90/AnalyticNumberTheory-Lean/AnalyticNumberTheory/PrimeDistribution/BombieriVinogradovPrimeCounting.lean#L138) · [相关拆题提案 #8236](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/8236) · 有限平方核复算

**6.8　候选信号与充分条件可以分开检查。** 对 6.4 中固定的实际区间和一条通道，把截断多项式写成 $V(t)=\sum_{j=0}^K b_jt^j$，其中 $b_j$ 含奇偶符号。置 $B_i=\sum_{j=0}^i b_j$。Abel 恒等式为
$$
 V(t)=(1-t)\sum_{i<K}t^i B_i+t^K B_K .
$$
权重 $w_i$ 非负、总和为 1。因此若 $\sigma V(t)\ge(1+\delta)S_N$，其中 $\sigma\in\{1,-1\}$，则同一窗口至少有一个 $\sigma B_i\ge(1+\delta)S_N$（必要条件，20 分）。反过来，对于所选 $N$、窗口、符号和 $t$，若能找到 $J\subseteq\{0,\ldots,K\}$ 使
$$
 \sum_{i\in J}w_i\big(\sigma B_i-(1+\delta)S_N\big)
 \ \ge\ \sum_{i\notin J}w_i\big[(1+\delta)S_N-\sigma B_i\big]_+ ,
$$
就足以超限（充分性代数 15 分）。**找同一漏点的候选前缀**约 95 分，**证明其加权超额能支付同窗全部亏损**约 95–100 分，两者逐点都开放。对于 6.7 的 Liouville 家族应先合成原 Liouville 多项式的系数，并使用 $\Omega(m/k^2)+2\Omega(k)\le K$ 的原次数截断，或在按 $k$ 合成时保留 $t^{2\Omega(k)}$ 带来的同一次数平移；各 $k$ 分别取不同的最大窗口会改变命题。

在仓库蓝组定理的前提下，对每个实际的充分大偶数，所有合法原窗口都有 $|W|\le S_N$，所以每个截断投影也都 $\le S_N+o(S_N)$（取绝对值）。固定倍数的超限只能作为从**假设漏点**推出矛盾的一步。把表做小或找到大前缀，仍未建立这一蕴涵。对仅有任意微小严格超限的原题，6.4 的固定余量离散化仍只给充分路线。[蓝组原声明](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/e6b4efa34a9ef792fc51b7735a47019b8856c593/lean/Conjectures/Goldbach/LiouvilleReflectedMoments.lean#L35331) · Abel 恒等式的有理核对

### 查重、分工及核验范围

- **查过的原件。** 主站目录中红二仍为开放、蓝组反射矩已证。主仓库的薄带定理给出 $a>1/3$ 范围，2.5 写出延及 $1/4$ 的经典大筛推论；蓝组源码已有 6.7a 的无阻尼版。toolkit 提供 Vaughan 拆分和有限和工具。arXiv 的 Huang–Li 依赖普通及 Möbius 扭曲分布假设；Zenodo 的 Moya 修正涉及移动端点，Arneth 的固定目标 Type II 预印本及 Hexagon 的 Hooley 型反例可用来检查路线。本次检索未找到一项可直接代入 2.5c、3.6b/c、5.7c 或 6.7c 的逐点定理。仓库的平衡粗因子例外集结论保持其原支撑和“几乎所有”的量词。主站本轮快照 · [toolkit](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/blob/1958535655a8395b99eabe52f659283f05d7565f/lean/GoldbachCircleToolkit/PrescribedResiduePacketsAC.lean#L422) · [Huang–Li](https://arxiv.org/abs/2005.03811v2) · [Moya](https://zenodo.org/records/21939906) · [Arneth](https://zenodo.org/records/23011093) · [Hexagon](https://hexagonmath.org/2611.00798v1) · [仓库例外集定理](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/ed5fe901fbb62cf29d73c0010aa195bba630fca3/lean/Conjectures/Goldbach/BalancedRoughSmallFactorException.lean#L1361)
- **实际分工。** 一位独立 GPT‑6.2‑Astra 复核冻结的六题，发现 5.1 的适用范围问题，并复核新增的下筛、模型、平均、Fourier 归约和平方核。本轮 M4 分正向、反向两路读资料，交换完整答卷，再从原文和常数两端复算中央下筛并交换答卷。共 8 个 MiniMax‑M4 请求，实际并发峰值为 2。M4 直连端没有浏览器，原文、版本和仓库声明由本机会话检索并中继。Astra 主控根据原文逐式判定。两份 M4 答卷曾把素数倒数和多除一个 $\log N$；2.5 已按 Mertens 修正。第二块多边形的一处顶点质疑也经核对，所举点位于同一条直边内部。另有一路担心许多小素数整除 $N$ 时 Wu 的维数常数会发散。按原式，若区间内每个素数都整除 $N$，则该区间的逆积恰为 1；删去因子只能减小逆积。3.7 据此保留一致下界。独立审查报告 · 实际分工及验证记录
- **形式化范围。** 本轮 5 条条件代数推论已在 Lean 4.36.0 编译，公理输出仅列 propext、Classical.choice、Quot.sound。题 2 的条带、题 3 的平均与下筛、题 5 的 Fourier 消项、题 6 的窗口拆分属于纸面数学。数值区间用有理运算向外舍入；另以 12,288 组平方核实例及 729 组 Abel 实例检查边界与符号。上轮 7 条条件预算及其工作回执仍与原版本绑定。本轮源码 · 本轮 Lean 日志 · 数值和有限复算 · 前版校验记录
- **交付状态。** 这是本地拆题单。当前父题需要同一假设漏点上的新估计。本轮没有新登记 AW、公开提案或证明提交。适合先独立形式化的条目为 2.5a、3.4、3.5、3.7 的经典下筛、4.4a、5.7b 及 6.7a/b。1.5c、2.5c、3.6b/c、5.7c 和 6.7c/6.8 最后一层是仍需研究的命题。[红二冻结原题](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bc079c289aeb68e72d51cefb41f71dac3a6fd677/research/problems/goldbach/routes/rough-fifth-parity/tasks/L-goldbach-liouville-red2-missed-target.json)
