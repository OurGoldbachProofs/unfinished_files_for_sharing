# 社区主仓：逐工具审查和实际代入（只读快照，2026-12-13 UTC）

**最可直接用的三项，各有边界。** 外接 ZeroZ0 有限不等式能转固定差 2，而且截正后的所需总质量已有下界；结合本项目既有 R77 单向下界，充分条件变成同样本一条带符号的上界 <.5017253，未证，见 [signed-interface.md](signed-interface.md)。主仓 ThreePrimeSwitchLoss 给 .302 真三素层上界 .15H，不控两素层。主仓 Z9 可真给一条 +2 双线性去均值估计，但只能直接编码浅预筛，不能据此消除 R80 的深粗双合数误差。五个 PR 和余弧中单个 pair 的已证范围另见 [pr-fourier.md](pr-fourier.md)；后者特意区分系数包络与真实 Gauss 系数。没有把新识别的接口算成固定差 2 的正下界，也没有重跑任何仓库的 Lean。

## 1. 冻结对象与覆盖分母

主仓 [CGandGameEngineLearner/goldbach-proofs](https://github.com/CGandGameEngineLearner/goldbach-proofs/tree/b7915e0f7172b5a939700f953cc5a8b577d6841e) 固定 **b7915e0f7172b5a939700f953cc5a8b577d6841e**。下文行号相对此提交，短路径 T/、S/、G/、F/ 分别代表 lean/Conjectures/{TwinPrimes,SieveParity,Goldbach,Tfc}/。除单列别名外，入口文件去 .lean 并补对应前缀 Conjectures.TwinPrimes. 等即全名。主仓不等于另一轮扫描的 OurGoldbachProofs 组织。

* 读取 README.md:7,14–19,24–26、AGENTS.md:7,14、研究目录、research/gaps.json、research/problems.json 与相关任务。research/local-progress/manifest.json 是 2026-11-28 的 conditional-goldbach-lean、grh-lean、twin-prime-spectrum、weak-S 等局部快照，不自动证明本次 HEAD。公开 verified-imports.json 的一次读取未取到记录；不以列表名、绿色任务状态、git 合入、无警示串替代核检。
* 自写 main-index.py 的静态扫描：81,564 条跟踪文件路径，76,840/76,840 个 .lean（75,780 不同 blob），逐 blob 复算 Git SHA1，按路径共 32,617,857 行，2,441,112 个声明头、其中 1,509,891 个 theorem/lemma 头，247,373 处 import。tree.tsv.gz 存路径、blob 与 seq，按 seq 联接 declarations.tsv.gz、imports.tsv.gz。metrics.tsv 为分目录复算。去注释及字符串后用词法匹配；命名空间猜测、同名、多行、宏生成、例子、脚手架与依赖副本均须留意。数字不是独立数学定理数。
* flags.tsv 全树 958 处词法警示，lean/Migrated/ 29,073 文件中 929 处（含依赖副本），lean/CheckLemma.lean 23 处，deploy/jenkins/leck/Policy.lean 5 处，research/paper-ports/KernelInventory.lean 一处。lean/Conjectures/ 43,032 文件内本次未匹配警示；**不能推出所有依赖均无附加公理**。未执行不受信仓库脚本、lake、Lean、#print axioms 或内核重放；只执行自写静态索引及纸笔代入。证明体核对限下列入口与关键调用，非全文证书审定。
* tasks.tsv 以 15 个目录的 3,689 个任务对预期源文件及显式同名声明行，命中 2,953。TP 编号取任务卡而非数组下标。下表分子仅指这种定位；没有命中不等于未解决，命中也不等于无条件已证。

|目录|定位/卡|Lean 路径|定理/引理词法头|阅读层次|
|---|---:|---:|---:|---|
|TwinPrimes|95/114|838|23,757|10 路；筛、移位、有号、二阶能量及缺口实读|
|Goldbach|1264/1438|21,069|512,944|55 路；陈氏移位、反射、实际外部依赖抽读|
|SieveParity|13/17|17|1,118|4 路；Type I、Weil、条件包抽读|
|Tfc|146/152|2,593|44,552|16 路；总入口及 TF044 抽读，无直接固定差结论|
|其余|见 tasks.tsv|见 metrics.tsv|见 metrics.tsv|机器核对：Erdős 176/630、二次素数 323/341、Legendre 6/26、负矩 24/24、奇完全数 8/23、JoshiABC 77/79、平方装箱 190/201、直线 199/202、平面 Jacobian 41/42、LogRank 193/202、哈希碰撞 198/198。未逐条阅读|

* repos.tsv 与 linked-heads.tsv：在任务及材料的 GitHub 链接和指定工具仓中锁定 39 个相关仓头，非全网递归；其中优先 14 个直接相关仓的整树 15,206 路径、12,149 个 Lean 文件、11,871 不同 Lean blob，2,645,616 行、227,311 声明头、130,946 定理/引理头。逐仓 SHA 与统计见 linked-metrics.tsv，逐路径与声明见 linked-tree.tsv.gz、linked-declarations.tsv.gz；其余 25 仓仅入口/版本层，不称已扫全代码。静态代码见 linked-index.py。警示 25 处（linked-flags.tsv）；openai/PrimeGaps186@61340d0b74163003b32756bb16e91d9209a5e330 的 PrimeGaps186.lean:147,159,1055 实有 PrimeGap186.kloosterman3_bound、kloosterman2_correlation_bound、physical_integral_bounds 三个 axiom，不能混为 openai/math 新定理。另有 Challenge 或工具诊断等非目标行，须按使用链区分。

## 2. 同一 +2 真支撑：哪些价可落地

统一 L=log X，C₂=∏_{p>2}(1−1/(p−1)²)，𝔖₂=2C₂，H=𝔖₂ X/L²。限此小节采用真素 p 与 p+2 的方向；反向不凭对称偷换。

1. **T/ThreePrimeSwitchLoss.lean:8–11**：任意 ε>0，所有充分大 U、所有 Y≤U，素 p∈(Y,U]，p+2=rst，异素 r<s<t、r⁷≥U²、rs²<U，计数 ≤(.15𝔖₂(U−Y)+εU)/log²U。实调 Tri.Price.grid_of_certificates、Tri.Price.price_verified、Tri.uRows_momentBounds、Tri.Price.continuous_le_stage、Tri.LayerPolicy.meshLevelLimit_all。取 U=2X,Y=X，若 r>X^.302，则 r⁷>U²；rs²=rst−rs(t−s)≤2X+2−rs<2X。重素由 ∑_{r>X^.302, r≤√(2X+2)}(2X/r²+1)=o(H) 处理。于是该方向 .302 粗的 Ω=3 总量 ≤(.15+o(1))H。既不是 Ω=2 上界，也不是 λ 相消。
2. **T/BalancedSwitchBand0568.lean:8–22**：所有 ε>0 最终 X′/2<rq≤X′、r<q、r,q,rq−2 真素，(X′)^.45≤r≤(X′)^.49 者 ≤(.568+ε)𝔖₂X′/(2log²X′)。实调 BlueBalancedSwitchLower.lean:186–195 的 TwinSwitch.OrdinaryBand.half_count（两个窗 0、80，每价 .28241）及 TwinSwitch.Sieve.rectUpper；RedTeamSplitSwitchUpper/Rect.lean:7–8 进入 Disp.rectangleDistribution ETwo.spectralInput，Spectral.lean:248。X′=2X 后得 .568H；固定倍端点改为 X^.45、X^.49 用 **T/CofactorTwoLinearSieve.lean:2969**（aux.cofactor_upper，任意 Y≥3 及奇素 r，Y<s≤2Y、s,rs−2 真素 ≤CY/log²Y）和端点素数倒数和 O(1/L) 只损 O(H/L)。R76c 同段已有 3.24331 log((.55·.49)/(.45·.51))≈.521，故不叠加。T/RedTeamSplitSwitchUpper.lean:7–24 经 TwinSwitch.finish TwinSwitch.Sieve.rectUpper 的 .091 价只在 r≠229 且 a³+1≡4a (mod r) 恰有三根的子族；不可整段替换。
3. **T/RefinedChenCount1715218.lean:16–26**：最终 p≤X，p+2=rq，q 素、r=1 或素，r^500000≤q^357609，有 >.036H。实调 Chen1715.Join.target_of_signal (IntegrationPack022:187)、Normal.signal_lower (NormalPack053:57)、Weight.eventually_AP_of_typeII (WeightPack044:51)、refined_typeII (HighPack099:131–146)，后者调用 bdh_available582 LFunction_eq_zero_re、Pascadi.eventually_pascadi_dyadic_pairs。结论控制 r 的**上限** (X+2)^(357609/857609)，没有下限；累计数下界不能直接减得任意 dyad 的下界。
4. **T/LiouvilleShiftTwoMoments.lean:34214–34227**：任 ε>0 最终所有 l≤u≤X，0<q,d≤log(X+2)，r<q，0≤t≤1，素 n∈(l,u] 满足 n≡r (mod q)、d²|n+2，m=(n+2)/d² 时，两种和 (−t)^Ω(m)、μ(m)t^Ω(m) 的绝对值各 ≤ ε π(X)/loglog(X+16)。真实权为 1，非任意 w。:34188–34209 TwinDamping.scored_target → uniform_damping_eventually :34101；:34168–81 TwinDampingPinned.grh_half、grh_goldbach、rh 进入 New.zeros_on_line New.grh、New.zeta_zeros_on_line New.grh。lean/lakefile.toml:34–42 选择 lean/Migrated/lsernau/grh-lean/grh_show_term/src/New/，Main.lean:5,13,17,28,47 与 Reduction/OneSidedBound.lean:239+ 的 grh 是仓内证明体而非在本入口显式 axiom；兄弟 Challenge.lean 的 sorry 不直接判污染。未重审该庞大 GRH 证明链。即便接受入口，t=1,d=q=1 仍没有 .161/.302 深筛，且误差尺度比 H 大约 L/log L，不能支付所需带符号项。

## 3. 主站四个明确检查点（research/twin-primes.md:30,32,34,44–46）

* **TP-0035，T/UnconditionalShort.lean:10957–75**。只导入 Mathlib，前注说明改编。对 X<p,50p<51X 的素 p，D=⌊X^(1/3)⌋，有
\[
  X^{-1}\sum_p\log p\sum_{\substack{d\mid p+2\\d\le D}}-\mu(d)\log d\ \longrightarrow\ 2C_2/50.
\]
实调 TP35Rate.mertens_log_rate :10573、TwinShortGlue.short_limit :10936、TwinShortAP.tendsto_short_sub_model :10840、TP35Hyperbola.hyperbola_log_rate :10384 等；:10783 的 roughFifthBVSubHalf (9/20) 2 对应 :7363,7355，SW :3730。价是截断除数和，不是真 PP。
* **TP-0038，LongMargin**：预期入口在此 SHA 未定位。research/problems/twin-primes/routes/04-divisor-split/tasks/L-twin-primes-long-margin.json:3 要求 ∃κ>0，∀B∃X>B，同窗 d>D 归一长和 >−2C₂/50+κ。TP-0039 T/DivisorBridge.lean:3–5 标明短、长、污染三输入，:164–184 才导向素数；不是无条件关门。T/SemiprimeCancellation.lean:2–17 是两异素四除数的完整抵消，不是截断后长和。DivisorNearSquareRootStrip 假设 RH/Dirichlet GRH，进展到 √X/log⁵(2+X) 条带亦非全部长端。
* **TP-0041，T/SecondDifference.lean:43–47,224–228**。v_X(n)=Λ(n)1_{n≤X}，负下标按零，F_X(H)=∑_{t=0}^{X+H}(∑_{0≤j<H}v_X(t−j))²；对每个 X 有 F_X(3)−2F_X(2)+F_X(1)=2∑_{n=0}^X v_X(n)v_X(n+2)。有限展开给等号，不给严格正超额；TP-0043 IncrementSurplus 预期入口未定位。
* **TP-0052、0052R**：PrescribedEnergy、PrescribedEnergyV2 预期入口未定位。research/problems/twin-primes/routes/06-theta-for-shift/tasks/L-twin-primes-prescribed-energy-v2.json:3,5,9 指定 N=2X+5、短窗真素 log 权，要求 ∀B∃X>B 使 \(\sum_{k\bmod N}\Re e(2k/N)|\hat f(k)|^2>0\)。T/EnergyBridgeV2.lean:193–196 以 H (max B 9) 调**前提**，:205–206 cosine_plancherel 还原 N∑f(j)f(j+2)，:251–258 排掉绕回；ShiftFourierPhase.lean:2–9 也为换式。TP-0054 终点预期文件未定位。该能量的正性与所求真移位现象同难，不是全局余弧资料。

## 4. 去均值矩阵：在整数轴上试一次

**S/Z9UnconditionalType1Clearance.lean:108–348**。任 0<δ<1/2，A>0，C≥0 与自然数 k，存在 B,K>0 和 N₀，对每个偶数 N≥N₀，M,L₁≥N^δ，ML₁≤N/4，所有 |c(d)|≤τ(d)^k log^C N，设 D=⌊√(ML₁)/log^B N⌋。在 (M,2M]×(L₁,2L₁]，A(m,n)=∑_{d|N−mn,d≤D} c(d)，A′ 为减行均值、减列均值、加总均值。结论
\[
 M^{-1}\sum_m(\sum_n A'(m,n)\mu(n))^2\le K L_1^2/\log^A N.
\]
:113,121,124,127,346 实调 box_high_tau_r_tail、moebius_dyadic_sum_bound、H_large_L2_bound、H_small_pointwise_bound、z9_linear_comb。

**逐项代入**：R=⌊√X⌋，P=∏_{p≤.1log X}p，N=P⌈(4R²+2)/P⌉−2 为偶数，δ=.4，M=L₁=R，k=C=0，c(d)=μ(d)1_{d|P}。P=X^(.1+o(1))，N∼4X，D>P，故 A=1_{(mn+2,P)=1}。Cauchy 用原式 2A 得任意 |α|≤1，
\[
 |\sum_{m,n}\alpha(m)\mu(n) A'(m,n)|\ll_A R^2/\log^A X .
\]
这是该源条目按原量词足以提供的 +2 子结果。不是深粗：P 若改到 X^.161，全乘积已远超 D；μ(n) 不可换成素权或任意符号，行列均值也不消失，故并未证明 R80 的反相关要求。

**S/KloostermanGeneralWeilBound.lean:5030–76** 经 :5057–60 primitive_prime_power 给 c≥1、m,n 自然数的 |Kl|≤τ(c)√(gcd(m,n,c)c)，取 c 为素即一例，单列 KloostermanPrimeWeilBound 无文件不等于无此工具。S/W18RealChenHb3Type1Closure.lean:322–41 形参列 GRH 但以 _hGRH 略过，主要用 hbound；μ(n)log n·W(H−n)λ(H−n) 的 n≤z≤H^(1/3) 小段，非真素同轴。SignedTitchmarshGrhClosure:14050、FordDivisorParityGrhClosure:15760 是显式条件的反射问题。SmoothMoving2factor107Part189、SmoothMovingTwf139Part228、U4BeurlingCapacityObstruction 未在给定路径定位。

## 5. Goldbach、TFC 与外接边界

* **G/ChenPairAdmissibleShifts.lean:5831–46** 在 :5835 调 ChenPairAdmissibleShifts.main_shift_bound H。任固定 H∈ℕ，存在 0<δ<1，所有充分大 X 一致于 0<|h|,|k|≤log^H X 的偶移位；[4,X] 局部容许的偶数 n，除 ≤X^(1−δ) 个外均有 p+q=n，p,q 素且 p+h,q+k>1，各 Ω≤2。取 h=2,k=−2 则恰 6|n 才容许（模 3 要 p=2,q=1；奇素 ≥5 至多四禁类）；ChenOppositeShifts.lean:35645–35701 有相关 dyad。不能把两端算成同一 p，也不保证 p+2 为素；ChenTwinOnOneSide 预期入口未定位。
* **G/BinaryChowlaLiouville.lean:209–218** 由 ChowlaReflectedExceptionalPairs 和 ChowlaTypicalLiouvilleCancellation 到偶数 H 上 λ(n)λ(H−n) 的 O(H/log^(1−ε) H) 型估计。外仓 Goldbach-Proofs/binary-goldbach-chowla@631ef17a1a11c6d78557cf7d6fc6f5f2a9eeae6e 同名入口见 Conjectures/Goldbach/BinaryChowlaLiouville.lean:209，所用 Dirichlet GRH 工程非本次重核。Visio-Vanitas/buchstab-switching@9ec62da6f397948f98a60e16ab9a62d982e5eaa2 的 k2/BuchstabSwitchingK2/AllEvenOnePlusTwo.lean:22,43 入口 chen_above_4e18_pure_grh、all_even_one_plus_two_pure_grh 追到 hCited.grh、hCited.small_even。均为固定和，不能把 H 随 n 逐点替换为 2n+2。
* **F/UniversalUniqueness.lean:9–34,48–64** 在此针有证明体：N>0、0<α<N、p>1+α/N、q>2Np/(N+α)，任意两个满足原文非负、可积性、方程和全局变分极小定义的 ground state，存在平移使两者几乎处处相等。调用 N37Spec.full、TfcTf000.P2Fractional.original_fractional_p2_groundStateUniqueness、P2Mass、NightSector、TF19.translated、NewtonUniqueness、Tf015、NorthSlide016 等。是唯一性，不反推存在性。F/Tf044.lean:6–89 走 TF44.bridge 与 finish 的 1<m<2 径向核局部论证，不等同某个私有补丁。Tf046、Tf082、Tf093、Tf086Part02、Tf086Part03、Tf086 在给定任务路径未命中；不能据此否定总入口。与移位有号相关无直接推导。
* 所列工具均按本次展示的量词估量，不把声明存在当成外部认证。未深读的其他材料只记目录或静态索引，未计入可用数学结论。凡引用本项目 R76–80 数值另依对应本地稿的前置估计；不属于社区仓库的 Lean 验证。
