# Nero：从真 BV 到素间隔矩，哪一步能付 +2

[OurGoldbachProofs/Our-Proof-Nero，ee2ee21bd4c36ef7533072a0280c80b0212f4bea](https://github.com/OurGoldbachProofs/Our-Proof-Nero/tree/ee2ee21bd4c36ef7533072a0280c80b0212f4bea)，下列路径相对 Erdős Problem： The order of consecutive prime gaps/Lean/。证据为 Lean 声明与下列 proof-body 调用，另有随库审计记录。没有在本机执行该工程、外部审计脚本或 Lean。没有将形式化的传统工具重复计为新的分布定理。所有数值接线在本项目的纸面层，不是仓中结论。

## 1. 两个可移植的真正一元工具

**Gaps.bombieriVinogradov** (GapsBV.lean:5–6)，其类型不是缩小到 1/3 的版本。BombieriVinogradov/Definitions/Statement.lean:26–31 的全局 BombieriVinogradov 命题为
\[
 \forall\theta<1/2,\ A\ge1,\quad \exists C>0,\ \forall x\ge3:\quad
 \sum_{1\le q\le \lfloor x^\theta\rfloor}\max_{a\in(\mathbf Z/q)^\times}
 |\pi(x;q,a)-\pi(x)/\phi(q)|\le Cx/(\log x)^A .
\]
θ,A,x 取实数。绝对值和最大余类在求和内。GapsBV.lean:6 直接用 BombieriVinogradov.PrimeCountingConversion.weighted_to_prime_counting (BombieriVinogradov/Assembly/PrimeCountingConversion/Main.lean:25–34)，先选 weighted_bombieri_vinogradov 再用 primePowerMeanError_global (BombieriVinogradov/Proof/PrimeCountingConversion/PrimePowerGlobal.lean:27)。相同层还有 **Gaps.bv** (GapsBV.lean:8–13)，对每个自然数 A、充分大 N，在 (N,2N] 以实际素数个数差作中心，模数上限 N^{1/3}、误差 N/log^A N。调用 Gaps.bv_of_bv (GapsBVInterface.lean:6–14)，先取 A+1 才消常数。这一层不能反向冒充全级结果。

**BombieriVinogradov.WeightedBombieriVinogradov.weighted_bombieri_vinogradov** (BombieriVinogradov/Assembly/WeightedBombieriVinogradov/Main.lean:31–36)。同一组量词和模数，替换为 Λ 加权；在每个模数内还可取自然端点 0≤y≤⌊x⌋ 的最大值，中心为 ψ(y)/φ(q)，不是 y/φ(q)（BombieriVinogradov/Definitions/WeightedDiscrepancy.lean:25–32）。前述 Assembly 同目录的 Eventual.lean:35–44 调 weighted_discrepancy_normalized 及存在幂间隙；NormalizedDiscrepancy.lean:30–55 调 primitive_conductor_mean_normalized、normalized_lifting_term、normalized_correction_term，区分本原导子和提升、修正。此链不是假设 EH；固定 θ<1/2 然后取极限，绝不把常数当成 θ↗1/2 一致。

**真实代入。** 令 H=𝔖₂X/log²X，𝔖₂=2∏_{p>2}(1−1/(p−1)²)。计 X<rs≤2X、r≤s 真素、r>X^.302、rs+2 真素。固定 .302≤u<v≤1/3 和 ε>0 足够小；r∈(X^u,X^v]，对 s 上筛所用奇 d≤X^{1/2−v−ε}。合模 rd<X^{1/2−ε} 对素数 p=rs+2 是类 2，因 d<r 不同 (r,d) 不重合。上式取 θ=1/2−ε/2，两个端点合付绝对误差 O_A(X/log^A X)。再接普通线性上筛（额外纸面输入），令筛界 X^.075，sieve ratio 属 (2,3)，主项 2/(.5−v−ε) 乘 ∫_u^v dt/t；详见 [R73 §2](../../../round73/repository/ogp-transfer.md)。先 X→∞ 再 ε→0 及有限分格加密，总计此条带
\[
  \limsup C_{(.302,1/3]}/H\le\int_{.302}^{1/3}\frac{2\,dt}{t(.5-t)}
  =4\log\frac{2(.5-.302)}{.302}<1.083949.
\]
每个方向分别成立。它不是全区、更不比 R76c 全区重新计付；向 .5 端积分发散。Λ 版的最大端点可多处理切窗，但不自动估计同一个素数类上以 Ω 或素商加权的余差。

## 2. 成对上界不是素对下界

**Gaps.Sieve.pair_upper** (GapsSievePairUpper.lean:6–20)。自然 m>0、K≥3、log K≤193m，存在 w，充分大 N、任 W,b 与 K 元移位 H，在 Good、W≤N^.01 及 VarEstimates 下，任 i≠j，
\[
 \sum_{N<n\le2N\atop n\equiv b(W),\; n+H_i,n+H_j\ {\rm prime}} \mathrm{raw}(W,N,H,n)
 \le (N/W)\,230(m/K)^2\,\mathrm{varD}(W,N,K)^K .
\]
GapsSieveBase.lean:9–23 的 raw 是 CRT 多项式平方，以 taper(Σ log d_i/log N)∏varG 加权，taper 在总量 1/32 至 1/20 线性降为零。Good 要 W>0、≤w 的素数皆整除 W、所有不整除 W 的素模上 H_i 两两不同、H_i≤log N。GapsSieveVarAPI.lean:11–22 是项级带宽、质量与一二矩界；不能把它默认为任意权。proof body 依次调用 pair_scale_error (GapsSievePairErr.lean:25)、quad_plain (GapsSieveQuad.lean:17)、pair_mass_lower (GapsSievePairDiagBase.lean:17)、pair_fold (GapsSievePair.lean:9)。

**Gaps.uniform_sieve** (GapsMain.lean:62) 直接用 Gaps.Sieve.uniform_from_bv bombieriVinogradov (GapsUniform.lean:10–29)。对所有充分大自然 m、所有 K 满足 191m≤log K≤193m，存在 w 和 c,C>0，对任意自然 A 及充分大 N，对 Good 且 W≤log^A N、(b+H_i,W)=1 的全部数据，存在非负概率权 μ（归一在该 dyad），μ(n)≤CW·varB(W,N)^K/N；其正支撑要求 n≡b mod W 且所有 n+H_i 无 ≤⌊N^c⌋ 素因子。素数命中数期望 ≥(5/2)m，每个指定不同 i,j 同是真素的概率 ≤256(m/K)²。出处 GapsClassAPI.lean:14–19、GapsBase.lean:37–42。调用 Gaps.Sieve.sieve_moments_for (GapsSieve.lean:7–14,23–28)、var_estimates (GapsSieveVar.lean:8–13)、dyadic_pnt 与 bv_of_bv；其中 moments 调 mass_bounds、single_prime、pair_upper、rough_loss，分别见 GapsSieveMass.lean:6、GapsSieveSingle.lean:8、GapsSievePairUpper.lean:6、GapsSieveRough.lean:9。另一路 Gaps.sieve_moments (GapsMain.lean:11–12) 取较窄 192m≤log K≤192m+2，调 Gaps.sieve_from_bv (GapsSieveFinal.lean:7–8) → class_estimates (GapsSieveBridge.lean:10–21) 和 sieve_moments_for，输出到 Gaps.three_fixed (GapsMain.lean:20–24 的 sieve_moments.three_fixed_indices)，即每个 R>1、每个三个间隔的次序有某个相隔的向量反复出现。这里的某向量不是可任意指定的 2。

**反测。** 只考虑期望和各对概率不等式，取 K 偶，将 K 位分成 K/2 指定对；每对独立以 5m/K 选中一端、均匀择端，否则不选。总期望恰 2.5m，不同对的两端同选概率 (2.5m/K)²≤256(m/K)²，同一对永不同时选中。位置可安排成 jD,jD+2，取 D 为足够大的固定偶 primorial，W 含所有小素及差的素因子，逐素选许可 b；这只是 Boolean 矩约束与 admissible 形状的反测，不伪造真素数行。不能从两矩推出指定差的同选，也不能去掉 raw 或把 H_i 换成随 n 变的乘积斜率。

## 3. 随库审计与复用范围

同项目 Lean/audit.log:1015,1395 分别列 Gaps.Sieve.pair_upper、Gaps.bv 的三标准公理（propext、Classical.choice、Quot.sound），不是一份对 Gaps.bombieriVinogradov 单独的同名清单。audit.py:16–23,29–37,46–53 说明逐源散列、拒绝 sorry、打印公理及 LeanChecker replayFromImports 的流程。各 Nero 路径内容 SHA 与作者所附日志的匹配见 files.tsv，按项目名汇总见 groups.tsv。本席没有独立重跑；匹配日志不等于另一内核复核，更不替本项目纸面代入背书。
