# 附录：从 OpenAI 的 Lean 源码与论文找到什么

## 核查范围

固定版本：OpenAI math 的 [0a7d702b](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1)，参见 [12 月 12 日发布清单](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/history.md#december-12-2026)。首轮给 42,810 个数论 Lean 源文件建索引，其中 13,496 个是新增；逐篇对照 12 篇稿件，找到 8 篇的相关主要声明，另外 4 篇的论文到源码的完整对应未核定。深挖时对有限频率路线选出的 26 个文件核对了固定 Git 对象和实际证明。索引不是人工逐行审查；数学转用、独立纸审、Lean 内核重放分开记录。

## 已经用上的两项

1. **用四式的局部碰撞控制抽样方差。** TwoPoint/FourFormLocal 与 [SieveModel](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/TwoPoint/Bounds/SieveModel.lean#L171-L188) 提供四个位置的局部条件和有限筛模型。我们加上按频率比计价的短斜率补全、真实行的八类余数排除以及适合当前尺度的 Selberg 平方，把总抽样方差从 Oₐ(1/W) 压到 Oₐ(S/(W L²))，L=log N，S 为所用奇异级数。不能偷删模 p 的重复标签，不能把方差节省转说成固定 N 的均值上界。这个转用已有独立纸审和有限检验，尚未在本机做 Lean 重放。
2. **把固定偶数的中央素数对转成有限高度零点差值。** [特征标正交与 Plancherel](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/DirichletL/Mellin/LogProfiles.lean#L199-L215) 给有限投影；[Ostmann 的平滑显式公式](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Ostmann/ZeroDensity/PublishedSmoothExplicitFormula.lean) 给零点表达。我们为固定中央窗补导数衰减、本原化和素数幂校正，可在不先假设 GRH 时截到 (256 log N)²，得到归一化误差 O(N⁻¹ᐟ² log² N)。保留零点重数及中心零。独立纸审已过；仍未证逐个 N 的正缺口，也未完成本机 Lean 转用重放。

## 能用在哪、不能用在哪

- [固定端点的 Bombieri–Vinogradov](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/PrimeGaps/Main.lean#L142-L161) 可接到两端点共同的单侧素数误差；不负责两侧相关，也不要把库里已有结果写成 12 月 12 日新定理。
- [全频率 Gauss 能量界](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/DirichletL/Mellin/LogProfiles.lean#L318-L322) 可用于重写和诊断；取值互不碰撞时只剩对角平方和，不会自动给短段的抵消。单模 Kloosterman 界在已代入的固定斜率块上，即便额外给平方根消去也仍不够，不能替掉混合尖点估计。
- [Dedekind ERH 稿的定量短区间切博塔廖夫](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L11501) 可按三次多项式的分解类型分组，把反例的必要异常分到三类。论文中的定量推论与已定位的 Lean 固定数域／区间版本不是同一个输入；没有得到固定偶数的双素数估计。ERH 根定理依赖重放记录在 120/1,081 暂停，未完成根定理和公理验收。
- [Vojta 稿](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L252) 和 [abc 稿](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L188) 可约束重复因子很大的补数；15 与 17 都平方自由，这个约束不区分它们。此处应标为依相应稿件输入的条件性应用。
- [算术张量几何的仿射重排](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L3405) 是抽样压缩思路的来源。本项目另外证明每行抽两项的无偏性和方差；在未折返段进入二次式。这不是从该论文直接引用的素数分布定理。

接手时优先查有限频率路线的四阶证明、零点路线的中心零和误差账，再决定是否对现有域、窗、权重精确移植。不要为重复索引新开全库构建。已有复核入口：本项目 V3 的 scout/internal-proof-finite.md、scout/audit-fourth-spectrum-slopes.md、scout/internal-proof-spectral.md、scout/review-internal-proof-spectral.md 以及 oai12-goldbach.zh.md。
