# R76–79 | OurGoldbachProofs：11 个公共仓，按数学接口去重

统计冻结于 2026-12-13 UTC。只读 Git 源码；**未跑 Lean、未运行第三方构建或验算脚本、未发送任何内容**。R79 又对照 [公开组织 API](https://api.github.com/orgs/OurGoldbachProofs/repos?type=public&per_page=100)，仓名、推送时间与原快照 11/11 一致。核算入口为 pins.tsv，完整的每仓 commit、tree、文件分类、镜像关系都在表内。后续行号均相对这些 commit，而非浮动分支。

## 1. 覆盖分母与证据

* 树目录 4,218 条，其中 Lean 3,833、TeX 31；这 3,864 条数源按 Git blob 去重为 3,060 件。每个 Lean 路径已读原始字节、核 SHA256、扫声明/import/禁词及可对上的随库日志：files.tsv；按工具目录聚合见 groups.tsv。去重后 **3,033** 个 Lean blob，词法头 **27,765** 个，其中 theorem 13,591，lemma 8,585。逐项见 declarations.tsv，列 namespaceGuess 是词法猜测，不是展开后的 Lean 名称。路径分母全覆盖不等于证明体逐项复证。复用课题、镜像与别名不计作独立证明。scan.py 本地只读扫描器接收含 pin.json 和相同命名裸仓的目录。[R73 归档说明](../../../round73/repository/ogp-transfer.md) 补 TeX 镜像差异。
* flags.tsv 是原始报警而非公理闭包。24 个 sorry 均在 anon 的 15/16/19 community_tasks（6/12/6）；两个分仓重复者未重计。另两处 sorryAx 与一处 g.admit 是 Nero Architect/Tactic.lean:86–101 的 sorry_using 辅助策略定义/引语，不是相应终端定理使用该策略的证明。不能据无报警推断一仓零公理、零元编程风险，更不能推出论文命题与形式化声明等价。
* evidence.tsv：Nero **3,224/3,224** 路径原文哈希与各课题自带 audit.log（个别独立 build.log）相符，亦有对应 replay PASS 条目；同 blob 多路径分别验哈希。Gaps 的 Lean/audit.log:1015,1395 直接报 Gaps.Sieve.pair_upper、Gaps.bv 只依常用三公理，**不是** Gaps.bombieriVinogradov 的直接 #print。audit.py:16–23 有剔除 Architect.Load 步骤，:29–37 检查 sorry 与打印依赖，:46–53 用 LeanChecker replayFromImports。证据归属作者发布日志，不是独立内核，也不是签名重验。00 README.md:110–112 所述 2,360 项为另一历史点，VerifyAll.lean:33,37,42–44 是命令，不作此 pin 的新执行结果。
* 深读为下表有数学输入的源声明、核心证明调用与现场代入；其余按目录筛查，未声称遍历所有项的依赖图或验证外部分析定理。**交叉审阅已实际送达**主导：00、11、Lü–Wang–Wu、Reichardt、Du。主导二次验算见 [R77 replacement](../../../round77/lead/replacement.zh.md)、[stability](../../../round77/lead/stability.md)、[R78 transfer](../../../round78/lead/transfer.md)、[R79 calibrated](../../../round79/lead/calibrated.md)。ATG 另分别交主导、相关和直接 Fourier 席。没有对外送审。

## 2. 总表（全长 SHA；Lean 路径数不是定理数）

|仓名及固定 SHA|Lean|本轮核法与实际口径|
|---|---:|---|
|[anon-manuscript](https://github.com/OurGoldbachProofs/anon-manuscript/tree/66d7489e5d813a3902999a437c9fa6b7950aa173) 66d7489e5d813a3902999a437c9fa6b7950aa173|465|主线 00、11 及 08–10 见下；其余按工具组。|
|[Our-Proof-Nero](https://github.com/OurGoldbachProofs/Our-Proof-Nero/tree/ee2ee21bd4c36ef7533072a0280c80b0212f4bea) ee2ee21bd4c36ef7533072a0280c80b0212f4bea|3224|15 课题；Gaps 的 BV 与 Selberg 等真输入见 [Nero.md](Nero.md)。|
|erdos-p953 55193b89e8e40d000c30ceb302d329c4d84727c2|3|Conjectures/Erdos/P953.lean:1037–1065 的 Conjectures.Erdos.P953：平面半径 r 内避整数距离集面积下界 c√r，非素数问题。|
|vilenkin-dirichlet-pairing 6e4fe98b9aa2cf801892dabc37010104bec0a5da|6|数位矩阵、遗漏数字，显式传入输入包，不是裸整数素数估计。|
|gaussian-five-prime-squares fd618e186734b2d781d3657ac51202564a7eb412|90|高斯整数五素平方和，见 §4。|
|math-repository-standard 8d27ff95a6cb21294d056a32c8e4d9789b94feb7|0|模板。|
|general-skolem-decidability cb108ea1bd05e5d0bc59a58413bf486182ff970c|0|13 递推零点/正性平行稿。|
|fouvry-iwaniec-bv-and-artin c2efbcab55bc9a58e7d257318d7dfa0e8a12113e|0|12 FI 平行稿。|
|non-cm-elliptic-artin 0e4590443f6e7c3b6f157e7b98e7f2a828d7d41b|0|14 非 CM 椭圆 Artin 平行稿，有版差。|
|abelian-surface-uniform-torsion 06b888500756a25e94f4f8ad4b43a9bbd278800c|15|15 平行稿；14 Lean blob 重合，另有 lean/AllGMerel/M2LocalRootGeneration.lean。|
|beal-darmon-witt2-closures ce9656e2019f5da7479730cead8636c173e23d87|30|16 平行稿；30 Lean blob 全重合。|

## 3. 整数移位最强的三个入口

1. **真分布但只能付放宽版。** [Nero](Nero.md) 给 Gaps.bombieriVinogradov 至任意固定 \(\theta<1/2\) 和 Gaps.bv 双尺度版本，核到 proof-body；固定类 −2 对素数端可用。实接 \(X<n\le2X,\ P^-(n)>X^{.302},\Omega(n)=2,\ n+2\) 真素：先拆最小素，再以筛上界代商为真素。仅 \(.302<u<1/3\) 已付的粗价 <1.083949 H；这不是全 C、也不是改进 R76 的 2.717220 H。连同 pair_upper / uniform_sieve 的差因子与真限制见独立稿。
2. **真有号式但高度不符。** [00 桥](00-bridge.md) 给主声明、MRT/VK、OpenAI 007 的实际接线和精确量词。00 的 378 个文件分为 Applications 39、Assembly 7、Community 26、DirectedSpectral 5、HighFrequency 14、LowFrequency 41、Stage2Elliott 65、TruncatedPadding 7、两组 Vendor 76/93、entry 5。用三次单位根可将 \(S=C-B\) 写成三个完全乘法相关的同一线性组合；四次根九项也可，但九项全小会与两侧粗数存在量矛盾。门槛 \(z=X^{.302}\) 不在现有子幂估计范围。不是简单把素指示塞进乘法权。
3. **真逻辑且已经实算，但前提空缺。** [11](11-rci.md) 的 RciGoldbach.rci_hardness_implies_prime_hit、weighted 版本和 family 接口要求额外的不可辨识或计数条件。已有对照下 .2 粗版本的阈值 .31120 是充分门，并无实测优势上界；R78 把截止与门改为 .170/.3578；R79 重选 .2593 粗参考使阈值 .8585。三个分母和检验不同，不能合成同一误差。R79 还给 [对应无权等大集合](../../../round79/lead/sets.md)，不是不可辨识证明。

## 4. 其余可能误读为“有号节省”的 Lean 数学工具

以下以 §2 的仓名固定 commit；08–10 前缀均在 anon/intermediate-lemmas/。均为直接查看声明及列出的调用行，非独立重做整棵辅助子树。

* 08-walsh-dirichlet-two-unitary-dichotomy/lean/Shell.lean:84–98，WD.dichotomy。对自然数 \(k\ge7,\ p=\lfloor(k-3)/2\rfloor,\ e=(k-3)\bmod 2,\ N(t)=2^t\)，\(V_2=AB,\ \operatorname{rank} V_2=N(p+e),\ V_1^*V_1=N(e)I\)，归一化后等距。:96 调 factor、exactRank、gram、normalized_isometry；:105–109 WD.even_obstruction 给 e=1 不归一化则非等距。秩与重新缩放非真有号谱隙。若把两列反乘同一等距映射，内积原样保留。
* 09-char3-resultant-collapse-and-cartier-vanishing/lean/Vanishing.lean:7–8,143–152，Slot.intervalVanishing。任一素 p、\(\alpha,q\in\mathbb F_p[X]\)，若 \(\deg q<(p-1)M\) 且 \(M=1\) 或 \(M\le \deg\alpha\) 或 \((-1)^{\deg q}\operatorname{lc} q=1\)，对整个短系数盒 interval p M 有 \(\sum_A\mathrm{res}(A+\alpha,q)=0\)。:147–152 调 shortCoeff、actualVanishing。值在域内，等式不是整数/Liouville 的实绝对量节省；也不能删去合数格点。
* 10-char3-top-reciprocity-and-kloosterman-collapse/lean/TopResultant.lean:43–52，Top3.topSign。三元域、\(\deg A<M,\deg B\le M-1,\deg C=M-1,\ C\ne0,\ (B,C)=1\)，两项 \(\chi(K(A\pm X^M,B,C),C)\) 乘积等于 \((-1)^{M-1}\)，用 topLocks、chiFormula、rawProduct、squareUnit。Collapse.lean:41–65 的 Top3.poissonKloosterman 另需 \(M\ge1,B(0)\ne0,\ P(B,C)\mid C\beta-B^2,\ C\mid Bb-1\)，以及 Coordinates (P B C) F 与域族。相同公共符号消去后，原 M 位盒和等于 \(3^{-(2M-2)}\sum_{h\in Box(2M-2)}\psi_C(-hb)\prod_i klFactor_i\)，依 topDegree、poisson、unitShift、completeSum、oddCoordinate。是精确分解而非给出任意权的 Kloosterman 抵消。普通素 p 上 \(x^2=1\) 不对所有单位成立；不向整数 \(+2\) 移植。
* vilenkin-dirichlet-pairing 的 lean/VilenkinDirichletPairing/Assembly.lean:32,48,74,115,131–141,146–158，VilenkinDirichletPairing.two_step_coherence_envelope、sparse_alphabet_shifted_char_power_saving。两者**明带 hAll : VdpAllInputs**，分别调用 hAll.transferOp.bound、hAll.missingDigit.power_saving。后者对基 \(b\ge3\)、字母表中有两位差与 b 互素，存在 \(C,\eta>0\)，全 \(k\ge4\)、位移 \(h_0\)、固定首位 \(a_0\) 满足 \((a_0+h_0,b)=1\)，任一本原模 \(b^k\) 特征的指定字母表平移和 ≤ \(C b^{-\eta k}\) 倍表大小。真素或真半素不是逐位笛卡尔约束，且不能以此去掉 hAll。
* gaussian-five-prime-squares 的 Conjectures/Goldbach/AlgfWaringGaussianFiveOddPrimeSquaresConjecture.lean:88–101，同名全限定 Conjectures.Goldbach.AlgfWaringGaussianFiveOddPrimeSquaresConjecture。对所有 GaussianInt z，五个奇高斯素的平方和表示当且仅当 \(z.re\) 奇、\(4\mid z.im\)。:100–101 调 GaussianFive.necessary 与 suffices_admissible；:74–79 后者调 GaussianFive.gaussian_rectSW（同名子目录 SectorPrimes.lean:713）、GaussianFive.Minor.minor_fixed（MinorArcs.lean:1750，MinorEstimate (50*1024) 433）、represent_of_estimates。只核入口与调用，非自行审计扇形 SW/小弧证明。平方和五变量的乘幂积分不能强制两个指定变量实、其余固定或换成差。
* Nero 的其他两个素数课题：Erdős Problem： Symmetric sums and products of primes/Lean/SymMain.lean:7,11–35，SymPrime.symmetric_primes 断言 goodPrime 与 midpointConvex 两个**指标集**密度零；many_changes 对每个固定 t 给变化数 <t 的指标零密度，均调 noBias，后者来自 Sym.Midpoint.no_bad；stationary_oscillation 另需平移不变、单调、可积、Sieve 及 Bohr 假设。不是固定半径 2，密度一结论可遗漏稀薄的同距对。Counting prime pyramids/Lean/Main.lean:7–13，Guy.prime_pyramids 给 \(\log A(n)= n(\log n-\log\log n-1+(3/2-2\log 2)/\log n)+O(n/\log^2n)\)，asymptotic 调 Q404.growth_of_expansion、absProof、she_suffix_cut。与 Gaps 复用 BV 目录，不重计。其余 12 课题按学科归类：Czipszer 平移、图距离、Erdős949/1127 无和与连续统、尖锐测度和凸多面体距离；Lebesgue 函数与 Sobolev 正交多项式；Fibonacci 行列式、分数数位重排、Smith 数、迭代二项式、无标号树的直径奇偶。所说 translation/parity 不自动表示真定移位 \(\Omega\) 检验。
* anon 15/16/19 的 lean/ 和 community_tasks/ 分开。15 的 AllGMerel/MainAssembly.lean:30,76,111,154,196,217 是带族和 Laws 的有限性拼装；16 的 BealWave14A/MainAssembly.lean:70 明列 EVCoreHeightWithoutEliminationProp，BealWave14B/MainAssembly.lean:37 与 :83 区分 core 和 master；19 的 MortonSilverman1D/MainAssembly.lean:13,30,48 为样本与动力高度族。按工具组核对，**没有**把任务区 sorry 判作所有已写本体的依赖，也没有由同仓 main 名称断言完整理论无条件。

## 5. 仅 TeX 的边界，不能算 Lean 成果

以 anon 的固定 SHA 读各 paper/main.tex。01–07 是 GL2、自乘法、多对数短区间、数域 Kubilius 与二维 MRT、高斯两点、Rankin–Selberg 平方、非线性乘法 LLT；03:314–342 的 (T) 原前提、真素处空支撑见 [R73](../../../round73/repository/ogp-transfer.md)。12–14 与 17、18 在该快照都没有对应 Lean 项目。

* **12** 12-fouvry-iwaniec-bombieri-vinogradov-and-artin:1003–1008 式 (E)：奇 p、\(a\ne0\) 在 \(\mathbb F_p^2\) 以范数关系作邻接并据称有 \(p^{-1/8}\) 算子节省。所需真半素局部关系 \(rs\equiv-2\bmod p\) 在单位群给 \(Uf(r)=f(-2/r)\)，是置换，\(\|U-J\|=1\)；对多个独立模的 CRT 亦然。比较 [R78c](../../../round78/correlation/atg-fiber.md)、[R79c](../../../round79/correlation/atg-residual.md) 与 [低模最优化](../../../round79/correlation/low-optimal.md)：联合两移位低模校正亦不能仅靠 Cauchy 榨出主尺度。
* **17** 17-small-q-fq-twin-primes-and-goldbach:87–108 oddform 允许固定非零 \(h,\deg h<n,\sigma=1\)，对所有奇 \(q\ge1511\) 声称 \(q^n\mathfrak S_q(h)+O_q(q^{(1-10^{-7})n})\) 的 monic 加权对；:152–168 evenform 要 \(q=2^a\ge4096\)、\(N=n,n-1\) 及首项兼容，误差 \(O_q(q^{(1-10^{-9})N})\)。**不是 \(q=2\)**。:1534–1538 Theorem C 在二元域给 \(n/2<m\le n\) 时未表示的合格非零目标数 \(O(n^3 2^{3n/2-m})\)，即便取 \(m=n\) 仍可漏掉单个 \(T^2+T\)。[Du 专项](../../../round78/repository/du-char2.md) 单列真实 fixed-h 与还需两项假设的边界。
* **18** 18-thin-prime-and-fixed-q-goldbach-exceptional-sets:85–95 列明 Dirichlet GRH、Dedekind ERH、Weil–Hayes、谱侧 Ramanujan 与外部有限比较等输入，未对各项独立复证。:98–116 (mixed) 取 \(F=c_1u^2+c_2v^2\)，\(c_i>0\) 互素，\(w_F(n)=\Lambda(n)\sum_{F(l,m)=n,l>0}\Lambda(l)\)。近 1 级是 \(d^{-1}\sum_{a\bmod d}\) 的加权平均，不是固定 a；:119–133 给全类的功率误差只写到 \(q\le x^{1/600}\)，且是 \(w_F\)，不用作 \(1_{\mathbb P}\)。:158–170 (field) 每固定 q 和 \(\theta>1/3\) 至多 \(O(X^\theta)\) 异常目标，另有依比较和谱估计的强化；:172–184 (int) 对**没有两素数和表示的偶数**在 \(t=29/225,3087/25000\) 给异常总数，Wang 与 T12 再列额外条件。单个目标可异常，和换差亦无授权。
* [同步预印记录](preprint-watch.md) 与 [ATG 源核](../../../round78/repository/atg-tools.md) 另列。本文只整理本次源码可复查的内容；不将第三方论文声称、作者日志、项目内纸面重推、独立核验混作同一等级。
