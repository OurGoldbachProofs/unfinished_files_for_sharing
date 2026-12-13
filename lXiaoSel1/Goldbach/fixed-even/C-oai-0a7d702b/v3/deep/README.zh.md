# 从 OpenAI 的 12 篇证明里，哪些工具能拿来做哥德巴赫

2026 年 12 月 12 日 · [仓库提交 0a7d702b](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory) · [原始发布清单](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/history.md#december-12-2026) · [逐稿源码定位](../oai12-goldbach.zh.md) · [617 个原文位置](proof-index.tsv) · 版本校验

**最值得继续的是第 1 篇。** 我们原来要固定一个偶数，把同一个素数 $q$ 搭配的许多斜率两两组合。现在有一条已过纸面独审的办法，只抽两条斜率就能估计所有 $q$ 合起来的有号总量。还可以让抽出来的数按一段一段的二次多项式排列。接下来能直接查二次多项式上的素数、合数和筛权的估计。**目前仍没有证明每个充分大偶数都有双素数表示。**

## 1　先看三件能实际用的事

1. **压缩计算对象。** [原文的仿射重排](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L3405)给了两个不同用法。要保留每行及以后任意选行的自由，需多抽样。只要整张表的一个有号总和，在已知原权重和归一化量时，每行只取两个位置即可。总量版本允许各行有误差，靠不同行间的抽样误差抵消。[逐行版](01.md) · [独审](audit-01.md) · [总量版](affine-graphs.md) · [独审](audit-affine-graphs.md)
2. **区分可压缩和压不动的数据。** 第 3、4、7、8 篇给出了可以实际计算的高度、秩、精度代价。以第 4 篇为例，哪怕允许给每一行和每一列各加一个任意常数，固定低秩模型仍会在正比例的真实素数命中格上留下固定大小的绝对误差。这能筛掉错误的近似办法。[双差和消元](04-06.md) · [独审](audit-04-06.md)
3. **保留同一对数上的正项。** 第 12 篇的位运算给出一种压错方法。若能把候选分数先做到接近 0 或 1 且方向正确，误差会按平方下降。粗筛错留的合数恰好也是 1，任何这种变换都纠正不了它。反过来把两侧一起展开，可以看出哪些合数配对要加回来。[试算及限制](12.md) · [独审](audit-12.md)

### 1.1　这些结果究竟把哥猜推进到哪里

| 现在能说的 | 对目标还差什么 |
|---|---|
| 在中央区间没有表示的假定下，C4 的二次和满足 $1/9-o_*(1)\le J(Y)$。由两段互不重叠的合数计数，原来 $11/3$ 的上界可降到 $11/3-0.00104-\delta$，其中 $\delta>0$ 尚未数值化。[算式](../round2/tensor.md) · [另一段](../round2/c4c5.md) · [复核一](../round2/audit-tensor.md) · [复核二](../round2/audit-c4c5.md) | 靠上界矛盾需要严格低于 $1/9$。明确的 $0.00104$ 是二次和的减量，不能换算成哥猜完成百分比。这一减量来自筛法里两段实算，和抽样压缩的收益要分开。 |
| 在项目采用的全导子本原 Dirichlet GRH 含 RH 输入下，C3 的原偏移检验中，若存在趋于无穷的漏点，异常频率集合总长度的下极限至少为 $10/9$。[推导](../round2/c3-moving.md) · [加强](../round2/audit-c3-moving.md) | 要逐个排除漏点，可证明该长度在可能漏点上统一小于 $10/9$ 并留固定余量。集合可能碎成许多小段。移动偏移后可保留至多 $Y^{1/2+o(1)}$ 个例外，不能把两种偏移混用。[计算](../round2/c3.md) · [复核](../round2/audit-c3.md) |
| C1 可以在很低的零点截断高度恢复中央光滑相关。C2 对短等差列有均方估计，两者都明确使用项目 GRH 输入。[C1](../round2/audit-c1.md) · [C2](../round2/audit-c2.md) | 仍缺单个偶数上的分离量。仅靠邻居平移叠加无法恢复真实素数向量。[改动有限个局部因子的试验](../round2/audit-c2-euler.md)保留多项平均估计，但改变了原来的算术对象。 |
| C5 的同斜率有号尾保留原恒等式。[原始计算](../model/global.md) | C4 增益发生在同一 $q$ 的两条不同斜率上。若强制两条斜率相同，要求同一个数同时是素数和合数，交叉项为零。 |

这里的 $o_*(1)$ 先固定小正数 $a$ 令 $N$ 趋于无穷，再令 $a$ 趋于零。所有“独审”只核从指定输入到本地结论的纸面推导。对外部稿件本身没有作整篇证明或公理验收。对不依赖外部主定理的计算，下文直接列出所用事实。

## 2　逐篇看证明里面的工具

### 2.1　第 1 篇　算术张量几何

[原文的成组重排](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L3405)利用有限域中的仿射置换。不同位置两两无放回，许多块还能共用一把随机钥匙。另查了误差舍入、放大、符号投影、退化匹配。筛权必须跟真实行一起保留，给张量任意翻号后仍不变的量不足以判定原有号和。

设 $L=\log N$，$S$ 为哥猜奇异级数。要保留行向量，完整表每行取 $\lceil L^{30}\rceil$ 个位置即可达到给定的均方误差。先估计并删去小素因子尾部，每行可取 $\lceil(L^2/S)\log L\rceil$ 个位置，随后还能挑选任意行集。这个成本有相应的方差下界，具体限于该抽样方式。只保全局量时有更便宜的版本，见第 3 节。[计算](01.md) · [复核](audit-01.md)

### 2.2　第 2 篇　阿代尔张量与 Hodge 滤过

[标签、翻号及局部比较](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L1683)把同一份全局数据放到实数和各个素数处比成本。对角线上放 $d$ 个互异、与 $N$ 同量级的素数，按原档位计算，比较式留下的余量是 $\tfrac12\log d+\log N+O(1)$。命中越多，余量越大，不能反推命中不许多。去掉标签以求有号抵消又会丢失直和条件。[计算](02-03-05.md) · [复核](audit-02-03-05.md)

### 2.3　第 3 篇　周期的单值群与代数关系

[原文的群像和格指数技巧](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L1346)提示我们查整数基究竟有多大。把三个斜率排序，记 $b=(k_3-k_1)/\gcd(k_3-k_1,k_2-k_1)$。平面由全一向量与斜率向量张成。复核者独算出其饱和整数格的最小基高度正好是 $\lceil b/2\rceil$。将原始差向量除去公因子并平移居中可达到此值，任何非恒定整列的最大差至少为 $b$。因而一眼看来只有三维的数据，也可能要很大的整数基。这个加强限定于所述平面。[计算](02-03-05.md) · [复核及加强](audit-02-03-05.md)

### 2.4　第 4 篇　Schanuel 猜想

[有限阶接触与消元](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Schanuels-conjecture-December-11-2026/build/main.tex#L1268)启发对 $\log(N-kq)$ 分别作行差和列差。两次相减消掉任意行列偏置，归一化后混合导数的绝对值由 $(1-xt)^{-2}$ 控制。用相互分离的真实命中小矩形和行列式估计，对每个固定秩得到正比例坏格。常数随秩变化，且原值约为 $\log N$，所以这是绝对误差结论。它不能直接给命中个数上界。[计算](04-06.md) · [复核](audit-04-06.md)

### 2.5　第 5 篇　阿贝尔簇的 Mumford–Tate 猜想

[高阶导数条件与同时插值](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-Mumford-Tate-conjecture-for-abelian-varieties-December-11-2026/build/main.tex#L539)用于测试能不能以少量系数同时控制许多真实节点。按文中归一化，$m$ 个点使次数倍率至少为 $m$。恰好取 $m$ 可以完成相应插值，若还要求吹起后的丰沛性必须严格增大。合流行列式的实数端小量还要和有限素数端的分子分母一起算。现有计算在此付回了所需的节省。[计算](02-03-05.md) · [复核](audit-02-03-05.md)

### 2.6　第 6 篇　奇 zeta 值的代数独立性

[端点递推](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/build/main.tex#L374)与[坐标消元](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/build/main.tex#L1125)给两种处理方法。迭代积分的次序关系能编排多个命中，但用原稿所启发的单项式矩编码去辨认一个整数，指定网格选择器需要至少 $\sqrt N$ 同阶的次数，给出的恢复方案还要求极高精度。另一法对同一列坐标作 $r$ 阶有限差分，恰好留下 $r!$ 倍的共同命中乘积。想读出命中数还需要控制所有这些平移后的值，普通单点值不够。[计算](04-06.md) · [复核](audit-04-06.md)

### 2.7　第 7 篇　Leopoldt 和 Gross–Kuzmin 猜想

[先乘幂，后插值](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-conjectures-of-Leopoldt-and-Gross-Kuzmin-December-11-2026/build/main.tex#L1378)适用于同一深同余类内的真实对数列。截到 $J$ 阶，再取 $t$ 次张量，选 2 进 Vandermonde 行列式绝对值最大的 $tJ+1$ 个节点即可插值，系数在 2 进范数下至多为 1。它省掉了插值放大损失。若直接套固定元组的对数下界，元组随 $N$ 改变，所需常数在我们的构造上至少长到 $n^2\log N$ 同阶。还要处理实数端的高度和各嵌入之间的比较。[计算](07-08.md) · [复核](audit-07-08.md)

### 2.8　第 8 篇　$p$ 进 Schanuel 猜想

[短区间消去与精度](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-p-adic-Schanuel-conjecture-December-11-2026/build/main.tex#L2354)可用于计算一块对数矩阵在多少位精度下还能被压成低秩。实算将行列式的 2 进赋值化成行差、列差、$N$ 的赋值以及阶乘项。复核附推进一步用各阶子式的最小赋值之差读出最佳精度。换成奇合数也会出现相同现象，所以还得找只对真实素数命中成立的额外条件。[计算](07-08.md) · [复核](audit-07-08.md)

### 2.9　第 9 篇　abc 猜想

[Witt 坐标的消元](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L724)能把高阶消失限制投回第一坐标，但只在一个辅助素数和一组不同剩余类下限制坏目标。换一批素数时坏集也能换。更可用的招是对两个补数相减，把公因子同时从高度和根基数的预算中扣除。取 $y=N-kt$，记 $b(y)=y/\operatorname{rad}(y)$。若 $\operatorname{rad}(k)\le N^\kappa$、两下标距离至多 $N^\alpha$，且 $2\epsilon>1+\kappa+\alpha$，在文中互素条件和[有效 abc 输入](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L128)下，足够大时两点不能同时有 $b(y)\ge N^\epsilon$。平方自由半素数的 $b=1$，没有被触及。立方数例要取 $\epsilon$ 略小于 $2/3$。[计算](09-11.md) · [更正和复核](audit-09-11.md)

### 2.10　第 10 篇　Vojta 与强 Bombieri–Lang

[截断计数](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L249)对同一素数在多个坐标的出现只计一次。在 $m$ 个偏移之间共享一批素因子，合计对数代价不超过 $\lambda\log N$，每个偏移另外的根基数不大于 $N^\alpha$，可在原互素条件下让偏移跨度很长。若采用稿件定理，选 $m(\epsilon-\alpha-\eta)>2+\lambda$ 后，异常点的笛卡尔积落进一个固定的真代数子集，再用逐变量插值把异常点数压到常数。若去掉例外方程坚持对每点都用同一估计，此处可用系数的上限会降到 $1/m$。[计算](09-11.md) · [复核](audit-09-11.md)

### 2.11　第 11 篇　有效 Zilber–Pink

[对整族对象统一控制次数](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Effective-Zilber-Pink-for-mixed-Shimura-varieties-December-11-2026/build/main.tex#L230)用于直线 $(q,N-k_1q,\ldots,N-k_rq)$。按文中环面解释和定理输入，有两条独立乘法关系的标签至多有 $O_r(1)$ 个。对平方自由坐标，还有一个不依赖这篇主定理的办法。素数赋值矩阵只含 0、1，若列相关，取子式就得到小整数系数的乘法关系，清分母后控制多项式根数。甚至一条关系就能处理。互异素数自身没有这些关系，故常数个例外仍不能限制一般素数簇。[计算](09-11.md) · [复核](audit-09-11.md)

### 2.12　第 12 篇　Dedekind zeta 的扩展黎曼猜想

[扇形分解](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L7666)保留信号总和，控制的是张量泛函的增量。[镜面估计](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L7866)需要独立的全排列标签，固定反射 $n\mapsto N-n$ 给不出这种随机性。[有序分解](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L10103)能消去指定方向上的一项。对截断平移矩阵直接算，剩下的中央系数正好还是原来的双素数计数。

[幂等位多项式](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L10280)最容易迁移。令 $X$ 为素数指示，$0\le z\le1$，$T=3z^2-2z^3$。则 $\lvert T-X\rvert\le3\lvert z-X\rvert^2$。若 $z\ge X$，写 $E=T-X$，撇号表示在 $N-n$ 上取值，求和在对称中央区间。逐项展开再用反射对称性，得到

$$
\sum XX'=2\sum XT'-\sum TT'+\sum EE'.
$$

最后一项非负。它需要同一个 $n$ 及其补数同时错留，不能用两条不同斜率的 C4 增益直接替代。以四次根粗筛作标尺，普通边际常数约为 2.245833。用独立模型估算交点约为 0.28043831，绝不当作逐偶数定理。另一路[数域分组](../new-papers/erh.md)能保留一些分解类型，仍没有有号计数。[计算](12.md) · [复核](audit-12.md)

## 3　推荐优先推的两步

### 3.1　把双重求和换成两条图

在 C4 中 $q$ 是共同素因子，$k$ 是另一个因子。给定 $N$，关心的是 $N-qk$。原先每个 $q$ 要把所有不同的 $k,j$ 成对。我们现在按 $Q\le q<2Q$ 分块，挑辅助素数 $p\asymp N/Q$ 大过合法斜率和 $2Q$。对整块只抽四个参数，取

$$
 k(q)=(Aq+B_0)\bmod p,\qquad j(q)=(Cq+D)\bmod p.
$$

抽样使用最小非负代表。把命中项乘 $p^2$，非法点、相同斜率项置零，原有正负权不变。不同 $q$ 的两个输出由可逆的二阶线性变换给出，故误差方差能逐行相加。整块方差至多 $Q^{-1+o(1)}$。这里随机的是取数位置，对素数本身没有作独立假设。

再限制 $A,C<pQ^{-1/2+\sigma}$，其中 $0<\sigma<1/2$，保留截距均匀。每块至多分成 $O(Q^{1/2+\sigma})$ 段，每段两个补数都是关于 $q$ 的二次多项式。固定正偏差下，抽样总量异常偏低的概率至多为 $N^{-2a\sigma+o(1)}$，这是独审附推。若能对每个可能漏掉的偶数，找到概率至少 $N^{-2a\sigma+\delta'}$ 的图族使总量严格低于门槛并留固定余量，其中 $0<\delta'<2a\sigma$，便能推出矛盾。[完整证明](affine-graphs.md) · [概率复算](audit-affine-graphs.md)

**限制。** 只取两点保留的是总量，恢复每一行或抽完再选行需另付代价。原归一化仍可能依赖整行。不能因为发现某一把随机钥匙给出小值，就宣布排除漏点。

### 3.2　把外部短区间工具推到真实权重

[Matomäki、Radziwiłł、Shao、Tao、Teräväinen 的定理 1.1(ii)](https://arxiv.org/html/2411.05770v2#S1)允许在几乎所有足够长的短区间上，同时处理任意二次相位。选 $\sigma<1/6$ 后可把短窗长度指数放在 $1/3$ 与 $1/2-\sigma$ 中间。对单独一对整除条件，有限 Fourier 展开的绝对系数和为一，因而有继续推的入口。真实筛权由大量此类条件组合而成，逐项取绝对值会付出幂级成本。下一个问题是保住它们之间的相消，以及素数标记与其他因子的耦合。单项通过不能写成整组通过。

## 4　查阅与协作

- [第一批 22 项](../tasks/哥猜拆题-22项.zh.md)和[第二批 7 项](../tasks/工具拆题-第二批.zh.md)分别是纸面任务底稿，合计中等 21 项、困难 8 项。发布状态以正式站逐题回执为准。它们能接成几个中间结论，仍有真正开放的反向估计。
- [专职检索日志](../scout/live-exploration.md)按来源登记原文和限制。[补充查重](../scout/search-supplement.md)和覆盖记录保留未完成项。Formalpedia 是部分分片，LeanExplore 检索受限。已核对的 12 份主文本共 103,626 行，索引抓取六类环境开头。它用于定位，并不表示逐行审过全部证明。
- [现有源码和主声明对照](../lean/claim-map.md)与编译暂停记录单列。新稿中的核心定理、已有项目 GRH 输入、从头重算的初等步骤、复核者额外加强各有不同证据等级。没有以任务发布、外部仓库收录或题面检查代替证明。
