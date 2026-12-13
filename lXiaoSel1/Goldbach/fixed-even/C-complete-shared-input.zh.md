# C　逐偶数双合数下界及共同亏损的输入复核

本轮只查两类用途。一类直接下界 [固定的二、三因子配对](C-complete-cubic-lower.zh.md) \(D_{23,N}\)，另一类能排除 [三次权稿](C-complete-cubic.zh.md) 各行同时走到最坏端点。结论是下列公开输入均不能直接改变原来的 \(.76907\) 或 \(.9946\)。[第四小坐标稿](C-complete-fourth.zh.md) 的改变来自另外的逐点抵消。本文不作全局文献覆盖声明。

## 1　需要的是哪一种下界

在 \(N/4\le x,y\le3N/4,\ x+y=N\) 上，\(D_{23,N}\) 只收两侧都恰有二或三枚素因子、最小指数至少 \(2^{-44}\) 的平方自由整数，权为两侧二次核之积。需要的量级是 \(\mathfrak S_N N/\log^2 N\)，并且要求每个充分大偶数。控制亏损则至少要在相同窗口内约束真素数对 \(R=T_-\)、\(L=T_+\) 的配对，或约束 \(\mathcal J(R,R),\mathcal J(R,H),\mathcal J(R,D)\) 等共同占用的行。窗口、权及因子阶的组合不可分别用不同定理的最优端点拼接。

- [Togashi–Uchiyama 1964，正文首面定理](https://eprints.lib.hokudai.ac.jp/repo/huscap/all/56055/JFSHIU_18_N1-2_060-068.pdf#page=2) 给每个充分大偶数的两侧各至多三素因子表示。存在性本身可以全落在含素数的一侧。即使恰有一对满足这里全部支撑条件，它在本归一化中仍是 \(o(1)\)。
- [Campbell，摘要及引言](https://arxiv.org/pdf/2608.09488#page=1) 的显式门槛处理 \(\Omega(xy)\le33\)。[Li v4 的 \(D_{1,2}\) 定义及结果](https://arxiv.org/pdf/2405.05727v4#page=1) 仍有一侧为素数。把这些结果的数量原样代入双合数项不成立。
- [Caraccioli Abrego，202510.2442 v1，式 (1)、定理 1](https://www.preprints.org/manuscript/202510.2442) 写了双半素数平滑截断的逐偶数渐近。其原式在有界的非负光滑分割权下与初等上界矛盾。因 \(p\le q\) 固定分解次序，每个半素数只算一次。给定第一项，第二项已定。故
\[
 R(N)\ll\#\{pq\le N:p\le q\}
 \le\sum_{p\le\sqrt N}\pi(N/p)
 \ll\frac{N}{\log N}\sum_{p\le\sqrt N}\frac1p=o(N).
\]
定理却同时要求主项至少 \(c_1 N\)，误差 \(o(N)\)。按文中窗函数的用途可选固定模板 \(W(x/N)\)，在中央窗为 1，范围在 \([0,1]\)，故此冲突不能用有限分拆消去。若打算用额外的增长权，必须先重写并证明相应命题。另在其命题 1 中，若把两列仅理解为任意有界列，则取 \(a_u=1_{u\equiv1\bmod3},\ b_v=1_{v\equiv1\bmod3}\)，取非零非负固定模板乘积窗及两长度皆趋无穷。单独模 3 的单位类 1 就给 \(\asymp X\) 级偏差。若需额外的类分布条件，不能从有界性推出。此次指定标题与编号的检索未核到解决上述冲突的修订。

## 2　双筛的联合约束

[Wu，§3 式 (3.1) 及其后定义](https://arxiv.org/pdf/0705.1652v1#page=9) 的联合增益针对 \(N-p\) 在指定除数 \(d\) 上的粗数计数。取 \(Q=N^{1/2-\delta}\)，测试 \(\sigma\) 是素数窄带卷积，依次满足 \(V_1\cdots V_{j-1}V_j^2\le Q\)。故标记部分必有 \(d\le Q\)。该文上下函数对这种测试有效。它的横向变量为素数，不能直接替换成此处的 \(R\) 加权合数行。

即使只试图减小 \(\mathcal S(R)\) 的费用，也无法把每个 \(R\) 盒子指定到只余一枚素数。在 \(m\ge5\) 且有一个坐标 \(\ge1/2\) 时，含该坐标的子集项全为零，余下坐标总和至多 \(1/2\)，故二次多项式的至少四次差分为零。因此 \(R,L\) 支撑上每个坐标均 \(<1/2\)。指定所有因子中除一枚以外的部分，指数和必大于 \(1/2\)，超过上述 \(Q\)。指定更少的因子时要另外控制未指定的合数余因子、权的变化以及窗外质量。上述双筛定理本身不供应这一步。这不排除再设计部分标记的组合。

## 3　公开主仓的精确量词

以下按 [主仓 8d11e31de3b785b146854c2d5013bc02fec9c500](https://github.com/CGandGameEngineLearner/goldbach-proofs/tree/8d11e31de3b785b146854c2d5013bc02fec9c500/lean/Conjectures/Goldbach) 的本机公开快照对照末定理，未编译，未查未公开证明。另查公开索引中的双半素数、粗数配对与双筛关键词，不能据此保证后来没有新模块。

| 公开声明 | 可接收范围及差距 |
|---|---|
| FareySemiprimeFactorRectangle | 两侧恰为半素数，最小因子指数在 \([1/3,1/2]\) 的两个固定区间。绝对误差在 \(X\le n\le2X\) 的偶数上求和，不能压住指定 \(N\)。 |
| FareyMatchedSemiprimeCofactors | 两侧最小因子互在二倍以内，允许 \(X^{1-\delta}\) 个例外，给非例外下界 \(\kappa n/\log^3 n\)。即便删去例外，按本尺度仍缺一对数。 |
| RoughFifthSemiprimeFirstBand201 | 确有逐大偶数结论。素数与五次方根以上粗数配对中，最小因子指数至 .201 的半素数比例上界 .039。窗为中三分之一。尾 \(R,L\) 至少五因子，最小指数至多 .2，完全不命中。 |
| RedARoughSemiprimeAverageV2 | 真素数对另一侧二因子与素数计数之差，按偶数求平均。 |
| ExploreType2SemiprimeStripUpperToGoldbachLower | 以粗数下界和半素数上界及严格常数差为前提，不能省去前提。 |
| SynthAdditiveDivisorDyadicShiftedConvolutionVariance | 先假定每个平移的普通除数相关误差，再求加权和。未给这里带符号的双大除数误差。 |

## 4　Pascadi 的大整数相位

令 \(d=gm,\ e=gn,\ X=N/g,\ m\asymp M,\ n\asymp V\)，取 [双大除数非零频](C-complete-pan-bc.zh.md) 的正频率 \(k\asymp K\)。相位为 \(e(kX\bar m/n)\)。以 \(Y\asymp\max(M,V)\) 统一上端，按原有两列的界 \(\|\alpha\|\|\beta\|\ll\sqrt{MV}N^{o(1)}\) 计费。考察必须处理的频率段 \(K\asymp MV/X\ge1\)，目标是相对 \(KMV\) 节省。Poisson 前因子 \(X/(MV)\) 在这一比较中两边相同。

[Pascadi v1，推论 4.9，第 44 页](https://arxiv.org/pdf/2611.34917v1#page=44) 可取 \(\vartheta=kX\)，但括号末项为 \(\sqrt{|\vartheta|}/Y\)。乘回 \(Y\) 和两列范数，再逐 \(k\) 求和，该项相对平凡预算为
\[
 \frac{K\sqrt{MV}\sqrt{KX}}{KMV}=\sqrt{\frac{KX}{MV}}\asymp1
\]
（省去次幂损失）。总端点不平衡也无济于事。

[推论 4.10，第 45 页](https://arxiv.org/pdf/2611.34917v1#page=45) 没有额外倍数 \(\vartheta\)。若用稀疏数组吸收 \(X\)，则 \(A\asymp XK\)，第三列范数取 \(\sqrt K\) 量级。最后一项 \(\sqrt A/Y\) 与外面的 \(Y\sqrt A\) 相乘，按相同口径收费为
\[
 \frac{\sqrt{MV}\sqrt K\, A}{KMV}\asymp
 \sqrt X\sqrt{\frac{KX}{MV}} .
\]
直接代 \(A=K\) 则相位已变。[推论 4.8，第 43 页](https://arxiv.org/pdf/2611.34917v1#page=43) 虽能同时容纳 \(X,K\)，其 \(\sqrt{XK}/Y\) 项仍给第一个障碍。这一检查只排除按上述范数直接代入得到所求节省，未给真实和的下界。原先 Bettin–Chandee 可消去的中央盒保持有效。
