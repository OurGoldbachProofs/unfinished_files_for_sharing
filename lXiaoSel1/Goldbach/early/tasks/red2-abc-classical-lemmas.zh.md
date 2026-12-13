# 哥德巴赫红 2 第二层拆题：六张带文献的经典引理形式化任务卡

这份题单供 Lean 实作者领取本地工作。第 1、2 张卡给出 A、B 的精确分解，第 3、4 张卡从 A 中分离一段已有上界的半素数，第 5、6 张卡把 C 中可由经典素数分布解释的部分算出来。每张卡都列出文献、目标、已有代码和验收方法。文献尚未解出的逐点估计列在题单之后，便于研究者接手。[第一层拆题与冻结父题](red2-missed-target-split.zh.md)

## 题目与分工

M4 负责检索原文与代码、定位定理、核对版本和声明名、整理引用及回执。遇到会改变拆题或评分的结果，让两路 M4 同时查同一个结论。一路从完整冻结声明和证明源码正查，一路从父题的引用、主站裁决及已核验模块摘要反查。哈希命名的 Cut 也沿依赖树查找。Astra 负责选择数学输入、推导常数与依赖、决定拆成哪些可交付的命题。已有结果先按同一个 $N$、同一个集合和同一种权核对，再纳入任务卡。

固定充分大偶数 $N$，在真实素数 $N/3<p<2N/3$ 上记 $n=N-p$。令 $C_j=\{p:n>1,\ P^-(n)>N^{1/j}\}$，其中 $P^-$ 表示最小素因子。令 $M=|C_5|$、$A=\sum_{C_6}\mu(n)$、$B=-\sum_{C_6\setminus C_5}\mu(n)$，$T_3=\#\{p\in C_5:\Omega(n)=3\}$，$\Omega$ 按重数计。第一层需要在每个假设漏点证明 $A\le M/6,\ B\le M/6,\ T_3\le3M/10$。以下经典工具本身都可对实际偶数列式和检验。

| 给谁 | 经典工具及形式化交付 | 下游 |
|---|---|---|
| 熟悉 Mathlib 算术函数的人 | 1．平方自由 Möbius 因子层，给出五因子层相消的精确等式 | A、B |
| 熟悉 `Finset` 重编号的人 | 2．带权 Buchstab 恒等式，按唯一最小素因子展开筛限差 | B |
| 做线性筛的人 | 3．一维下筛在中央区间的归一化，保留显式常数 | A、C，共用 $M$ |
| 熟悉已有 Goldbach 模块的人 | 4．实例化陈氏切换上界，控制接近平方根的半素数 | A |
| 做等差数列素数分布的人 | 5．最大端点 Bombieri–Vinogradov 加 Abel 分部求和 | C 的四个因子区 |
| 会做有理区间证书的人 | 6．Mertens 部分求和及四块主项积分的严格上界 | C 的常数预算 |

第 1、2、3、5、6 卡可以先行。第 4 卡的 $\Theta$ 尺度结论可直接做，换成 $M/24$ 时再调用第 3 卡。第 5 卡先输出平滑主项，第 6 卡给它定价。下面的符号命名为本地接口建议，仓库现有声明另用原名标出。

## 1．按平方自由素因子数分层

**待形式化。** 令 $F_k$ 为 $C_6$ 中 $n$ 平方自由且 $\Omega(n)=k$ 的个数，$S_k$ 为同一条件在 $C_6\setminus C_5$ 上的个数。证明
\[
 A=-F_1+F_2-F_3+F_4-F_5,\qquad
 B=-S_2+S_3-S_4+S_5,\qquad F_5=S_5 .
\]
用严格整数比较 $N<P^-(n)^j$ 实现筛限。$C_6$ 中至多五个素因子，因为 $P^-(n)^6>N>n$；$C_5$ 中至多四个。同样，充分大时中央素数补数若为素数，必大于 $N^{1/5}$，所以 $S_1=0$。非平方自由项对这两条 Möbius 和的贡献为零。由此直接得到
\[
 (F_4-F_5)+(S_5-S_4)=F_4-S_4.
\]
右端只数 $C_5$ 中平方自由的四因子补数。联合估计 A、B 时，五因子层可在开始解析估计之前完整消去。

**文献与验收。** 用经典 Möbius 定义、素因子唯一分解和有限和分割。Mathlib 已有 `moebius_apply_of_squarefree` 与 `moebius_eq_zero_of_not_squarefree`。仓库已有 `minFac_pow_cardFactors_le`。交付物应从真实的 `rough N j` 推出上式，尤其要让素数幂自动落进正确分支。[NIST DLMF §27.2](https://dlmf.nist.gov/27.2) · [Mathlib 的 Möbius 等式](https://github.com/leanprover-community/mathlib4/blob/fc4f59e577feb1a4956671bc04ac18aaaf8cd842/Mathlib/NumberTheory/ArithmeticFunction/Moebius.lean#L62) · [仓库最小因子幂界](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b1aa96b234b6f9cf30656fc8068796986f19938a/lean/Conjectures/Goldbach/RoughFifthBridge.lean#L5)

## 2．把筛限差精确移到最小素因子上

**待形式化。** 先对任意有限 $E\subset\{n:n>1\}$、任意权 $w:E\to\mathbb R$、整数 $z\le y$ 证明
\[
 \sum_{\substack{n\in E\\z<P^-(n)\le y}}w(n)
 =\sum_{\substack{z<s\le y\\s\ {\rm prime}}}\ 
   \sum_{\substack{sb\in E\\ b=1\ \lor\ P^-(b)\ge s}} w(sb).
\]
内层按正整数 $b$ 求和。唯一性来自 $s=P^-(n)$。代入中央反射集合与 $w=-\mu$ 后，$s\mid b$ 的项消失；其余项等于 $\mu(b)$。对我们的条带 $N^{1/6}<s\le N^{1/5}$，充分大时中央条件排除了 $b=1$。得到 B 的具体求和
\[
 B=\sum_{\substack{N^{1/6}<s\le N^{1/5}\\s\ {\rm prime}}}
    \ \sum_{\substack{P^-(b)>s\\N/3<N-sb<2N/3\\N-sb\ {\rm prime}}}\mu(b).
\]
$P^-(b)$ 这一写法在内层只用于 $b>1$。验收包括 $s^2\mid n$、两个端点以及 $N-p=sb$ 的唯一反向重建。

**文献与复用。** Stadlmann 的 §1.3.1 给出按最小素因子取差的 Buchstab 恒等式。其不等号约定为 $z\le s<w$，任务中的约定为 $z<s\le y$，要用整数端点对齐。`GoldbachCircleToolkit.level13_lower_of_band` 对剩余数和已知带宽上界进行组合；本卡补带权重编号。仓库的 `rough-mobius-least-factor-strip` 还要求每层先取负部，可直接复用已证的组合接口。[Stadlmann，§1.3.1，印刷页 10](https://ora.ox.ac.uk/objects/uuid:43fbe71b-3a58-453d-975b-76ebf5ca44eb/files/dq811kk458#page=18) · [toolkit 的带宽组合](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/blob/fe0e5ac963ba1f9335dfeeacbc00752213063e26/lean/GoldbachCircleToolkit/BuchstabLevelKit.lean#L459) · [已有条带题](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b1aa96b234b6f9cf30656fc8068796986f19938a/research/problems/goldbach/routes/rough-fifth-parity/tasks/L-goldbach-rough-mobius-least-factor-strip.json)

对接 toolkit 时，`GoldbachCircleToolkit.level13_lower_of_band` 的三个显式前提是筛限有序 `hz`、旧筛限下界 `hlow` 和条带基数上界 `hband`。其中条带上界需要调用方提供。

## 3．保留常数的一维下筛

令 $C_2=\prod_{\ell>2}(1-(\ell-1)^{-2})$，$D(m)=\prod_{\ell\mid m,\ \ell>2}(\ell-1)/(\ell-2)$，两处乘积均遍历素数，$\Theta=C_2D(N)N/\log^2N$。

**待形式化。** 用经典一维线性下筛，针对同一中央集合证明：对任意 $\varepsilon>0$，每个充分大偶数满足
\[
 M\ge \left(\tfrac83\log(3/2)-\varepsilon\right)\Theta .
\]
下游只需固定常数 $M\ge(16/15)\Theta$。已有 `RoughFifthMass` 的公开结论给出某个 $c>0$ 使 $M\ge cN/\log^2N$，实例化时必须重新取出奇异因子和常数。

**推导提示。** 取筛限 $z=N^{1/5}$，分布水平 $D_0=N^{1/2}/\log^K N$，故 $\log D_0/\log z\to5/2$。中央素数基数的主项是 $N/(3\log N)$。对 $\ell\nmid N$ 局部密度为 $1/(\ell-1)$；$\ell\mid N$ 的小素数在中央反射上无需筛除。Euler 积为 $(2e^{-\gamma}C_2D(N)+o(D(N)))/\log z$。代入 $f(s)=2e^\gamma\log(s-1)/s$ 即得上述系数。验收要控制移动余类的分布误差、给出局部积的一致性，并处理严格阈值（可用 $\lfloor N^{1/5}\rfloor+1$ 作严格小于型筛限）。取下筛时输入为非负指示函数。

**文献与复用。** Bordignon–Johnston–Starichkova 的《An explicit version of Chen’s theorem and the linear sieve》（arXiv:2207.09452v6）定理 6 含乘积条件 (4)、上界 (5) 与此处所需的下界 (6)。Ford 第 VII 章给出 $2\le s\le4$ 上的显式 $f$。已有移植 `bjs_linear_sieve_lower` 的参数还包括 `AllLevelsMertensCond`、级数求和及余项；需逐项接上这些前提。[BJS，定理 6](https://arxiv.org/html/2207.09452v6#Thmtheorem6) · [Ford，第 VII 章](https://ford126.web.illinois.edu/Sieve_methods_notes_part6.pdf) · [移植的下筛接口](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b1aa96b234b6f9cf30656fc8068796986f19938a/lean/Migrated/Visio-Vanitas/buchstab-switching/k2/BuchstabSwitching/Sieve/LinearSieveBJS/Theorem6.lean#L325) · [现有质量题的冻结类型](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b1aa96b234b6f9cf30656fc8068796986f19938a/research/problems/goldbach/routes/rough-fifth-parity/tasks/L-goldbach-rough-fifth-mass.json)

## 4．从 A 移除一段接近平方根的半素数

**待形式化。** 令 $F_2^{\rm bal}$ 数 $F_2$ 中可写为 $n=rq$、$r<q$ 且 $r\ge N^{499/1000}$ 的项。调用已收录的 `Conjectures.Goldbach.ChenG3SwitchedUpper`，取 $\tau=499/1000,\ \varepsilon=1/20,\ \eta=1/200$，得到
\[
 F_2^{\rm bal}\le \bigl(8\log(501/499)+1/200\bigr)\Theta
                 < \Theta/24 \le M/24
\]
（最后一步使用第 3 卡）。严格常数只需 $\log(1+x)\le x$ 和 $16/499+1/200<1/24$。中央条件保证 $p<(1-\varepsilon)N$。若有素因子同时整除 $rq$ 和 $N$，它也整除素数 $p$，故 $p\mid N$。又 $N/3<p<2N/3$ 迫使 $N=2p$，与 $rq=N-p$ 为合数矛盾。平方自由条件保证 $r<q$。这样每个被计的 $p$ 可逐项嵌入上游题的集合。

**文献与验收。** Halberstam 的论文给出陈氏筛的经典证明背景，带系数 8 和这组量词的精确来源是仓库已证声明。验收的实质是集合嵌入、检查 $\Theta$ 在 `Nat.Primes` 与自然数乘积两种定义下相同，以及常数换算。[Halberstam，*A proof of Chen’s theorem*，pp. 281–293](https://www.numdam.org/article/AST_1975__24-25__281_0.pdf) · [精确的陈氏切换上界](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b1aa96b234b6f9cf30656fc8068796986f19938a/lean/Conjectures/Goldbach/ChenG3SwitchedUpper.lean#L9886)

## 5．C 的四个因子区共用一个小模数素数分布引理

Lean 查找名为 `AnalyticNumberTheory.PrimeDistribution.bombieriVinogradov_piAP`；加权求和可查 `Conjectures.Goldbach.AbelTotalVariation`。

**经典输入与待形式化推论。** 对互素余类，取 $\pi(t;u,a)-\mathrm{Li}(t)/\varphi(u)$ 在 $a$ 和端点 $2\le t\le N$ 的最大绝对值，记为 $\Delta_u(N)$。最大型 Bombieri–Vinogradov 定理给出任意固定 $A_0>0$ 时
\[
 \sum_{u\le N^{1/3}}\Delta_u(N)\ll_{A_0} N/\log^{A_0}N .
\]
将它和离散 Abel 全变差不等式组合，允许每个 $u$ 选择不同端点和有界变差的权。主仓库已收录 `AbelTotalVariation`；移植文件中定位到 `bombieriVinogradov_piAP`，其声明确实取端点和既约余类双重最大值。第 3 卡使用完整的平方根除对数分布水平；本卡只用立方根水平。[Vaughan，*The Bombieri–Vinogradov Theorem*，§1](https://personal.science.psu.edu/rcv4/Bombieri.pdf) · [素数计数版 Lean 声明](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b1aa96b234b6f9cf30656fc8068796986f19938a/lean/Migrated/lixiang90/AnalyticNumberTheory-Lean/AnalyticNumberTheory/PrimeDistribution/BombieriVinogradovPrimeCounting.lean#L138) · [已证 Abel 全变差界](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b1aa96b234b6f9cf30656fc8068796986f19938a/lean/Conjectures/Goldbach/AbelTotalVariation.lean#L3)

**本题怎样使用。** 将平方自由的三因子补数写成 $uvw$，$N^{1/5}<u<v<w$。这次用**最小因子 $u$ 作模数**，所以四区都满足 $u<N^{1/3}$，即使 $uv>\sqrt N$ 也适用。令 $m=vw$，$I_u=\{m:N/3<um<2N/3\}$，$V_j(u)$ 为第 $j$ 区允许的素数 $v>u$，并要求 $(uv,N)=1$。区域边界见第 6 卡。定义
\[
 b_{j,u}(m)=\#\{v\in V_j(u):v\mid m,\ v<m/v,\ m/v\text{ 素}\},
\quad
 h_{j,u}(m)=\frac{\varphi(u)}u
       \sum_{\substack{v\in V_j(u)\\v^2<m}}
       \frac{2C_2D(uvN)}{v\log(m/v)} .
\]
$b_{j,u}$ 由实际素因子给定，$h_{j,u}$ 是平滑主项。对 $m\in I_u$，有 $\|h_{j,u}\|_\infty+\operatorname{Var}(h_{j,u})\ll D(N)/\log N$：每个 $v$ 只有一次启用跳点，其后 $1/\log(m/v)$ 单调下降，且 $\sum_{N^{1/5}<v<N^{2/5}}1/v=O(1)$。在 $p=N-um\equiv N\bmod u$ 的素数和上分部求和，于是带 $h$ 的部分等于下列 $H_j$ 加 $o(\Theta)$，对偶数 $N$ 一致：
\[
 H_j=2C_2\sum_{u,v}D(uvN)
   \int_{\substack{w>v\\N/3<uvw<2N/3}}
                 \frac{dw}{\log w\,\log(N-uvw)} .
\]
求和只取该区互素且内区间非空的 $u,v$。$\varphi(u)/u$ 正好抵消等差数列主密度与变量代换的因子。验收时在整数端点保留指示函数的跳跃；从整数平滑和到积分的端点误差也需写出（可直接对素数计数与 $\mathrm{Li}$ 对应的 Stieltjes 测度做部分求和）。

## 6．把四个平滑主项化为有理数可核验的预算

**待形式化。** 写 $x=\log u/\log N,\ y=\log v/\log N$。无序重复在前面已排除，积分区域是 $1/5\le x\le y,\ x+2y\le1$。将区域切成四块：前三块取 $x\le1/4$，按 $x+y\le5/12$、$5/12<x+y\le1/2$、$x+y>1/2$ 分开；第四块取 $x>1/4$。端点在整数计数中按原题分配，积分边界为零测集。Mertens 素数倒数和的部分求和给出
\[
 H_j/\Theta\le I_j+o(1),\qquad
 I_j=\frac23\iint_{\mathcal D_j}\frac{dx\,dy}{xy(1-x-y)} .
\]
证明时先放宽正主项中的互素限制，使用 $D(uvN)/D(N)=1+O(N^{-1/5})$；中央 $p$ 的对数为 $\log N+O(1)$，$w$ 区间长度至多 $N/(3uv)$。素数倒数和在固定幂区间 $[N^\alpha,N^\beta]$ 收敛到 $\log(\beta/\alpha)$，用上下矩形逼近即可覆盖这些多边形。直接使用仓库的离散 $w$ 素数主项时，还需用素数定理及部分求和将该素数和换成上述积分。各区都满足 $w>N^{1/5}$，中央区间端点的误差可取一致。

**证书与验收。** 令 $\kappa=(1,1,6/5,6/5)$。本轮实跑了带方向的有理三角形上下和，得到
\[
 \sum_j\kappa_j I_j\ \le\
 \frac{392971975489}{1250000000000}
 <\frac{1581}{5000}=0.3162 .
\]
脚本用分母为 120 的顶点、七层四等分和整数向外舍入，无需浮点。形式化交付应包含多边形覆盖、积分上下界及有理数证书重放。这个数只给模型主项定价，真实三因子数还有下节的余项。[Mertens 素数倒数和与乘积，式 (2)、(3)](https://terrytao.wordpress.com/2013/12/11/mertens-theorems/) · [仓库四区预算的来源](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b1aa96b234b6f9cf30656fc8068796986f19938a/research/problems/goldbach/routes/rough-fifth-parity/tasks/L-goldbach-blue-rough-fifth-balanced-product-switch.json) · 可重放的整数证书

## 经典工具用完后，A、B、C 各自还缺什么？

下列不等式是**研究输入**。A、B 中每项的份额是为兼容第一层提出的一组充分预算，可在保持父题总额时调整。以下每个估计均须在同一个充分大假设漏点上成立。

| 父题 | 留给数学研究的具体估计 | 拼回方式 |
|---|---|---|
| A | ① $(F_2-F_2^{\rm bal})-F_3-F_1\le M/12$。② $F_4-F_5\le M/24$。漏点上 $F_1=0$。 | 第 4 卡再付 $F_2^{\rm bal}\le M/24$，三项合计 $M/6$。①保留了真实反射序列的奇偶障碍。 |
| B | ① $S_3-S_2\le M/8$。② $S_5-S_4\le M/24$。这两项都只在最小因子条带内计数。 | 两项合计 $M/6$。若只求 $A+B\le M/3$，A② 与 B② 合并后只需 $F_4-S_4\le M/12$。仓库已证同一集合上的四因子数至多 $M/20$，直接覆盖合并题，详见下文。 |
| C | 定义 $R_j=\sum_u\sum_{m\in I_u,\ N-um\ {\rm prime}}(b_{j,u}(m)-h_{j,u}(m))$。对任意 $\varepsilon>0$，前两区要 $R_j\le\varepsilon M$，后两区要 $R_j\le H_j/5+\varepsilon M$。 | 第 5 卡给每区的实际平方自由计数 $H_j+R_j+o(\Theta)$。第 6 卡和 $M\ge16\Theta/15$ 给主项至多 $(0.2964375+o(1))M$。四区可各取 $\varepsilon=1/4000$，剩余余量足以吸收重复因子和趋零误差。 |

C 中重复素因子部分由第一层的已证平方误差 $o(M)$ 覆盖。$R_j$ 中保留了“$N-um$ 为素数且 $m$ 为指定半素数”的相关性；把模数降到 $u$ 只解决平滑项。Möbius 权的正负也仍须在实际素数支撑上控制。三项全部证明后，原组合给 $P\ge M/60$，进而排除充分大的假设漏点；完整冻结题的有限段衔接仍见第一层。上轮机器通过的条件组合

## 逐题难度评分

以无条件证明强哥德巴赫猜想为 100 分。评分是 Astra 对这份题单的主观判断，按 5 分取档。经典引理卡按复用已列文献和代码后完成整张卡的难度评估。研究子题按在同一个充分大假设漏点上证明指定不等式的难度评估。各题的分数不能相加，也不表示证明进度。第一层沿用 A（粗筛 Möbius 和）95 分、B（改变筛限的有符号损失）85 分、C（三因子数上界）90 分。

| 经典形式化卡 | 难度 / 100 | 评分依据 |
|---|---:|---|
| 1．平方自由 Möbius 分层 | 15 | Möbius 公式和最小因子幂界已有代码，余下是有限分割与五因子层相消。 |
| 2．带权 Buchstab 恒等式 | 25 | 按唯一最小素因子重编号，需处理重复素因子、余因子为 1 和筛限端点。 |
| 3．保留常数的中央区间下筛 | 70 | 要把线性下筛、局部 Euler 积和分布误差统一到同一归一化，得到所需的显式系数。 |
| 4．近均衡半素数的陈氏切换上界 | 30 | 已有精确上游定理，增量工作是集合嵌入、互素性和常数换算。换成 $M/24$ 时依赖第 3 卡。 |
| 5．最大端点 Bombieri–Vinogradov 与 Abel 分部求和 | 60 | 要在随最小因子变化的端点和分段权下统一控制全变差与误差，再接入四个区域。 |
| 6．Mertens 部分求和与四区积分预算 | 50 | 已有有理数值证书，整卡还要证明素数和向积分的逼近、多边形覆盖及有向舍入。 |

| 逐点解析子题 | 难度 / 100 | 评分依据 |
|---|---:|---|
| A①　$(F_2-F_2^{\rm bal})-F_3-F_1\le M/12$ | 95 | 在漏点 $F_1=0$。剔除近均衡半素数后，仍须在同一反射素数序列上比较二因子数与三因子数。 |
| A②　$F_4-F_5\le M/24$ | 80 | 因子数限制了乘积范围，但整个 $C_6$ 上的差额只容许 $M/24$。 |
| B①　$S_3-S_2\le M/8$ | 85 | 最小因子已限于窄带，余因子为半素数或素数的计数仍与 $N-sb$ 的素性相关。 |
| B②　$S_5-S_4\le M/24$ | 70 | 五因子的取值空间较小，若能单独给 $S_5$ 足够强的上界，也可完成此题。 |
| C①　$uv\le N^{5/12}$ 的小乘积区 | 80 | 第三因子取值区间最长，但须把真实相关余项压到任意 $\varepsilon M$。 |
| C②　$N^{5/12}<uv\le\sqrt N$ 的过渡区 | 85 | 与 C① 要求同样紧的余项，乘积逼近平方根后可用的长度余量更小。 |
| C③　$uv>\sqrt N,\ u\le N^{1/4}$ 的非均衡区 | 90 | 乘积跨过平方根，要在因子长度不均衡时把相关余项控制在 $H_3/5+\varepsilon M$ 内。 |
| C④　$u>N^{1/4}$ 的三大因子区 | 90 | 三个因子都较大，要在反射素数条件下把相关余项控制在 $H_4/5+\varepsilon M$ 内。 |

**合并题评分更正（2026-12-05）。** 上一版把 $F_4-S_4\le M/12$ 当作须重新做上筛的题，暂评 65/100。已查到覆盖它的已核验 Cut。按本题单的评分口径，尚需的集合包含和常数换算约 **5/100**。分别证明 A②、B② 仍是更强的两项要求。

## 把 A② 和 B② 合成已有答案的题

在同一中央窗口，$C_5\subset C_6$。$F_j$ 数 $C_6$ 中平方自由且有 $j$ 个素因子的补数，$S_j$ 数条带 $C_6\setminus C_5$ 中的同类补数。若 $p\in C_5$，补数的五个素因子若都大于 $N^{1/5}$，它们的乘积便大于 $N$。由于 $N-p<N$，$C_5$ 中没有五因子补数。于是 $F_5=S_5$，并且
\[
(F_4-F_5)+(S_5-S_4)=F_4-S_4.
\]
原题单给两个括号各分 $M/24$。只要求它们的总贡献至多 $M/12$ 时，恰好只需数 $C_5$ 中平方自由的四因子补数。例取 $N=1\,662\,358$，用整数不等式 $N<P^-(N-p)^j$ 枚举得到 $M=9863$、$F_4=147$、$F_5=S_5=1$、$S_4=140$。两项为 $146$ 和 $-139$，合计为 $7$。这个有限例子展示了同一批候选怎样相消。

记 $B_j=\#\{p\in C_5:\Omega(N-p)=j\}$，这里按重数计，允许重复因子。主站已核验的定理给出一个阈值，对超过该阈值且大于 1000 的每个偶数都有 $B_4\le M/20$。它的中央窗口、最小素因子门槛和分母与这里逐字对应。因此
\[
F_4-S_4\le B_4\le M/20\le M/12 .
\]
原预算还省出 $M/30$。引用笔记中的 $M/40$ 对应另一等式里的 $B_4/2$。定理本身给 $B_4$ 的常数是 $1/20$。主站的已核验模块登记与所读源码的 SHA-256 均为 33a3f08db5bb35cad8fd67ed1b5aed79fbff8ad942ad08675801d4335aa82f03。[冻结 Lean 定理](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/a487d21a933eb12d4a4e1e4593062d1a8a1c080c/lean/Conjectures/Cuts/Task8d07a28158b09287eb165feb.lean#L1671) · [四因子主站裁决](https://www.goldbach.tech/api/task?lemma=L-goldbach-cut-8d07a28158b09287eb165feb) · [上游引用说明](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/a487d21a933eb12d4a4e1e4593062d1a8a1c080c/research/notes/goldbach-split-7-fixed-loss.md#L38)

### 同一个计数恒等式允许怎样重新出题？

$C_5$ 中每个补数恰有一至四个素因子。记 $P=B_1$，它数真正的中央双素数表示。于是 $M=P+B_2+B_3+B_4$ 精确成立，含平方因子的补数也只计入一层。应用四因子定理后，若对同一个 $N$ 有 $B_2+B_3\le sM$，便有 $P\ge(19/20-s)M$。下表每行都以已知的 $B_4\le M/20$ 为共同输入。

| 二因子与三因子还需证明什么 | 若在所有充分大偶数上成立 |
|---|---|
| 主站两项原目标为 $B_2\le 11M/20$ 和 $B_3\le3M/10$ | $P\ge M/10$ |
| 保留三因子目标，放宽二因子界至 $B_2\le19M/30$ | $P\ge M/60$ |
| 保留二因子目标，放宽三因子界至 $B_3\le23M/60$ | $P\ge M/60$ |
| 直接证明 $B_2+B_3\le14M/15$，允许两项互相补偿 | $P\ge M/60$ |

这三种 $M/60$ 方案是可替换的充分条件。在充分大的假设漏点上得到其中一行，结合 $M>0$ 即产生矛盾。主站二因子和三因子两题截至本次读取均为待证。直接做总和虽然去掉了分项限制，但 $B_2+B_3\le14M/15$ 也等价于 $P+B_4\ge M/15$，证明时仍须带来新的素数分布信息。优先检验哪一个因子区的现有估计能够达到放宽后的常数，才决定是否需要跨区合并。[二因子原工单](https://www.goldbach.tech/api/task?lemma=L-goldbach-cut-8a774267dac296d72df153ce) · [三因子原工单](https://www.goldbach.tech/api/task?lemma=L-goldbach-rough-fifth-triples) · [粗筛候选下界](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/a487d21a933eb12d4a4e1e4593062d1a8a1c080c/research/problems/goldbach/routes/rough-fifth-parity/tasks/L-goldbach-rough-fifth-mass.json)

**本次核对范围。** 两路 M4 分别从完整源码和主站裁决核对四因子结论。主控用本机 Lean 4.36.0 将主站原声明接到平方自由子集的 $M/12$ 界，证明真实候选集的四层分割，并验证表中四组常数。三条声明仅列出 propext、Classical.choice 和 Quot.sound。四因子原证明的核验依据是主站裁决及匹配的模块摘要。本地归约源码 · Lean 检查输出 · 来源、常数和 M4 请求回执

## 前沿检索对这次选题的影响

按父题和已知子题 ID 查在审 PR 时，`rough-fifth-triples` 命中了 #443。C 的四区沿用现有题目 ID；第 5、6 卡只准备它们共同需要的形式化输入。[在审的切换与奇偶分工 PR](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/443)

| 来源 | 核对到的结果 | 对这三题的用途 |
|---|---|---|
| arXiv | Huang–Li 的 v2 在普通 Elliott–Halberstam 和 Möbius 扭曲变种的分布水平之和大于 1 时推出充分大偶数的哥德巴赫。Ford–Maynard 对给定 Type I、II 估计的非负序列分析上、下筛能给什么。 | 分别提供 A 的条件性比较和 C 的估计形式。应用前要给出本题实际序列的分布估计。[Huang–Li](https://arxiv.org/abs/2005.03811v2) · [Ford–Maynard](https://arxiv.org/abs/2407.14368) |
| Zenodo | Huang 等 2026-12-05 的存档在长约 $N^{697/800}$ 的窗口内研究平方自由、$N^{9/50}$-粗的补数。TeX 主定理以最小二次非剩余素因子定义 $F_q$，给出 $F_q(0.185769)$ 的正下界。 | 可借鉴有理常数证书。其符号、归一化和窗口均与 B 不同，即使指数处在相近范围也无法直接代入。[存档、TeX 与证书，DOI 10.5281/zenodo.24854295](https://zenodo.org/records/24854295) |
| Hexagon 与黎曼工具 | Liu 的 v1 定理 1.1 在所有本原 Dirichlet $L$ 函数（含 Riemann $\zeta$）的 GRH 前提下给出 $1+P_2$，补数可为素数、两不同素数之积或素数平方。独立的 Dirichlet-GRH 验证页提供精确的形式声明和核验记录。 | 如走显式等差数列误差路线，可以核对 Dirichlet 版本的输入。即使该前提完整接上，Liu 的结论仍允许半素数。第 5 卡用经典无条件的平均模数定理即可。[Hexagon 原稿 v1](https://hexagonmath.org/pdf/2612.00047v1) · [Dirichlet-GRH 的形式验证记录](https://math.mit.edu/~drew/shortgrh/) |
| GitHub 和 toolkit | `BuchstabLevelKit` 有有限筛限差，`GoldbachCircleToolkit.apMangoldtSum_vaughan_decomp` 有精确的 AP Vaughan 分解；主库有陈氏切换和最大型素数计数接口。 | 第 2、4、5 卡可直接从这些具体声明开始。Vaughan 分解给出后续 Type II 项的表达式，估计仍由研究题承担。[Buchstab 接口](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/blob/fe0e5ac963ba1f9335dfeeacbc00752213063e26/lean/GoldbachCircleToolkit/BuchstabLevelKit.lean#L459) · [Vaughan 接口](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/blob/fe0e5ac963ba1f9335dfeeacbc00752213063e26/lean/GoldbachCircleToolkit/PrescribedResiduePacketsAC.lean#L585) |

**交接状态。** 主库比对版本 `b1aa96b`，toolkit 版本 `fe0e5ac`。主站目录复核了 `ChenG3SwitchedUpper`、`AbelTotalVariation` 及第一层粗筛模块的已证标记。移植目录中的最大型 BV 和 BJS 已逐字检查公开接口，在团队锁定工具链内的独立导入及公理检查留给对应卡。六张卡属于本地形式化题单；本次没有新增平台领取、发布或验收。M4 六路分别提出检索式，经本地只读中继获取结果和补充原文，再由同一角色阅读并交回。查询与读源两轮各六个已完成响应，各轮实测同时已受理的请求峰值均为六。M4 又并行完成两项校对，分别核查书目页码和 Lean 命名空间、输入前提。共 14 个完成的请求，峰值 6 路。Astra 负责推导与拆题。M4 分工与请求回执
