# 固定差二：共享工具的试用账与组合入口（R86–R87）

**判决只针对表中那一笔。没有一行给出了无条件的正孪生素数下界。** 先读各行的样本、适用条件和第一处失配，不要按通过数排序。主账为 [shared-tool-trials.tsv](shared-tool-trials.tsv)，增补为 [shared-tool-trials-2.tsv](shared-tool-trials-2.tsv)。两表按同一表头拼接；编号 86/、87/ 等是报告根目录下 round86/、round87/ 的简写。调用层对照 [仓库席原物清单](../repository/shared-source.md)、[主论文与实际工具](boundary-matrix.md)、[数字工具分支](digital-and-inventory.md)、[初始适用性矩阵](applicability.md)。**静态源码审查、纸上条件转用、非作者复查、数值代入、Lean 核重放是五件事；本轮未做最后一项。**

## 从哪一笔继续

- **实用的代换。** S1–S3 以整数奇偶工具笔记的卷积恒等式和真正的 BV 短模误差为起点。S4 在未筛 n 下给整批粗标签的总变差，甚至能指定一个严格负价的真平滑样本；不能把它重新加到已核过的总价。S5 把 LD2 单个 B 的 Dickman 计算转到真实有号标签。S6 用同一半素的两种素标校准端点，**不需要未证的平衡带 W 输入**，固定 \(P^-(n)>X^{.0001}\)，把 R 搬到 \(d>X^{.4913},m>X^{.0001}\) 的同一个真素长账。详见 [整批标记及证据](../../round87/literature/rough-labels.md)、[混标与校准](../../round87/literature/edge-mix.md)。后者纸稿 27AFA34A 通过主推理席 §§2–4 与长除数席 §§1–4 的直接复查。替换的渐近误差 \(<10^{-40}\) 不是 \(|R|<10^{-40}\)，不表示给定 X 有这种精度。
- **S6 → LD6 的交点，取代旧 X2 的无限制用法。** [真粗前缀](../../round87/long-divisors/rough-prefix.md) 把真实 \(J(n)\) 的剩余筛模一起装箱，而不是在 LD4 结论后再筛。R87 的 \(Y=X^{.0001}\)，\(p_1\cdots p_jt=d,\ t\le X^{.004}\)，前缀总指数 \((.524,.610]\)，排序和每步三槽约束沿原稿；上界 .62216、.62276 均小于 .624，才可进外部输入 [Pascadi 2505.00653v2, Theorem 1.3(i)](https://arxiv.org/html/2505.00653v2#S1)。因每个 \(p_i\le X^{.622/3}\)，高位混标和 t 不参与，\(F=-1-\sum_i w(v_i)/(1-v_i)\) 逐项相同。偶前缀为负，绝对主价在 (.05091846,.06324508)，奇前缀为正，在 (.05152345,.06385613)；两组的净额未定。只扣偶前缀，奇前缀必须仍在未付和内，余项 .766038 是**新的充分条件**，不是拿到 .05 的净收益。纸稿 EE57DE20 §§3–4、9C1F9F23 脚本复验通过，§§1–2 的分布和装箱要同时采用。与 X5 的稀带、原始无筛前缀不相加。
- **真有号的局部省量。** F1–F3 依次是 Gauss 条目+稀图、局部幂斜率+子群和、按偏置平方和。F7 另以 [Xi v1 Lemma 2.2, §3.1](https://arxiv.org/pdf/1809.04286v1#page=4) 的非配对 Gauss 界、匹配三和能量和六闭路，扩展到若干高阶的**整条**匹配。投影交叉在同一行处理，只扣一次。F4、F6 则是负面实测：Q13 正谱探测在原始 Gauss 核或原始素数列表不具所需集中；不推出投影后也失败。压缩、逐行排序或抽样后的缩放因子仍要计。下一步先问高能量匹配和剩余未完整分子弧能否在同一归一化获得真正的单侧价。
- **另一条总账。** D2→D6→D7 为双 \(\Lambda\) 代入。D6 已实核 Poi 零频、原始第三个 k 的平均及两端截断；D7 是仓库席用非等长频估计替换 D6 的同一部分，本表不据此给第二次增益。它只需双长剩余除 \(HL^2\) 的上极限严格大于 −1，跟 R 的门不是两笔。
- **仍未解决的主项。** 令 \(I=(X,2X],h=\pm2,L=\log X,H=\mathfrak S_2 X/L^2\)，P 真素，\(F_I\)（下标换作指数区间）标两枚不同素中较小素的 X 指数。\(f'=-P+\tfrac12(F_{(.161,.170]}+F_{(.206,.46]})+F_{(.46,\infty)}\)，\(m=-.212635489862452\ldots,\ R=H^{-1}\sum f'(n)P(n+h)-m+o(1)\)。单 log 乘 \(HL\)，双 log 乘 \(HL^2\)。早期行 .71457 对应 S° 的 \(-m-.71457\)；X4 的短小数仅示意。按 [R86b](../lead/fixed-axis.md) 的条件，最新版充分门 \(\liminf R\le.71512\)，S° 的充分下门为 \(-m-.71512=-.50248451013754\ldots\)。所需**上界**仍缺，任何阈值放宽均非真素计数提高。

## 怎样核对源

|表中代号|固定源与证据|
|---|---|
|OG00–19|[OurGoldbachProofs/anon-manuscript 66d7489e](https://github.com/OurGoldbachProofs/anon-manuscript/tree/66d7489e5d813a3902999a437c9fa6b7950aa173)，[R76 目录](../../round76/repository/ogp/coverage.md)、[R86 §4](../repository/shared-source.md)。01–07 在 elliott-extensions 下，与 [旧 ffde79a 源矩阵](../../round13/literature/anon-matrix.md) 的七篇 paper/main.tex Git blob 逐一比对完全相同，依次 2ca481ee、d250adc2、007504e9、c6ec97fe、1284374b、19bd6ab4、82e9ad92。不能从此推断其它目录未变。11 的 RCI 仍是条件，18 的 Fourier 模型另有 GRH。|
|UF，Nero|[unfinished_files_for_sharing 4144ee05](https://github.com/OurGoldbachProofs/unfinished_files_for_sharing/tree/4144ee057f3b0a939b2477839b8b4a8eff741ae8/lXiaoSel1) 中 Twin-Primes/round85/lead/phases.md 的 Git blob 3b2ef487d0ae81b8a6472c9aaa856f4ff28a94d7 与本地稿统一 LF 后相符，故 O3 是同一材料，不是第二来源。[Our-Proof-Nero ee2ee21b](https://github.com/OurGoldbachProofs/Our-Proof-Nero/tree/ee2ee21bd4c36ef7533072a0280c80b0212f4bea) 的 Gaps.bombieriVinogradov 只取固定次幂，不借用它声称移动根号。|
|Q，A18b|[QSSXHH/new-paper-drafts dd2038c4](https://github.com/QSSXHH/new-paper-drafts/tree/dd2038c428226add4750f14f8ba83c4c72c4d658) 的精确 TeX 与调用位置见 [§5](../repository/shared-source.md)、[正谱实测](../../round87/lead/concentration.md)。Q2 的字符权参数可填，所以原文审阅作 PARTIAL；主账按上游证明未全查采用 HOLD。A18b 是 OG18 的一个独立 GRH 子引理，非 Q 家族。|
|UP，C0|整数奇偶工具笔记 `user-parity-toolkit.zip` SHA256 7bccfb28fa78402362a595b9ff5fa51cd66ce6b5481c5bd579822377aae29af0；[Visio-Vanitas/goldbach-sieve-parity-toolkit 45d84ca2](https://github.com/Visio-Vanitas/goldbach-sieve-parity-toolkit/tree/45d84ca2e8d1cbf91c205cdf0f42d087002edae4) 另有 ZeroZ0 Lean。两者不是一份附件。|
|C + 数字|[社区仓 b7915e0f](https://github.com/CGandGameEngineLearner/goldbach-proofs/tree/b7915e0f7172b5a939700f953cc5a8b577d6841e)，C2898 等是 phase2-all.tsv `phase2-all.tsv` **含表头的文件行号，不是站点 ID**。按 source、actualDecl、statement、calls 查声明和应用；否证与官方收录不是同一事。C0 独立取外链，C12 是其余卡的覆盖空位。|
|OA|[openai/math 0a7d702b](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1) 的 [论文与 Lean 对照](../../round10/literature/paper-lean-crosswalk.tsv)、实际调用候选 `trace-review.tsv`、[Ostmann Gauss 复查](gauss-calls.tsv)。Gauss 范数与归一是已有工具；斜率、图、交集、六闭路等为本项目推导，不归为 OpenAI 已证差二。|
|Du|[429349613/fq-char2-superpoly-chowla b043e1bb](https://github.com/429349613/fq-char2-superpoly-chowla/tree/b043e1bbab75e5b879cc5148f8a2e52795516a6a)，[分支对照](../../round82/lead/du-research-branches.md)：Part55 21f9b7e8、Part59–61 5e99d8fb、Part62 ce6f5696、Elliott a0d31d57。各分支不是一套消尽假设的顺次调用。|

## 审计口径、未完部分及重放

DIRECT 只指所写子块已给出所需精度或低于该块预算；PARTIAL 指能精确代入一环、仍缺数值或只把目标等价改写；NO 是第一条量词、支撑或精度失配；HOLD 是未取得完整证明、未做独立转用或尚在分解的簇。有些 PARTIAL 代入本身已完成，有些 NO 是在非常明确的反例上失败。全表既含试验、也含占位和用同一工具得到的不同组合，行数**不能**解释为通过的定理数。第一表 75 行（10/29/29/7），第二表 12 行（3/6/2/1），顺序按上述四档。待办主要为 A13、O4、Q11、C12、L10（内部工具尚未逐一抽出），另有 Q2、Q12a 上游及 X4 对固定伸缩假设的改造；不声称扫完所有可知分支。X4 原 JointDickman 的直接转用失败，S5–6 用的是另一套短模计算。

从报告根目录运行下列本地脚本（标准库，不下载、不写入外仓）：
- py -3 -B round86/literature/trial_signed.py；同目录 slanted_row.py、gauss_graph.py、offset_check.py 依次核对旧的真整数、局部斜率、图及偏置均方。
- py -3 -B round87/literature/smooth_tv.py；同目录 edge_mix.py 以分数和有向界核对 λ。有限测试检代数和证书，不证明分布定理或极限速率。
- py -3 -B round87/lead/cycle87.py；py -3 -B round87/long-divisors/rough_prefix_check.py。前者核角色六环，后者核固定粗前缀的积分界。
