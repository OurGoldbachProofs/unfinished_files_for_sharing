# 第 12 轮｜固定差 2：能从 OpenAI 的证明中移来什么？

**没有证明孪生素数猜想。** 此轮分开了三个问题：允许观察的素因子能否随 X 移动，固定 +2 后能否保留模数限制，以及大分母上的真实符号到底需要多少能量。前两个有可核对的推广；第三个得到了必要下界而不是所需的反向上界。

版本：[openai/math@0a7d702ba75db81ba09de7600adeefcd637588c1](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1/lean)。[固定版本全库机器目录](../../round10/repository/README.md) 不能代替正文调用；本轮另有逐条调用表。下面区分原 Lean 声明、取其内部已有引理后另作的纸面推导、只有论文的补充。未启动我方 Lean 形式化，也未重编或独立验证上游内核。文中复核指非作者纸面检查，非外部同行评议。

## 1. 真正移动的行：能在看到数据后选区间

[007 正文调用记录](../../round10/red/lean007-spectral-paths.tsv)中，OAI.TwoPointCorrelations.ModFiveThetaInput.eventually_actual_affine_compression_uniform 和 MRTShortExponentialInput 分别进入保留矩阵与短和估计。[上轮纸面适配](../../round11/red/marked-fibers.md)先改用随 X 变的乘性函数而不是只引用固定斜率结论。

[本轮结果](ordered-marks.md)取 \(m=pd,\ m+2=qe,\ p=P^+(m),q=P^+(m+2)\)，两个最大素因子都在 \((X^\epsilon,X^{.45}]\)。对每个 p 可**单独任选 q 的一个区间**，例如 \(q\le p\)；可另带共同的任意有界 \(q\) 权。各 p 行的 \(\mu(d)\mu(e)\) 先求和、再取绝对值、最后相加，仍有 \(O_\epsilon(X/\log^{c'}X)\)，其中 \(c'>0\) 很小。两席复核通过。原目标还乘 \(\log p\log q\)，现有节省不够。这里不是每对 \((p,q)\) 可任意选符号，也没有在双粗支撑上省出相对误差。

[真粗支撑的匹配障碍](../red/rough-matching.md)解释了后一个区别：两边都不含小素因子时，膨胀后所需边在固定小因子部分下构成匹配。对这种子图，单凭整体算子范数加其余部分的正上界，不能比逐边取绝对值更省。该反例不排斥对特定向量方向的分析。相关席复核。

## 2. 从连续两整数到固定 +2，而不放掉同余类

原终点 OAI.JointDickmanPaper.joint_law 是 **\(n,n+1\)** 的最大素因子分布，不能把 1 打字改为 2。实际 44 条调用与[源证据](../repository/jd-source.md)分别给出定义行、调用行和量词。关键是 OAI.JointDickman.all_residues_coarse_shifted_short_proved 的短均方容许固定模数和随辅助参数变的平移上限，arithmetic_block_energy_approximation 对所有 2 有界测试成立。

[固定差共轭](../repository/fixed-gap-dickman.md)把放大的边按模 h 拆开，恢复原步长图；[同字符补全](jd-balanced-ap.md)给两端乘同一个 Dirichlet 特征，交叉相位严格抵消。再用约化单位比值分离非单位层。例如 \(h=2,d=5\)，1、2、4 三类的两端都不是 5 的倍数，原 gcd 测试分不开，但比值 \((n+2)/n\bmod5\) 分别为 3、2、4。

由此得到的**纸面推广**：固定任意正 h、固定任意模数和类，以及第二个整数上固定精度的素因子分箱事件 E，以 \(\nu(E)\) 记其极限密度。特别地，对 \(Q\) 遍历 \((X^{.55},X^{.70}]\) 的素数，
\[
 \sum_Q\left|\sum_{Qu<X,\ Qu\equiv11\ (30)}
      \left(1_E(Qu+2)-\nu(E)\right)\right|=o(X).
\]
可取 E 为“无大于 \(\sqrt X\) 的素因子”，\(\nu(E)=1-\log2\)。这里每一行余因子 u 可为任意正整数。要求它也是素数会破坏放大不变性，且 \(o(X)\) 远不能代替 \(o(X/\log^2X)\)。这些扩展依赖所列源内分析输入，不是已发布的 Lean 结论。

## 3. 真联合样本的频率约束

[Ostmann 实际声明和参数](ostmann-transfer.md)、[逐条正文调用](ostmann-uses.tsv)、[有理数复算](ostmann-band-check.py)。提取中心 Ramanujan 核、张量展开和大筛；另核 publishedComplexZeroDensity 实际证明而非同名命题。使用 \(L=\log X,\ S=2\prod_{p>2}(1-(p-1)^{-2}),\ H=SX/L^2\)，并记 \(J_a(m)=1_{\{X<m\le2X,\ P^-(m)>X^a,\ m+2\ \mathrm{素}\}}\)。

* 对 \(J_{.175}\)，分母在 \(X^{1/3}<d\le\sqrt X/L^{A+5}\)、平方自由且所有素因子不超过 \(X^{.175}\) 的既约分数，取半宽 \(L^6/X\)。只用普通 BV 下筛，至少 **7.07%** 的这个联合序列的平方傅里叶能量在这些邻域。不是两个独立变换的乘积。两席审过。
* 对 \(F=\lambda J_{.258}\)，若孪生数为 \(o(H)\)，同类光滑分母邻域中至少有 \(.000732H+o(H)\)。[扩大到全部平方自由分母](../correlation/ostmann-q-square.md)后，对唯一可能的大素因子 q 把 0 类单列，保留另一个平方；同一假设下增至 **\(.00793H+o(H)\)**。这两组邻域嵌套，不可相加。已复核 [4096 格有理验算](../correlation/ostmann-q-check.py) 与式 (1) 至 (5)。若能证扩大后能量上界为 \(.0078H\) 即足够，但该上界未证，也没有理由先假设它成立。

## 4. 其他分支与未闭合的量

* [两端局部投影](../literature/gap-two-local-projection.md)、[符号投影](../literature/gap-two-sign-projection.md)：用双侧剩余类作正交投影，将局部可解部分与剩余两端的交叉项区分。两个函数各自几乎正交于同一低模空间，不能推出二者彼此正交。
* [全合数光滑质量](../sieve/smooth-composite-mass.md)：在平滑重定权下控制绝对量和边缘厚度。仓库席复核。不能从 \(O(X)\) 的绝对上界推出真实下界严格高于 \(-SX\)。
* [条件高导子](../correlation/grh-high-triangle.md)：另取 Dirichlet GRH 分支，排除部分低导子后仍有三高导子相互作用。不是无条件结果。
* [仅论文：Pascadi 多边形](../correlation/pascadi-polygon.md)（两席复核）：在[第 11 轮固定幂双粗分解](../../round11/sieve/fixed-double-rough.md)上，对 \(d,e>X^{.499}\) 删除 \(de\le X^{1.04875}\) 和更大非矩形区域，使剩余满足 \(BQ<5X^{.95125}\)，原为 \(5X^{.98}\)。这是**范围**缩小，不是剩余量的相对节省，也没有把 007 另一个分解的结果加进来。

第 13 轮并行检查用户指定的 anon-manuscript 全仓与本地旧文献，保留 OpenAI 的精确引用。新组合需给出两个来源、实际变换、实例、可证范围和缺口。
