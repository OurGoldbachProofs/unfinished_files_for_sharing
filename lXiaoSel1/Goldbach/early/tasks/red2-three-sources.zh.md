# 三份新材料能把红二推进到哪里

**三份材料推进了 A7 这一个计数步骤**，采用预印本 002 的解析估计，可保证每个充分大偶数都有更多候选，改善 G1、G4、G5 三项预算，六个最终缺口仍然开放。

| 材料与结论 | 对哪一项有用 | 有什么用 | 现在能不能用 |
|---|---|---|---|
| 002，把实际的下筛权拆开估计 | A7 → G1、G4、G5 | 候选总数的下界提高约 7.12%。G1 的上界从 2.67515 降到 2.49724 倍候选数。G4 的允许超额从 3.609% 增至 5.330%，G5 从 71.05% 增至 72.999% | **可以用于纸面推理。** A7 采用 002 的解析输入，后两项还沿用原有的乘积计数上界。实际超额仍待控制 |
| 002，把最小素因子提高到 $N^{0.27}$ | 路线 2 改用更小的候选集 | 四因子情形全部消失，但旧预算要扣掉的两类配对，在新候选中连平均数量都不够 | 可用来研究新候选。按本文重算的保证，保留原来的五次根候选更有利 |
| 003，改变少数因子层的权重 | G1–G5 的方法选择 | 在只准改动两层时，低于 $1/2$ 的整除水平仍可能看不出素数伙伴全被删掉 | 可用来排查方法。论文给几乎所有偶数的结果，容许漏掉最需要检查的那个偶数 |
| 工具仓 1，特殊余类上的四个分布水平 | A7、G1 | 三个数字超过 A7 所需的 0.5709，但只覆盖特定余类和权重，最高的一个也低于 G1 的要求 | 能复用分组引理；从这些纪录到任意偶数的红二估计还缺条件 |
| 工具仓 2，有符号的陈氏筛权 | 与 G4、G5 相邻的另一种计数 | 0.51895 是另一套算法使主项转正的数值门槛，仍需压住一个带正负号的和 | 有限求和不等式可用。0.51895 无法代入 G1 |
| 工具仓 3，固定一个偶数时的反射抵消 | G5、设计 1 的 $D(N)$ | 能在每个大偶数上估计一批带额外乘子的项；主仓已提供它所用的 Dirichlet 广义黎曼定理 | 大乘子结论可用。红二要控制的无乘子项及其实际权重仍待证 |
| 工具仓 4，单因子估计和稀疏替换的容量 | G4、G5、$D(N)$ 的方法选择 | 排除一类通过少量替换伪装素数的模型，也定位了抵消须发生的地方 | 可用于排除特定模型；剩余的双因子相关仍无逐点上界 |

**建议保留 $N^{1/5}$ 的候选，优先研究 G5，检查在一个假定无解的偶数上，半素数真数加三因子超额能否合计压到候选数的 72.999% 以内。**

<!-- 第一页结束 -->

<div style="break-after:page"></div>

## 1　A7 究竟补上了哪一步

固定偶数 $N$，保留 $N/3<p<2N/3$ 的素数 $p$，要求补数 $N-p$ 的所有素因子都大于 $N^{1/5}$。$M$ 是这样得到的候选数。令 $\Theta=C(N)N/\log^2N$，其中 $C(N)$ 等于孪生素数常数乘以 $\prod_{q\mid N,\ q>2}(q-1)/(q-2)$。002 用完整奇异级数，中央窗的标尺是 $W=(1/3)\mathfrak S(N)N/\log^2N=(2/3)\Theta$。窗口一端的开闭最多影响一个整数。以下三个预算都采用这个单位。[冻结的缺口清单](red2-missing-inputs.zh.md) · [002 全文，式 (1)–(3)](https://github.com/ZougeKanade/math/blob/429abcd1c9cf042cc5e9678dd61b9703db544689/preprints/002-chen-windows/Manuscript.tex) · [讨论 #8251 的计算](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8251#discussioncomment-20166564)

**原文与本次推导的分界。** 002 §2.1 取随规模移动的余数 $a=N\asymp x$。它对三个互相独立的模数系数列求带符号的素数分布误差，系数各自有界、与 $N$ 互素，三个模数箱和源变量长度必须同时满足式 (3) 的四条不等式。对双线性源还要求粗糙支撑和带额外互素条件的 Siegel–Walfisz 均匀性。该节通过素数分解、两长自由变量和部分求和接入真实的锐截中央素数窗。§3.3 把有界长度的有序素因子串按大小分箱，再用有限傅里叶展开保留原来的排序及筛权符号，分箱内可按源变量长度 $U$ 另选三列分法。§4 给适用的装箱方法，§5 把它用于作者自己的无标记、单标记和三标记组合。估计对**每个充分大的偶数**成立，允许旧参数固定后把 $N$ 取得更大。002 附录处理可比移动余数的互反相位，并注明所用外部谱估计。[002 §§2–5 及附录](https://github.com/ZougeKanade/math/blob/429abcd1c9cf042cc5e9678dd61b9703db544689/preprints/002-chen-windows/Manuscript.tex) · [Lichtman，命题 3.2、5.2 及定理 1.8](https://arxiv.org/html/2309.08522v1#S5)

**这里原文下筛权的适用范围。** #8251 的第四素因子检验发生在下筛串的偶数位置；002 的普通组合下界还调用大素数的上筛串，其立方约束在奇数位置。两种串有不同的支撑。直接把 §5 的最后积分截到 $1/5$ 时，保留三标记损失后，它能保证 $1.47956579\Theta$，该公式的精确系数仍小于 $1.479736$。即使无限细化同一积分也达不到 $1.48035$。这个上限只约束该公式。[002 §3.2、§5、§7.1](https://github.com/ZougeKanade/math/blob/429abcd1c9cf042cc5e9678dd61b9703db544689/preprints/002-chen-windows/Manuscript.tex) · [独立复核，第 4 部分](../workers/red2-three-sources-20261206/independent-05-review.md)

**实际通过的接法。** 对起始筛 $z=N^{0.143}$、水平 $N^{0.5709}$，把筛素数分成小、大两段。记两段“没有素因子整除”的指示为 $J,I$。小段的上下包络为 $S^+\ge J\ge S^-$，大段只使用下筛权 $R^-\le I$。可用下面的下界代替原组合。
$$
R^-S^+-(S^+-S^-)\le IJ .
$$
理由是右端减左端恰等于 $(I-R^-)S^+ +(1-I)(S^+-S^-)+I(J-S^-)$，三项均非负。小段修正项只含小模数，经典半水平分布已够。取截断深度 $k$，小素数截止指数 $\nu=\kappa/(8k+12)$，固定小量 $\kappa>0$ 后，裸修正的代价是 $O(k4^{-k}/\kappa)\Theta$，可在取 $N$ 极限前压到任意给定预算。其余真正带符号的下筛串逐一装入 §2.1 的三个模数箱，再用 §3.3 分离。难点在第四个因子较大时，把第三、第四个因子放在同一列，偶数位置的立方约束恰好付得起；较小时首次装不下可挪动两列的剩余容量，已经装入的因子无须搬动。[冻结作者推导，含四种分支和严格余量](../workers/red2-three-sources-20261206/002-A7-synthesis.md) · [独立签署](../workers/red2-three-sources-20261206/independent-05-review.md)

合上 A6 的单标记上筛，沿全部偶数有
$$
\liminf_{2\mid N,\ N\to\infty} M(N)/\Theta(N)
  \ge (2/3)\,2.22072178156\ldots=1.48048118770\ldots .
$$
取安全系数 $1.48035$ 留约 $0.00013119\Theta$ 余量。**只就 A7 的充分计数接口，结论为「补上」；信任层级是给定 002 §2.1 输入的、经非作者复核的纸面推论。** #8251 若另要求最初未经改写的 Rosser 权本身有小误差，本次没有交付那个更强命题。002 修订 1 未经同行评审，底层谱论没有在这次复核中重新证明；也没有这整个推论的 Lean 证书。冻结及哈希 · [复核结论](../workers/red2-three-sources-20261206/independent-05-review.md) · [002 证据说明](https://github.com/ZougeKanade/math/blob/429abcd1c9cf042cc5e9678dd61b9703db544689/preprints/002-chen-windows/Evidence.md)

| 仍在原五次根候选上 | 原数字 | 采用新分母后的数字 | 该数字能做什么 |
|---|---:|---:|---|
| G1，半素数起头的整行计数 $U_2/M$ | 上界 2.67515 | 上界 **2.49724** | 沿用 A9 的 $\limsup U_2/\Theta\le (8/3)\log4$。距目标 1.45 仍多 1.04724，属「缩小」 |
| G4，五块三因子真数减模型数 $R_E/M$ | 充分门槛 3.609% | 充分门槛 **5.330%** | 在 A8/A10 的盒支出下，$0.295-C_f/1.48035>0.05330$。多容许 1.721 个百分点，逐点超额尚待证 |
| G5，潜在全局漏点上的合计 $J/M$ | 充分门槛 71.05% | 充分门槛 **72.999%** | 在同一盒支出下，$1-(C_f+C_s)/1.48035>0.72999$。多容许 1.949 个百分点，须在那个偶数上守住 |

这里 $C_f=0.357786062252\ldots,\ C_s=0.041914177563\ldots$。G4、G5 的两笔正支出仍采用王、朱、宋 v1 命题 4.1 在原区域的应用。G2 的逐点扣除 $0.62M$、G3 的逐点扣除 $0.17M$ 都没有从这个分母得到。G6 仍需解析有效起点或补齐计算范围。此前逐项核实和常数公式 · [王、朱、宋 v1，命题 4.1](https://arxiv.org/html/2612.04863v1#S4)

## 2　把粗糙指数改成 0.27，哪些项真的消失

002 定理 1 在每个固定比例窗 $0<A<B<1$ 对每个充分大偶数给出 $P+B_{2,\mathrm{distinct}}\ge c(B-A)\mathfrak S(N)N/\log^2 N$，其中补数的最小素因子严格大于 $N^\eta$。依次取 $\eta=0.267,0.2695,0.27$，对应 $c=0.052,0.0092,0.00064$。在中央窗，第三行至少给 $0.00042666\ldots\Theta$ 的素数或互异半素数补项。下界允许全部由半素数提供。[002 定理 1、式 (1)–(2)](https://github.com/ZougeKanade/math/blob/429abcd1c9cf042cc5e9678dd61b9703db544689/preprints/002-chen-windows/Manuscript.tex)

两个加数均改用 $N^{0.27}$ 门槛。令 $Z_{ij}$ 数中央有序配对中两端分别有 $i,j$ 个素因子的项，因子个数按重数计；以下各项和分母 $M_{.27}$ 都按新集合计数。四个因子的乘积大于 $N^{1.08}$，因此所有 $Z_{i4},Z_{4j}$ 精确为零。若 $u<v<w$ 是三因子，则 $u>N^{1/4}$，原题的 II、III 区和“小乘积区”都空了，仅余原 IV 的两块，重复因子贡献 $O(N^{1-.27})=o(\Theta)$。仍有同点恒等式
$$
 B_{2,.27}=U_{2,.27}-Z_{22} -Z_{23},\qquad
 P=M_{.27}-B_{2,.27}-Z_{13}.
$$
$Z_{13}$ 在这个精确式中包括重因子。[原区域定义](red2-missing-inputs.zh.md) · [002 §1](https://github.com/ZougeKanade/math/blob/429abcd1c9cf042cc5e9678dd61b9703db544689/preprints/002-chen-windows/Manuscript.tex)

**先看旧的扣款能否在新集合兑现。** 对一批 $X<N\le2X$ 偶数，方括号表示把各点的计数先相加、再除以同批 $\sum M_{.27}$。设
$$
 a=\log((1-\eta)/\eta),\qquad b=\int_\eta^{1/3}
 \frac{\log((1-2x)/x)}{x(1-x)}\,dx,\qquad L=1+a+b .
$$
$a$ 来自两个素因子按大小排序，$b$ 来自依次积分三个素因子并用素数定理计数最大因子。对有序 $n_1+n_2=N$ 在中心区域用矩形逼近，两边的一元密度在区间合计时相乘，故 $[Z_{ij}]=a_i a_j/L$，其中 $(a_1,a_2,a_3)=(1,a,b)$。据此 $a=0.9946225751\ldots,\ b\approx0.08340$。该推导给区间加权平均，缺少对指定偶数的误差控制。[旧的区域平均证明及中心面积](../workers/red2-core-round-20261205-01-r3/round3-author.md) · 新数值与积分夹逼

| 量，以各自的 $M$ 为单位 | 五次根 | 0.27 | 要紧的变化 |
|---|---:|---:|---|
| 整行 $[U_2]$ | 1.38629 | 0.99462 | 平均降低 |
| 双半素数 $[Z_{22}]$ | 0.68458 | 0.47607 | 原逐点下限 0.62 已超过新平均 |
| $[Z_{23}+Z_{24}]$ | 0.20789 | 0.03992 | $Z_{24}=0$，原逐点下限 0.17 也超过新平均 |
| 素数配半素数 $[B_2]$ | 0.49382 | 0.47864 | 距 $2/3$ 的合计波动预算从 0.17284 增至约 0.18803 |
| 两个扣项之和若能达到其联合均值，整行容许多大 | 1.55914 | 约 1.18265 | 新值为 $2/3+a-a/L$，仍要求同一偶数达到扣除条件 |

因此把 G2、G3 的旧下限直接搬过来，会得到两条可由新平均**反驳**的逐点命题。一组符合新均值方向的预算示例是整行至多 $1.12M_{.27}$，两笔至少 $0.43M_{.27}$、$0.025M_{.27}$，这样 $B_{2,.27}\le0.665M_{.27}$。这三条只演示如何核算，均未得到逐点证明。两组预算的复算

**再看每个偶数能保证的数。** 002 的 $1/4$ 下筛给 $M_{.25}$ 的下极限至少 $0.8522053W$。把 §7.4 的 10,000 个有向上界积分小格按最小素因子指数 $0.27=1/4+24/1200$ 原样分成 4,224 格与 5,776 格。两组的三因子上界分别为 $0.21596358929789W$ 与 $0.28332283746262W$，相加精确等于作者的 $0.49928642676051W$。另外，被删去的双因子窄带至多 $0.35220050279772W$。边界或重复因子由 $o(\Theta)$ 吸收。在同一 $N$ 上从**总数下界**减去两个被删类的**上界**，得到
$$
 \liminf M_{.27}/\Theta\ \ge\ (2/3)(0.8522053-0.35220050279772-0.21596358929789)
   =0.18936080526\ldots .
$$
留下的三因子有 $\limsup Z_{13}/\Theta\le 0.1888818916417\ldots$。以上两个界单独相除，只能保证其比值上极限至多约 0.99748，远超原来的 0.295 预算。原半水平整行上筛在新指数仍给 $\limsup U_{2,.27}/\Theta\le(8/3)a$，配这个分母只得到 $U_{2,.27}/M_{.27}$ 上极限至多 14.00674。这里报告的是指定算法可兑现的界。[002 §7.4 积分和带宽上界](https://github.com/ZougeKanade/math/blob/429abcd1c9cf042cc5e9678dd61b9703db544689/preprints/002-chen-windows/Manuscript.tex) · [原有理数逐格算法](https://github.com/ZougeKanade/math/blob/429abcd1c9cf042cc5e9678dd61b9703db544689/preprints/002-chen-windows/certificates/upper.py#L106) · 按新边界的复算

原 IV 的模型权均为 $6/5$，因此新模型 $H_{.27}=(2.4\,b/3+o(1))\Theta$，系数小于 0.066728。如果继续用 G4 的三因子预算 $0.295M_{.27}$，以上界相除只留出约 **−5.74%** 的保守超额配额。即使将三因子预算增至 $M_{.27}/3$，也只有约 **−1.91%**。新 G5 因其余小类仅剩 $o(\Theta)$，同法得到保守的充分门槛 **64.76%**。例如只在假定全局无解的偶数上证 $J_{.27}\le0.6476M_{.27}$ 即有严格余量。这比在五次根上允许的 72.999% 更严。新平均中三因子只占约 4.01%，说明还值得问同点上下界之间能否互相补偿。仅凭三份材料，改用 0.27 的收益限于删类和平均预算，无法据此替换冻结路线。[模型归一化](../workers/red2-core-round-20261205-01-r3/round3-author.md) · 两种支出的复算

## 3　工具仓的四个分布水平能用在哪些余类上

“光滑移动余数”要求在一次对所有模数求和时用**同一个**整数 $a$，满足 $0<|a|\le x^{1+o(1)}$，且最大素因子 $P^+(|a|)\le x^{o(1)}$。$a=2^k$ 是合适的例子。红二取 $a=N\asymp x$ 并允许每个偶数 $N$，包括 $N=2p$、$p$ 为大素数的情形。对每个 $q$ 单独改写余类代表 $N\bmod q$，无法提供所有模数共用的光滑位移。[工具仓四项纪录及其条件](https://github.com/Visio-Vanitas/goldbach-sieve-parity-toolkit/tree/45d84ca2e8d1cbf91c205cdf0f42d087002edae4) · [002 §2.1 对一般可比位移的处理](https://github.com/ZougeKanade/math/blob/429abcd1c9cf042cc5e9678dd61b9703db544689/preprints/002-chen-windows/Manuscript.tex)

| 仓库标出的权或问题 | 水平 | 减去 A7 的 0.5709 | 距 G1 的 0.797 | 距放宽目标的 0.712 |
|---|---:|---:|---:|---:|
| 双重可分解的素数模权 | $107/189=0.566138$ | −0.004762 | 0.230862 | 0.145862 |
| 三线性模权，$q_0=e$ | $3092/5409=0.571640$ | +0.000740 | 0.225360 | 0.140360 |
| 上筛串 $D^+$ 的几何分解 | $7/12=0.583333$ | +0.012433 | 0.213667 | 0.128667 |
| 三重可分解的素数模权，$q_0=1$ | $139/228=0.609649$ | +0.038749 | 0.187351 | 0.102351 |

G1 的这条充分路线需要中央素数源与中央粗半素数源，在同一偶数的移动余类上同时有匹配的下筛、上筛分布。根据筛函数计算的临界值约为 0.79685 和 0.71161，表中采用冻结时留有余量的 0.797 和 0.712。即使暂时只比数字，四行也都够不到 G1。[G1 的两序列推导](red2-missing-inputs.zh.md) · 分数差的复算

**形式化覆盖。** `dplus_7_12_full_arbitrary_length_theorem` 对每个满足上筛条件的有限实数列、每个 $\nu\in[0,1/3]$，给出满足 Version B 不等式的三列分割。相邻定理在 $7/12+\epsilon$ 用六个同样大的因子证明该几何方法的阻碍。二者均可用于相应几何子问题。把四个数合在一起的 `smooth_moving_four_records_of_automorphic_inputs` 则接收 `SpectralLargeSieveDispersionInput`，其 `level_bounds_at_ks` 字段已经包含四个等式。公理审计允许这类**显式传入**的解析结构。A7 的逐点结果来自第 1 节一般位移上的带符号下筛，光滑位移上的纪录可作为方法参考。[几何定理和六因子阻碍](https://github.com/Visio-Vanitas/goldbach-sieve-parity-toolkit/blob/45d84ca2e8d1cbf91c205cdf0f42d087002edae4/lean/SieveParity/DPlusSevenTwelfths.lean#L406) · [解析结构与合成定理](https://github.com/Visio-Vanitas/goldbach-sieve-parity-toolkit/blob/45d84ca2e8d1cbf91c205cdf0f42d087002edae4/lean/SieveParity/AutomorphicInterfaces.lean#L178)

## 4　0.51895 压低的量，以及真正需要抵消的和

取 $2\le z_0\le z_1$，$S$ 为任意有限集，所有 $n\in S$ 满足 $1\le n<z_1^3$。下权 $w^-(n)$ 不超过“没有小于 $z_0$ 的素因子”的指示。上权 $w^+(n,q)$ 非负，且至少等于同一条件在 $n/q$ 上的指示。对不同素因子 $z_0\le q<z_1,\ q\mid n$，令
$$
 \widetilde W(n)=w^-(n)-\tfrac12\sum_q w^+(n,q),\qquad \lambda(n)=(-1)^{\Omega(n)} .
$$
实际 Lean 定理 `zero_z0_chen_weighted_goldbach_sum` 给出
$$
  \sum_{n\in S}\widetilde W(n)-\sum_{n\in S}\widetilde W(n)\lambda(n)
   \le 2P_1+P_3^*+E_{\rm sqful}.
$$
$P_1$ 数 $S$ 中至少为 $z_0$ 的素数；$P_3^*$ 数恰有三个素因子、只有一个指定带内素因子且其平方不整除的粗数；最后一项处理指定带内的平方因子。取 $S=\{H-p\}$ 并保持范围后，若左边严格大于后两项，就得到一个双素数表示。这是已形式化的有限不等式。[实际顶层声明及权的假设](https://github.com/Visio-Vanitas/goldbach-sieve-parity-toolkit/blob/45d84ca2e8d1cbf91c205cdf0f42d087002edae4/lean/SieveParity/ZeroZ0ChenWeightedLiouville.lean#L274)

作者脚本优化的是**暂且取走有符号和后**，主项下估计 $T_1-T_2-P_3^{*,\rm UB}$ 转正所需的水平。三项共享试探水平时，优化值约 0.51895；三因子换筛只给半水平时约 0.52063。原程序对积分用中点求积，主积分 160 段，三因子项用二维 60 段，另做参数网格和二分。这里按数值结果引用，没有把小数最后一位作为严格阈值。用于存在性还须带权 Liouville 和低于正余量，并处理平方因子误差。G1 所需的量却是 $U_2/M$，两处的权、计数对象和证明方向都不同。与 G4、G5 相邻的是能否保持同点带符号抵消；L08 的原判保留。[作者的积分和扫描程序](https://github.com/Visio-Vanitas/goldbach-sieve-parity-toolkit/blob/45d84ca2e8d1cbf91c205cdf0f42d087002edae4/verification/pkg1_sieve_hecke/verify_dplus_7_12_and_wchen.py#L418) · [原调查 L08](red2-discussion-survey.zh.md)

## 5　工具仓已覆盖每个偶数的大乘子段，剩余是 $m=1$

**Dirichlet GRH 在主仓已证，可直接用。** 此处需要所有模 $q\ne0$ 的 Dirichlet 特征 $\chi$ 在 $\Re s>1/2$ 的 $L(s,\chi)\ne0$，平凡特征的 $s=1$ 除外。主仓 `ResearchSupport.GRH` 导出 `LFunction_ne_zero_of_half_lt_re : DirichletLNonvanishingRightOfHalf`，证明项为 `New.grh`。工具仓 `ChowlaMajorArcRM.DirichletGRH` 展开后的量词、特征、实部、不等号、例外条件以及 $L$ 函数逐字一致，`ZArith.DirichletGRH` 是它的别名。因此在同时导入这两模块的环境中，能直接把 `LFunction_ne_zero_of_half_lt_re` 传给 `ZArith.prime_rough_reflected_chowla_of_grh`。此项分类为**已证可直接用**；1A、1B 都只需要这一种 Dirichlet GRH。[主仓无假设定理](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/6a90bb75894d4b85c16e6881f47f748fc76a55ed/lean/ResearchSupport/GRHSource/Main.lean#L8) · [主仓完整挑战类型](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/6a90bb75894d4b85c16e6881f47f748fc76a55ed/lean/CheckerSuite/GRHConsumer.statement) · [工具仓输入定义](https://github.com/Visio-Vanitas/goldbach-sieve-parity-toolkit/blob/45d84ca2e8d1cbf91c205cdf0f42d087002edae4/lean/GoldbachChowlaUpstream/ChowlaMajorArcRoughMoebius.lean#L23) · [1A、1B 的实际声明](https://github.com/Visio-Vanitas/goldbach-sieve-parity-toolkit/blob/45d84ca2e8d1cbf91c205cdf0f42d087002edae4/lean/ZArith/EndToEndGRH.lean#L36)

主仓固定提交 `6a90bb75894d4b85c16e6881f47f748fc76a55ed`；证明来自 `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`，主仓将模块纳入自己的基线。上游独立回放对五条定理记录的公理均为 `propext`、`Classical.choice`、`Quot.sound`，复核页另给内核及外部检查器结果。上游社区仓也可从 `src/Main.lean` 找到无假设的两个出口，`New.zeros_on_line` 在内部接收已证的 `New.grh`。主仓 `CheckerSuite.GRHConsumer` 导入 `ResearchSupport.GRH` 并一次消费五条定理。工具仓和主仓均为 Lean 4.36.0，Mathlib 均锁 `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`。主仓允许在任务导入清单列入 `ResearchSupport.GRH` 后使用这些定理。本轮做了类型比对和工具仓静态审计，跨仓调用未另编译。主仓这个专用 GitHub Actions 工作流的公共 runs 接口本次返回空列表；可核的独立运行回执来自上游，不把工作流配置当作本次运行。[主仓导入说明](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/6a90bb75894d4b85c16e6881f47f748fc76a55ed/lean/vendor/grh-compact/README.md) · [社区仓固定版本](https://github.com/leanprover-community/riemann-hypothesis/blob/e384746c3ccd6a7c03c49fa8caf636cc029d5aaf/src/Main.lean) · [独立核验页](https://math.mit.edu/~drew/shortgrh/) · [公理输出](https://math.mit.edu/~drew/shortgrh/compact-axioms.log) · [工具仓审计入口](https://github.com/Visio-Vanitas/goldbach-sieve-parity-toolkit/blob/45d84ca2e8d1cbf91c205cdf0f42d087002edae4/lean/AxiomsAudit.lean)

**1A 的确是逐个 $H$。** 对每个固定 $0<\epsilon<1$，存在 $C,H_0$，对每个 $H\ge H_0$ 的偶数，令 $L=\log H,\ z=\exp(L^{3/4}),\ W=\lfloor H^{1/100}\rfloor$。对每个满足 $W^2\le M_2,\ 4M_2W^2\le H$ 的素数区间尺度，两种 $g=\lambda,\mu$ 均有
$$
\left|\sum_{\substack{W^2<m<H\\P^-(m)>z}}\mu(m)
 \sum_{\substack{M_2<p\le2M_2\\p\ \mathrm{prime},\ mp<H}}g(H-mp)\right|
 \le C H/L^{9/4-\epsilon}.
$$
选 $0<\epsilon<1/4$ 即为 $o(H/\log^2H)$。相邻的 1B 把内层素数换成粗数 $r$ 并乘 $\mu(r)$，上界为 $CH/L^{2-\epsilon}$。Lean 的筛选谓词虽含 `m = 1 ∨ …`，外层开区间 $m>W^2$ 已排除了 1。审计清单列出两个顶层定理，全仓编译和逐条公理结果采用作者记录。[1A、1B 的完整类型](https://github.com/Visio-Vanitas/goldbach-sieve-parity-toolkit/blob/45d84ca2e8d1cbf91c205cdf0f42d087002edae4/lean/ZArith/EndToEndGRH.lean#L36) · [作者编译与公理范围](https://github.com/Visio-Vanitas/goldbach-sieve-parity-toolkit/tree/45d84ca2e8d1cbf91c205cdf0f42d087002edae4)

**把乘子压到 1 具体是什么意思。** 同一个 $H$ 上许多 $m$ 的带符号和很小，不能抽出其中一行。走到 $m=1$ 时内层要一直允许 $p\asymp H$，例如 $H/3<p<2H/3$。原范围要求 $M_2\le H/(4W^2)$，同时也排除了这个中央区间。最简单的无乘子原型是 $\sum_{p\in I}g(H-p)$；要付红二的账，还必须保留相应的筛选或模数权。两个实际消费者如下。[1A 的区间与权](https://github.com/Visio-Vanitas/goldbach-sieve-parity-toolkit/blob/45d84ca2e8d1cbf91c205cdf0f42d087002edae4/lean/ZArith/EndToEndGRH.lean#L36) · 冻结的两个消费者

| 实际消费者 | 去掉乘子后要在同一个 $N$ 上控制什么 | 需要多强 |
|---|---|---|
| G5 | $J=B_2+V_E-Z_{E,2}-H_E$。$V_E$ 数一端为五区三因子、另一端为任一粗候选的配对；$Z_{E,2}$ 扣掉另一端恰为半素数的配对；$H_E$ 是同五区加权模型 | 在每个充分大的**假定全局无解**偶数上证 $J\le0.72999M$ 即够，沿用第 1 节的支出。1A 没有给出这些筛选和同一偶数的比值 |
| 设计 1 的 $D(N)$ | 取 $\alpha=N^{.495},\,y_k=N-\alpha k,\,f(n)=\Lambda(n)\mu(N-n)$。令 $\Delta_i(k,y)$ 为 $n<y,\ n\equiv N\bmod k$ 上 $f(n)\log^i(N-n)$ 的和减去全部 $1\le n<y$ 上同一和的 $1/\varphi(k)$。求 $\displaystyle D(N)=\sum_{k<(N-1)/\alpha,\ (k,N)=1}\mu(k)\{\log k\,\Delta_0(k,y_k)-\Delta_1(k,y_k)\}$ | 在每个充分大的假定漏点上证 $D(N)\ge-\mathfrak S(N)N/(64\log N\log\log N)$ 即够。需保留严格移动截点、同余类和对数权。之前的粗下界所用尺度约为容忍量的 $64(1+a_N)\log N\log\log N$ 倍，$0\le a_N\le1$；本材料没有缩小它 |

1A 的 GRH 输入已经交付。上表是无乘子端需要落实到的真实算术陈述；普通无权的区间和即使能控，也还要证明它如何给相应权重和截点。若选择连到 $D(N)$，只需要该表的单侧余量。设计 1 独立推导与逐项数值复核 · [窗口与尾项说明](../workers/red2-discussion-survey-20261205/parity-designs.md)

## 6　003 和替换模型究竟排除了什么方法

**003 定理 1、2。** 对固定正整数 $K$，允许给全部素数 $p<N$ 取 $0\le w_N(p)\le C$，$N-p$ 为素数时强制为零，$\Omega(N-p)>K$ 时强制为一。对每个 $d\le N^\theta$，先在区间 $I$、小模数 $q\le(\log N)^B$ 和余类 $h\bmod q$ 上取 $\left|\sum_{p\in I,\ p\equiv h(q),\,d\mid N-p}(w_N(p)-1)\right|$ 的最大值，再对 $d$ 求和，记为 $D_\theta$。它与上一节的 $D(N)$ 有不同的符号、权和量词。[003 §§1.1–1.4](https://github.com/ZougeKanade/math/blob/429abcd1c9cf042cc5e9678dd61b9703db544689/preprints/003-fixed-layers/Manuscript.tex)

定理 1 将算术可行水平的上确界 $\Theta_K$，等同于有界单纯形密度的可行上确界、以及无穷多个网格分母上的线性规划可行上确界。任一**严格较低**水平存在固定 $C$，对任意固定 $A,B,J>0$ 及充分大 $Y$，除 $O(Y/\log^JY)$ 个偶数外可在 $Y\le N<2Y$ 的实际素数上选权，使 $D_\theta\ll Y/\log^A Y$。定理 2 在 $\Theta_K<\theta<1$ 时，对每个固定 $C>0$ 有 $c>0$，对每个固定 $J$ 以及除 $O_J(Y/\log^JY)$ 外的偶数，**每组**允许的权仅在 $q=1$ 的测试就有 $D^0_\theta>c\mathfrak S(N)N/\log^2N$。§7.1 给典型目标的素数对质量下界，附录 A.4 另给借粗糙陈氏输入的证明选择，附录 B 还给较弱的正比例版本。[003 定理 1、2、§7 与附录](https://github.com/ZougeKanade/math/blob/429abcd1c9cf042cc5e9678dd61b9703db544689/preprints/003-fixed-layers/Manuscript.tex) · [作者证据说明](https://github.com/ZougeKanade/math/blob/429abcd1c9cf042cc5e9678dd61b9703db544689/preprints/003-fixed-layers/Evidence.md)

$\Theta_1=0,\ \Theta_2=1/2$，第二层在 $1/2$ 端点也不可行。证明中，在小于 $1/2$ 时可以把补偿质量放在中间的双因子层，而到端点时其对称消去约束与总质量冲突。$K=3,4$ 没有给出相应精确数值。公开的 $K=3,n=12,\eta=1/4,C=7$ 有理数例子是**同一组赋值**在 $1/2$ 通过、在 $61/120$ 失败，后者的单标记、双标记变差分别为 $5/2,1/3$。本机已重跑。把此例当成 $\Theta_3$ 的上界会弄反量词。M4 的论文路一度误报 $\Theta_2=1/3$，已按论文 §1.4、配套说明和另一路的原文定位更正。[003 原文](https://github.com/ZougeKanade/math/blob/429abcd1c9cf042cc5e9678dd61b9703db544689/preprints/003-fixed-layers/Manuscript.tex) · [网格原程序](https://github.com/ZougeKanade/math/blob/429abcd1c9cf042cc5e9678dd61b9703db544689/preprints/003-fixed-layers/certificates/grid.py)

对红二的含义很具体。低于 $1/2$ 的这类整除测试与“删光素数伙伴”相容，单凭它们无法给出一个对这类改权保持有效的素数伙伴正下界。高于门槛的障碍也只覆盖几乎所有偶数。若 $N$ 恰是**全局漏点**，取 $w_N\equiv1$ 就同时满足全部规则，并有 $D_\theta=0$，任意测试水平都如此。故它没有否定真实未经改权的 G1–G4 中任何具体数值，也无法单独交付 G5。这个例子解释了为何优先找可能漏点上的独有约束。[003 式 (1)、(2)、(9)](https://github.com/ZougeKanade/math/blob/429abcd1c9cf042cc5e9678dd61b9703db544689/preprints/003-fixed-layers/Manuscript.tex)

**工具仓第 4 项的两种 Type I 清理。** Type I 指先固定一侧、用另一侧较长的单变量平均来估计。工具仓第 1 路声称对每个偶数及两边长均至少 $N^\delta$、$ML\asymp N$ 的盒子，在 $D\le\sqrt{ML}/\log^B N$ 范围清理这类项，并给出 $N=30030$ 短侧失效的精确有限例。余下的六变量等式为
$$
 n_2p_1v_1-n_1p_2v_2=N(n_2-n_1),
$$
要求保留两边算术符号。第 2 路在已证的 Dirichlet GRH 下，作者对特定 Chen 权、与 $d$ 无关的除数系数及 $z\asymp H^{1/3}$ 给出 $H^{1/2+o(1)}(z+\sqrt D)$ 的 HB3 单项上界，$D=H^{3/5}$ 时为 $H^{5/6+o(1)}$。两套出处是研究说明、有限程序和日志，没有从该上界到五区行或 $D(N)$ 全和的顶层 Lean 声明。适用范围不同的 Type II 带符号项仍须控制。[两种方法、范围及出处](https://github.com/Visio-Vanitas/goldbach-sieve-parity-toolkit/tree/45d84ca2e8d1cbf91c205cdf0f42d087002edae4) · [第 1 路程序](https://github.com/Visio-Vanitas/goldbach-sieve-parity-toolkit/blob/45d84ca2e8d1cbf91c205cdf0f42d087002edae4/verification/pkg3_typeI_and_obstructions/verify_z9_typeI_clearance.py) · [第 2 路程序](https://github.com/Visio-Vanitas/goldbach-sieve-parity-toolkit/blob/45d84ca2e8d1cbf91c205cdf0f42d087002edae4/verification/pkg3_typeI_and_obstructions/verify_w18_hb3_typeI.py)

**工具仓的稀疏替换容量。** 令 $K_{\rm swap}$ 为从素数集合中删去、再用合数补回的数量，替换后权取 0 或 1。作者的 B1–B3 论证还要求傅里叶误差在全圆或 $Q=\sqrt H$ 的检测族有平方根界 $B\ll\sqrt H(\log H)^C$。在这些假设下 $K_{\rm swap}\ll_C H(\log\log H)^2/\log^3H=o(H/\log^2H)$，故该模型无法在保留所述精度时替换哥猜主项规模的质量。中间界是 $K_{\rm swap}\le U_y+\pi(y)(4B+\log H)/\log(H/2)$。作者还给有界改权的两种容量门槛，对称或半窗约束下 $M_{\min}\ge(1-\theta/2)^{-1}\to2$，全窗可自由补偿时 $M_{\min}\ge(1-\theta/4)^{-1}\to4/3$。这限制特定模型的作假能力，未给真实配对计数的逐点界。003 允许一般有界实权并限制移动因子层，两者不能互相扩大量词。[仓库容量结论和必要前提](https://github.com/Visio-Vanitas/goldbach-sieve-parity-toolkit/tree/45d84ca2e8d1cbf91c205cdf0f42d087002edae4) · [有限有理证书与模型检查](https://github.com/Visio-Vanitas/goldbach-sieve-parity-toolkit/blob/45d84ca2e8d1cbf91c205cdf0f42d087002edae4/verification/pkg3_typeI_and_obstructions/verify_w20_u4_capacity.py)

## 7　把 Dirichlet GRH 计为已证后，旧结论怎样更正

以下以 2026-12-06 的主仓定理作对照。上一批 L14 引到的 `New.zeros_on_line` 是内部推论，须继续读到顶层 `LFunction_ne_zero_of_half_lt_re := New.grh` 和 `LFunction_eq_zero_re := New.zeros_on_line New.grh`。主仓的半平面无零与带内零点在线两个接口均已证。下列项另需的算术输入各自列出。工具仓第 3 项没有额外的更一般 $L$ 函数 GRH 要求；圆法短窗、高阶相关和谱分布等属于不同命题。[主仓定理](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/6a90bb75894d4b85c16e6881f47f748fc76a55ed/lean/ResearchSupport/GRHSource/Main.lean#L8) · [主仓五条定理核对](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/6a90bb75894d4b85c16e6881f47f748fc76a55ed/lean/CheckerSuite/GRHConsumer.statement) · [独立公理审计](https://math.mit.edu/~drew/shortgrh/compact-axioms.log)

| 原缺口 | 已证 GRH 怎样影响它 | 本次交付后的状态 |
|---|---|---|
| G1 | 单个特征的误差可用，两个真实序列的共同高水平分布仍缺 | 002 改进逐点比值上界至 2.49724；目标 1.45 仍开 |
| G2 | 单余类边际数无法给同一偶数的双半素数正密度 | $Z_{22}\ge0.62M$ 仍开 |
| G3 | 一个 Dirichlet $L$ 函数的零点控制未估计两种乘积同时发生的次数 | $Z_{23}+Z_{24}\ge0.17M$ 仍开 |
| G4 | 五块上的三素因子与另一端素性同点相关仍缺 | 002 与既有盒支出允许 5.330%；实际超额仍开 |
| G5 | 大乘子反射和能逐点使用。无乘子、真实权重的同点估计仍缺 | 改善后的目标为漏点上 $J/M\le0.72999$，仍开 |
| G6 | GRH 的全称量词没有给本路线各渐近不等式的共同有效起点 | 已发表连续核验至 $4\times10^{18}$，仍需起点或补验 |

| 原调查的线索 | 更正或保留的判定 |
|---|---|
| L01，候选总量 | 变化由 002 的逐权转移产生。A7 的充分计数推论已独立复核，仍标明预印本解析输入 |
| L02，截断三因子 | 新分母可用于原帖限定最大素因子 $\le N^{0.43917}$ 的预算，仍需其盒上界。该支持没有覆盖全部三因子 |
| L03，短窗好偶数 | 原记录里的 Dirichlet GRH 前提已满足；39%、20% 等各自还看相应短窗估计和所数性质。每窗有一部分好点，无法指定中心就是好点 |
| L04，半素数矩形 | 该矩形的平均或排除例外结果仍只覆盖原矩形 |
| L05，半素数窄段 | 13% 那项所数的第一端是素数，无法给 G1 整行 |
| L06，三因子与哪一端配对 | 红二 G3 首端必须有两个素因子，原线索的首端是素数 |
| L07，$6/5$ 模型权 | 旧筛法超支针对具体系数，单余类 GRH 未修复超支 |
| L08，有符号陈氏权 | 有限不等式可用。主项优化和移位 Liouville 抵消分开，见第 4 节 |
| L09，漏点检测器 | 有限定理的 $M/199$ 仍未达到蓝组阈值 |
| L10，例外指数 $29/225$ | 固定仓中的 `upstream_dirichletGRHInput` 已直接装入两个主定理；`compact225_sumEndpoint_of_zerosOnLine` 从零点定理加其内部 DS6 构造导出端点。端点控制例外总数，仍可容许一个例外。[端点桥](https://github.com/wangyafu/goldbach-endpoint-29-225/blob/38098b6bb687468d85a46cc77436470335c95a7a/b1/GoldbachB1/GRHBridge.lean) |
| L11，单点 Chowla 分解 | 双线性大乘子段新增了能用的定理；原候选在分解中两端均非典型、无乘子的部分仍待付清 |
| L12，有限计算 | 已核验端点和待接区间取决于实际计算与解析起点 |
| L13，已反驳的上界 | 两个旧上界的反驳继续有效，支持、方向与 G2 的下界不同 |
| L14，GRH 与圆法工具 | Dirichlet GRH 更新为**已证可直接用**。圆法的短窗不等式仍需对应的算术输入，G5 与 $D(N)$ 的逐点缺口见第 5 节 |
| L15，重复出现的半素数输入 | 最终仍需原来缺失的半素数比例；没有从 GRH 推出该数 |
| L16，显式稀疏序列 | 序列内几乎所有仍允许例外，也没有覆盖每个充分大的偶数 |

以上编号对应 [原调查逐条证据](red2-discussion-survey.zh.md) 和 原线索台账。

| 六类绕法 | 计入 GRH 后的决定 |
|---|---|
| P01，双线性估计 | 大乘子 1A 可用，仍需 $m=1$ 端的真权估计 |
| P02，渐近筛和分布水平 | 普通 Dirichlet 无零不能单独给出 $\Lambda(n)\mu(N-n)$ 的扭曲分布或设计 1 的单侧容忍量 |
| P03，异常零点二分法 | Dirichlet 实特征在 $1/2<\beta<1$ 不可能有实零点。删去“存在靠近 1 的异常零点”分支；依赖这种零点产生偏向的有利估计没有可触发的 $N$。只研究无异常零点分支，仍需同一偶数上的相关控制 |
| P04，Liouville 和短窗平均 | 平均范围和例外集合依旧存在 |
| P05，增加一个自由度 | 多出的乘子、移位或变量求和带来抵消。从该和抽出规定的一行仍缺估计 |
| P06，漏点结构 | 有限恒等式可用；排除一个满足它们的真实漏点仍需足够强的上界 |

| 三回合里明确使用 GRH 的旧尝试 | 现在可取的前提和仍缺的算术量 |
|---|---|
| R1-3.3.5-03 | 单余类边际已具有 GRH 工具；固定 $u,v$ 的 $1_{\mathbb P}(w)1_{\mathbb P}(N-uvw)$ 仍为两个素性同时出现，原三片的 $0.0056M$ 未得到 |
| R1-3.2.1-02 | 单模平方根界可用；逐项累加到 $N^{8/15}$ 仍会付 $N^{31/30}$ 乘对数幂，需要有符号聚合 |
| R1-2.2.1-03 | 区间内单特征可估；到平方根逐模相加过大，还要求另一个因子为素数 |
| R1-2.2.2-03 | 低段单模边际误差可压低，去掉余因子的素性会丢一个对数；该素性仍要恢复 |
| R1-3.1.4-03 | 单行等分布工具可用；同时检验两个素性的三素数相关仍缺 |
| 第 2、3 回合复用上述尝试 | 复核了两回合的机制清单，没有另外以 GRH 为唯一前提的待解项。第 3 回合的反射恒等式、五块超额原封可用，新增计数下界按第 1 节接入 |

三回合机制和原卡点 · 第 3 回合记录 · 六类绕法的原始记录

## 8　版本与证据

| 材料 | 固定版本 | 本轮核到哪里 |
|---|---|---|
| ZougeKanade 002 | Revision 1，2026-12-06，v1.2.0；PDF 39 页，SHA-256 `cd800b0e6105ace38697da225430817be361ba68eed4c404bd9e38555be1ff27` | PDF、TeX、附录、公开有理数程序。重跑四顶点下界证书并按 $0.27$ 新切原程序的三因子上界。A7 条件推论另有非作者签署。[PDF](https://github.com/ZougeKanade/math/releases/download/v1.2.0/002-chen-windows.pdf) · [证据说明](https://github.com/ZougeKanade/math/blob/429abcd1c9cf042cc5e9678dd61b9703db544689/preprints/002-chen-windows/Evidence.md) |
| ZougeKanade 003 | 同一日期、修订和发布，PDF 20 页，SHA-256 `ea6cc20076499d4ac2ab50b4a1e23192e326a67c5718772f55f09d91fcd9cafe` | PDF、TeX 和有限网格证书，已重跑。作者报告部分必要方向、连续与网格的关系等曾在本地形式化，公开版没有可重建全部定理的 Lean 项目。[PDF](https://github.com/ZougeKanade/math/releases/download/v1.2.0/003-fixed-layers.pdf) · [证据说明](https://github.com/ZougeKanade/math/blob/429abcd1c9cf042cc5e9678dd61b9703db544689/preprints/003-fixed-layers/Evidence.md) |
| 两篇的源码 | `ZougeKanade/math@429abcd1c9cf042cc5e9678dd61b9703db544689` | 两个本地文件的 SHA-256 均与 GitHub Release 资产摘要一致。[发布记录](https://github.com/ZougeKanade/math/releases/tag/v1.2.0) |
| 工具仓 | `Visio-Vanitas/goldbach-sieve-parity-toolkit@45d84ca2e8d1cbf91c205cdf0f42d087002edae4` | 本机静态审计通过，实查 49 个 Lean 文件。作者在该版本报告 6,645 条本地定理声明、14/14 套程序通过。本轮未重跑全构建。已对照每条顶层声明的显式前提。[README](https://github.com/Visio-Vanitas/goldbach-sieve-parity-toolkit/tree/45d84ca2e8d1cbf91c205cdf0f42d087002edae4) · [公理审计程序](https://github.com/Visio-Vanitas/goldbach-sieve-parity-toolkit/blob/45d84ca2e8d1cbf91c205cdf0f42d087002edae4/lean/AxiomsAudit.lean) |
