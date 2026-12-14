# 固定差 2 的研究路线和目前缺口

[回到总览](README.md) · [R113 数学稿](round97/brainstorm-r113/exchange-r113-final.zh.md) · [R111 数学稿](round97/brainstorm-r111/exchange-r111-final.zh.md) · [分轮索引](ROUNDS.md) · [有限计算输出](REPLAYS-111.md)

## 1. 哪一步可以走到原题

固定 $h=+2$，把另一方向 $h=-2$ 单独验证。令 $P$ 为素数指示，$[F]=H^{-1}\sum_{X<n\le2X}P(n+h)F(n)$，$H=\mathfrak S X/\log^2 X$。目标是 $\limsup B_X>0$，其中 $B_X=[P]$。这是无穷多对的一个充分条件。

[LD52](round97/long-divisors/reclaim.md) 的两层下界仍容许半素数。[R97r](round97/lead/smooth.md) 固定了平滑筛权 $R$，把含因子数奇偶符号的量写作 $U_X=[\lambda R^2]$。[R97y 第 1 节](round97/lead/deconvolve.md) 把它拆成短模主项和长合数模数项 $M_X$。长端保留 $m=1$，且短端、长端、真素数计数用同一 $X$。合并后有

$$
\liminf_X\big(M_X+(1+z^2)B_X\big)>2.17586184757.
$$

还需要一列 $X_j\to\infty$ 使 $\limsup_j M_{X_j}\le 2.17586184757$，或给出其他能保证 $B_X$ 在无穷多个尺度上为正的估计。仅有 $M_X$ 的较大上界时，取 $B_X=0$ 仍可能与上述不等式相容。

## 2. 同一个长模量的上界怎样变化

表中先用各稿的非负性去掉 $B_X$ 和相应正项，只比较对 $\limsup M_X$ 的推论。每行替换前一行，不能把各行改进重复相加。所有常数沿用稿件声明的上游输入和内部审查范围。

|步骤|给出的上界|具体改动|
|---|---:|---|
|[R97y.2](round97/lead/price.md)|5.3721869580514487|在原样本上给长模和定出可计算上界。|
|[LD65](round97/long-divisors/refund-square.md)|4.88602348473|以短平方估计处理半素数层，先固定半径再取极限。|
|[LD67](round97/long-divisors/two-ramps.md)|4.780472016|两个半径共同计数，区分互不相交的半素和四素部分。|
|[LD68](round97/long-divisors/tagged.md)|4.754269277|引入带素因子标记的平方，对不同分支取共同可用的节省。|
|[LD70](round97/long-divisors/partners.md)|4.753045909558|将原长模中的两项与三、四素层配对，只使用式 (1) 第一行。|
|[L48](round97/literature/pair-square.md)|4.75196507609854|保持同一个平方，重新计入两个标记同时出现的代价。|
|[LD71](round97/long-divisors/six-credit.md) 与 [R111 复核](round97/brainstorm-r111/recompute-extra.md)|4.73557249735470|只在普通积分经过既定转移的一处扣除 0.01639257874384。|
|[R112 有号分解](round97/brainstorm-r112/exchange-r112-final.zh.md)|4.73557249735470|只控制一个局部项，全量未变。|
|[R113 八素层](round97/brainstorm-r113/exchange-r113-final.zh.md)|4.73557242155150|在同一参考测度加入两块不交区域，按保守端点扣减一次。[脚本和输出](REPLAYS-113.md)|

**容易误读的两点。** LD71 原稿保留了写作当时的“待核”标记。后续复核在第 3 节补充边界说明，支持上述保守值。其第二行包含负的四素项，不能直接删去。另一种算法输出的更小常数按候选保留。六素小格的计算也没有直接给出真素数轴上六素数的下界。

## 3. 还可以从哪些地方进入

|方向|可复核材料|限制或下一项检验|
|---|---|---|
|早期正反例、筛法与傅里叶|[R01–R84](ROUNDS.md)、[傅里叶支路](route-fourier/README.md)、[R84 两端联合估计](round84/repository/joint-review.md)|对照模型可检测某种统计量的不足。不能由此推出整数上的否定结论。|
|局部正带与相位|[R85 复核](round85/repository/corner-review.md)、[R86](round86/lead/shoulder.md)、[R87](round87/lead/decision.zh.md)、[R88](round88/lead/decision-update.zh.md)|不同筛权定义的余量分开计算。|
|有限域结构|[R89](round89/lead/decision.zh.md)、[R90](round90/lead/bare.md)、[R91](round91/lead/decision.zh.md)、[R92](round92/lead/transverse.md)、[R93](round93/lead/trace-flat.md)、[R94](round94/lead/four-lines.md)|斜率、标签数、特征及相位都有范围限制，尚不能代入所有整数行。|
|真实粗合数和除数层|[R95](round95/lead/radial.md)、[R96](round96/lead/complementary.md)、[递归式](round97/lead/recursive.md)、[粗窗口](round97/lead/annulus.md)、[复权](round97/lead/contract.md)|粗窗口仍欠符号，复权与平滑平方的常数不能混用。|
|除数层之间的重合|[实际标签](round97/repository/joint.md)、[嵌套记录](round97/repository/nested-tags.md)、[非嵌套交叉](round97/repository/non-nested.md)、[对角项](round97/repository/diagonal-pair.md)|需控制保留相同素数条件、相同权重的有号交叉项。|
|近平方根范围|[双侧移动](round97/lead/bilateral.md)、[真素标记](round97/lead/prime-tag.md)、[三次误差](round97/lead/cubic-collar.md)、[平滑截断](round97/lead/smooth-power.md)|区分固定参数与随 $X$ 变化的参数。平滑截断不能直接代替原硬截断。|
|特征二的启发|[原论证比较](round97/repository/du-even-20261214.md)、[整数窄带](round97/repository/du-integer-collar.md)、[双边条件核查](round97/brainstorm-r111/du-integer-collar-audit.md)|一边仍为真素时的结果未覆盖双边有号误差。|
|对角线与复合余商|[R97z.7](round97/lead/diagonal.md)、[网格](round97/brainstorm-r111/recompute.md)、[复核](round97/brainstorm-r111/red-recompute-review.md)、[正部检验](round97/brainstorm-r111/red-adjudication-review.md)|控制同一个有号量 $\mathcal C_X$，分别放大正负部会丧失抵消。局部阈值不等于全量阈值。|
|反投到合数层|[推导](round97/brainstorm-r111/attack.md)、[复核](round97/brainstorm-r111/red-attack-review.md)、[固定盒](round97/brainstorm-r111/attack-external01.md)|在 $pqu+2=rs$ 中保留真素数 $u$ 时，新系数会依赖旧标签。整盒估计和双端的 II×II 项还缺。|
|乘法矩形|[独立初稿](round97/brainstorm-r111/invent-blind.zh.md)、[公式复核](round97/brainstorm-r111/red-blind-formula-review.md)、[近邻试验设计](round97/brainstorm-r111/invent-fusion.zh.md)|先检验目标方向的行方差。四点共用乘法关系，不能当作四个独立素数。|

## 4. 社区成果怎样接入

[已通过的 41 项如何使用](round97/repository/audit41/41.zh.md)针对旧清单中 79 个固定编号，附[逐题定位表](round97/repository/audit41/41.tsv)和[实际代入计算](round97/repository/audit41/applied.md)。这是当时快照，不代表主站实时总数。读到源码调用也不等于在此仓库重编了 Lean。

[第 28–43 批](ROUNDS.md#community)主要追踪共同整数商上的素因子标记。[第 46 批](community/batch46/half-level.zh.md)讨论半级内估计，[第 51 批](community/batch51/bilinear-residual.md)核对双线性余项，[第 57 批](community/batch57/zero-density.zh.md)保留同一真素数条件。[第 63 批](community/batch63/trace-packet.zh.md)至[第 65 批](community/batch65/inverse-window.zh.md)仍须在同一个商上保住另一轴的真实系数。将该轴扩为全部整数所得的上界不能直接替代该有号估计。
