# 第四批｜出处、参数和未用结论

## 直接核过的依据

- NS、CH 的[题证](finite-interfaces.md)只用有限分组、初等实不等式、中国剩余定理和有限群上的特征求和。NS 的[通用上限](negative-slots.md)与[变截点证明](negative-cutoff.md)合在一起才是所述充要条件。二者都是本地推导；未借用外部文献作为命题已证的保证，亦未声称首创。
- 远端应用使用 Alexandru Pascadi, [On the exponents of distribution of primes and smooth numbers, v2, pp.20–21](https://arxiv.org/pdf/2505.00653v2#page=20)，Definition 4.3、Proposition 4.4 的 (4.15)，以及 [p.24](https://arxiv.org/pdf/2505.00653v2#page=24) 的 (5.3)、Proposition 5.2。前期对照该版本原文后，[R2](../../round02/literature/pascadi-two-factor.md) 落下了双组用法。本批三槽必须额外检查输入轴粗度、Siegel–Walfisz 性质、模数截断及严格余量。NS 只解决三组指数的可放置性；单靠它不能代替这些条件。不能默认为所有不依赖符号的任意系数都可调用。
- [R13 §5](../../round13/sieve/rosser-sign.md) 的线性筛函数约定：当 s>4 时，积分递推给 sf(s)≥2e^γ log(s−1)，不能再把它当等式。这里 [a=.132](rough-neighbours.md#3-all-marks-versus-the-unique-least-mark) 正在此区间。所有级数取极限前均先让出固定正量。
- 一维素因子质量按 [R6 §3](../../round06/lead/rough-parity-gate.md) 与[前批的分带核算](../batch03/arithmetic-targets.md)；数的是带重素因子。双端乘积的纸面下界并非把两个这样的单端质量直接相乘。

## 已读的转用链

- [R5](../../round05/repository/prime-support-transfer.md)、[R19](../../round19/lead/balanced-axis.md)、[CI §3](../../round20/sieve/CI-folded.md)：真素数轴、无中轴时的双长处理和带标号权的两次转用。[E 修正](E-correction.md)使用的是固定参数下的有限分盒，没有从小模数结论推断任意大模数均匀性。[WP](witness-pair.md)另外用到 [M6](../batch03/M6-exact-low-factors.md) 的按商整除，包括同一素因子再现的情形。
- [R21 单价](../../round21/correlation/unit-price.md)的第三组 a=.132、h=.265 给 g≤1.723964、e<.828563；[单价脚本](../../round21/correlation/unit_price.py)已另行复跑。桥接脚本只接受其保守输入，**不**在内部重新导出两个初值。另两组 .245、.260 的数字属于别的权重。
- [R20 Test A](../../round20/correlation/fourth.md)：用覆盖 through .2 的同一个上筛，输入为真三素，最小轴在 [.265,1/3+o(1)]。保留非相邻的第四次改写；不借用只在某一特殊输出类成立的抵扣。单向开销由 .325032 改为 .318693，是替换而非相加。相关席重放两项常数及余量。

## 尚无证明或未核实的部分

- [EQ 和 OE](arithmetic-targets.md)分别是有两端粗条件的联合有号量、单端有向偏差。PB 要求另一端已为素数；Y0 按至少一端合数计非归一化的总量；两者都不是本批研究目标。取模 3 的换色和模数均匀平均不能取代真实整数对上的加权比例。相同字面引发的检查见复核。
- 没有逐条审查全球文献，也未使用任何形式化产物证明新命题。刊物最终版、实时题库更新、站点路线、获准公开的确切题面以及审批均待核。
