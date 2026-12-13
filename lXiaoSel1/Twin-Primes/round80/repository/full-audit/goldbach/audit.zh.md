# Goldbach：阶段一冻结表及会改变数学判断的核对

对象仅为 [CGandGameEngineLearner/goldbach-proofs 本次固定树](https://github.com/CGandGameEngineLearner/goldbach-proofs/tree/b7915e0f7172b5a939700f953cc5a8b577d6841e)。下文 # 是 research/gaps.json 中 gaps 数组的 **1 起序号**，不是站点号；g:L 表示该 JSON 的 statement 行；所有 Lean 文件若无特别说明均在 lean/Conjectures/Goldbach/。完整固定 URL 见 逐卡表 source 列，序号和哈希在 sources.tsv。同仓其他项目不在本表。

## 1. 这次确知什么

- 锁定表 SHA256 **01f6ab272c2ae5302e06827613d2d41669118c4a01a13da39768928faf9bc5d6**，1438 条与 main/tasks.tsv 的 goldbach 前八列逐行一致，ID 唯一。54 个具名 route.json 有 790 张卡；另 648 张旧卡 route 为空，不能称 55 条具名路线。790 份 route 内任务与总卡 statement 等值，含 module 的 254 份也相符，536 份无此字段。
- 1264 份命中对应 Lean 声明并处理证明体：其中 **48 份人工读命题和所选调用，1216 份仅静态解析**。其余 174 份为 task-only（114 target、56 lemma、2 conditional、1 endpoint、1 无角色）。没在该树找到预期文件和词法同全名替代入口，不等于题目开放，更不等于否证。另有 46 份命中自己的文件也有其他词法位置，不把重名当另一证明。
- 入口与卡的文本比较：827 去空白同，199 排版归一同，216 包裹差，22 需单列核对；逐项保留真实 head、差异说明和行号，不作 Lean definitional equality 断言。词法抽取覆盖 40,030 非空证明行。仅在这些文件内检查占位词等，不能替代依赖闭包、#print axioms、工具链或独立重放；未执行 Lean，未跑外仓脚本。可用性初筛另有 168 算术复算、75 逐题、328 子题组、867 路线级；**不能把这些数字和 review 列相加**。
- 本表只对 #1252 L-goldbach-chen-pair-admissible-shifts 有 单项 Desk 留证：proved、seed、resolved_sha256 匹配、verified_proof 缺；这不是核验通过。其余 1437 的 unchecked 仅表示本表无单项证据。后续独立记录不反写冻结表。
- readout/evidence.jsonl 含逐卡原文及入口、证明片段、调用候选和证据哈希，候选可能是局部记号、域、常量或同名对象；imports 不是调用图。复算须先拷贝目录结构和静态索引，在副本本目录依次执行本地自写的 py -3 -B read_goldbach.py --gitdir <本地该仓只读 bare git 路径> 和 py -3 -B assemble.py。前者用 ls-tree 对全树路径及 blob ID，再经 cat-file --batch 按 Git blob 格式验 SHA-1。初测在 pilot/；这两个脚本会写输出，请勿在冻结副本盲目覆盖。

## 2. 一组可独立复算的重复家族

#202–369 = L-goldbach-cert-2 至 L-goldbach-cert-169。逐卡核分母为 φ(q)、右端为 μ(q)/φ(q)、左端是约化剩余系上的标准加性特征和除 φ(q)，量词为所有 (a,q)=1。乘 a 置换约化剩余系。对每个 q，以 X^q−1 逐一整除真约数的 Φ_d 得 Φ_q；检验 Σ_{(b,q)=1} X^b−μ(q) 被 Φ_q 整除。μ 独立用除数和递推。见 moduli.tsv：共 168 个模，8,765 个单位乘子剩余类；**q=18、49、64、121、125** 仍是 task-only，算术重算没有补出仓内 Lean 文件。一般公式 #1150 RamanujanCoprimeMoebius L77–92 及 #91 RamLocalFactor L63–65 可校验局部因子；对 h=2，仅奇模可直接用互素式，2 处另算。局部因子不是带素数权的余项抵消。

## 3. 五对逐字互否：目录同时列正反任务，不是仓内同时证明两侧

先对原卡 statement 只去空白，检查反卡 = “¬(正卡)”，再分开看有无同名声明及证明。表中“命中”是静态在源，**非 Lean 认证**。

|正卡 ID、g:L|反卡 ID、g:L|仅命中方向及逻辑|
|---|---|---|
|#580 L-goldbach-frontier-deep-fourth-moment-conjecture 12069|#675 L-goldbach-deep-fourth-moment-refutation 14145|反；DeepFourthMomentRefutation L971–973。给定宽弧补集上质数对数指数和四次绝对矩，不是对每 η>0 都最终 ≤n^(2+η)。不推出固定差 2 的某个 Fourier 系数下界。|
|#1174 L-goldbach-major-denominator-dilation 26092|#1173 L-goldbach-major-denominator-dilation-refute 26066|正；MajorDenominatorDilation L1418–1420。充分大偶 n，所有只依 q 的 r(q)∈[1/2,2]，主弧实部 ≥n。|
|#1176 L-goldbach-major-dilation-oscillation 26144|#1175 L-goldbach-major-dilation-oscillation-refute 26118|反；MajorDilationOscillationRefute L814–842。不存在对各分子可独立选择 r(q,a) 的一致 o(n) 扰动界。|
|#1179 L-goldbach-major-numerator-dilation 26218|#1178 L-goldbach-major-numerator-dilation-refute 26192|正；MajorNumeratorDilation L2321–2323。即使 r(q,a) 独立，实部下界仍 ≥n；推出 #1174。下界与 #1175 的大波动相容。|
|#1268 L-goldbach-beaumont-central-local-prediction 28211|#1267 L-goldbach-beaumont-central-local-prediction-refute 28189|反；BeaumontCentralLocalPredictionRefute L769–771。否定每个大 X 均能选 b(n)≥M=X/log²X，在偶 n∈[X,2X] 上将中心表示数 H(n)+H(n+2) 均方和误差压至 o(XM²)；H 计 p+(n−p)=n 且 n/3≤p≤2n/3 的素对。n 与 n+2 是两个总和，不是同一素数的偏移。|

#1173–1179 所用积分核是 S(t)^2 e(−nt)，不是 |S(t)|² e(−2t)。换成共轭会改变算术对象，不能沿用波动或下界。

## 4. 三个 Ratios 接口：矛盾发生在冻结的函数取值，不可外推

以下只检查本树中**精确写法**。在库内 riemannZeta 为全定义函数，取 1 处的值是具体有限值；此处并非亚纯延拓在极点的极限，更非 1/ζ 在 1 的解析值。不可称“推翻 Ratios 猜想”“否定 GRH”“形式化证明孪生素数”。

1. **#1259 L-goldbach-ratios-prime-conductor-pointwise**（g:28009，[L631–655](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b7915e0f7172b5a939700f953cc5a8b577d6841e/lean/Conjectures/Goldbach/RatiosPrimeConductorPointwise.lean#L631-L655)）。在其精确全称域取 η=η₀/2，ε=ω/2，a=b=1/2，s=t=1/2+η，高度 0，q 趋于无穷的素数。L338–353 比值和实部非负：逐χ是模平方之比，Lean 也把除零定义成 0。L206–226、270、399–412 给 A_q≥7/8，原始特征数 q−2，中心的两种 Gamma 乘子均为 1。于是模型两项合为
   2(q−2) ζ_q(1) ζ_q(1+2η) A_q / ζ_q(1+η)²。
   L466–478 明用 zeta_one_negative，使 ζ_q(1)=(1−1/q)ζ(1)<0。余两个实参数均在 1 右侧，分子正有统一下界，分母正有统一上界。模型实部 ≤−c_η(q−2)，与比值和的距离 ≫_η q，违背 O(q^(1−ω/2))；见 L564–587、602–624。L654–655 将 false.elim 用在固定**和**结论，根本不需随后 GRH。
2. **#1258 L-goldbach-ratios-conditional-pointwise**（g:27986，[L815–841](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b7915e0f7172b5a939700f953cc5a8b577d6841e/lean/Conjectures/Goldbach/RatiosConditionalPointwise.lean#L815-L841)）。两 head 去空白仅将 1<q 改成 Nat.Prime q 即相同，故限制素 q 已矛盾。该文件自身另走 4 与 4·2^n 比较，取 a=1/2+iv，b=1/2，s=t=1/2+η。先对 v≠0 的双主项相减后取极限，反射项 q 因子的导数乘极点留数产生 log q；直接代 v=0 则只使用同一个有限值。归一化后的实际比值和连续，误差假设给的有界差不能容许该增长。核对位置 L101、173–248、367、621–674、715–811，末 L841 以矛盾消去。结论仍为 ∑Λ(m)Λ(N−m) 的偶 N 点估计。
3. **#1260 L-goldbach-ratios-uniform-prime-pairs**（g:28032，[L441–579](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b7915e0f7172b5a939700f953cc5a8b577d6841e/lean/Conjectures/Goldbach/RatiosUniformPrimePairs.lean#L441-L579)）。结论这次是**差**：每 ε,δ>0，对 1≤h≤X^(1−δ)，∑Λ(n)Λ(n+h)=𝔖(h)X+O(X^(1−ω+ε))。若有可用证明，取 h=2、δ=1/2、ε=ω/2，去至少一端高次幂 O(√X log³X)，即得孪生素数。实际 L463–475 用 exfalso、以模 1 特征把全 Dirichlet 条件特化到 ζ。L500–549 取 a=b=t=ω/8∈(0,1/16]，u=v=0，Q≥exp(8/ω)。此时实际积分和第一模型项均等 Q；第二项系数的模 κ=|Z₁(1/2−t,1/2−t,1/2+t,1/2+t)|>0，L418–433 **两次使用 riemannZeta_one_ne_zero**。而乘的 χ_ζ 模平方积分 ≥Q^(1−3t)（L244–251、549）。κQ^(1−3ω/8) 与 CQ^(1−ω/2) 冲突（L554–579）。这里断定的是该文使用的**一组前提**矛盾，不借机推出某单独假设为假；若改为极点正规化的 1/ζ(1)=0，这一步不成立。

## 5. 可以提取的真实子结论及精度缺口

以下用“取在源声明为输入”表示纸面接口审计；不宣称闭包验证。R80 的口径见 [unweighted](../../../lead/unweighted.md)。记 L=log X，H=𝔖₂X/L²，Y=1_{P⁻>X^.161}、P 为素数指示、C=Y−P（在大数区间）。要给 [C,C] 即 H^−1∑ C(n)C(n+2) 下界，不能把一端无门的 o(X/L) 当 o(H)。

**#1344 L-goldbach-liouville-shifted-primes、#1360 平方层。** [LiouvilleShiftedPrimes L490–525](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b7915e0f7172b5a939700f953cc5a8b577d6841e/lean/Conjectures/Goldbach/LiouvilleShiftedPrimes.lean#L490-L525)，g:30047。L372、412、441、449–486 把 λ(p+2) 展为 ∑_{d²|p+2} μ((p+2)/d²)，固定奇 d 调 [ShiftedPrimeSquareLayers L36570–78](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b7915e0f7172b5a939700f953cc5a8b577d6841e/lean/Conjectures/Goldbach/ShiftedPrimeSquareLayers.lean#L36570-L36578)（g:30451），偶 d 只可能 p=2。关键是终段先取**各层绝对值的和**：L496–519 依次由 finite、KingMiddle.bound、KingLarge.bound 付 d≤D 且 d⁸≤x、D<d 且 d⁸≤x、d⁸>x，末 L520 才放回总和。

故比入口本身多取一个推论：令 D(n) 为 d²|n 的最大 d；质因数分解逐素给 μ(n/d²)≠0 当且仅当 d=D(n)，此时 μ(n/d²)=λ(n)。所以对任意 |a_X(d)|≤1（可随 X 变动），
Σ_{X<p≤2X} a_X(D(p+2)) λ(p+2) = o(X/L)
一致成立。证明是分别在 2X 和 X 使用上述层绝对值和，再相减；无需不同 X 的权相容。等价地，D 与奇偶的联合分布距离“真实 D 边缘×均匀奇偶”趋于零。只引用 #1344 的 theorem head 不能推出这个加强。

**为什么仍不够。** Y 上有平方大因子的整数至多 O(X^(1−.161)+√X)=o(H)，所以门内几乎全在 D=1。二维上筛给门内 p 的总数 O(H)。任意修改这些样本的符号会使上述全族和变化至多 O(H)=o(X/L)，达到目标规模的振荡完全可能看不见。这里是测量精度的局限，不是构造另一条乘性 λ 序列。[MoebiusShiftedPrimesSubexpShift L10353–60](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b7915e0f7172b5a939700f953cc5a8b577d6841e/lean/Conjectures/Goldbach/MoebiusShiftedPrimesSubexpShift.lean#L10353-L10360) #1347 g:30113 对正偶 h≤exp((log x)^(1/3)) 的 μ 有相同尺度，调用 GoldbachMod8Subexp.mod8_main_theorem_subexp；导入 New.Main 并不表示已核所有依赖。#1346 的 Θ 零点界另只及 x≤h≤2x，不能取 h=2。

**两条能照搬的恒等式，不重加主项。** #1251 MobiusComplementaryCutoffs L80–83：n>1 平方自由，T(t)=∑_{d|n} μ(d) max(t−log d,0)，取 t=(log n)/2 得 Λ(n)=(1−μ(n))T(t)。仍需带权相关。#1353 RoughFifthBridge L46–110 对 N−p 的五次根门给 2P=M−L_λ−2T₃（M 总质量，L_λ 为 λ 总和，T_j 是 Ω=j 的质量）。固定差端 .161 时 Ω≤6，逐点推广必须改为 2P=M−L_λ−2(T₃+T₅)，不能漏掉 5，也不能由恒等式自动控制双侧相关。

**最接近的陈氏卡。** #737 g:15608 L-goldbach-chen-twin-on-one-side 是仅卡片：几乎所有 n≡4 (mod 6) 要有 p+q=n，两者为陈氏素数且 p+2 还是素数。若仅有限个这样的 p，至 2X 能覆盖 O(X/L) 个 n，和需覆盖 X/6−o(X) 矛盾。故这张卡已蕴含孪生素数；不能当已付输入。#1252 ChenPairAdmissibleShifts L5831–5846 g:27846 的 p+h、q+k 都只要求 Ω≤2，既非该加强，亦非同一对固定差素数。
