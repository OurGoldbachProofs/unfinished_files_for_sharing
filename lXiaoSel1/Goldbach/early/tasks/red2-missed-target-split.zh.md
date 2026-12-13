# 红 2 拆题：一个真正漏掉的偶数，会在哪一步产生矛盾？

**交给三位拆题人时，先分 A、B、C。** A 估计中央区间的一个 Möbius 和，B 估计改变筛限带来的有符号损失，C 控制同一批候选中三个素因子的比例。三项都落实到同一个假设漏点，就能排除充分大的漏点。若要交付从 $N=4$ 开始的冻结红 2，还需要文末的有限覆盖。

**查重快照。** 2026-12-05 15:49 UTC，Goldbach 主站把红 2 标为 `proved=false`、`assignment=working`。蓝组反射矩、五次根粗筛恒等式、候选数下界和平方误差均标为已证。下文用的主仓库提交为 `b1aa96b`，逐题核对了这些冻结声明与主站记录的哈希。ProofMesh 的同名任务为 `ACTIVE`，当次读取有一个 `OPEN` 根节点，待审拆分提案为零。这份文件是本地拆题稿。[冻结红 2](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b1aa96b234b6f9cf30656fc8068796986f19938a/research/problems/goldbach/routes/rough-fifth-parity/tasks/L-goldbach-liouville-red2-missed-target.json) · [主站题目状态](https://www.goldbach.tech/api/catalogue-status) · [ProofMesh](https://proofmesh.goldbach.tech)

## 父题究竟要求什么？

令 $\pi_{<N}=\#\{p<N:p\text{ 是素数}\}$，$S_N=\pi_{<N}/\log\log(N+16)$。如果偶数 $N\ge4$ 没有素数表示，红 2 要求在**这个 $N$** 找到一个窗口，使 $|W|>S_N$。窗口取所有满足 $l<p\le u,\ p<N,\ p\equiv r\bmod q,\ d^2\mid N-p$ 的真实素数 $p$。其中 $0\le l\le u\le N$，$q,d$ 是不超过 $\log(N+2)$ 的正整数，$0\le r<q$。置 $m=(N-p)/d^2$，$0\le t\le1$，对同一窗口可选的两种求和权为 $(-t)^{\Omega(m)}$ 和 $\mu(m)t^{\Omega(m)}$。$\Omega$ 按重数计。蓝组定理恰好说明，对每个充分大的偶数，所有这些窗口都满足 $|W|\le S_N$。因此证明大偶数上的红 2，就能和蓝组合出充分大偶数的 $1+1$。[蓝组冻结声明](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b1aa96b234b6f9cf30656fc8068796986f19938a/research/problems/goldbach/routes/rough-fifth-parity/tasks/L-goldbach-liouville-reflected-moments.json) · [原作者的组合验证](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8212#discussioncomment-20162487)

## 三个可以分工的估计

记 $I_N=\{p<N:p\text{ 素},\ N<3p<2N,\ N-p>1\}$。对 $j=5,6$，令
\[
 C_j=\{p\in I_N:P^-(N-p)>N^{1/j}\},\qquad M=|C_5|.
\]
这里 $P^-(n)$ 是 $n>1$ 的最小素因子。$C_5\subseteq C_6$。在 $C_5$ 上分别用 $P,T_3,D$ 表示补数是素数、恰有三个素因子、含平方素因子的候选数。平方项与三因子项可以重叠，各自有明确的用途。令 $L=\sum_{p\in C_5}\lambda(N-p)$。仓库给出
\[
 2P=M-L-2T_3,\qquad M\gg N/\log^2N,\qquad
 zD\le N\quad(1\le z,\ z^5\le N).
\]
取 $z=\lfloor N^{1/5}\rfloor$，就有 $D/M\to0$，故充分大时 $M>0$ 且 $D\le M/30$。[恒等式](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b1aa96b234b6f9cf30656fc8068796986f19938a/lean/Conjectures/Goldbach/RoughFifthBridge.lean#L46) · [候选下界](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b1aa96b234b6f9cf30656fc8068796986f19938a/research/problems/goldbach/routes/rough-fifth-parity/tasks/L-goldbach-rough-fifth-mass.json) · [平方误差](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b1aa96b234b6f9cf30656fc8068796986f19938a/research/problems/goldbach/routes/rough-fifth-parity/tasks/L-goldbach-rough-fifth-square-error.json)

以下 A、B、C 的最小共同假设均为「$N$ 是充分大的偶数，且 $N$ 没有素数表示」。能对全部充分大偶数证明时，可得到后面的定量下界。

| 分工 | 对这个 $N$ 需要交付的精确不等式 | 仓库已有题目及可缩小的范围 |
|---|---|---|
| **A．中央六次根和** | $\displaystyle A_N=\sum_{p\in C_6}\mu(N-p)\le M/6$ | 已有 `rough-mobius-sixth-prefix` 要求所有前缀、所有允许的筛限和余类。这里直接估计一个中央区间，只需单侧上界。 |
| **B．改变筛限的损失** | $\displaystyle B_N=-\sum_{p\in C_6\setminus C_5}\mu(N-p)\le M/6$ | 已有 `rough-mobius-least-factor-strip` 要求把每个最小因子层的负部单独付清。这里允许不同层之间互相抵消。 |
| **C．三因子比例** | $\displaystyle 10T_3\le3M$ | 复用已有 `rough-fifth-triples` 及其四个乘积分区。红 2 的这条路线只在假设漏点上需要这个比例。 |

**A 的切入口。** 在现有前缀题中取 $q=1,\ r=0,\ z=\lfloor N^{1/6}\rfloor$。两个前缀的右端点分别取 $\lfloor(2N-1)/3\rfloor$ 和 $\lfloor N/3\rfloor$。相减恰得严格中央区间。两个误差各 $M/12$，合计 $M/6$。拆题人可以直接处理两端之差，避免先证明所有截点的绝对值界。对偶数取平均的估计要另外处理例外偶数，才能接入 A。[已有前缀题](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b1aa96b234b6f9cf30656fc8068796986f19938a/research/problems/goldbach/routes/rough-fifth-parity/tasks/L-goldbach-rough-mobius-sixth-prefix.json)

**B 的切入口。** 对 $N^{1/6}<s\le N^{1/5}$ 的素数 $s$，把补数唯一写成 $N-p=sb$，其中 $s=P^-(N-p)$。$s\mid b$ 的项因 Möbius 权为零；其余项满足 $P^-(b)>s$（约定 $P^-(1)=+\infty$）且 $\mu(sb)=-\mu(b)$。因此 $B_N$ 可直接写成 $\mu(b)$ 对真实素数 $p=N-sb\in I_N$ 的有符号和。已有题在每一层先取负部，直接求和可保留层间抵消。需要在这个固定的 $N$ 上交付 $M/6$ 的单侧预算。[已有分层题及其对上界筛的比较](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b1aa96b234b6f9cf30656fc8068796986f19938a/research/problems/goldbach/routes/rough-fifth-parity/tasks/L-goldbach-rough-mobius-least-factor-strip.json)

**C 的切入口。** 写平方自由的三因子补数为 $uvw$，$u<v<w$ 都是素数，$u>N^{1/5}$，记 $a=uv$。四个现成的题分别处理：① $u\le N^{1/4},\,a\le N^{5/12}$；② $u\le N^{1/4},\,N^{5/12}<a\le N^{1/2}$；③ $u\le N^{1/4},\,a>N^{1/2}$；④ $u>N^{1/4}$。第四区自动满足 $a>N^{1/2}$。它们估计 $N-uvw$ 为素数的计数减去各区规定的局部主项。最后要把四个主项、余项和重复因子都合回同一个 $3M/10$ 预算，使用 $D=o(M)$ 处理重复因子时要预留余量。仅有四条余项界而未比较主项与 $M$，仍欠这一步。[三因子总题](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b1aa96b234b6f9cf30656fc8068796986f19938a/research/problems/goldbach/routes/rough-fifth-parity/tasks/L-goldbach-rough-fifth-triples.json) · [区①](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b1aa96b234b6f9cf30656fc8068796986f19938a/research/problems/goldbach/routes/rough-fifth-parity/tasks/L-goldbach-blue-rough-fifth-small-product-switch.json) · [区②](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b1aa96b234b6f9cf30656fc8068796986f19938a/research/problems/goldbach/routes/rough-fifth-parity/tasks/L-goldbach-blue-rough-fifth-early-switch.json) · [区③](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b1aa96b234b6f9cf30656fc8068796986f19938a/research/problems/goldbach/routes/rough-fifth-parity/tasks/L-goldbach-blue-rough-fifth-skew-product-switch.json) · [区④](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b1aa96b234b6f9cf30656fc8068796986f19938a/research/problems/goldbach/routes/rough-fifth-parity/tasks/L-goldbach-blue-rough-fifth-balanced-product-switch.json)

## 怎样验收，再接回红 2？

两次筛限之间有精确等式 $\sum_{p\in C_5}\mu(N-p)=A_N+B_N$。平方自由处 $\lambda=\mu$；其余至多 $D$ 项满足 $\mu=0,\ \lambda\le1$。所以
\[
 L\le A_N+B_N+D
 \le \left(\frac16+\frac16+\frac1{30}\right)M
 =\frac{11}{30}M .
\]
代回已证恒等式并使用 C，
\[
 2P\ge \left(1-\frac{11}{30}-\frac{6}{10}\right)M
      =\frac{M}{30},\qquad P\ge\frac M{60}.
\]
这就是免于寻找具体超限窗口的路线。若三项仅对假设漏点成立，则在那里同时得到 $P=0$ 和 $P>0$，从而排除漏点。若三项对全部充分大偶数成立，则每个这样的偶数都有至少 $M/60$ 个中央素数补项。允许在 A、B 之间调配预算；只要 $A_N+B_N\le M/3$，上面的计算相同。

**阈值须衔接。** 令 $K$ 同时超过 A、B、C、$M>0$ 和 $D\le M/30$ 的起点。证明充分大偶数的 $1+1$ 到这里已经够用。完整红 2 从 $4$ 开始，仍需覆盖偶数 $4\le N<K$。一种直接证书是给每个这样的 $N$ 提供一对素数。已发表计算覆盖至 $4\cdot10^{18}$；当 $K$ 没有有效上界时，这两段之间仍可能有空档。[Oliveira e Silva、Herzog、Pardi 的有限验证](https://doi.org/10.1090/S0025-5718-2013-02787-1)

**机器检查范围。** 配套文件逐字保留红 2 和粗筛恒等式的冻结类型。`quantitative_glue` 证明上面的 $M/60$ 组合；`red2_of_missed_bounds` 把同一阈值、有限段和三项留作显式输入，推到冻结红 2。两条声明经 Lean 4.36.0 本机检查，仅列出 `propext`、`Classical.choice`、`Quot.sound`。A、B、C 的解析证明、这个 $K$ 对应的实际有限证书，以及下附筛估计尚无本次 Lean 证明。可复算的 Lean 文件

一个可供接手者检查取整和符号的小例子是 $N=100000$。本地用整数条件 $N<P^-(N-p)^j$ 直接枚举，得到 $M=1285$，$A_N=-30$，$B_N=-5$，$D=40$，$T_3=158$，$L=-59$，$P=514$。两边都给出 $2P=1028$。这组数用于复现定义；三项待证估计的量词仍是逐个充分大偶数。

## 想走原题的窗口路线，应去哪里找信号？

$C_5$ 的候选下界适合上面的**正性**论证。直接寻找超限窗口时，每一候选权的绝对值至多 $1$，整个 $C_5$ 最多贡献 $M$。下面给一个一致的纸面上界，把「粗筛样本偏小」变成可以用来选题的结论。

设 $A=\log N,\ B=\log\log N,\ Y=\exp(B^4)$。令 $E_N$ 表示所有素数 $p<N$ 中，$N-p$ 没有不超过 $Y$ 的素因子者的数目；包含 $N-p=1$。对充分大的偶数一致有
\[
 E_N\ll\frac{N}{A B^2}\ll\frac{S_N}{B}.
\]
特别地，$Y<N^{1/5}$ 时，$M\le E_N=o(S_N)$。**在直接窗口路线中，假设漏点若能产生越界，量级为 $S_N$ 的有符号贡献必须在带小素因子的补数中寻找。** 对 $d\ge2$ 的合法窗口，$d\le\log(N+2)<Y$，每个入选补数本来就有这样的小素因子。

**上界的推导。** 取偶数 $k=2\lceil32B\rceil$，$X=N^{1/(4(k+1))}$。充分大时 $Y<X$。先用 $X$ 控制 $p\le X$ 的个数。对其余 $p$，在整数 $1,\ldots,N$ 中筛掉每个素数 $\ell\le X$ 的余类 $0$，并在 $\ell\le Y$ 时筛掉余类 $N\bmod\ell$。记不同禁类数为 $\nu_\ell\le2$；在 $\ell\mid N$ 时两类重合。截断到偶数阶 $k$ 的容斥给出上界。由中国剩余定理，各交集的取整误差合计至多 $(1+2X)^k\ll N^{1/3}$。主项与完整乘积 $N\prod_\ell(1-\nu_\ell/\ell)$ 的差至多
\[
 N\,\frac{(\sum_{\ell\le X}\nu_\ell/\ell)^{k+1}}{(k+1)!}
 \le N\left(\frac{3eB}{k+1}\right)^{k+1}\ll N/A^4 .
\]
这里用相邻两阶的 Bonferroni 界以及 Mertens 素数倒数和估计。对乘积再用 Mertens 乘积估计，
\[
 \prod_\ell(1-\nu_\ell/\ell)
 \ll \frac{\prod_{\ell\mid N}(1-1/\ell)^{-1}}{\log X\,\log Y}
 \ll \frac{B}{(A/B)B^4}=\frac{1}{AB^2}.
\]
最后一处分子按 $\ell\le\log N$ 与 $\ell>\log N$ 分开，前者的乘积为 $O(B)$，后者至多有 $\log N/\log2$ 个因子，乘积有绝对常数上界。连同 $X$、取整和截断误差即得所述界，用 $\pi_{<N}\asymp N/\log N$ 换到蓝组尺度。[Mertens 估计](https://terrytao.wordpress.com/2013/12/11/mertens-theorems/) · [组合筛与截断容斥](https://kskedlaya.org/ant/chap-brun.html)

**直接路线的独立探索题。** 对父题允许的窗口 $w$，令 $U_N(w)$ 为同一窗口、同一权在「$N-p$ 有素因子 $\le Y$」上的和。则 $|W_N(w)-U_N(w)|\le E_N$。足以交付的算术命题是：对某个固定 $\delta>0$，每个充分大假设漏点都有一个合法的 $w$ 满足 $|U_N(w)|\ge(1+\delta)S_N$。当 $E_N<\delta S_N$，相同窗口严格越界。反向只能从实际见证得到 $|U_N(w)|>S_N-E_N$；固定正裕量属于更强的充分条件。这项仍待证，筛上界本身仅定位了所需信号。仓库已给出抽取素数子集、保留矩与首因子统计却使子集没有内部反射配对的构造，因此这里应保留**全体真实素数**及 $p+(N-p)=N$ 的关系。[已证 Liouville 影子模型](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b1aa96b234b6f9cf30656fc8068796986f19938a/research/problems/goldbach/routes/rough-fifth-parity/tasks/L-goldbach-red-team-a-liouville-family-shadow.json) · [已证首因子影子模型](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b1aa96b234b6f9cf30656fc8068796986f19938a/research/problems/goldbach/routes/rough-fifth-parity/tasks/L-goldbach-red-a-rough-factor-fiber-shadow.json)

## 领取前先查哪几处？

主站快照中，红 2、A 对应的完整前缀题、`rough-fifth-liouville` 和 C 的总题均在做；B 的完整分层题当时未显示认领。C 的区②在做，区①、③、④当时未显示认领。主仓库另有讨论红 2 与蓝组关系的 #8212、创建相关任务的 #7523 及涉及蓝组输入的 #8134。A、B 的缩小版可直接给现有题主作研究接口。本稿没有另建工单。使用的技能是 `goldbach-research-tasks`（冻结与查重）、`goldbach-proof-teams`（反向拆题和同点组合）、`lean-verify`（本机核对条件归约）。[讨论 #8212](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8212) · [PR #7523](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/7523) · [PR #8134](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/8134)
