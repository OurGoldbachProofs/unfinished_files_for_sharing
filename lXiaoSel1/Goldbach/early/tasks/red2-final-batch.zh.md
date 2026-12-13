# 红二拆题终稿 · 从六片真实误差缩到三片

**有一条可以少做三片真实素数估计的路线。** 计数时，先用文献上界直接支付六片中的三片。留下的三个区域仍要估实际素数，只要求它们的有符号误差在同一个偶数上合计过关。另一条路线保留六片原来的三因子目标，把半素数的充分条件从候选数的 60% 放宽到 2/3。两条路线各有开放的逐点估计。

**整批复核结论为带限定接受。** 按强哥猜为 100 分，甲线的两项开放输入分别是 96、94 分，乙线是 93、87 分，丙线的一项联合估计是 100 分。三条路线各自的前提足以推出充分大范围的正余量。乙线所需的最难估计在三条里评分最低，仍要新证明两条逐点上界。[各题评分理由](#ratings-why) · 独立复核原件

**这次实际省去了什么。** 甲线可跳过旧 C② 整块和 C④ 的高段，乙线可跳过原来要求的 60% 半素数上界。单是把已知量代入公式，甲线只评 6 分、乙线只评 5 分。这两个分数的前提分别列在主图中。逐点估计仍然开放，本批没有得到新的无条件 $1+a$。文献输入采用王、朱、宋预印本 v1 中给出的引理 3.12 和命题 4.1。命题 4.1 的证明引用了与初值不一致的筛函数极限表述，本批复核了调用条件和本地数值，未独立重证该预印本的完整乘积上界。[依据与限定](#evidence) · [预印本命题 4.1](https://arxiv.org/html/2612.04863v1#S4)

[三条可选路线](#routes) · [六个区域逐片看](#slices) · [为什么有足够余量](#arith) · [六个主题的 42 项命题和评分](#all-now) · [186 个旧节点逐一对照](#history) · [早期 A、B、C](#abc-old) · [来源与复核](#evidence)

![红二合计计数的三条可选路线与最难的开放输入](red2-final-batch-routes.png)

[放大全部 42 项的评分图](red2-final-batch-all-scores.png) · 逐题难度与评审理由

<a id="routes"></a>

## 到底少做了哪一步

固定同一个充分大的偶数 $N$。在中央区间 $N/3<p<2N/3$ 中，取素数 $p$，要求补数 $n=N-p$ 的每个素因子都大于 $N^{1/5}$。$M$ 为这批候选总数，$P$ 数其中补数也为素数的候选，$B_2$ 数补数为半素数的候选（含素数平方）。$\Theta=C(N)N/\log^2 N$，$C(N)$ 取所引论文式 (2.1) 的奇异乘积。下文三条路线每次任选一条。[仓库计数恒等式](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bc079c289aeb68e72d51cefb41f71dac3a6fd677/lean/Conjectures/Goldbach/RoughFifthBridge.lean) · [归一化](https://arxiv.org/html/2612.04863v1#S2)

| 路线 | 还须有人证明的算术量 | 接回父题 | 可以从这条路线中删去什么 |
|---|---|---|---|
| **甲 · 把六片缩成三片** | 在同一 $N$ 上，$B_2\le0.600M$ 且 $T_{\rm 留}-H_{\rm 留}\le0.00560M$。$T_{\rm 留}$ 数补数确为这三个区域中三素数乘积的候选，$H_{\rm 留}$ 是同区域的离散模型。 | 直接支付的其余合数至多 $0.2271M$，剩余模型至多 $0.1645M$，所以 $P\ge0.0028M>M/400$。 | C② 两片和 C④ 高段的独立素数误差估计。旧 C②、C④ 对任意容差的整区强命题仍开放。 |
| **乙 · 放宽半素数要求** | $B_2\le2M/3$，且**全部**大乘积互异三因子数 $T_h\le0.295M$。 | 三个小项合计最终至多 $0.0305M$，所以 $P/M\ge1-2/3-0.295-0.0305>1/400$。 | 对本条路线，原半素数 60% 上界可整条跳过。新的 2/3 上界仍须证明。 |
| **丙 · 直接估联合计数** | $B_2+T_{\rm 留}\le0.7700M$，允许两类在同一 $N$ 互相补偿。 | $P/M\ge1-0.7700-0.2271=0.0029>1/400$。 | 两个独立数额和模型 $H_{\rm 留}$ 都可以跳过。联合界本身仍是哥猜级开放题。 |

甲、乙、丙都用到同一候选数和相应的文献估计。**不能取乙的 2/3，再只证明甲的三片余项，把两条路线的余量各用一遍。** 如果输入只对假设的哥猜漏点证明，则正余量给反证；要对每一个充分大偶数都断言 $P\ge M/400$，相应的输入也须对每一个充分大偶数成立。冻结红二的全部偶数版本从 4 起，有限段另见旧 6.6。[冻结红二](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bc079c289aeb68e72d51cefb41f71dac3a6fd677/research/problems/goldbach/routes/rough-fifth-parity/tasks/L-goldbach-liouville-red2-missed-target.json) · [蓝组结论](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/e6b4efa34a9ef792fc51b7735a47019b8856c593/lean/Conjectures/Goldbach/LiouvilleReflectedMoments.lean#L35331)

<a id="slices"></a>

## 原来的六片，每一片现在做什么

只考虑 $n=uvw$、$u<v<w$ 均为素数，$u>N^{1/5}$。令 $x=\log_Nu$、$y=\log_Nv$、$s=x+y$。$X$ 数其中 $N-uvw$ 也为素数的三元组。模型 $H$ 在同一区域的有序素数三元组上施加权 $2C_{\rm twin}D(uvN)/\log(N-uvw)$，保留原来的互素条件和中央区间。每个三元组只落入一行。表内“直接支付”表示这一行的真实计数用乘积上界处理。[原定义及分区](red2-six-numbered-problems.zh.md#q3) · [乘积上界](https://arxiv.org/html/2612.04863v1#S4)

| 原区域 | $x,s$ 的范围 | 甲线上这片怎样使用 |
|---|---|---|
| C② 低 | $x\le1/4,\quad5/12<s\le11/24$ | **直接支付实际数**。 |
| C② 高 | $x\le1/4,\quad11/24<s\le1/2$ | **直接支付实际数**。至此整个 C② 的两片都能从余项研究中移出。 |
| C③ 低 | $x\le1/4,\quad1/2<s\le9/16$ | 保留 $X-\tfrac65H$。 |
| C③ 高 | $x\le1/4,\quad s>9/16$ | 保留 $X-\tfrac65H$。 |
| C④ 低 | $1/4<x\le7/24$ | 保留 $X-\tfrac65H$。最小因子超过四次方根时，已有 $s>1/2$。 |
| C④ 高 | $x>7/24$ | **直接支付实际数**。 |

保留三行的实际数之和记为 $T_{\rm 留}$，保留三行的 $6H/5$ 加总记为 $H_{\rm 留}$。三行共用一份 $0.00560M$。旧六片有符号和有可能依靠已移出的三片提供负抵消；因此“旧六片之和过关”不能仅靠删项推出“新三片之和过关”。新路线成立的原因是对移出的三片另给了实际计数上界。剩余三片即使改切成更小区间，也须真的解决同一 $N$ 上素数与素数乘积的相关。[作者逐步推导](../workers/red2-final-batch-20261205/author-math.md) · 有理区间核算

<a id="arith"></a>

## 为什么这次有足够余量

**第一步，提高同一个 $N$ 的分母下界。** 对王、朱、宋预印本引理 3.12 使用无标记的中央素数盒，筛限为 $N^{1/5}$。原来只用到筛级指数 $8/15$。这里令物理筛级由下逼近 $T_*=249/448$。最大残余筛素因子的指数记为 $t_1$。一变量分支与三变量分支的两条界在 $t_*=25/224$ 处相遇，满足 $(1+t_*)/2=153/256-3t_*/8=T_*$。对充分接近且小于 $T_*$ 的 $T$，换支点选在 $2T-1$ 与 $t_*$ 之间，高、低两侧都有严格余量来满足原文的激活条件。零、一、两个粗筛因子的实际模数在恢复小因子后仍落入经典 BV 范围。中央素数盒的总数约为 $N/(3\log N)$。代回下筛函数的局部公式，得到

$$
\liminf_{N\to\infty,\;2\mid N}\frac{M}{\Theta}
\ \ge\ \frac{1792}{747}\log\frac{797}{448}
\ =1.3819305380\ldots>1.38.
$$

所以可对充分大的每个偶数取 $M\ge1.38\Theta$。零、一、两个粗筛因子如何处理、立方与平方支撑条件及移动余类均在作者稿中逐项列出。[预印本引理 3.12](https://arxiv.org/html/2612.04863v1#S3.SS12) · [Lichtman 命题 6.1](https://arxiv.org/html/2309.08522v1#S6) · [纸面推导](../workers/red2-final-batch-20261205/author-math.md)

**第二步，直接数容易覆盖的合数。** 预印本命题 4.1 对有序素数乘积盒给 $K=6.78273257$ 的上界，控制补数同时为素数的实际个数。式 (6.1) 的几何测度在中央区间有径向宽度 $1/3$。三因子区域的系数因此为

$$
J(D)=\frac13\iint_D\frac{dx\,dy}{xy(1-x-y)}.
$$

把曲边或斜边区域从外侧用盒覆盖，按绝对值合计盒误差，先让 $N$ 增大，再缩小网格。四个互异素因子的指数均至少为 $1/5$，按升序只数一次。写成 $1/5$ 加非负增量，四个增量之和为 $1/5$。按最大指数是否超过 $0.30$、$0.35$ 分为三段，其体积份额为 $1/2,7/16,1/16$，对应的密度上界为 $2500/9,2000/7,625/2$。所得四因子几何系数至多 $653/124416$。有重复因子的补数被某个 $q^2$ 整除且 $q>N^{1/5}$，总数至多 $N\sum_{j>N^{1/5}}j^{-2}=O(N^{4/5})=o(M)$。这同时支付四因子中的重复项和重复三因子。[命题 4.1](https://arxiv.org/html/2612.04863v1#S4) · [式 (6.1)](https://arxiv.org/html/2612.04863v1#S6) · [四因子原界](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/55e72374e57f7f17b7fd947f481b090706a33344/lean/Conjectures/Cuts/Task8d07a28158b09287eb165feb.lean#L1671)

**第三步，只对保留的三片估模型。** 在这三片上模型系数均为 $6/5$，模型单项原有的系数是 2。因此剩余模型按 $12J(D)/5$ 计入。中央区间内 $\log(N-uvw)=\log N+O(1)$，$D(uvN)/D(N)=1+O(N^{-1/5})$。正项上界可扩大互素支撑，对有序素数使用素数定理及 Mertens 求和。实际筛选用命题 4.1，模型使用自己的素数三元组测度。二者在这一步的作用不同。[旧题 3.5 的同点模型推导](red2-six-numbered-problems.zh.md#q3) · [式 (6.1)](https://arxiv.org/html/2612.04863v1#S6)

| 量（按 $M$ 归一） | 有理包围给出的极限上界，以下小数向上舍入 | 最终采用 |
|---|---:|---|
| 全部四因子 $B_4$ | 0.025796606 | 与下一行、可忽略的 $D_3$ 合用 |
| 小乘积互异三因子 $T_0$ | 0.004575988 | 三个小项充分大时合计 ≤0.0305 |
| 三个小项加直接支付的 C② 两片、C④ 高段 | 0.227068062 | 充分大时 ≤0.2271 |
| 保留三片的模型 $H_{\rm 留}$ | 0.164480267 | 充分大时 ≤0.1645 |

程序用整数三角形细分及有向舍入计算了全部六片和小三因子区域，保留了各片有理上下界。有限样本另在 177 个偶数、14,017 个真实候选上核对了分区、严格端点的分类和因子计数恒等式。上述逐点渐近结论由前面的解析论证支撑。区间程序 · 完整数值 · 有限核对

**为什么到三片为止。** 若仍采用同一个 $K$ 直接支付第四片，并沿用另外各片的旧模型上界，枚举六选四后，这一证明办法给出的系数至少为 $0.60583998\Theta$。即使把四因子和小三因子全当作免费，仅依据这里的分母下界、保留 $B_2\le0.60M$ 时，可给它们之外的部分的系数也只到约 $0.55278\Theta$（按已证极限下界折算）。所以现有通用上筛和这份分母证明不足以再删第四片。这是对特定估计办法的常数比较；新的分区域上界、不同模型或对 $M$ 更强的逐点下界仍可能改变结果。六片的下包围与比较

<a id="all-now"></a>

## 六个主题的全部 42 项

31 项沿用上一份编号，本轮增加 11 项。下面“难度”按强哥猜为 100 表示相对研究难度。“条件推论”的分数只衡量把写明的前提合成结论的工作；开放的前提另外列号。主线是否降难，看必须解决的最难项。每个新节点均注明它替代了哪一份工作或仍缺哪条估计。[上一版 31 项与原始评级](red2-complete-balanced-list.zh.md) · [主线取舍](red2-proof-roadmap.zh.md)


### 题目 1　正余量与合计

| 现行编号 | 难度 / 100 | 要解决什么 | 目前能交付什么、是否值得单派 | 用在哪里 | 对应资料 |
|---|---:|---|---|---|---|
| <a id="final-1-1-1"></a>**1.1.1** | 4 | 同点的分层上界全都已知，扣完合数，P 至少剩多少？ | **引用。** 原五项输入齐时直接相减。新路线把三个小项的定量界换强，见现 1.2.1、1.2.2。 | 原用途见 [上版原句](red2-complete-balanced-list.zh.md#now-1-1-1) | [粗筛桥](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bc079c289aeb68e72d51cefb41f71dac3a6fd677/lean/Conjectures/Goldbach/RoughFifthBridge.lean) · 条件 Lean |
| <a id="final-1-1-2"></a>**1.1.2** | 100 | 只在同一个偶数上估两类合数的合计，能否严格小于 359M/400？ | **备选开放。** 原联合上界仍能给正性。直接用现 1.2.3 可把已支付的三因子区域移出未知计数。 | 原用途见 [上版原句](red2-complete-balanced-list.zh.md#now-1-1-2) | [粗筛桥](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bc079c289aeb68e72d51cefb41f71dac3a6fd677/lean/Conjectures/Goldbach/RoughFifthBridge.lean) · 条件 Lean |
| <a id="final-1-2-1"></a>**1.2.1** | 6 | 给定 60% 半素数界与三片余项，推出 P≥M/400。 | **条件推论。** 同一个 N 上给 B₂≤0.600M、R留≤0.00560M。将直接计数与剩余模型分别取 0.2271M 和 0.1645M，P≥0.0028M。 | 2.1.1、3.3.3、3.3.4、3.3.5 | [WZS 命题 4.1](https://arxiv.org/html/2612.04863v1#S4) · [粗筛桥](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bc079c289aeb68e72d51cefb41f71dac3a6fd677/lean/Conjectures/Goldbach/RoughFifthBridge.lean) |
| <a id="final-1-2-2"></a>**1.2.2** | 5 | 给定 2/3 半素数界与全部大乘积三因子界，推出 P≥M/400。 | **条件推论。** B₂≤2M/3、T大≤0.295M，配上 T₀+B₄+D₃≤0.0305M 足够。路线乙单独使用同一份余量。 | 2.2.1、3.1.5、3.3.2 | [WZS 命题 4.1](https://arxiv.org/html/2612.04863v1#S4) · [粗筛桥](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bc079c289aeb68e72d51cefb41f71dac3a6fd677/lean/Conjectures/Goldbach/RoughFifthBridge.lean) |
| <a id="final-1-2-3"></a>**1.2.3** | 100 | 半素数与剩余三片的真实计数之和能否逐点至多占 77%？ | **开放。** 若 B₂+T留≤0.7700M，直接支付的其余全部合数≤0.2271M，故 P≥0.0029M。允许两类计数相互补偿。 | 可独立替代甲线的两个分别上界 | [WZS 命题 4.1](https://arxiv.org/html/2612.04863v1#S4) · [粗筛桥](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bc079c289aeb68e72d51cefb41f71dac3a6fd677/lean/Conjectures/Goldbach/RoughFifthBridge.lean) |

### 题目 2　半素数

| 现行编号 | 难度 / 100 | 要解决什么 | 目前能交付什么、是否值得单派 | 用在哪里 | 对应资料 |
|---|---:|---|---|---|---|
| <a id="final-2-1-1"></a>**2.1.1** | 96 | 每个相关偶数的中央半素数补数是否至多占 60%？ | **路线甲开放。** 保留同点 B₂≤0.600M。路线乙可改求现 2.2.1，但要配全六片的大乘积三因子上界。 | 原用途见 [上版原句](red2-complete-balanced-list.zh.md#now-2-1-1) | [WZS 命题 4.1](https://arxiv.org/html/2612.04863v1#S4) · [仓库条带](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bc079c289aeb68e72d51cefb41f71dac3a6fd677/lean/Conjectures/Cuts/Task59f2e4c63a7e83617b0a8d0d.lean#L419) |
| <a id="final-2-1-1-1"></a>**2.1.1.1** | 14 | 对整个半素数区直接套通用乘积上筛，数字够不够？ | **方法检验已做。** 通用 K 覆盖整段的常数太大，只用作排除这一种证明方法。 | 原用途见 [上版原句](red2-complete-balanced-list.zh.md#now-2-1-1-1) | [WZS 命题 4.1](https://arxiv.org/html/2612.04863v1#S4) · [WZS 式 (6.1)](https://arxiv.org/html/2612.04863v1#S6) |
| <a id="final-2-1-2"></a>**2.1.2** | 36 | 只数较小素因子 r 在 N^(99/200) 与 √N 之间的半素数，能否给具体上界？ | **已有文献推论。** 边缘带≤0.036M 可复用。直接给 B₂ 总界时可以跳过边缘带。 | 原用途见 [上版原句](red2-complete-balanced-list.zh.md#now-2-1-2) | [WZS 命题 4.1](https://arxiv.org/html/2612.04863v1#S4) · [WZS 式 (6.1)](https://arxiv.org/html/2612.04863v1#S6) |
| <a id="final-2-1-2-1"></a>**2.1.2.1** | 24 | 暂不要求 N−rw 为素数，计算这条边缘带的有序素数对数。 | **随边缘界引用。** 有序素数对的区间测度已知，无须独立派工。 | 原用途见 [上版原句](red2-complete-balanced-list.zh.md#now-2-1-2-1) | [WZS 式 (6.1)](https://arxiv.org/html/2612.04863v1#S6) · [Mertens](https://terrytao.wordpress.com/2013/12/11/mertens-theorems/) |
| <a id="final-2-1-2-2"></a>**2.1.2.2** | 32 | 怎样在各乘积区间加回 N−rw 的素性，再与 M 比较？ | **随边缘界引用。** 乘积上筛与分母换算已在现 2.1.2 合并。 | 原用途见 [上版原句](red2-complete-balanced-list.zh.md#now-2-1-2-2) | [WZS 命题 4.1](https://arxiv.org/html/2612.04863v1#S4) · [WZS 式 (6.1)](https://arxiv.org/html/2612.04863v1#S6) |
| <a id="final-2-1-3"></a>**2.1.3** | 96 | 边缘带以外，实际半素数能否逐个 N 控到 0.564M？ | **分区备选开放。** 若先给边缘 0.036M，甲线的内部 0.564M 仍待证。也可以直接研究总数。 | 原用途见 [上版原句](red2-complete-balanced-list.zh.md#now-2-1-3) | [仓库条带](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bc079c289aeb68e72d51cefb41f71dac3a6fd677/lean/Conjectures/Cuts/Task59f2e4c63a7e83617b0a8d0d.lean#L419) · [WZS 命题 4.1](https://arxiv.org/html/2612.04863v1#S4) |
| <a id="final-2-2-1"></a>**2.2.1** | 93 | 全体中央粗筛半素数能否逐点至多占 2/3？ | **开放。** 只要路线乙所需的这条较宽上界，配 T大≤0.295M 即可。不要求得到原先的 60%。 | 1.2.2 | [WZS 命题 4.1](https://arxiv.org/html/2612.04863v1#S4) · [仓库条带](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bc079c289aeb68e72d51cefb41f71dac3a6fd677/lean/Conjectures/Cuts/Task59f2e4c63a7e83617b0a8d0d.lean#L419) |
| <a id="final-2-2-2"></a>**2.2.2** | 91 | 沿用中、高段公开题时，低段能否逐点至多占 83/300？ | **开放备选。** 按较小因子区分低、中、高，83/300+13/100+26/100=2/3。低段加权平均约 0.24691，低于新额度；三段各自的逐点上界均待证。 | 与两道仓库工单给 2.2.1 | [中段工单](https://www.goldbach.tech/api/task?lemma=L-goldbach-cut-5ce05f31975318305a6ac258) · [高段工单](https://www.goldbach.tech/api/task?lemma=L-goldbach-cut-7c5686ed315ecc9eea9db24c) · [Mertens](https://terrytao.wordpress.com/2013/12/11/mertens-theorems/) |

### 题目 3　三因子与候选总数

| 现行编号 | 难度 / 100 | 要解决什么 | 目前能交付什么、是否值得单派 | 用在哪里 | 对应资料 |
|---|---:|---|---|---|---|
| <a id="final-3-1-1"></a>**3.1.1** | 30 | 有限 Selberg 二次型在哪组有界权上取得最小值？ | **已有解。** 有限 Selberg 二次型已由 Sol 解出；只有选用该平方权时才调用。 | 原用途见 [上版原句](red2-complete-balanced-list.zh.md#now-3-1-1) | [Ford](https://ford126.web.illinois.edu/sieve2023.pdf#page=43) · [仓库二次型](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b4c7ace689fed91fa1ddb843dc624752044e8069/lean/Migrated/Visio-Vanitas/buchstab-switching/k2/BuchstabSwitching/Sieve/SelbergDiagonalization/QuadraticForm.lean#L258) · [筛权实现](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b4c7ace689fed91fa1ddb843dc624752044e8069/lean/Migrated/Visio-Vanitas/buchstab-switching/k2/BuchstabSwitching/Sieve/SelbergDiagonalization/Weights.lean#L329) |
| <a id="final-3-1-2"></a>**3.1.2** | 35 | 把平方筛所有小模数、所有移动前缀的误差一起压到 o(M)。 | **已有推导。** 小模数与前缀的 o(M) 已合并。它没有估计余下大模数。 | 原用途见 [上版原句](red2-complete-balanced-list.zh.md#now-3-1-2) | [最大端点 BV](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bc079c289aeb68e72d51cefb41f71dac3a6fd677/lean/Migrated/lixiang90/AnalyticNumberTheory-Lean/AnalyticNumberTheory/PrimeDistribution/BombieriVinogradovPrimeCounting.lean#L138) · [Ford §4.4](https://ford126.web.illinois.edu/sieve2023.pdf#page=51) · [原推导](red2-scored-subtasks.zh.md) |
| <a id="final-3-1-2-1"></a>**3.1.2.1** | 25 | 固定前缀 t，移动的两个端点是否都在经典 BV 范围？ | **随小模数引用。** 两个移动端点的 BV 输入直接交现 3.1.2。 | 原用途见 [上版原句](red2-complete-balanced-list.zh.md#now-3-1-2-1) | [最大端点 BV](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bc079c289aeb68e72d51cefb41f71dac3a6fd677/lean/Migrated/lixiang90/AnalyticNumberTheory-Lean/AnalyticNumberTheory/PrimeDistribution/BombieriVinogradovPrimeCounting.lean#L138) · [原推导](red2-scored-subtasks.zh.md) |
| <a id="final-3-1-2-2"></a>**3.1.2.2** | 29 | 误差上多出的除数权 3^ω(q)，会耗掉多少对数节省？ | **随小模数引用。** 已有除数权的对数损耗，沿用同一带系数余项。 | 原用途见 [上版原句](red2-complete-balanced-list.zh.md#now-3-1-2-2) | [Ford §4.4](https://ford126.web.illinois.edu/sieve2023.pdf#page=51) · [最大端点 BV](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bc079c289aeb68e72d51cefb41f71dac3a6fd677/lean/Migrated/lixiang90/AnalyticNumberTheory-Lean/AnalyticNumberTheory/PrimeDistribution/BombieriVinogradovPrimeCounting.lean#L138) |
| <a id="final-3-1-2-3"></a>**3.1.2.3** | 18 | 从逐行估计回到所有前缀，会不会把节省再花光？ | **随小模数引用。** 前缀加总已有 Mertens 输入，回接现 3.1.2。 | 原用途见 [上版原句](red2-complete-balanced-list.zh.md#now-3-1-2-3) | [Mertens](https://terrytao.wordpress.com/2013/12/11/mertens-theorems/) · [原推导](red2-scored-subtasks.zh.md) |
| <a id="final-3-1-3"></a>**3.1.3** | 37 | 在 N=2ʲ 上，现有截断的最优筛系数与目标密度尺度相差多少？ | **方法检验已做。** 截断常数比值 32 说明特定平方权能给的系数。它只服务选取该权的路线。 | 原用途见 [上版原句](red2-complete-balanced-list.zh.md#now-3-1-3) | [Ford §4.4](https://ford126.web.illinois.edu/sieve2023.pdf#page=51) · [局部密度](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b4c7ace689fed91fa1ddb843dc624752044e8069/lean/Migrated/Visio-Vanitas/buchstab-switching/k2/BuchstabSwitching/Sieve/SelbergAsymptoticBridge/DiscreteJFull.lean#L23) |
| <a id="final-3-1-4"></a>**3.1.4** | 95 | 能否把原来指定的六片真实余项合计压到 0.00560M？ | **六片强题保留。** 甲线只对现 3.3.5 的三片要 0.00560M。旧六片的有符号和与新三片的有符号和没有已证的相互蕴含。 | 原用途见 [上版原句](red2-complete-balanced-list.zh.md#now-3-1-4) | [原模型](red2-six-numbered-problems.zh.md#q3) · [Ford–Maynard](https://arxiv.org/abs/2407.14368) |
| <a id="final-3-1-5"></a>**3.1.5** | 87 | 利用增强质量界，能否逐个 N 证明大乘积的真实三因子数 T大≤0.295M？ | **路线乙开放。** 沿用 T大≤0.295M，能与现 2.2.1 的较宽半素数界配合。甲线绕过这条单项上界。 | 原用途见 [上版原句](red2-complete-balanced-list.zh.md#now-3-1-5) | [原模型](red2-six-numbered-problems.zh.md#q3) · [WZS 引理 3.12](https://arxiv.org/html/2612.04863v1#S3.SS12) · [Ford–Maynard](https://arxiv.org/abs/2407.14368) |
| <a id="final-3-1-5-1"></a>**3.1.5.1** | 9 | 从新质量下界反算，原模型及边界之外可留多少误差？ | **预算已算。** 0.04890M 是前版六片路线允许的总余项。新三片的 0.00560M 用在另一个集合上。 | 原用途见 [上版原句](red2-complete-balanced-list.zh.md#now-3-1-5-1) | [原模型](red2-six-numbered-problems.zh.md#q3) · [WZS 引理 3.12](https://arxiv.org/html/2612.04863v1#S3.SS12) · 前版数值 |
| <a id="final-3-1-5-2"></a>**3.1.5.2** | 20 | 把通用乘积上界套到所有三因子区域，强度足够吗？ | **方法检验已做。** 全六片的上筛系数有下包围 0.9107253Θ。现有分母下界能支持的系数约为 0.40767Θ。旧的单矩形比较已不足，现 3.3.3 只将 K 用于选定三片。六片数值 | 原用途见 [上版原句](red2-complete-balanced-list.zh.md#now-3-1-5-2) | [WZS 命题 4.1](https://arxiv.org/html/2612.04863v1#S4) · [WZS 式 (6.1)](https://arxiv.org/html/2612.04863v1#S6) · 前版数值 |
| <a id="final-3-2-1"></a>**3.2.1** | 88 | 原题指定的 Wu 下筛权在新增模数带的有符号误差能否为 o(Θ)？ | **主线可跳过。** 指定 Wu 权的强余项仍开放。现 3.3.1 允许使用预印本的上下筛权，交付了父题所需的候选数下界。 | 原用途见 [上版原句](red2-complete-balanced-list.zh.md#now-3-2-1) | [Wu](https://www.impan.pl/shop/publication/transaction/download/product/82961#page=6) · [Lichtman §6](https://arxiv.org/html/2309.08522v1#S6) · [WZS 引理 3.12](https://arxiv.org/html/2612.04863v1#S3.SS12) |
| <a id="final-3-2-2"></a>**3.2.2** | 43 | 中央粗筛候选总数能否对每个充分大偶数保证 M≥1.27Θ？ | **已有较强版本。** 1.27Θ 可直接沿用。现 3.3.1 给出对同一候选数的 1.38Θ 文献推论。 | 原用途见 [上版原句](red2-complete-balanced-list.zh.md#now-3-2-2) | [WZS 引理 3.12](https://arxiv.org/html/2612.04863v1#S3.SS12) · [Lichtman §6](https://arxiv.org/html/2309.08522v1#S6) |
| <a id="final-3-2-2-1"></a>**3.2.2.1** | 30 | 残余模数有至少三个大筛因子时，两种指数范围能覆盖全部吗？ | **参数已更新。** 原高秩对照支持 8/15。现 3.3.1 在 25/224 附近换分支，得到更高的极限筛级。 | 原用途见 [上版原句](red2-complete-balanced-list.zh.md#now-3-2-2-1) | [Lichtman §6](https://arxiv.org/html/2309.08522v1#S6) · [WZS §3.2](https://arxiv.org/html/2612.04863v1#S3.SS2) |
| <a id="final-3-2-2-2"></a>**3.2.2.2** | 39 | 零、一、两个大筛因子及恢复小素因子之后，模数仍可控制吗？ | **共享输入。** 低秩的实际模数仍低于平方根；恢复小因子的顺序及系数假设沿用。 | 原用途见 [上版原句](red2-complete-balanced-list.zh.md#now-3-2-2-2) | [最大端点 BV](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bc079c289aeb68e72d51cefb41f71dac3a6fd677/lean/Migrated/lixiang90/AnalyticNumberTheory-Lean/AnalyticNumberTheory/PrimeDistribution/BombieriVinogradovPrimeCounting.lean#L138) · [WZS §3.2](https://arxiv.org/html/2612.04863v1#S3.SS2) · [WZS 引理 3.12](https://arxiv.org/html/2612.04863v1#S3.SS12) |
| <a id="final-3-2-2-3"></a>**3.2.2.3** | 20 | 预印本能否直接用于我们的中央区间，余类仍然取 N？ | **共享输入。** 仍用同一偶数、单个中央素数盒和零个已标记因子。 | 原用途见 [上版原句](red2-complete-balanced-list.zh.md#now-3-2-2-3) | [WZS §3.3](https://arxiv.org/html/2612.04863v1#S3.SS3) · [WZS 引理 3.12](https://arxiv.org/html/2612.04863v1#S3.SS12) |
| <a id="final-3-2-2-4"></a>**3.2.2.4** | 13 | 文献的下筛系数换到中央区间和我们定义的 Θ 后究竟是多少？ | **参数已更新。** 原系数换算继续使用，取新的极限筛级后得到 1.381930538… 的下界系数。 | 原用途见 [上版原句](red2-complete-balanced-list.zh.md#now-3-2-2-4) | [WZS §2](https://arxiv.org/html/2612.04863v1#S2) · [WZS 引理 3.12](https://arxiv.org/html/2612.04863v1#S3.SS12) · 前版数值 |
| <a id="final-3-3-1"></a>**3.3.1** | 49 | 中央粗筛候选数能否在每个充分大偶数上至少达 1.38Θ？ | **文献推论。** 引理 3.12 的物理筛级从下方逼近 249/448，换支点趋近 25/224。推得 liminf M/Θ≥(1792/747)log(797/448)>1.38。 | 给甲乙两线换算同点分母 | [WZS 引理 3.12](https://arxiv.org/html/2612.04863v1#S3.SS12) · [Lichtman §6](https://arxiv.org/html/2309.08522v1#S6) |
| <a id="final-3-3-2"></a>**3.3.2** | 47 | 已知的三类小项能否合计控制在 0.0305M？ | **文献推论。** 小乘积互异三因子 T₀ 的极限上界系数≤0.004575988，四因子 B₄ 的系数≤0.025796606。重复三因子 D₃=o(M)。合起来最终≤0.0305M。 | 1.2.2，也是 3.3.3 的一部分 | [WZS 命题 4.1](https://arxiv.org/html/2612.04863v1#S4) · [WZS 式 (6.1)](https://arxiv.org/html/2612.04863v1#S6) · [四因子界](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/55e72374e57f7f17b7fd947f481b090706a33344/lean/Conjectures/Cuts/Task8d07a28158b09287eb165feb.lean#L1671) |
| <a id="final-3-3-3"></a>**3.3.3** | 43 | 能否把六个三因子分片中的三片直接计入已付合数？ | **文献推论。** 合计 T₀+B₄+D₃、整块 C② 的两片及 C④ 中最小因子大于 N^(7/24) 的一片，充分大时≤0.2271M。 | 1.2.1 与 1.2.3 | [WZS 命题 4.1](https://arxiv.org/html/2612.04863v1#S4) · [WZS 式 (6.1)](https://arxiv.org/html/2612.04863v1#S6) · [原模型](red2-six-numbered-problems.zh.md#q3) |
| <a id="final-3-3-4"></a>**3.3.4** | 38 | 剩余三片的离散模型 H留 至多占多少？ | **文献与模型推论。** 剩余区域全在 C③ 与 C④，模型系数同为 6/5。几何积分及同区素数模型给 H留≤0.1645M（充分大）。 | 1.2.1 | [WZS 式 (6.1)](https://arxiv.org/html/2612.04863v1#S6) · [原模型](red2-six-numbered-problems.zh.md#q3) |
| <a id="final-3-3-5"></a>**3.3.5** | 94 | 剩余三片的真实有符号余项合计能否逐点 ≤0.00560M？ | **开放。** R留=T留−H留，取 C③ 两片与 C④ 的低段。三片可以相互补偿。该主张足以和 B₂≤0.600M 完成甲线。 | 1.2.1 | [WZS 命题 4.1](https://arxiv.org/html/2612.04863v1#S4) · [原模型](red2-six-numbered-problems.zh.md#q3) · [Ford–Maynard](https://arxiv.org/abs/2407.14368) |

### 题目 4　Möbius 分层

| 现行编号 | 难度 / 100 | 要解决什么 | 目前能交付什么、是否值得单派 | 用在哪里 | 对应资料 |
|---|---:|---|---|---|---|
| <a id="final-4-1-1"></a>**4.1.1** | 5 | 已给分层界后，怎样用半素数界同时控制 Möbius 符号和？ | **已有条件恒等式。** 需要符号和时可用半素数、四因子与重复项代入。甲乙两条正计数路线已直接扣除实际合数。 | 原用途见 [上版原句](red2-complete-balanced-list.zh.md#now-4-1-1) | [粗筛桥](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bc079c289aeb68e72d51cefb41f71dac3a6fd677/lean/Conjectures/Goldbach/RoughFifthBridge.lean) · [Mathlib](https://github.com/leanprover-community/mathlib4/blob/913696b210883bcac87e56594fe0dc6822048c1a/Mathlib/NumberTheory/ArithmeticFunction/Moebius.lean#L74) · 条件 Lean |
| <a id="final-4-2-1"></a>**4.2.1** | 9 | 按不超过补数平方根的不同素因子个数加权，能否直接去掉半素数？ | **恒等式已得。** 记 h 为这种素因子数，n_j 为 h=j 的候选数。权 1−h+binom(h,2)/2 的总和等于 P−(n₂+n₃)/2。它消去 h=1,4，正下界仍待新的同点矩估计。 | 检验一种替代思路；不单派为主攻 | [粗筛桥](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bc079c289aeb68e72d51cefb41f71dac3a6fd677/lean/Conjectures/Goldbach/RoughFifthBridge.lean) · [WZS 命题 4.1](https://arxiv.org/html/2612.04863v1#S4) |

### 题目 5　真实相关误差

| 现行编号 | 难度 / 100 | 要解决什么 | 目前能交付什么、是否值得单派 | 用在哪里 | 对应资料 |
|---|---:|---|---|---|---|
| <a id="final-5-1-1"></a>**5.1.1** | 40 | 能否删去真实支撑只与几个普通区间相差很少的完整行？ | **有用时引用。** 保留真实 Möbius 权和支撑，已证的整行删项可以复用。 | 原用途见 [上版原句](red2-complete-balanced-list.zh.md#now-5-1-1) | [Davenport](https://annals.math.princeton.edu/wp-content/uploads/annals-v175-n2-p03-p.pdf#page=2) · [原推导](red2-scored-subtasks.zh.md) |
| <a id="final-5-1-2"></a>**5.1.2** | 96 | 完整行处理后，能否估计实际频率与原符号下的逐点行间相关？ | **方法备选开放。** 用于甲线的三因子部分时，须给出保留三片的精确支撑、行系数和同点预算。若还用本方法估半素数，须另给半素数的对应条件。 | 原用途见 [上版原句](red2-complete-balanced-list.zh.md#now-5-1-2) | [Davenport](https://annals.math.princeton.edu/wp-content/uploads/annals-v175-n2-p03-p.pdf#page=2) · [短区间论文](https://arxiv.org/abs/1501.04585) · [原推导](red2-scored-subtasks.zh.md) |
| <a id="final-5-1-2-1"></a>**5.1.2.1** | 20 | 同一频率只有少量行使用时，能否把它的全部贡献一起删去？ | **有用时引用。** 低重叠部分可删；遇到全部质量共用一个频率的情形，这步可能删不到任何质量。 | 原用途见 [上版原句](red2-complete-balanced-list.zh.md#now-5-1-2-1) | [Parseval](https://terrytao.wordpress.com/wp-content/uploads/2012/12/gsm-117-tao3-epsilon1.pdf#page=203) · [原推导](red2-scored-subtasks.zh.md) |
| <a id="final-5-1-2-2"></a>**5.1.2.2** | 94 | 很多真实行集中在同一频率时，还可从其相位和符号得到多少抵消？ | **方法备选开放。** 密集频率仍须控制相位与符号。已有范数界不能给出所需的同点抵消。 | 原用途见 [上版原句](red2-complete-balanced-list.zh.md#now-5-1-2-2) | [Davenport](https://annals.math.princeton.edu/wp-content/uploads/annals-v175-n2-p03-p.pdf#page=2) · [短区间论文](https://arxiv.org/abs/1501.04585) · [原推导](red2-scored-subtasks.zh.md) |

### 题目 6　漏点窗口

| 现行编号 | 难度 / 100 | 要解决什么 | 目前能交付什么、是否值得单派 | 用在哪里 | 对应资料 |
|---|---:|---|---|---|---|
| <a id="final-6-1-1"></a>**6.1.1** | 31 | 给定一扇合法窗口和误差，怎样验证严格超限并给出实证？ | **见证出现时调用。** 给定合法窗口和经过认证的阈值，检查实根、端点和相切可认证严格超限。如果阈值误差区间仍有重叠，此次检验可能无法判定。 | 原用途见 [上版原句](red2-complete-balanced-list.zh.md#now-6-1-1) | [实根隔离](https://github.com/sympy/sympy/blob/16fa855354eb7bcabd3fe10993841e03b1382692/sympy/polys/rootisolation.py#L590) · [冻结题面](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bc079c289aeb68e72d51cefb41f71dac3a6fd677/research/problems/goldbach/routes/rough-fifth-parity/tasks/L-goldbach-liouville-red2-missed-target.json) |
| <a id="final-6-1-2"></a>**6.1.2** | 100 | 每个充分大假设漏点是否必有一扇同点严格超限的窗口？ | **独立路线开放。** 充分大范围的蓝组全称上界使普遍窗口存在性与同范围的二元哥猜等价。将此项留作备选；从 4 起另需有限段。 | 原用途见 [上版原句](red2-complete-balanced-list.zh.md#now-6-1-2) | [冻结题面](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bc079c289aeb68e72d51cefb41f71dac3a6fd677/research/problems/goldbach/routes/rough-fifth-parity/tasks/L-goldbach-liouville-red2-missed-target.json) · [蓝组原文](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/e6b4efa34a9ef792fc51b7735a47019b8856c593/lean/Conjectures/Goldbach/LiouvilleReflectedMoments.lean#L35331) |

<a id="ratings-why"></a>

### 42 项独立评分的理由

分数以书面命题和写明的已知输入为准。下表的 4、5、6 分题都预先给定了算术上界。给同一上界的开放题打分时，评审按从头证明它所需的工作量衡量。评审原文

| 题号 | 难度 / 100 | 为什么这样评 |
|---|---:|---|
| 1.1.1 | 4 | 五项同点上界齐备后，将互不相交的合数从总数中扣除一次。 |
| 1.1.2 | 100 | 若能在每个假设漏点上估住两类真实合数，就能排除所有充分大的漏点。 |
| 1.2.1 | 6 | 同一个偶数上的半素数界、真实余项和模型都已给定，余下是一次加减。 |
| 1.2.2 | 5 | 全部大乘积三因子和半素数的上界已给定，代入即可。 |
| 1.2.3 | 100 | 77% 的联合上界单独就够排除漏点，目前缺少这样的逐点估计。 |
| 2.1.1 | 96 | 须在每个目标偶数上控制半素数的整个内部区域，才能把占比压到 60%。 |
| 2.1.1.1 | 14 | 一个有序二因子积分与一次常数比较，足以检验通用上筛这一种方法。 |
| 2.1.2 | 36 | 已给分母下界和乘积上界，仍须保持因子顺序，按外侧小盒求和。 |
| 2.1.2.1 | 24 | 用素数定理数最后一个因子，再对前一个因子的倒数求和，保留中央区间宽度。 |
| 2.1.2.2 | 32 | 各盒误差合计须可控，补数为素数的条件和同一偶数上的分母也须保留。 |
| 2.1.3 | 96 | 平方根边缘只占至多 3.6%，余下的内部区间仍有几乎全部逐点相关难度。 |
| 2.2.1 | 93 | 放宽到三分之二确实多了余量，现有平均定理和通用乘积上筛仍给不出这个逐点界。 |
| 2.2.2 | 91 | 低段须逐点控制在距其加权平均相当近的数值，中段与高段还各有开放前提。 |
| 3.1.1 | 30 | Selberg 对角化和可容许的最优权给出有限二次型的解。 |
| 3.1.2 | 35 | 给定最大型 Bombieri–Vinogradov 定理，仍须同时处理移动双端点、约数权和全部前缀。 |
| 3.1.2.1 | 25 | 检查互素条件与有效变量大小后，模数和端点都落在已有定理的范围内。 |
| 3.1.2.2 | 29 | 在这里的模数范围内，Cauchy 不等式与约数矩只消耗固定次对数。 |
| 3.1.2.3 | 18 | 前缀素因子的指数落在固定区间，相应倒数和有界。 |
| 3.1.3 | 37 | 须在指定截断和二的幂序列上算出最优二次型的卷积渐近及系数 32。 |
| 3.1.4 | 95 | 六片真实的有符号和要在每个偶数上压到给定的细余量，仍须新的奇偶敏感估计。 |
| 3.1.5 | 87 | 放宽六片误差指标后，全部大乘积三因子的真实个数仍需逐点上界。 |
| 3.1.5.1 | 9 | 给定六片模型、边界和分母后，允许的余量由有理数运算得出。 |
| 3.1.5.2 | 20 | 对全六片做几何下包围即可检验通用上界的系数，只衡量这种上筛能否够用。 |
| 3.2.1 | 88 | 指定的 Wu 权需要新模数区间的真实有符号分布，粗筛总数提供的信息不足。 |
| 3.2.2 | 43 | 从原论文单独推出原 1.27 分母下界须核支撑、筛级及归一化，采用 3.3.1 后可直接引用。 |
| 3.2.2.1 | 30 | 要检查两条指数上界、激活条件、切换处的严格余量和指数底的换算。 |
| 3.2.2.2 | 39 | Rosser 权的支撑、恢复小因子的位置与低秩模数低于平方根三者都须成立。 |
| 3.2.2.3 | 20 | 核对首个素数变量、移动余类、参与筛分的素数与中央区间端点。 |
| 3.2.2.4 | 13 | 用筛函数的小参数初值和中央素数计数，按规定的次序取极限。 |
| 3.3.1 | 49 | 要找出所有残余素因子组都允许的严格切换区间，并把高、低秩界接到同一个偶数上。 |
| 3.3.2 | 47 | 四因子的有序几何、分段密度、三因子区域及重复素因子尾都须与真实乘积上界匹配。 |
| 3.3.3 | 43 | 在选定三片上应用真实乘积计数上界，按绝对值合计误差并保留正余量。 |
| 3.3.4 | 38 | 离散模型、奇异因子和中央径向宽度须在同三片上保留，再估其积分。 |
| 3.3.5 | 94 | 三片留给真实计数超过模型的余量仅 0.560%，要对每个偶数成立。原六片之和还可能有别片的负抵消。 |
| 4.1.1 | 5 | 已有分层估计时，代入有限的 Möbius 分层恒等式即可。 |
| 4.2.1 | 9 | 二次权在五个整数上分别取值即可验证消去关系。要证明加权和为正还须新的估计。 |
| 5.1.1 | 40 | 先估清 Möbius 序列的真实支撑及其与若干区间之差，方可套 Davenport 界。 |
| 5.1.2 | 96 | 必须在这个偶数上同时保留实际频率、算术权以及误差额度，才能估余下有符号相关。 |
| 5.1.2.1 | 20 | 给定重叠量与范数预算后，稀疏部分可直接用 Cauchy 和 Parseval 控制。 |
| 5.1.2.2 | 94 | 密集部分的相位可能完全同向，需要超出平方范数的新算术信息。 |
| 6.1.1 | 31 | 给定具体窗口和经认证的阈值后，实根隔离、端点和相切检查可判别严格超限。 |
| 6.1.2 | 100 | 在蓝组全窗口结论下，每个充分大的假设漏点必有超限窗口，等价于该范围内没有哥猜漏点。 |

### 高于 85 分的题，哪些真要派

42 项中有 13 项超过 85 分。选甲只需攻 2.1.1 和 3.3.5，选乙只需攻 2.2.1 和 3.1.5，选丙只需攻 1.2.3。下表说明其余 8 项在什么条件下才有独立用途。各行的“足够”均沿用前文写明的文献前提与充分大范围。[三条路线](#routes)

| 其余高分题 | 已试的拆法及派工取舍 |
|---|---|
| 1.1.2 | 旧题直接估两类合数的合计。丙线可先用已知上界处理其中三片，再估更小支撑上的联合计数。两条任选。 |
| 2.1.3 | 将半素数划成边缘和内部。边缘已可引用，留下的内部估计仍是 96 分。全域 2.1.1 若能直接解决，可以跳过这一路。 |
| 2.2.2 | 乙线半素数还可以拆成低、中、高三个段。若走这一路，须把 91 分低段与仍开放的中、高段逐点上界同时交齐。 |
| 3.1.4 | 这是六片原有符号余项的严格目标。甲线另用真实上界覆盖三片，因此可跳过这项原目标。 |
| 3.2.1 | 若沿旧 Wu 权路线，需要更大模数上的有符号分布。为取得本批所用分母，可以直接走 3.3.1 的预印本路线。 |
| 5.1.2、5.1.2.2 | 若用频率方法，低重叠部分可由经典不等式处理。所有行相位一致时，低重叠步骤消去的质量可以为零，仍要付出 94 分的密集相关估计。 |
| 6.1.2 | 给出一扇具体窗口后，31 分的 6.1.1 可以核验它。缺的是对每个漏点都能找到一扇窗口，因此将全称题作为独立备选保留。 |

<a id="history"></a>

## 旧六题树的 186 个节点如何处理

以下逐号连接原命题、旧评分和本轮去向。“旧 3.1”这一套编号属于历史树，与上文的现行编号各自独立。直接支付 C② 两片、C④ 高段只覆盖通往父题的用途。历史题若要求任意 $\epsilon$ 的逐片余项，仍保留原状态。旧表中的 82 个评分区间上端达到 85 的节点，也逐一列在这里。[186 项的原命题和已知答案](red2-complete-balanced-list.zh.md)


### 总题

| 旧号与原句 | 旧评 / 100 | 本轮去向 |
|---|---:|---|
| [旧 R](red2-complete-balanced-list.zh.md#old-R)　假设一个偶数写不成两素数之和，会发生什么？ | 100 | 见本页题 1 至 6 及三条可选路线；全范围版另接有限段。 |

### 旧题目 1　正余量与合计

| 旧号与原句 | 旧评 / 100 | 本轮去向 |
|---|---:|---|
| [旧 1](red2-complete-balanced-list.zh.md#old-1)　筛出的候选能否至少留下一个素数？ | 100 | 见本页题 1 至 6 及三条可选路线；全范围版另接有限段。 |
| [旧 1.1](red2-complete-balanced-list.zh.md#old-1-1)　每个候选落在哪一类？ | 5 | 现 1.1.1、1.2.1–3。原有限分割可复用，旧预算保留为路径条件。 |
| [旧 1.2](red2-complete-balanced-list.zh.md#old-1-2)　两类最难的合数合起来能少于九成吗？ | 100 | 现 1.1.1、1.2.1–3。原有限分割可复用，旧预算保留为路径条件。 |
| [旧 1.3](red2-complete-balanced-list.zh.md#old-1-3)　半素数与三因子各可占多少？ | 85–95 | 现 1.1.1、1.2.1–3。原有限分割可复用，旧预算保留为路径条件。 |
| [旧 1.4](red2-complete-balanced-list.zh.md#old-1-4)　如果改成数全部三因子，怎样判定 P>0？ | 85–100 | 现 1.1.1、1.2.1–3。原有限分割可复用，旧预算保留为路径条件。 |
| [旧 1.5](red2-complete-balanced-list.zh.md#old-1-5)　必须逐个处理哪批偶数？ | 100 | 用来定位可能的漏点。逐点任务由现 1.2.3 或 6.1.2 承担。 |
| [旧 1.5a](red2-complete-balanced-list.zh.md#old-1-5a)　怎样用一个比例先排掉一批偶数？ | 10 | 现 1.1.1、1.2.1–3。原有限分割可复用，旧预算保留为路径条件。 |
| [旧 1.5b](red2-complete-balanced-list.zh.md#old-1-5b)　已经安全的部分有多大？ | 35 | 用来定位可能的漏点。逐点任务由现 1.2.3 或 6.1.2 承担。 |
| [旧 1.5c](red2-complete-balanced-list.zh.md#old-1-5c)　怎样处理仍有可能漏掉的每个偶数？ | 100 | 用来定位可能的漏点。逐点任务由现 1.2.3 或 6.1.2 承担。 |
| [旧 1.2.1](red2-complete-balanced-list.zh.md#old-1-2-1)　九成这个数从哪里来？ | 10 | 现 1.1.1、1.2.1–3。原有限分割可复用，旧预算保留为路径条件。 |
| [旧 1.2.2](red2-complete-balanced-list.zh.md#old-1-2-2)　怎样把“不到九成”变成两个人能各自交付的题？ | 85–95 | 现 1.1.1、1.2.1–3。原有限分割可复用，旧预算保留为路径条件。 |
| [旧 1.3.1](red2-complete-balanced-list.zh.md#old-1-3-1)　第一套数够吗？ | 10 | 现 1.1.1、1.2.1–3。原有限分割可复用，旧预算保留为路径条件。 |
| [旧 1.3.2](red2-complete-balanced-list.zh.md#old-1-3-2)　第二套数够吗？ | 10 | 现 1.1.1、1.2.1–3。原有限分割可复用，旧预算保留为路径条件。 |
| [旧 1.3.3](red2-complete-balanced-list.zh.md#old-1-3-3)　给三因子一条可调的额度够吗？ | 10 | 现 1.1.1、1.2.1–3。原有限分割可复用，旧预算保留为路径条件。 |
| [旧 1.3.4](red2-complete-balanced-list.zh.md#old-1-3-4)　当前选择的第四套能留下多少？ | 10 | 现 1.1.1、1.2.1–3。原有限分割可复用，旧预算保留为路径条件。 |
| [旧 1.4.1](red2-complete-balanced-list.zh.md#old-1-4-1)　不做符号和，能直接用总量吗？ | 15 | 现 1.1.1、1.2.1–3。原有限分割可复用，旧预算保留为路径条件。 |
| [旧 1.4.2](red2-complete-balanced-list.zh.md#old-1-4-2)　怎样把大乘积变成全部三因子上界？ | 85–95 | 现 1.1.1、1.2.1–3。原有限分割可复用，旧预算保留为路径条件。 |
| [旧 1.4.3](red2-complete-balanced-list.zh.md#old-1-4-3)　有了符号和还差哪半边？ | 10 | 现 1.1.1、1.2.1–3。原有限分割可复用，旧预算保留为路径条件。 |
| [旧 1.5c.1](red2-complete-balanced-list.zh.md#old-1-5c-1)　如果半素数已不超过六成，漏点必须是什么样？ | 10 | 用来定位可能的漏点。逐点任务由现 1.2.3 或 6.1.2 承担。 |
| [旧 1.5c.2](red2-complete-balanced-list.zh.md#old-1-5c-2)　如果三因子已不超过 0.295M 呢？ | 10 | 用来定位可能的漏点。逐点任务由现 1.2.3 或 6.1.2 承担。 |
| [旧 1.5c.3](red2-complete-balanced-list.zh.md#old-1-5c-3)　两个较宽的目标都没通过时还有哪条出路？ | 95–100 | 用来定位可能的漏点。逐点任务由现 1.2.3 或 6.1.2 承担。 |

### 旧题目 2　半素数

| 旧号与原句 | 旧评 / 100 | 本轮去向 |
|---|---:|---|
| [旧 2](red2-complete-balanced-list.zh.md#old-2)　补数恰是两个素数相乘的能占多少？ | 85–95 | 见本页题 1 至 6 及三条可选路线；全范围版另接有限段。 |
| [旧 2.1](red2-complete-balanced-list.zh.md#old-2-1)　平均而言，低、中、高三段各占多少？ | 55 | 现 2.2.2 的区间平均检验。旧均值不能替代现 2.1.1 或 2.2.1 的逐点上界。 |
| [旧 2.2](red2-complete-balanced-list.zh.md#old-2-2)　三种旧的低段额度能对所有大偶数成立吗？ | 10 | 现 2.2.2 的区间平均检验。旧均值不能替代现 2.1.1 或 2.2.1 的逐点上界。 |
| [旧 2.3](red2-complete-balanced-list.zh.md#old-2-3)　如何给三个区间分配六成的上限？ | 85–95 | 现 2.1.1（甲）或 2.2.1（乙）可直接估整段。选分区时共用现 2.1.2 和同点额度。 |
| [旧 2.4](red2-complete-balanced-list.zh.md#old-2-4)　怎样切成六片，又不漏掉边界？ | 85–95 | 现 2.1.1（甲）或 2.2.1（乙）可直接估整段。选分区时共用现 2.1.2 和同点额度。 |
| [旧 2.5](red2-complete-balanced-list.zh.md#old-2-5)　去掉很窄的边界后，还要证明什么？ | 85–95 | 现 2.1.1（甲）或 2.2.1（乙）可直接估整段。选分区时共用现 2.1.2 和同点额度。 |
| [旧 2.5a](red2-complete-balanced-list.zh.md#old-2-5a)　一个很窄的切口会丢多少半素数？ | 55 | 可直接引用原题在最小素因子指数 1/4 或 1/3 附近的内部窄带上界。现 2.1.2 专指靠近平方根的边缘，处理原切口时回到本行链接的结果。 |
| [旧 2.5b](red2-complete-balanced-list.zh.md#old-2-5b)　许多小切口能否合计很小？ | 25 | 在原 2.5a 的适用范围内加总有限个内部切口，并记录它们对同一 N 的总损失。现 2.1.2 只供平方根边缘使用。 |
| [旧 2.5c](red2-complete-balanced-list.zh.md#old-2-5c)　低、中、高段加起来真能控制在六成吗？ | 85–95 | 现 2.1.1（甲）或 2.2.1（乙）可直接估整段。选分区时共用现 2.1.2 和同点额度。 |
| [旧 2.3.1](red2-complete-balanced-list.zh.md#old-2-3-1)　若保留现有中段工单，其余段可用多少？ | 10 | 现 2.1.1（甲）或 2.2.1（乙）可直接估整段。选分区时共用现 2.1.2 和同点额度。 |
| [旧 2.3.2](red2-complete-balanced-list.zh.md#old-2-3-2)　若保留现有高段工单呢？ | 10 | 现 2.1.1（甲）或 2.2.1（乙）可直接估整段。选分区时共用现 2.1.2 和同点额度。 |
| [旧 2.3.3](red2-complete-balanced-list.zh.md#old-2-3-3)　怎样检验一套三个目标真的能同时成立？ | 85–95 | 现 2.1.1（甲）或 2.2.1（乙）可直接估整段。选分区时共用现 2.1.2 和同点额度。 |
| [旧 2.4.1](red2-complete-balanced-list.zh.md#old-2-4-1)　低、中、高怎么各拆两片？ | 25 | 现 2.1.1（甲）或 2.2.1（乙）可直接估整段。选分区时共用现 2.1.2 和同点额度。 |
| [旧 2.4.2](red2-complete-balanced-list.zh.md#old-2-4-2)　给六片还留多少额度？ | 35 | 现 2.1.1（甲）或 2.2.1（乙）可直接估整段。选分区时共用现 2.1.2 和同点额度。 |
| [旧 2.4.3](red2-complete-balanced-list.zh.md#old-2-4-3)　边界解决后还剩什么？ | 85–95 | 现 2.1.1（甲）或 2.2.1（乙）可直接估整段。选分区时共用现 2.1.2 和同点额度。 |
| [旧 2.5c.1](red2-complete-balanced-list.zh.md#old-2-5c-1)　固定较小素因子后，到底还在数谁？ | 20 | 现 2.1.1（甲）或 2.2.1（乙）可直接估整段。选分区时共用现 2.1.2 和同点额度。 |
| [旧 2.5c.2](red2-complete-balanced-list.zh.md#old-2-5c-2)　可否先数宽一点，再准确减去多算的部分？ | 25 | 现 2.1.1（甲）或 2.2.1（乙）可直接估整段。选分区时共用现 2.1.2 和同点额度。 |
| [旧 2.5c.3](red2-complete-balanced-list.zh.md#old-2-5c-3)　怎样给半素数实际数量付清六成？ | 85–95 | 现 2.1.1（甲）或 2.2.1（乙）可直接估整段。选分区时共用现 2.1.2 和同点额度。 |

### 旧题目 3　三因子与候选总数

| 旧号与原句 | 旧评 / 100 | 本轮去向 |
|---|---:|---|
| [旧 3](red2-complete-balanced-list.zh.md#old-3)　有三个素因子的补数，实际会比模型多多少？ | 85–90 | 见本页题 1 至 6 及三条可选路线；全范围版另接有限段。 |
| [旧 3.1](red2-complete-balanced-list.zh.md#old-3-1)　三个素因子怎样分区研究？ | 85–90 | 原强题仍可追溯。甲线只在现 3.3.5 的三片保留未知余项，另三片转现 3.3.3。 |
| [旧 3.1a](red2-complete-balanced-list.zh.md#old-3-1a)　前两个因子的乘积很小时还要费力吗？ | 80 | 旧 C① 的实际计数由现 3.3.2 强化。任意精度模型偏差仍开放。 |
| [旧 3.1b](red2-complete-balanced-list.zh.md#old-3-1b)　小首因子、中等乘积这块怎样数？ | 85 | 旧 C②。其两片的实际计数都纳入现 3.3.3，甲线整体移出。原任意精度模型偏差仍开放。 |
| [旧 3.1c](red2-complete-balanced-list.zh.md#old-3-1c)　第一因子较小、前二因子之积较大时，模型低估了多少？ | 90 | 旧 C③。两片保留在现 3.3.5，共用三片总额度。按区任意精度的原强题另存。 |
| [旧 3.1d](red2-complete-balanced-list.zh.md#old-3-1d)　连最小的因子都较大时，模型低估了多少？ | 90 | 旧 C④。最小因子指数大于 7/24 的高段给现 3.3.3，低段给现 3.3.5。原强题仍开放。 |
| [旧 3.2](red2-complete-balanced-list.zh.md#old-3-2)　模型本身最多占多少？ | 50 | 现 3.3.1 的同点下界及现 3.3.4 的剩余模型。旧平均只作诊断。 |
| [旧 3.3](red2-complete-balanced-list.zh.md#old-3-3)　模型与真实误差合起来能否给 0.295M？ | 85–90 | 原强题仍可追溯。甲线只在现 3.3.5 的三片保留未知余项，另三片转现 3.3.3。 |
| [旧 3.4](red2-complete-balanced-list.zh.md#old-3-4)　真实的大乘积三因子平均占多少？ | 60 | 现 3.3.1 的同点下界及现 3.3.4 的剩余模型。旧平均只作诊断。 |
| [旧 3.5](red2-complete-balanced-list.zh.md#old-3-5)　离散求和的模型能否接上积分？ | 55 | 现 3.3.1 的同点下界及现 3.3.4 的剩余模型。旧平均只作诊断。 |
| [旧 3.6](red2-complete-balanced-list.zh.md#old-3-6)　到底哪些误差要合起来控制？ | 85–90 | 原强题仍可追溯。甲线只在现 3.3.5 的三片保留未知余项，另三片转现 3.3.3。 |
| [旧 3.6a](red2-complete-balanced-list.zh.md#old-3-6a)　候选总数够不够当分母？ | 65–90 | 现 3.3.1 的同点下界及现 3.3.4 的剩余模型。旧平均只作诊断。 |
| [旧 3.6b](red2-complete-balanced-list.zh.md#old-3-6b)　中乘积两片需要交出哪笔误差？ | 85 | 原强题仍可追溯。甲线只在现 3.3.5 的三片保留未知余项，另三片转现 3.3.3。 |
| [旧 3.6c](red2-complete-balanced-list.zh.md#old-3-6c)　大乘积四片如何交出可核的单边误差？ | 90 | 原强题仍可追溯。甲线只在现 3.3.5 的三片保留未知余项，另三片转现 3.3.3。 |
| [旧 3.7](red2-complete-balanced-list.zh.md#old-3-7)　经典下筛能把误差要求放松到多少？ | 65–90 | 现 3.3.1 的同点下界及现 3.3.4 的剩余模型。旧平均只作诊断。 |
| [旧 3.1b.1](red2-complete-balanced-list.zh.md#old-3-1b-1)　固定前两个因子后，第三个应在哪？ | 25 | C②。固定前两个因子后第三个因子的严格端点已有精确公式。原逐片任意精度的真实余项仍开放。 |
| [旧 3.1b.2](red2-complete-balanced-list.zh.md#old-3-1b-2)　怎样分别算模型并处理切线上的数？ | 45–55 | C②。同区模型和窄边已有纸面估计。原逐片任意精度的真实余项仍开放。 |
| [旧 3.1b.3](red2-complete-balanced-list.zh.md#old-3-1b-3)　怎样把“w 和 N−uvw 同时为素数”分成两件事？ | 25 | C②。粗筛通过数减多算的半素数是此片实际数，恒等式可直接复用。原逐片任意精度的真实余项仍开放。 |
| [旧 3.1b.4](red2-complete-balanced-list.zh.md#old-3-1b-4)　余项要小到什么程度才够？ | 85 | 旧 C②。其两片的实际计数都纳入现 3.3.3，甲线整体移出。原任意精度模型偏差仍开放。 |
| [旧 3.1c.1](red2-complete-balanced-list.zh.md#old-3-1c-1)　固定前两个因子后，第三个应在哪？ | 25 | C③。固定前两个因子后第三个因子的严格端点已有精确公式。原逐片任意精度的真实余项仍开放。 |
| [旧 3.1c.2](red2-complete-balanced-list.zh.md#old-3-1c-2)　怎样分别算模型并处理切线上的数？ | 45–55 | C③。同区模型和窄边已有纸面估计。原逐片任意精度的真实余项仍开放。 |
| [旧 3.1c.3](red2-complete-balanced-list.zh.md#old-3-1c-3)　怎样把“w 和 N−uvw 同时为素数”分成两件事？ | 25 | C③。粗筛通过数减多算的半素数是此片实际数，恒等式可直接复用。原逐片任意精度的真实余项仍开放。 |
| [旧 3.1c.4](red2-complete-balanced-list.zh.md#old-3-1c-4)　余项要小到什么程度才够？ | 90 | 旧 C③。两片保留在现 3.3.5，共用三片总额度。按区任意精度的原强题另存。 |
| [旧 3.1d.1](red2-complete-balanced-list.zh.md#old-3-1d-1)　固定前两个因子后，第三个应在哪？ | 25 | C④。固定前两个因子后第三个因子的严格端点已有精确公式。原逐片任意精度的真实余项仍开放。 |
| [旧 3.1d.2](red2-complete-balanced-list.zh.md#old-3-1d-2)　怎样分别算模型并处理切线上的数？ | 45–55 | C④。同区模型和窄边已有纸面估计。原逐片任意精度的真实余项仍开放。 |
| [旧 3.1d.3](red2-complete-balanced-list.zh.md#old-3-1d-3)　怎样把“w 和 N−uvw 同时为素数”分成两件事？ | 25 | C④。粗筛通过数减多算的半素数是此片实际数，恒等式可直接复用。原逐片任意精度的真实余项仍开放。 |
| [旧 3.1d.4](red2-complete-balanced-list.zh.md#old-3-1d-4)　余项要小到什么程度才够？ | 90 | 旧 C④。最小因子指数大于 7/24 的高段给现 3.3.3，低段给现 3.3.5。原强题仍开放。 |
| [旧 3.3.1](red2-complete-balanced-list.zh.md#old-3-3-1)　哪几笔加起来等于 0.295M？ | 10 | 原强题仍可追溯。甲线只在现 3.3.5 的三片保留未知余项，另三片转现 3.3.3。 |
| [旧 3.3.2](red2-complete-balanced-list.zh.md#old-3-3-2)　如何防止给六片重复使用同一笔钱？ | 85–90 | 原强题仍可追溯。甲线只在现 3.3.5 的三片保留未知余项，另三片转现 3.3.3。 |
| [旧 3.6a.1](red2-complete-balanced-list.zh.md#old-3-6a-1)　中央候选数能否达到 1.08 倍尺度？ | 65 | 现 3.3.1 的同点下界及现 3.3.4 的剩余模型。旧平均只作诊断。 |
| [旧 3.6a.2](red2-complete-balanced-list.zh.md#old-3-6a-2)　要再提高到 1.27 倍，真正多要了什么？ | 85–90 | 原指定权强题保留在现 3.2.1；计数下游改用现 3.3.1。 |
| [旧 3.6b.1](red2-complete-balanced-list.zh.md#old-3-6b-1)　中乘积两片的边界属于谁？ | 25 | 原强题仍可追溯。甲线只在现 3.3.5 的三片保留未知余项，另三片转现 3.3.3。 |
| [旧 3.6b.2](red2-complete-balanced-list.zh.md#old-3-6b-2)　怎样消化这两片的实际误差？ | 85 | 原强题仍可追溯。甲线只在现 3.3.5 的三片保留未知余项，另三片转现 3.3.3。 |
| [旧 3.6c.1](red2-complete-balanced-list.zh.md#old-3-6c-1)　为何放宽以后多算的恰好是一类数？ | 25 | 原强题仍可追溯。甲线只在现 3.3.5 的三片保留未知余项，另三片转现 3.3.3。 |
| [旧 3.6c.2](red2-complete-balanced-list.zh.md#old-3-6c-2)　怎样给粗筛总数一个可计算的上界？ | 85–90 | 现 3.1.1–3 给出平方权、已覆盖的小模数分布和系数检验。将粗筛上界与同一片中要扣回的真实合数下界结合后，能否达到所需常数仍开放。 |
| [旧 3.6c.2.1](red2-complete-balanced-list.zh.md#old-3-6c-2-1)　平方权展开后需要哪些模数？ | 35 | 现 3.1.1–3 已有结果；选平方权时按实际区域复用。 |
| [旧 3.6c.2.2](red2-complete-balanced-list.zh.md#old-3-6c-2-2)　这些小模数的素数分布误差能一起付掉吗？ | 65 | 现 3.1.1–3 已有结果；选平方权时按实际区域复用。 |
| [旧 3.6c.2.3](red2-complete-balanced-list.zh.md#old-3-6c-2-3)　给一套具体权，怎样判定它够不够用？ | 65–80 | 给定具体权时可复用二次型最优化和小模数分布。上界到底够不够，还须计入同一 N 上能实际扣回的合数。 |
| [旧 3.6c.3](red2-complete-balanced-list.zh.md#old-3-6c-3)　多算的合数能否至少扣回足够多？ | 85–95 | 原强题仍可追溯。甲线只在现 3.3.5 的三片保留未知余项，另三片转现 3.3.3。 |
| [旧 3.6c.3.1](red2-complete-balanced-list.zh.md#old-3-6c-3-1)　怎样挑不会重复的一部分合数？ | 25 | 原强题仍可追溯。甲线只在现 3.3.5 的三片保留未知余项，另三片转现 3.3.3。 |
| [旧 3.6c.3.2](red2-complete-balanced-list.zh.md#old-3-6c-3-2)　固定 a、t 后，哪一对线性式要同时为素数？ | 35 | 原强题仍可追溯。甲线只在现 3.3.5 的三片保留未知余项，另三片转现 3.3.3。 |
| [旧 3.6c.3.3](red2-complete-balanced-list.zh.md#old-3-6c-3-3)　这样的成对素数究竟能扣回多少？ | 85–95 | 原强题仍可追溯。甲线只在现 3.3.5 的三片保留未知余项，另三片转现 3.3.3。 |
| [旧 3.6c.4](red2-complete-balanced-list.zh.md#old-3-6c-4)　上界与扣回量如何才真正产生进展？ | 90 | 原强题仍可追溯。甲线只在现 3.3.5 的三片保留未知余项，另三片转现 3.3.3。 |
| [旧 3.7.1](red2-complete-balanced-list.zh.md#old-3-7-1)　已有分布范围能给多大的候选总量？ | 65 | 现 3.3.1 的同点下界及现 3.3.4 的剩余模型。旧平均只作诊断。 |
| [旧 3.7.2](red2-complete-balanced-list.zh.md#old-3-7-2)　超过平方根的那些模数能否另外处理？ | 85–90 | 原指定权强题保留在现 3.2.1；计数下游改用现 3.3.1。 |
| [旧 3.7.2.1](red2-complete-balanced-list.zh.md#old-3-7-2-1)　把加权和换成哪一个可检验的量？ | 25 | 原指定权强题保留在现 3.2.1；计数下游改用现 3.3.1。 |
| [旧 3.7.2.2](red2-complete-balanced-list.zh.md#old-3-7-2-2)　把平方展开，相同素数的对角项贵吗？ | 35 | 原指定权强题保留在现 3.2.1；计数下游改用现 3.3.1。 |
| [旧 3.7.2.3](red2-complete-balanced-list.zh.md#old-3-7-2-3)　不同素数造成的中心化误差还要压到多少？ | 85–90 | 原指定权强题保留在现 3.2.1；计数下游改用现 3.3.1。 |
| [旧 3.6c.3.3.1](red2-complete-balanced-list.zh.md#old-3-6c-3-3-1)　两条线性式在某个素数模下会不会必有一个合数？ | 35 | 原强题仍可追溯。甲线只在现 3.3.5 的三片保留未知余项，另三片转现 3.3.3。 |
| [旧 3.6c.3.3.2](red2-complete-balanced-list.zh.md#old-3-6c-3-3-2)　只拿一部分行，够不够有机会支付补偿？ | 40 | 原强题仍可追溯。甲线只在现 3.3.5 的三片保留未知余项，另三片转现 3.3.3。 |
| [旧 3.6c.3.3.3](red2-complete-balanced-list.zh.md#old-3-6c-3-3-3)　留存行里，有多少 k 使 w 和 b 真的都为素数？ | 85–95 | 原强题仍可追溯。甲线只在现 3.3.5 的三片保留未知余项，另三片转现 3.3.3。 |
| [旧 3.7.2.3.1](red2-complete-balanced-list.zh.md#old-3-7-2-3-1)　不同素数若相距较近，该部分到底有多大？ | 40 | 原指定权强题保留在现 3.2.1；计数下游改用现 3.3.1。 |
| [旧 3.7.2.3.2](red2-complete-balanced-list.zh.md#old-3-7-2-3-2)　删去近邻以后还需要什么超平方根分布？ | 85–90 | 原指定权强题保留在现 3.2.1；计数下游改用现 3.3.1。 |
| [旧 3.6c.2.3.1](red2-complete-balanced-list.zh.md#old-3-6c-2-3-1)　计算主项时，换一个前缀要重做整套权吗？ | 40 | 现 3.1.1–3 已有结果；选平方权时按实际区域复用。 |
| [旧 3.6c.2.3.2](red2-complete-balanced-list.zh.md#old-3-6c-2-3-2)　给定 N，这个上界中的权怎样选得最好？ | 45 | 现 3.1.1–3 已有结果；选平方权时按实际区域复用。 |
| [旧 3.6c.4.1](red2-complete-balanced-list.zh.md#old-3-6c-4-1)　六片的上下界怎样合成一行，防止重复扣同一批数？ | 35 | 原强题仍可追溯。甲线只在现 3.3.5 的三片保留未知余项，另三片转现 3.3.3。 |
| [旧 3.6c.4.2](red2-complete-balanced-list.zh.md#old-3-6c-4-2)　诚实计入上界主项后，到底缺多少合数补偿？ | 90 | 原强题仍可追溯。甲线只在现 3.3.5 的三片保留未知余项，另三片转现 3.3.3。 |

### 旧题目 4　Möbius 分层

| 旧号与原句 | 旧评 / 100 | 本轮去向 |
|---|---:|---|
| [旧 4](red2-complete-balanced-list.zh.md#old-4)　用正负号计数能不能留下素数？ | 85–95 | 见本页题 1 至 6 及三条可选路线；全范围版另接有限段。 |
| [旧 4.1](red2-complete-balanced-list.zh.md#old-4-1)　旧的四条符号估计，哪些可以合做？ | 85–95 | 原分层关系可复用，正计数路线无需逐条证明符号上界。见现 4.1.1、4.2.1 与早期 A、B 表。 |
| [旧 4.1a](red2-complete-balanced-list.zh.md#old-4-1a)　宽筛中二因子比三因子多出多少？ | 95 | 原分层关系可复用，正计数路线无需逐条证明符号上界。见现 4.1.1、4.2.1 与早期 A、B 表。 |
| [旧 4.1b](red2-complete-balanced-list.zh.md#old-4-1b)　宽筛的四因子减五因子要多大？ | 80 | 原分层关系可复用，正计数路线无需逐条证明符号上界。见现 4.1.1、4.2.1 与早期 A、B 表。 |
| [旧 4.1c](red2-complete-balanced-list.zh.md#old-4-1c)　新加条带里，三因子比二因子多多少？ | 85 | 原分层关系可复用，正计数路线无需逐条证明符号上界。见现 4.1.1、4.2.1 与早期 A、B 表。 |
| [旧 4.1d](red2-complete-balanced-list.zh.md#old-4-1d)　新加条带的五因子减四因子怎么处理？ | 70 | 原分层关系可复用，正计数路线无需逐条证明符号上界。见现 4.1.1、4.2.1 与早期 A、B 表。 |
| [旧 4.2](red2-complete-balanced-list.zh.md#old-4-2)　扣完可控端点后，怎样估中央的符号差？ | 95 | 原分层关系可复用，正计数路线无需逐条证明符号上界。见现 4.1.1、4.2.1 与早期 A、B 表。 |
| [旧 4.3](red2-complete-balanced-list.zh.md#old-4-3)　哪些步骤可以直接从经典引理做起？ | 15–70 | 原分层关系可复用，正计数路线无需逐条证明符号上界。见现 4.1.1、4.2.1 与早期 A、B 表。 |
| [旧 4.4](red2-complete-balanced-list.zh.md#old-4-4)　题 2 的半素数界能不能同时供给题 4？ | 90 | 原分层关系可复用，正计数路线无需逐条证明符号上界。见现 4.1.1、4.2.1 与早期 A、B 表。 |
| [旧 4.4a](red2-complete-balanced-list.zh.md#old-4-4a)　怎样把符号和换成能数的整数？ | 15 | 原分层关系可复用，正计数路线无需逐条证明符号上界。见现 4.1.1、4.2.1 与早期 A、B 表。 |
| [旧 4.4b](red2-complete-balanced-list.zh.md#old-4-4b)　若半素数占六成，符号和够小吗？ | 10 | 原分层关系可复用，正计数路线无需逐条证明符号上界。见现 4.1.1、4.2.1 与早期 A、B 表。 |
| [旧 4.4c](red2-complete-balanced-list.zh.md#old-4-4c)　如果做不到六成，还能走符号路线吗？ | 90 | 原分层关系可复用，正计数路线无需逐条证明符号上界。见现 4.1.1、4.2.1 与早期 A、B 表。 |
| [旧 4.1a.1](red2-complete-balanced-list.zh.md#old-4-1a-1)　接近平方根的那批二因子怎样另算？ | 35 | 原分层关系可复用，正计数路线无需逐条证明符号上界。见现 4.1.1、4.2.1 与早期 A、B 表。 |
| [旧 4.1a.2](red2-complete-balanced-list.zh.md#old-4-1a-2)　如果坚持证明旧 A，具体还要估哪一个量？ | 95 | 原分层关系可复用，正计数路线无需逐条证明符号上界。见现 4.1.1、4.2.1 与早期 A、B 表。 |
| [旧 4.1a.3](red2-complete-balanced-list.zh.md#old-4-1a-3)　若目的只为红二，可以把哪两项合起来？ | 15 | 原分层关系可复用，正计数路线无需逐条证明符号上界。见现 4.1.1、4.2.1 与早期 A、B 表。 |
| [旧 4.1c.1](red2-complete-balanced-list.zh.md#old-4-1c-1)　新增条带按谁分？ | 25 | 原分层关系可复用，正计数路线无需逐条证明符号上界。见现 4.1.1、4.2.1 与早期 A、B 表。 |
| [旧 4.1c.2](red2-complete-balanced-list.zh.md#old-4-1c-2)　两片分别估还是一起估？ | 85 | 原分层关系可复用，正计数路线无需逐条证明符号上界。见现 4.1.1、4.2.1 与早期 A、B 表。 |
| [旧 4.2.1](red2-complete-balanced-list.zh.md#old-4-2-1)　固定端点路线剩多少钱？ | 30 | 原分层关系可复用，正计数路线无需逐条证明符号上界。见现 4.1.1、4.2.1 与早期 A、B 表。 |
| [旧 4.2.2](red2-complete-balanced-list.zh.md#old-4-2-2)　如果把端点向平方根推近呢？ | 35 | 原分层关系可复用，正计数路线无需逐条证明符号上界。见现 4.1.1、4.2.1 与早期 A、B 表。 |
| [旧 4.2.3](red2-complete-balanced-list.zh.md#old-4-2-3)　这个有符号界实际要从谁减谁？ | 90–95 | 原分层关系可复用，正计数路线无需逐条证明符号上界。见现 4.1.1、4.2.1 与早期 A、B 表。 |
| [旧 4.3.1](red2-complete-balanced-list.zh.md#old-4-3-1)　卡一如何给各层贴正确的正负号？ | 15 | 原分层关系可复用，正计数路线无需逐条证明符号上界。见现 4.1.1、4.2.1 与早期 A、B 表。 |
| [旧 4.3.2](red2-complete-balanced-list.zh.md#old-4-3-2)　卡二如何保证条带只数一次？ | 25 | 原分层关系可复用，正计数路线无需逐条证明符号上界。见现 4.1.1、4.2.1 与早期 A、B 表。 |
| [旧 4.3.3](red2-complete-balanced-list.zh.md#old-4-3-3)　卡三能给一个明确分母吗？ | 70 | 原分层关系可复用，正计数路线无需逐条证明符号上界。见现 4.1.1、4.2.1 与早期 A、B 表。 |
| [旧 4.3.4](red2-complete-balanced-list.zh.md#old-4-3-4)　卡四能扣掉哪段二因子？ | 30 | 原分层关系可复用，正计数路线无需逐条证明符号上界。见现 4.1.1、4.2.1 与早期 A、B 表。 |
| [旧 4.3.5](red2-complete-balanced-list.zh.md#old-4-3-5)　卡五怎样给小模数和端点估误差？ | 60 | 原分层关系可复用，正计数路线无需逐条证明符号上界。见现 4.1.1、4.2.1 与早期 A、B 表。 |
| [旧 4.3.6](red2-complete-balanced-list.zh.md#old-4-3-6)　卡六如何给模型一个可核的数？ | 50 | 原分层关系可复用，正计数路线无需逐条证明符号上界。见现 4.1.1、4.2.1 与早期 A、B 表。 |
| [旧 4.4c.1](red2-complete-balanced-list.zh.md#old-4-4c-1)　二因子最多可放松到多少还能接上？ | 15 | 原分层关系可复用，正计数路线无需逐条证明符号上界。见现 4.1.1、4.2.1 与早期 A、B 表。 |
| [旧 4.4c.2](red2-complete-balanced-list.zh.md#old-4-4c-2)　怎样把这个较松的数用在实际半素数上？ | 85–95 | 原分层关系可复用，正计数路线无需逐条证明符号上界。见现 4.1.1、4.2.1 与早期 A、B 表。 |
| [旧 4.4c.3](red2-complete-balanced-list.zh.md#old-4-4c-3)　若想允许四因子较少来补偿二因子呢？ | 90 | 原分层关系可复用，正计数路线无需逐条证明符号上界。见现 4.1.1、4.2.1 与早期 A、B 表。 |

### 旧题目 5　真实相关误差

| 旧号与原句 | 旧评 / 100 | 本轮去向 |
|---|---:|---|
| [旧 5](red2-complete-balanced-list.zh.md#old-5)　怎样在这个 N 上给实际素数计数估误差？ | 85–95 | 见本页题 1 至 6 及三条可选路线；全范围版另接有限段。 |
| [旧 5.1](red2-complete-balanced-list.zh.md#old-5-1)　小模数部分能按经典素数分布算掉多少？ | 65 | 先按原题的一至三个互异因子区域计算小模数主项，再与选定模型作差。这是现 5.1.2 使用的一个输入，仍须逐区核对。 |
| [旧 5.2](red2-complete-balanced-list.zh.md#old-5-2)　余下的正负误差具体要加哪些数？ | 85–95 | 现 5.1.2。用于甲须对应现 3.3.5 的三片或实际的半素数掩码。 |
| [旧 5.3](red2-complete-balanced-list.zh.md#old-5-3)　非常短的移位和块平均能先消掉吗？ | 45 | 现 5.1.2。用于甲须对应现 3.3.5 的三片或实际的半素数掩码。 |
| [旧 5.4](red2-complete-balanced-list.zh.md#old-5-4)　哪些端点对由于本来就少，可以先去掉？ | 40 | 现 5.1.2。用于甲须对应现 3.3.5 的三片或实际的半素数掩码。 |
| [旧 5.5](red2-complete-balanced-list.zh.md#old-5-5)　两个端点中恰好一个 Möbius 值为零，要怎样估？ | 85–90 | 现 5.1.2。用于甲须对应现 3.3.5 的三片或实际的半素数掩码。 |
| [旧 5.6](red2-complete-balanced-list.zh.md#old-5-6)　两端都平方自由且符号相反时，怎样估？ | 85–95 | 现 5.1.2。用于甲须对应现 3.3.5 的三片或实际的半素数掩码。 |
| [旧 5.7](red2-complete-balanced-list.zh.md#old-5-7)　能用频率分解进一步缩小难点吗？ | 85–95 | 现 5.1.2。用于甲须对应现 3.3.5 的三片或实际的半素数掩码。 |
| [旧 5.7a](red2-complete-balanced-list.zh.md#old-5-7a)　两类移位是真正独立的难点吗？ | 30 | 现 5.1.2。用于甲须对应现 3.3.5 的三片或实际的半素数掩码。 |
| [旧 5.7b](red2-complete-balanced-list.zh.md#old-5-7b)　哪些频率已有经典估计可以处理？ | 55 | 现 5.1.2。用于甲须对应现 3.3.5 的三片或实际的半素数掩码。 |
| [旧 5.7c](red2-complete-balanced-list.zh.md#old-5-7c)　剩下哪些行真的还要估正负抵消？ | 85–95 | 现 5.1.2。用于甲须对应现 3.3.5 的三片或实际的半素数掩码。 |
| [旧 5.2.1](red2-complete-balanced-list.zh.md#old-5-2-1)　哪些条件必须一直留在求和里？ | 30 | 现 5.1.2。用于甲须对应现 3.3.5 的三片或实际的半素数掩码。 |
| [旧 5.2.2](red2-complete-balanced-list.zh.md#old-5-2-2)　短的一边是否越出 N 的三次方根？ | 85–95 | 现 5.1.2。用于甲须对应现 3.3.5 的三片或实际的半素数掩码。 |
| [旧 5.5.1](red2-complete-balanced-list.zh.md#old-5-5-1)　怎样区分左边为零和右边为零？ | 30 | 现 5.1.2。用于甲须对应现 3.3.5 的三片或实际的半素数掩码。 |
| [旧 5.5.2](red2-complete-balanced-list.zh.md#old-5-5-2)　能否少攻一种独立抵消？ | 85–90 | 现 5.1.2。用于甲须对应现 3.3.5 的三片或实际的半素数掩码。 |
| [旧 5.6.1](red2-complete-balanced-list.zh.md#old-5-6-1)　左右两端都非零还要分哪四种？ | 30 | 现 5.1.2。用于甲须对应现 3.3.5 的三片或实际的半素数掩码。 |
| [旧 5.6.2](red2-complete-balanced-list.zh.md#old-5-6-2)　这四组怎样真正回到父题？ | 85–95 | 现 5.1.2。用于甲须对应现 3.3.5 的三片或实际的半素数掩码。 |
| [旧 5.7c.1](red2-complete-balanced-list.zh.md#old-5-7c-1)　有没有整行可以在做 Fourier 之前直接剥掉？ | 40 | 现 5.1.1 作为具体方法的输入；有真实行支撑时才使用。 |
| [旧 5.7c.2](red2-complete-balanced-list.zh.md#old-5-7c-2)　剥去整行后，中间频段还能去掉哪些行？ | 25 | 现 5.1.2。用于甲须对应现 3.3.5 的三片或实际的半素数掩码。 |
| [旧 5.7c.3](red2-complete-balanced-list.zh.md#old-5-7c-3)　哪些相位只会帮忙，哪些会妨碍上界？ | 35 | 现 5.1.2。用于甲须对应现 3.3.5 的三片或实际的半素数掩码。 |
| [旧 5.7c.4](red2-complete-balanced-list.zh.md#old-5-7c-4)　非均衡的剩余行还能给出足量抵消吗？ | 85–90 | 现 5.1.2。用于甲须对应现 3.3.5 的三片或实际的半素数掩码。 |
| [旧 5.7c.5](red2-complete-balanced-list.zh.md#old-5-7c-5)　两边都长的剩余行呢？ | 90–95 | 现 5.1.2。用于甲须对应现 3.3.5 的三片或实际的半素数掩码。 |
| [旧 5.7c.4.1](red2-complete-balanced-list.zh.md#old-5-7c-4-1)　短边情形能否先合并共享同一 Möbius 序列的行？ | 40 | 现 5.1.2。用于甲须对应现 3.3.5 的三片或实际的半素数掩码。 |
| [旧 5.7c.4.2](red2-complete-balanced-list.zh.md#old-5-7c-4-2)　平方展开后哪些行对无论相位如何都付得起？ | 45 | 现 5.1.2。用于甲须对应现 3.3.5 的三片或实际的半素数掩码。 |
| [旧 5.7c.4.3](red2-complete-balanced-list.zh.md#old-5-7c-4-3)　短边的远距小公因子行对还能抵消多少？ | 85–90 | 现 5.1.2。用于甲须对应现 3.3.5 的三片或实际的半素数掩码。 |
| [旧 5.7c.5.1](red2-complete-balanced-list.zh.md#old-5-7c-5-1)　均衡情形也能合并行吗？ | 40 | 现 5.1.2。用于甲须对应现 3.3.5 的三片或实际的半素数掩码。 |
| [旧 5.7c.5.2](red2-complete-balanced-list.zh.md#old-5-7c-5-2)　均衡时能剥掉哪些行对？ | 45 | 现 5.1.2。用于甲须对应现 3.3.5 的三片或实际的半素数掩码。 |
| [旧 5.7c.5.3](red2-complete-balanced-list.zh.md#old-5-7c-5-3)　两边都长时，远距行对的同点相关有多大？ | 90–95 | 现 5.1.2。用于甲须对应现 3.3.5 的三片或实际的半素数掩码。 |

### 旧题目 6　漏点窗口

| 旧号与原句 | 旧评 / 100 | 本轮去向 |
|---|---:|---|
| [旧 6](red2-complete-balanced-list.zh.md#old-6)　假设有漏点，能在它自己的一段素数上看见反常吗？ | 100 | 见本页题 1 至 6 及三条可选路线；全范围版另接有限段。 |
| [旧 6.1](red2-complete-balanced-list.zh.md#old-6-1)　只看含小素因子的补数会损失多少？ | 60 | 给定窗口时纳入现 6.1.1；见证存在性的量词仍归现 6.1.2。 |
| [旧 6.2](red2-complete-balanced-list.zh.md#old-6-2)　哪些窗口连项数都不够超限？ | 45 | 给定窗口时纳入现 6.1.1；见证存在性的量词仍归现 6.1.2。 |
| [旧 6.3](red2-complete-balanced-list.zh.md#old-6-3)　很高的素因子次数能否一致截去？ | 40 | 给定窗口时纳入现 6.1.1；见证存在性的量词仍归现 6.1.2。 |
| [旧 6.4](red2-complete-balanced-list.zh.md#old-6-4)　能不能把无穷多的阻尼取值变成一张有限表？ | 30 | 给定窗口时纳入现 6.1.1；见证存在性的量词仍归现 6.1.2。 |
| [旧 6.5](red2-complete-balanced-list.zh.md#old-6-5)　怎样保证每个假设漏点的表里真的有超限项？ | 95–100 | 供现 6.1.2 的全称存在性使用。等价性用于在蓝组上界下覆盖每个充分大假设漏点的完整命题，单一窗口判据须另证覆盖范围。 |
| [旧 6.5a](red2-complete-balanced-list.zh.md#old-6-5a)　哪些漏点单靠平方自由项已经足够？ | 95 | 供现 6.1.2 的全称存在性使用。等价性用于在蓝组上界下覆盖每个充分大假设漏点的完整命题，单一窗口判据须另证覆盖范围。 |
| [旧 6.5b](red2-complete-balanced-list.zh.md#old-6-5b)　平方自由那条路没覆盖的漏点怎么办？ | 95–100 | 供现 6.1.2 的全称存在性使用。等价性用于在蓝组上界下覆盖每个充分大假设漏点的完整命题，单一窗口判据须另证覆盖范围。 |
| [旧 6.6](red2-complete-balanced-list.zh.md#old-6-6)　怎样从充分大范围接到所有 N≥4？ | 20 | 冻结题从 4 起。这一步还需要渐近阈值与有限证书相接。 |
| [旧 6.7](red2-complete-balanced-list.zh.md#old-6-7)　能把两种符号通道放到同一组参数上吗？ | 100 | 给定窗口时纳入现 6.1.1；见证存在性的量词仍归现 6.1.2。 |
| [旧 6.7a](red2-complete-balanced-list.zh.md#old-6-7a)　为什么一个平方核只会贡献一次？ | 25 | 给定窗口时纳入现 6.1.1；见证存在性的量词仍归现 6.1.2。 |
| [旧 6.7b](red2-complete-balanced-list.zh.md#old-6-7b)　合成时出现的平方参数会不会太大？ | 50 | 给定窗口时纳入现 6.1.1；见证存在性的量词仍归现 6.1.2。 |
| [旧 6.7c](red2-complete-balanced-list.zh.md#old-6-7c)　怎样保证单窗或同窗家族中至少一条真的超限？ | 100 | 供现 6.1.2 的全称存在性使用。等价性用于在蓝组上界下覆盖每个充分大假设漏点的完整命题，单一窗口判据须另证覆盖范围。 |
| [旧 6.8](red2-complete-balanced-list.zh.md#old-6-8)　看到一个高峰，怎样判断它够不够？ | 95–100 | 给定窗口时纳入现 6.1.1；见证存在性的量词仍归现 6.1.2。 |
| [旧 6.5a.1](red2-complete-balanced-list.zh.md#old-6-5a-1)　平方自由通道能否先试最容易的阻尼？ | 20 | 给定窗口时纳入现 6.1.1；见证存在性的量词仍归现 6.1.2。 |
| [旧 6.5a.2](red2-complete-balanced-list.zh.md#old-6-5a-2)　若整段的差不够，可以看较早的次数吗？ | 30 | 给定窗口时纳入现 6.1.1；见证存在性的量词仍归现 6.1.2。 |
| [旧 6.5a.3](red2-complete-balanced-list.zh.md#old-6-5a-3)　哪些漏点能由这条通道交付？ | 95 | 平方自由通道交付的是它能覆盖的那部分漏点。只在各通道合起来覆盖每个假设漏点时，才交付现 6.1.2。 |
| [旧 6.5b.1](red2-complete-balanced-list.zh.md#old-6-5b-1)　含有很大的平方因子的项多吗？ | 25 | 给定窗口时纳入现 6.1.1；见证存在性的量词仍归现 6.1.2。 |
| [旧 6.5b.2](red2-complete-balanced-list.zh.md#old-6-5b-2)　小平方修正如何分给不同人又不重计？ | 30 | 给定窗口时纳入现 6.1.1；见证存在性的量词仍归现 6.1.2。 |
| [旧 6.5b.3](red2-complete-balanced-list.zh.md#old-6-5b-3)　平方自由主项不够时，修正至少要补多少？ | 95–100 | 供现 6.1.2 的全称存在性使用。等价性用于在蓝组上界下覆盖每个充分大假设漏点的完整命题，单一窗口判据须另证覆盖范围。 |
| [旧 6.7c.1](red2-complete-balanced-list.zh.md#old-6-7c-1)　同一族的阻尼和次数如何对齐？ | 25 | 给定窗口时纳入现 6.1.1；见证存在性的量词仍归现 6.1.2。 |
| [旧 6.7c.2](red2-complete-balanced-list.zh.md#old-6-7c-2)　较强的一个方向怎样靠其余项补足？ | 30 | 给定窗口时纳入现 6.1.1；见证存在性的量词仍归现 6.1.2。 |
| [旧 6.7c.3](red2-complete-balanced-list.zh.md#old-6-7c-3)　怎样在每个剩余偶数上找到这样的同窗参数？ | 95–100 | 供现 6.1.2 的全称存在性使用。等价性用于在蓝组上界下覆盖每个充分大假设漏点的完整命题，单一窗口判据须另证覆盖范围。 |
| [旧 6.8.1](red2-complete-balanced-list.zh.md#old-6-8-1)　给某个次数以前的总和，怎样恢复阻尼和？ | 20 | 给定窗口时纳入现 6.1.1；见证存在性的量词仍归现 6.1.2。 |
| [旧 6.8.2](red2-complete-balanced-list.zh.md#old-6-8-2)　一段连续高位要多高、多宽才够？ | 30 | 给定窗口时纳入现 6.1.1；见证存在性的量词仍归现 6.1.2。 |
| [旧 6.8.3](red2-complete-balanced-list.zh.md#old-6-8-3)　哪里取 t 能给这段最高权重？ | 25 | 给定窗口时纳入现 6.1.1；见证存在性的量词仍归现 6.1.2。 |
| [旧 6.8.4](red2-complete-balanced-list.zh.md#old-6-8-4)　哪些候选窗口或区间肯定撑不起这份证书？ | 25–50 | 给定窗口时纳入现 6.1.1；见证存在性的量词仍归现 6.1.2。 |
| [旧 6.8.5](red2-complete-balanced-list.zh.md#old-6-8-5)　余下窗口怎样确保至少有一种形状足够？ | 95–100 | 供现 6.1.2 的全称存在性使用。等价性用于在蓝组上界下覆盖每个充分大假设漏点的完整命题，单一窗口判据须另证覆盖范围。 |
| [旧 6.8.5.1](red2-complete-balanced-list.zh.md#old-6-8-5-1)　最末一层本身过线吗？ | 20 | 给定窗口时纳入现 6.1.1；见证存在性的量词仍归现 6.1.2。 |
| [旧 6.8.5.2](red2-complete-balanced-list.zh.md#old-6-8-5-2)　多段高位怎样共享同一个阻尼？ | 35 | 给定窗口时纳入现 6.1.1；见证存在性的量词仍归现 6.1.2。 |
| [旧 6.8.5.3](red2-complete-balanced-list.zh.md#old-6-8-5-3)　如果端点都不够，能从漏点推出一个够高的内部前缀吗？ | 95 | 足够高的内部前缀是窗口路线的局部判据，还须检查持续宽度和同窗阻尼，并证明覆盖全部假设漏点，才交付现 6.1.2。 |
| [旧 6.8.5.4](red2-complete-balanced-list.zh.md#old-6-8-5-4)　有高峰后，能在同一窗留下足够长的正信号吗？ | 95–100 | 供现 6.1.2 的全称存在性使用。等价性用于在蓝组上界下覆盖每个充分大假设漏点的完整命题，单一窗口判据须另证覆盖范围。 |

<a id="abc-old"></a>

## 更早的 A、B、C 和经典卡

| 早期命题 | 当前去向 |
|---|---|
| A①、B① | 两个式子的窄带 $S_3-S_2$ 一正一负，合起来只需估一个中央有符号项。其余中央二、三因子的逐点比较仍开放，见现 2.1.1、3.3.5 或 1.2.3。 |
| A②、B② | $F_5=S_5$，所以两式之和等于 $F_4-S_4\le B_4\le M/20<M/12$。父题所需的合计已有答案，可省两道强单项。 |
| C① | 计数用途用现 3.3.2 的小乘积三因子界。原模型任意精度的偏差是更强命题。 |
| C② | 两个子区域的实际数现在都能用现 3.3.3 直接支付。 |
| C③、C④ | C③ 两片与 C④ 低段进入同一条现 3.3.5；C④ 高段由现 3.3.3 直接支付。 |
| 六张经典卡、其他早期备选预算 | 依次为 Möbius 分层、最小因子重编号、中央下筛、陈氏切换、BV 与 Abel、Mertens 与积分。现 3.3.1、3.3.4 复用适合的部分。各卡的完整原编号、引用及其他备选条件保留在原表。 |

[早期全部 A、B、C 及经典卡原表](red2-proposition-index.zh.md) · [三题逐式与文献](red2-abc-classical-lemmas.zh.md)

<a id="evidence"></a>

## 来源范围与最终复核

计数推导采用王、朱、宋 arXiv:2612.04863 **v1** 的引理 3.12 和命题 4.1。该文 §2 对归一化筛函数极限的文字与其初值不一致。按定义，归一化函数的标准极限为 $1/(2e^\gamma)$。本题的分母计算用 $2<5T<3$ 内的局部公式。命题 4.1 证明中也出现了这处归一化文字；这里按所引命题作为输入，本轮没有独立重证该文完整的解析论证及数值常数。题单与区间证书属于纸面研究，没有新增 Lean 内核验收、正式提交或 $1+a$ 指数。[原文初值](https://arxiv.org/html/2612.04863v1#S2) · [命题 4.1 的证明](https://arxiv.org/html/2612.04863v1#S4) · [作者计算仓库](https://github.com/WestriverOfJLU/goldbach-1745928/tree/70e18424dccaf9bf10046fb1056d89d5220acc25)

从 Goldbach 主站清单读取的版本为 f825f6f4f1e7c49b77fdeb6ea09d6e6f628ec479，包含 5,085 项。冻结红二仍显示开放，蓝组反射矩和粗筛桥显示已通过，前述 13%、26% 的两条中高段工单仍开放。主仓、toolkit、GitHub 检索和文献版本记录见本轮取样。Hexagon 的例外集界和 Zenodo 的条件转移只能按其原有量词使用。本轮目录与仓库取样 · [Hexagon 例外集论文](https://hexagonmath.org/2611.01394v1) · [Zenodo 条件转移](https://zenodo.org/records/23560521)

整批稿先冻结，纳入六个主题的 42 项现行题、186 个旧节点、早期题号、作者稿和数值证书。随后由一名未参与撰写的 GPT-6.2-Astra 对整批作一次独立数学复核并给出逐题评分。M4 的三路探索及第二批两路交叉查源都在冻结前结束，五次请求全部返回，实测在途峰值为 3。另有一名推理 Astra 负责计数推导。评分表示相对研究难度，条件拼接题与其待证前提分开计分。冻结清单 · 整批独立复核 · 来源交叉核查 · 交付校验
