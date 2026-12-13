# OpenAI 数论库的 12 篇新稿，到底对哥猜有何用

2026 年 12 月 12 日　[固定版](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory)　[更新清单](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/history.md#december-12-2026)　[正文与声明对照](../papers12.md)　[证明内部的条件核对](lean/claim-map.md)

**最能用上的三件事。** 扩展黎曼稿能把共同素数按三次多项式的分解类型再分组。Vojta 稿能把极短区间中重复因子特别大的补数控制到常数个。张量稿给出了追踪近似误差的办法，并促成了一个不用该预印本也能证明的排除结果。三件事都已接到实际算式，仍没有给出每个偶数的正下界。

这里所说的通过指所列输入到本地结论的纸面推理经过非作者检查。每篇论文自身的证明、公理和形式化一致性另计。项目原有的 Dirichlet GRH 直接沿用。第 384 组中更广的数域结论和定量推论分别标明。没有用网页标题、提交时间或 Comparator 配置代替证明。

## 1　逐稿判断

|序号与原文锚点|核到的结论或条件|实际代入和边界|
|---|---|---|
|1　[算术张量几何](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L234)|同时允许范数误差和高整除误差，限制张量表示的成本|把 C4 的同一素数标签复制到三个位置。[主稿](tensor/fixed-even.md)证明粗分组办法的平方误差下不去。[附录](tensor/weighted-stability.md)按论文输入给出带权尾界。尚缺廉价且有足够小误差的表示。[复核](audit-tensor.md)|
|2　[张量与 Hodge 滤过的阿代尔比较](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L386)|全局高度约束各赋值处的加权比较。源码需要 Height、Matches 及匹配的锥形数据|尚无将真实素数行表示成这套局部比较数据的构造。全局和的非负性不能直接决定特定偶数的有号和。|
|3　[单值群与周期关系](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L2730)|给定几何族中的轨道和低高度生成证书。固定维数、饱和指标和嵌入有作用|共同素数簇的行数可增长，未建立其几何实现及随维数一致的高度控制。|
|4　[Schanuel](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Schanuels-conjecture-December-11-2026/build/main.tex#L155)|独立复数与指数的超越次数下界，含四指数推论|对互异素数的实对数，唯一分解给有理线性无关。用本文结论可推出任意代数平移下的精确改格下界。但在共同命中的矩形上秩一近似的相对误差仍可只有常数倍的 $1/\log N$。[原证](new-papers/log-rigidity.md)和[复核](audit-log-rigidity.md)|
|5　[阿贝尔簇的 Mumford–Tate](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-Mumford-Tate-conjecture-for-abelian-varieties-December-11-2026/build/main.tex#L109)|比较几何系统的连通群与各素数处的表示|即便群相等，还缺可编码每个 $N$ 的系统及随之变化的有效分布误差。|
|6　[奇数点 ζ 值](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/build/main.tex#L116)|π、正奇数点 ζ 值的代数独立及 Hoffman 基|C1 所需的是不同特征零点的有号相关。常数之间没有代数关系不足以限制这些零点和。|
|7　[Leopoldt 与 Gross–Kuz’min](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-conjectures-of-Leopoldt-and-Gross-Kuzmin-December-11-2026/build/main.tex#L205)|代数数的局部对数独立性、关系理想和调节子|排除固定局部素数后，逐个素数取赋值即可检验关系理想。给出局部精确秩结论。定量常数在输入元组和次数之后选取，不能用于不断增大的实误差估计。|
|8　[p 进 Schanuel](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-p-adic-Schanuel-conjecture-December-11-2026/build/main.tex#L930)|开指数圆盘内的秩和超越次数|可对素数单位取幂进入圆盘，再用局部对数。与第 7 项在本场景重合，没有多得到一条独立平均估计。|
|9　[abc](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L188)|定理 B 允许同次数的无重根二元型随参数变化，代价含系数高度|把相近输入的差写成根，能限制同一行重复因子过大的密集输出。对本来就平方自由的合数没有判别力。B 和经典 abc 的 Lean 顶层声明分开。[推导](new-papers/dioph.md)|
|10　[Vojta 与强 Bombieri–Lang](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L252)|在固定几何对象上先取例外集，再取高度常数。截断计数对同一素数只收费一次|用笛卡尔积排除例外集。得到下文逐行界和固定条数的同步平方自由公式。[复核](audit-dioph.md)|
|11　[有效 Zilber–Pink](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Effective-Zilber-Pink-for-mixed-Shimura-varieties-December-11-2026/build/main.tex#L230)|给定嵌入，对最优子簇作有效控制，Lean 文件在相邻的 AlgebraicGeometry 目录|在本次构造的模曲线上，各命中的分母有不同素数，点的特殊闭包是全空间。它们不是定理可枚举的最优点。仅排除此编码。|
|12　[Dedekind ζ 的扩展黎曼假设](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L11501)|论文附录给带次数、判别式依赖的短区间切博塔廖夫估计。项目已有的 Dirichlet 版本只覆盖其中部分用途|对几乎所有选定三次域，几乎所有选定高行在三类上仍同时偏高。高斯平均另有反验。[推导](new-papers/erh.md)和[复核](audit-erh.md)。源码中已定位的定性切博塔廖夫不能直接替换这里的定量输入。|

## 2　能落到具体数字的地方

### 2.1　同一个无解偶数要通过更多检验

[共同素数推导](slopes/common-prime.md)要求整个区间上没有双素数表示。于是可挑出许多 $k$，在同一批输入素数 $q$ 上，输出 $N-kq$ 为素数的比例超过各自基准的 $1.3334$ 倍。固定 $r$ 时，正比例的斜率组共同命中的数量还要超过带局部因子的基准的 $1.3333347^r$ 倍。这不等于单行门槛提高到该幂。

按第 12 篇定量输入，选 $r_i\equiv13\bmod16$ 的素数，令 $u_i=(r_i+27)/4$，考察 $X^3-u_iX-u_i$。按照它在模 $q$ 下如何分解，把输入分成三类。在几乎所有选定数域里，几乎所有上述高行在三类中同时超过相应基准的 $1.33339$ 倍。这让我们可以按类寻找矛盾。分组本身没有证明哪一类必须低于门槛。

### 2.2　大重复因子的上界和它的极限

固定 $0<\delta<\epsilon<1$，令 $1\le k\le N$，$(k,N)=1$，$1\le y_t=N-kt\le N$。按第 10 篇定理 A，在任意直径至多 $N^\delta$ 的整数指标段，
$$
\#\{t:y_t/\operatorname{rad}(y_t)\ge N^\epsilon\}=O_{\delta,\epsilon}(1).
$$
原因是把各个输出除以同一个锚点输出，做成固定数量的有理坐标。公因数损耗抵消，重复接触的素数只收费一次。若坏点够多，它们的全部坐标组合都要落在同一个真代数子集中，这和逐变量插值矛盾。

对固定的 $r$ 条相容斜率，可以进一步算出所有输出同时平方自由的比例，误差可省任意固定次对数。可惜这一比例趋近 1，真正要控制的同时为素数的比例约在 $(\log N)^{-r}$ 这一尺度，另有局部因子。比如 $15=3\cdot5$ 和 $17$ 都没有平方因子。

### 2.3　张量和对数矩阵在两种精度下的表现

在共同命中的块内，实对数有很高精确秩，仍可能靠一个低秩光滑函数逼近。换成包含未命中零格的整张矩阵，情况改变。只用已经获得的共同命中上界，在不改格、平方相对误差固定小于 1 时，所需秩至少为 $(\log N)^{2-o(1)}$。这个版本无需 Schanuel，见[额外证明](audit-log-rigidity.md)和[独审](audit-rank-extension.md)。仍缺从漏点假设推出相反低秩上界的理由。

对于三腿张量，每项保留两个标签，只粗分第三个标签，合计分类数相对标签数趋于零时，纵使另让出足够高的整除误差，最佳平方误差在选定归一化下仍是 $J(Y)+o_a(1)$。这个排除结果不依赖第 1 篇。它没有否定任意张量网络。

### 2.4　一个精度很高却不能用来证明目标的平均

在第 12 篇启发的高斯伸缩下，沿用原项目 Dirichlet GRH，可给每个充分大的 $N$ 得到主项 $e^{1-\sqrt 2}$ 和误差 $O_B(\exp(-c(\log N)^{1/5}))$。但 $m+n=N$ 本身的贡献仅为 $O_B((\log N)^{3/2}N^{-1/8})$。甚至去掉所有 $m+n=kN$、$k\le N^{0.49}$ 的层，原精度都不会变。正主项来自别的倍数，这条推法到此不能用作原目标的判据。

## 3　范围、版本与证据

- 检查时远端 HEAD 和固定提交一致。提交时间为 2026-12-12 09:28:30 UTC−8。相对第一父提交 231fff3d，数论目录共有 42,810 份源码，新增 13,496 份、修改 1 份。新增中超越论 11,724，ERH 631，Vojta 569，ABC 332，EffectiveVojta 234，其他 6。唯一修改为 Approximation/Weak.lean。
- 逐文件索引是脚本筛查。稿件线索、[新增源码网址](../scout-links.tsv)和[完整网址索引](../links-number-theory.tsv)分别保留。数论源码中 38 次直接网址出现，对应 28 个不同网址。新增文件里的网址主要是许可、百科和数列表条目，数学内容更多藏在导入模块与论文源码中。访问情况见原访问清单和[逐链接判断](scout/links28.zh.md)。没有逐行人工审完 42,810 个文件。
- 8 篇定位到相关主要声明及 Comparator 目标，另 4 篇即第 1、2、3、5 篇有支撑源码，完整跨层对应尚未核实。复四指数属于第 4 篇的推论。不能把附件中的所有主张都计作已复演定理。
- 本轮遵守先纸面后 Lean。先前依赖检查停在 120/1081，没有根声明验收、公理审计或本次平台可导入结论。
