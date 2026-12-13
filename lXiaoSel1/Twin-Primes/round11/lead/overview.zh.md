# 第 11 轮｜从 OpenAI 的实际证明里拆出能用的工具

**结论：可以控制随尺度增长的一批真实差 2 的行，不能据此推出无穷多孪生素数。** 这次最重要的区别是：只读最终定理会把斜率钉死，进入原证明里重做筛选和插值，可以允许它们增长。但这离允许所有需要的斜率还有距离。

版本：[openai/math@0a7d702ba75db81ba09de7600adeefcd637588c1](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1/lean)。本轮查源码、读证明调用，并在纸面重新推导；没有做我方 Lean 形式化，没有重编上游，也没有独立内核复放。下列“复核”指非作者的纸面检查，不等于同行评议。工具的新用途不等于宣称其数学优先权。

## 先认清同一行

写 \(L=\log X,\ m=Bd,\ n=m+2=Qe,\ Qe-Bd=2\)。例如 \(B=3,Q=5\) 给 \(d=10j+1,e=6j+1\)。我们要控制的主要是 \(\mu(d)\mu(e)\) 的正负总和，不是仅数这些整数有多少。用 [第 10 轮重定权](../../round10/lead/007-fixed-fibers.md) 后，每行权是 \(\log B\log Q\)。最终余项有 \(d,e>\sqrt X\exp(-L^{1/10}),de>X^{1.02},BQ<5X^{.98}\)。需要其整体下界严格高于 \(-SX\)，其中 \(S=2\prod_{p>2}(1-(p-1)^{-2})\)。

## 逐项裁决

| 来源与实际调用 | 对固定 +2 做了什么 | 不能据此推出什么 |
|---|---|---|
| 007 [源文件和 68 条证明正文调用](../../round10/red/lean007-spectral-paths.tsv)，含 OAI.TwoPointCorrelations.ModFiveThetaInput.eventually_actual_affine_compression_uniform、BravermanDepth22Input.eventually_canonical_shifted_source_deletion_uniform、MRTShortExponentialInput | [移动标记，式 (1)–(3)](../red/marked-fibers.md)：固定池、修改掩码、用同一个复变量做三圆插值，再分离对数权；存在绝对 \(c>0,\delta_0=c/10^5\)，使 \(B,Q\le \exp(L^{\delta_0})\) 的**带两对数、有号合计**为 \(o(X)\)。另有双侧任意分离的大素标签，在无对数权时获 \(XL^{-c+4\delta_0}\) 量级。相关席核过全部 1–9 节。 | 不是把每个行和取绝对值后相加。指数极小；这个矩形大过任意固定对数幂，却小过任意固定 X 正幂。大素标签的节省也付不了两层对数。这些推论是新纸面适配，不是源代码已有声明。 |
| [007 证书与 Selberg 的实际路径](../../round10/sieve/lean007-certificate-tools.md)，OAI.Problem337.SelbergOptimal.siftedSum_le_log_error、OAI.TwoPointCorrelations.AC0Circuit.dyadic_comparison | [另一种分解](../sieve/fixed-double-rough.md)：先给原 \(\Lambda\Lambda\) 两边筛去不超过 \(X^{1/500000}\) 的素因子，再重算主项。剩下 B、Q、d、e 全粗，B、Q 都必须大于该阈值；总绝对质量是 \(O_\delta(X)\)。相关席核 2–5 节，红队核第 7 节。 | 公式 (2) 中小于 \(10^{-29}\) 的只是**余项之外**的归一化误差，余项本身并未证小。电路工具能处理用 Jacobi 符号代换的模型，不等于真正的莫比乌斯符号。这条分解不能和上一条相减或相加。 |
| [OAI.NumberTheory.GRH.generalized_riemann_hypothesis 的调用链与显式公式](../correlation/grh-window.md)，含 FormalConjectures.lean:179–208、私有 regularOffLine:124、Main.lean:38–45 | 若另行接受标准 Dirichlet GRH 输入，可算分母 \(r\le X\)、半宽 \(1/(r^2L^A)\) 的那些有理数邻域对实际加权计数的贡献。大分母 \(r\ge\sqrt X/L^{A/4}\) 已可无条件处理，条件增量仅在中段。仓库席复核。 | 不含剩余频率。读到无额外 GRH 前提的声明不等于我们验证了 GRH。源声明和向此问题的条件推论必须分开。 |
| [OAI.SquareDifference.power_saving，Main.lean:83–91](../literature/square-step-prime-matching.md) | 取每条模 \(2d\) 的进程做匹配，得到大量真实素数对，差为 \(2d k^2\)，\(k\) 至多为对数幂。 | 不能锁定 \(k=1\)。只取 \(1\bmod 4\) 素数，仍有同阶结论却完全排除差 2。 |
| [OAI.NumberTheory.Transcendence.MixedTate.Interpolation.swatch_variance，Sieve.lean:467–494](../literature/mixed-tate-palette.md) | 源中单色有限方差引理实际被 discrepancy_price、fair_palette 等调用。两色版本用差 2 确保不共享奇素因子，再按整行求二矩，可同时保留预定测试及事后所选行区间。 | 这是把大素因子按颜色分开，不会自动产生有号相消。原引理和新适配不同；源正文只追到已列装配点，未冒充已找到 Comparator 调用路径。 |

## 源码盘点与复核入口

* [全库机器清单和复核说明](../../round10/repository/README.md)：211,642 个 Lean 路径全扫；629/629 个 Comparator 目标槽位、291/291 个 YAML 记录均定位到源码头。三个入口的传递导入并集覆盖 202,705/210,925 个 OAI 文件，余下 8,220 个也已扫描。456 个配置对公理的许可不是编译后实际依赖。
* [007 的 105 条合并引用](../../round10/lead/007-uses.tsv)、数论专项检索、分色调用表。全库静态覆盖不等于每一条都由人逐行精读，不据命令数判断新数学成果数。
* [计算检查](../sieve/rough_budget.py) 只验证数值预算，不验证解析定理。所有路径相对本文件，可从本地项目根目录 reports/twin-primes-rci-20261213/round11/lead 打开。

## 独立附录：只出现在论文端的输入

[Hughes 的单侧短条带](paper-only-hughes-strips.md) 另行处理。若采纳该预印本的输入，可以扩大可控的短侧区域；这里不把它叫作 OpenAI 的 Lean 工具，更不把两端不同的分解重复入账。

## 下一轮

最值得追问的不是缩小已经很小的外部误差，而是：能否把有号相消带入**没有小素因子**的真实支撑？第 12 轮分开验证最大素因子的有序选择、007 放大图在粗支撑上的障碍、整数版局部到整体、以及能否扩大实际可消的固定幂区域。无论哪一条，验收看其对上述真实差 2 总和的影响。
