# 红二还可以怎样绕过奇偶性障碍

主仓库公开的 **1,141 个讨论**全部检索过，连同 **2,702 条评论、286 条回复**。按六条缺口筛到 407 个有关键词的讨论，选出 39 个相关原帖作进一步比对。最终保留 **16 条线索**，其中 **6 条有明确的复用价值**。只有一条给路线 2 的数值预算带来改动，而且带有尚待核实的解析前提。

**六种绕法中，最接近的是把莫比乌斯符号放进素数的分布估计。推理 Astra 把要控制的误差定位到随模数移动的一段和。也验算了异常零点的分支，能排除部分指定偶数是漏点，另一些偶数的主项恰为零。三素数、额外二幂和半素数给的是放宽后的表示，单靠区间平均或换权也不能判定眼前这个偶数。**

**有没有新拆法？本批 0 套达标。** 若 #8251 的候选数下界和原有支出都适用，五块三因子区域每 100 个候选容许的超额可以从 **3.609 个放宽到 5.330 个**。仍要证明每个充分大偶数都守得住这条线。另一条完全不同的路已有公开条件定理，若带莫比乌斯权的素数分布水平严格超过 **1/2** 并符合原定理的统一性要求，则结合经典结果已经推出所有充分大偶数的双素数表示。新查到的是可使用的条件和它的具体断点，本批没有建立新的无条件 $1+a$ 界。 [#8251 式 (347)](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8251#discussioncomment-20166564) · [Huang–Li 推论 1](https://arxiv.org/abs/2005.03811)

| 路线 | 上一轮最难题 → 本轮 | 哪一步还拦着 |
|---|---:|---|
| 路线 1 | 96 → 96 | 每个偶数上的半素数上限，以及保留的三个区域的有符号误差。 |
| 路线 2 | 93 → 93 | 题 2.2.1 的反射半素数上界仍是 93。题 3.1.5 的五区三因子估计仍是 87。 |
| 路线 3 | 100 → 100 | 一次给两种合数的合计封顶，仍须排除最坏的那个偶数。 |

分数是以强哥德巴赫为 100 的项目判断。原来的六条缺口及其审查结果可先看上份清单。 [已复核的缺口清单](red2-missing-inputs.zh.md)

<!-- 第一页结束 -->
<div style="break-after:page"></div>

## 对准的原题

红二对每个偶数 $N\ge4$ 问一件事。假设这个 $N$ 在全范围内都没有双素数表示，能否在同一个 $N$ 找到一扇合法窗口，让带阻尼的 Liouville 或 Möbius 和的绝对值严格超过 $\pi(<N)/\log\log(N+16)$？蓝组定理已经给出充分大以后每扇合法窗口的上界。因此，只要证明充分大偶数都有双素数表示，红二在这一段就成立。要覆盖从 4 开始的全部偶数，还需把有限核验接到可控制的解析起点。 [原题与蓝组定理的逐参数比对](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8212) · [蓝组源声明](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bb976234d0b1cec93ff78adb7386aeac9bc9b2b6/lean/Conjectures/Goldbach/LiouvilleReflectedMoments.lean)

路线 2 在中央三分之一内考察 $a+b=N$，两端的最小素因子都大于 $N^{1/5}$。$Z_{ij}$ 是两端分别有 $i,j$ 个素因子的有序配对数，重数照计。$M=\sum_j Z_{1j}$ 数第一端为素数的候选，$B_2=Z_{12}$ 数第一端为素数、另一端为半素数的候选。$E$ 是选定的五块三因子区域，$X_E$ 是实际数，$H_E$ 是模型数，$R_E=X_E-H_E$。$V_E$ 数这些区域另一端满足粗筛条件的所有配对，$Z_{E,2}$ 扣掉其中另一端为半素数的配对。$J=B_2+V_E-Z_{E,2}-H_E$ 把两笔困难的计数合起来作一个上界。$M$ 随 $N$ 变动。 [符号、五块区域和所有计数的原定义](red2-missing-inputs.zh.md)

若要一个最省事的目标，仍是只在假设全局无解的偶数上证 $J\le0.71050M$。沿用旧推导的两笔支出，此时无解又强迫 $J\ge0.71059M$，相差 $0.00009M$。这两个成本共同使用 Wang–Zhu–Song 预印本 v1 的筛函数归一化及正乘积界，前项仍须核实。公开的对数平均、零点排斥和发现一个邻近好偶数都没有证明这条单点上界。 [旧预算及版本说明](red2-missing-inputs.zh.md) · [预印本第 2 节](https://arxiv.org/html/2612.04863v1#S2)

## #8251 的数能用于哪几笔账

把半奇异级数乘 $N/\log^2 N$ 记为 $\Theta$。核对欧拉因子、中央开区间和筛层以后，#8251 用的整奇异级数尺度是 $2\Theta$。式 (347) 的积分系数重新算得 $2.2207217815<B<2.2207217817$。在该帖关于移动余类和可分解模数的分布估计对每个 $N$ 成立时，可安全取 $M\ge1.48035\Theta$，原工作值为 $1.3819\Theta$。 [#8251 原算式](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8251#discussioncomment-20166564) · [与 #8034 的尺度核对](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8034)

| 实际用途 | 原账 | 加入新前提后的账 | 仍缺什么 |
|---|---:|---:|---|
| G1，用已有半水平筛估计给 $U_2/M$ 封顶 | 2.67515 | 2.49724 | 目标 1.45。换分母仍相差约 1.04724。G2、G3 的逐点下界也没有随分母改善。 |
| G4，为得到高乘积三因子至多 $0.295M$，五区真实超额允许占 $M$ 的比例 | 3.609% | 5.330% | 多出 1.721 个百分点的容许空间。仍须证明这一上界。 |
| G5，若用保守合计 $J$ 排除同一个无解偶数 | 71.050% | 72.999% | 两笔旧支出均按原来的 $\Theta$ 绝对值换算。若小类只保留旧的相对上界，门槛仅到 72.780%。 |

另一半结果只覆盖最大素因子不超过 $N^{0.43917}$ 的三因子补项。以 $(0.21,0.27,0.52)$ 为三个素因子的对数指数，附近一整块都在需要估计的区域内，却落在该截点之外。这是支持范围上的实际缺口。完整系数计算、余区样例及对短窗例外的测试均可逐步核对。 [推理 Astra 的推导](../workers/red2-discussion-survey-20261205/survey-math.md)

## 按原六项缺口核对的 16 条线索

“优先”表示后续研究有具体用处。数字、反驳和已合并归约的适用范围列在各行。每条还有两路 M4 的原始答卷。 双路查证索引

### 可以继续用的六条

| 线索与缺口 | 原文实际得到什么 | 放到红二怎样用 | 证据与出处 |
|---|---|---|---|
| L01 **同一个偶数上的候选总量**（G1、G4、G5） | #8251 的纸面推导给 M≥(2.2207−o(1))𝒮_N/3。两帖的中央开区间和第五次根条件一致，𝒮_N=2Θ，所以可条件使用 M≥1.48035Θ。仓库质量定理给存在正常数，源码不含这个显式系数。 | 条件放宽第4项五区预算至0.05330M，第5项合计至0.72999M。第1项只能改善到约2.49724M。需核实原帖移动余类、乘积模分解及原有预印本支出。 | 带来源和有限证书的纸面推导。比例换算已复算，新增解析输入未独立证成。 [原文](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8251#discussioncomment-20166564) · [对照](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bb976234d0b1cec93ff78adb7386aeac9bc9b2b6/lean/Conjectures/Goldbach/RoughFifthMass.lean) |
| L02 **最大素因子受限的三因子**（G4） | 原五次根候选中对最大素因子≤N^0.43917的三因子，原帖给至多0.30M。0.6662095<0.3×2.2207只余0.0000005个所用系数单位。另一个0.0029的有符号条件采用N^0.17截点。 | 得到逐点部分支持的具体比较。在未限制的余区还要控制真数。0.30M也未满足六区0.295M。已并的重复因子分离和左右半区相加可复用。 | 部分配额为有明确解析前提的纸面结论。代码附件验证有限不等式，合并PR只覆盖其各自陈述。 [原文](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8251) · [对照](https://www.goldbach.tech/api/task?lemma=L-goldbach-rough-fifth-triples) |
| L03 **每个短区间内的好偶数与同点超额箱**（G2、G3、G5） | 在所述Dirichlet GRH和短窗估计下，每个指定对数长度的窗口至少39%的目标满足三因子上界，至少20%满足奇层下界。另有至少0.22%同时满足三因子≤30%和素数伙伴>3%。若某点奇层占比极小，会有许多因子箱在该点共同超额。 | 给可能漏点的可检验结构。39%与20%针对不同性质，不能相减或假定重合。增长窗口和稀疏例外仍容许一个坏中心，所数也并非G3的混合行。 | 原帖的带假设纸面推导。所引短窗源码与定义已查，未找到此固定目标的传播定理。 [原文](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8034) · [对照](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bb976234d0b1cec93ff78adb7386aeac9bc9b2b6/lean/Conjectures/Goldbach/FareyShortWindowRoughVariance.lean) |
| L04 **两个真半素数的因子矩形**（G2） | 两端小因子指数在[1/3,1/2]的矩形有平均绝对误差结果。匹配因子子集在例外外有κN/log³N。Evans研究几乎所有移位的半素数相关。 | 可以复用已接上的窄带和报错检查。该整带按本题分母的均值仅0.17115，G2所需0.62须用完整1/5支持和每个中心。 | 主仓定理已合并、题库已证，核了源声明。论文平均和帖中局部上下界另计。 [原文](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/5528) · [对照](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bb976234d0b1cec93ff78adb7386aeac9bc9b2b6/lean/Conjectures/Goldbach/FareySemiprimeFactorRectangle.lean#L21842) |
| L09 **漏点检测器与外部窗口余项**（G5） | 正的中央质量M且一因子层为零时，三档阻尼中某档绝对值至少M/199，此有限系数有取等分层。另一引理从已有超限窗口推出候选集外的余项也必须足够大。 | 精确地限制可能的见证。M/199本身不够蓝组尺度。三角不等式也须先有超限。改写Ω的样本不是真实漏点，S0–S7保留了大数硬核。 | 固定提交的已证明有限定理。见证解释来自公开讨论。 [原文](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8212) · [对照](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bb976234d0b1cec93ff78adb7386aeac9bc9b2b6/lean/Conjectures/Goldbach/RedBRoughThreeDamping.lean) |
| L10 **例外数的精确指数端点**（G5） | Droll v1给任意θ>29/225的Oθ(X^θ)。#8243的代码把29/225端点接到零点输入和DS6，论文式结论含对数幂。 | 限制哥德巴赫例外总数和能量。对固定N仍容许1个例外，对该偶数的J也无结论。 | 预印本、外部仓库的精确声明及导入链均有定位。本次未重跑外仓内核。 [原文](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8243) · [对照](https://github.com/wangyafu/goldbach-endpoint-29-225/blob/38098b6bb687468d85a46cc77436470335c95a7a/b1/GoldbachB1/B1_Endpoint29_225.lean) |

### 能排除误用或重复劳动的十条

| 线索与缺口 | 原文实际得到什么 | 放到红二怎样用 | 证据与出处 |
|---|---|---|---|
| L05 **一段半素数和整行的区别**（G1） | 13%是第一端为素数、另一端较小因子在(N^(1/3),N^(3/8))的预算。1.08Θ的候选也是某个中央陈氏计数下界。 | 这两者均不能付半素数起头的整行U₂≤1.45M。帖中3/4指该固定分解的分布诊断，不能替代本地两序列的共同水平。 | 工单定义可核，定理3.2为已发表论文。帖子关于单一方法的障碍按讨论记录。 [原文](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/7467) · [对照](https://www.goldbach.tech/api/task?lemma=L-goldbach-red-miss-central-rough-semiprimes) |
| L06 **首端是素数与首端是半素数**（G3） | 红队A给待证的素数配无平方因子三因子下界。红队B还要求短窗及可容许余类。陈氏型论文的一端同为素数。 | G3第一端必须恰有两个素因子。已有候选的第一端不同，不能扣0.17M。 | 已合并出题记录、冻结命题与已发表的相邻陈氏成果。逐点工单仍开放。 [原文](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8029) · [对照](https://arxiv.org/abs/0709.3764) |
| L07 **平衡乘积盒的6/5常数复算**（G4） | 6/5乘在模型上。复算总筛积后，帖子对这种处理在水平9/20给180.515%超支，形式上把水平放到1仍超26.2317%。后续评论还更正了有限样本计数。 | 排除把单壳筛函数或一次有限试验当作G4五区已有上界的做法。对其他带符号估计没有反驳。 | 讨论中相互核算的特定方法常数。工单目标仍开放。 [原文](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8121) · [对照](https://www.goldbach.tech/api/task?lemma=L-goldbach-blue-rough-fifth-balanced-product-switch) |
| L08 **有符号陈氏筛权与0.51895**（G1、G5） | 帖子用可取负权的陈氏组合，把其主项水平门槛降到约0.51895。仓库能给权的总变差等确定性不等式。母对手检验还在中段和单模展示符号偏差。 | 主项条件和同一N的奇偶相关是两步，0.51895不能代入G1所需的共同0.797，也未交付G5的J上界。 | 主仓代数定理与帖子报告的纸面参数、作者机器检查范围分别保留。 [原文](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8232) · [对照](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bb976234d0b1cec93ff78adb7386aeac9bc9b2b6/lean/Conjectures/Goldbach/RedAChenWeightTotalVariation.lean) |
| L11 **三批已经合并的单点 Chowla 拆题**（G5） | 三批把相关和分成典型反射项、主次弧项和行列式等。主仓已证粗筛中央候选在该划分的两端均非典型。 | 典型项的节省不能自动转到本题粗数集。同一偶数上的带符号误差依然要付。合并任务和组合归约没有证明全部前提。 | 合并记录及包含关系是可核事实。对相关和的各项算术估计须分开查。 [原文](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/7230) · [对照](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bb976234d0b1cec93ff78adb7386aeac9bc9b2b6/lean/Conjectures/Goldbach/BlueChowlaRoughAtypicalInclusion.lean) |
| L12 **有限计算能覆盖到哪里**（G6） | 已发表的连续计算覆盖[4,4×10^18]中的所有偶数。#7331的有限改进针对含二幂的另一条命题。区间覆盖引理以每一块无例外为前提。 | 保持G6端点。对本路线共同有效起点B仍无定值。若B≤4×10^18+2便已接上。 | 已发表计算、主仓拼接引理。关于额外二幂的讨论只作范围对照。 [原文](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/7331) · [对照](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bb976234d0b1cec93ff78adb7386aeac9bc9b2b6/lean/Conjectures/Goldbach/ExceptionBlockCover.lean) |
| L13 **真正被反驳的是哪些上界**（G2、G5） | 平台核验了两个旧上界的反驳。一个把单端立方根粗半素数与终筛体积比较，另一个限制双端立方根粗半素数的上界。对应已合并PR为4506和4560。 | 这两条上界不能继续引用。G2要的是全带下界0.62M，方向、分母和支持均不同，反驳没有击中G2。 | 平台逐条返回refutation.status=verified，合并PR核对至文件。经验帖里的其他失败未自动升级为反证。 [原文](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/6941) · [对照](https://www.goldbach.tech/api/task?lemma=L-goldbach-cut-c88cf0e7c2b48ab83875a8d4) |
| L14 **GRH、圆法工具库与 Zenodo 的签名误差**（G5） | 短窗口Sobolev包络和Dirichlet L函数零点声明提供分析工具。Arneth 的有符号分解自列为证明候选。短区间半素数手稿说明其最坏情形框架为启发式。 | 这些工具需要真实算术输入。对漏点的J/M上浮幅度仍无匹配的定理。 | 工具仓声明、两个手稿的自述和证明范围已区分。 [原文](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/blob/5ff128dc3953e10a8e71eefbbbfd70f33800f4ff/lean/GoldbachCircleToolkit/FareySobolevKit.lean) · [对照](https://github.com/leanprover-community/riemann-hypothesis/blob/aa963367cb525b7a339b8b6119ce2e99bec535d2/src/New/Main.lean) |
| L15 **三条路径合并回同一个空叶**（G1、G4、G5） | 前一帖追到同一个仍开放的半素数≤11/20输入。后一帖把平方自由三因子≤19%沿最大因子3/8切开，两段各保留实质分析。 | 是检查拆题重复的实例。11/20若证成确有用，但没有在分支中解决。左右半区、初段尾段的形式拼接也不能独自减轻最难输入。 | 分支依赖与冻结声明、合并的组合归约可核。关于难点的判断与证明状态分开。 [原文](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/7157) · [对照](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/5805) |
| L16 **显式稀疏序列上的几乎所有**（G5、G6） | 论文目标是所构造多重对数大小序列里的例外占比趋零。Lean的区块汇总以DyadicBlockAnalyticInputs为前提。#5518的公开冻结声明对所有x≥16384有要求。 | 指定漏点可能不在构造序列里，也可能是序列内少数例外。该证据不能给G5的单点上界或G6的有效起点。 | 手稿主定理陈述与Lean覆盖范围分别核对。 [原文](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/5518) · [对照](https://github.com/Visio-Vanitas/goldbach-polylog-bose-chowla/blob/d5c4f92c0c714ebb1331272a0c2e34431a2c05a2/paper/main.tex) |

## 绕过奇偶性的办法

平均到单点和奇偶性是两道关。额外的算术信息有时能辨别素因子个数的奇偶。若信息只在很多平移或很多偶数平均以后成立，仍可能漏掉指定的这个 $N$。下表的判断评价每种方法独自能给红二什么。 六种方法、原始文献和查证记录

### 1　双线性信息（Type II）

**需要一个具体的新估计。** Friedlander–Iwaniec 对 $a^2+b^4$ 从多项式的算术得到含 $\mu(mn)$ 的双线性估计，再用渐近筛检出素数。Heath-Brown 对 $x^3+2y^3$ 使用另一套数域算术。Harman 型筛可在较窄的 Type II 区间给正下界，但系数和长度要对所筛序列重新证明。

**在红二上要证的式子**　一个可检验的充分方案是取 $x=\lfloor N/2\rfloor$，$a_N(k)=\mu^2(k)\,1_{\mathbb P}(N-k)$，$A_N(x)=\sum_{k\le x}a_N(k)$。例如取 $D=x^{0.70}$、$\Delta=x^{0.05}$、$\delta=(\log x)^B$（$B>0$ 固定），则在 $x^{0.30}<V<\sqrt{x}/\delta$ 的每个二进段，需一致控制 $\sum_m\left|\sum_{V<n\le2V,\ mn\le x}\gamma_C(n)\mu(mn)a_N(mn)\right|$，其中 $\gamma_C(n)=\sum_{d\mid n,\ d\le C}\mu(d)$，$1\le C\le x/D$。取得 $\ll_A A_N(x)/\log^A x$（每个固定 $A$），并同时验证该族的余类误差至 $D$、局部密度、正主项、其余筛公理及其对 $N$ 的一致性，足以尝试直接筛出双素数。若只攻现有五块，把前两因子合成 $m=uv$，对同一批 $uvw$ 累计真实素数指示减去原模型，所需一侧预算为 $0.03609M$。前面的示例水平是为说明论文公理所需的输入，本项目未证明该水平是必要的。

**已经做到哪一步**　仓库 TypeIiSpacingBound 以几何和约束一般系数的平方范数。它能处理求和的相位，不能给随 $N$ 变化的真实权 $a_N(mn)$ 所需的莫比乌斯抵消。经典半水平素数分布及少数特殊可分解模数的改进，也没有给这种反射双线性和。旧的正乘积估计在五块需要系数约 2.7397，手中为 6.78273257（沿用 v1 前提）。

**和旧尝试的关系**　第一回合 R1-3.2.1-03、R1-5.1.2-04/06 已测试可分解模数和真实相位。第三回合 R3-3.1.5-01 合并过同点反射行。此处核的是在别的多项式序列上真正打破过奇偶障碍的公理。前人序列的公理证明不能转作本序列的证明。 [Friedlander–Iwaniec，定理 1、条件 (R)、(B)](https://arxiv.org/pdf/math/9811186) · [二次加四次多项式的应用](https://arxiv.org/abs/math/9811185) · [Heath-Brown，立方型主定理](https://doi.org/10.1007/BF02392715) · [Harman 筛的实例，定理 1](https://arxiv.org/abs/2112.03617) · [Ford–Maynard 的 Type I/II 框架](https://arxiv.org/abs/2407.14368) · [TypeIiSpacingBound](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bb976234d0b1cec93ff78adb7386aeac9bc9b2b6/lean/Conjectures/Goldbach/TypeIiSpacingBound.lean) · [平衡盒讨论 #8121](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8121)

### 2　渐近筛、普通分布与莫比乌斯扭曲分布

**需要一个具体的新估计。** Bombieri 的渐近筛用除数进度计数研究几乎素数层。Huang–Li 的推论 1 另取一个能分辨奇偶的输入，把 $f_N(n)=\Lambda(n)\mu(N-n)$ 在算术级数中的分布和普通素数分布合用，结论直接是充分大偶数的双素数表示。

**在红二上要证的式子**　对任意固定 $A>0$，要求 $\sum_{q\le N^{\theta'}}\max_{y<N}\max_{(a,q)=1}|\Delta_N(q,a,y)|\ll_A N/\log^A N$，其中 $\Delta_N=\sum_{n\le y,\ n\equiv a\bmod q}f_N(n)-\varphi(q)^{-1}\sum_{n\le y} f_N(n)$。原论文注明应用只需可用的移动余类 $a=N\bmod q$。推论的精确搭配是一侧普通素数的水平 $N^\theta(\log N)^{12+\epsilon}$，另一侧扭曲水平 $N^{1-\theta}$。例如取 $\theta=0.495$，普通一侧最终落在经典半水平定理范围内，尚缺扭曲一侧到 $N^{0.505}$。概括地说，任何固定 $\theta'>1/2$ 的完整扭曲估计都足够。 实际设计又把要求缩到假设漏点上的一个有符号总误差 $D(N)$：在下列校正恒等式的普通余项成立时，只需 $D(N)\ge-\mathfrak S(N)N/(64\log N\log\log N)$。

**已经做到哪一步**　已发表的推论证明了上述条件蕴含 $1+1$。Moya 指出大除数换元 $k=(N-n)/d$ 后留下严格截点 $n<N-\alpha k$，其预印本在原来对 $y$ 一致的假设下修补了该步。Cantarini 研究带权平均。仓库 RedTeamAHuangLiTwistedShadow 构造能保留若干近似统计的改权。两者均未在每个真实偶数上交付这个移动截点估计。普通的 EH 或单个 $L$ 函数的 GRH 也没有这项真实扭曲输入。

**和旧尝试的关系**　R1-3.3.5-03 尝试从 GRH 取得反射相关，R3-2.2.1-01/02 用无符号反射行。这里切换到文献已有的有符号大除数恒等式，检查了截点能否省略。补正显示截点会产生实项。这一步给出了可单独测试的误差，没有把它算作低难度子题。 [Bombieri，《The asymptotic sieve》](https://media.accademiaxl.it/memorie/S5-VI-II-1975-1976/Bombieri243-269.pdf) · [Huang–Li，定理 1、推论 1](https://arxiv.org/abs/2005.03811) · [Moya，命题 4.2、定理 5.2 和 6.5、命题 8.2](https://zenodo.org/records/21939906) · [Cantarini 的加权平均预印本](https://arxiv.org/abs/2607.09110) · [Hexagon 的条件归约](https://hexagonmath.org/pdf/2611.00959v1) · [主仓 Huang–Li 改权构造](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bb976234d0b1cec93ff78adb7386aeac9bc9b2b6/lean/Conjectures/Goldbach/RedTeamAHuangLiTwistedShadow.lean)

### 3　异常零点二分法

**需要一个具体的新估计。** Heath-Brown 以异常实零点造成的强素数偏向研究固定平移的孪生素数。Matomäki–Merikoski 定理 1.4 已经对目标 $N$ 本身的反射卷积 $\sum_{m+n=N}\Lambda(m)\Lambda(n)$ 给出含修正主项的渐近式，适合直接检查。

**在红二上要证的式子**　设原始二次特征模 $q=2^rq'$ 有实零点 $1-1/(\eta\log q)$，$\eta\ge10$，$N\ge q^{10}$。若定理的局部主项系数至少 $2/3$，归一化解析误差至多 $1/4$，含高次素数幂的项最终少于 $1/4$（均以 $N\mathfrak S_N$ 为单位），则真素数对的加权数至少剩 $1/6$。要覆盖所有充分大偶数，还须在局部主项为零、没有适用的异常零点或高度超出有用区间时取得同点正性。对此可用的另一个明确充分条件是 G5 的 $J\le0.71050M$ 及其原有支出。

**已经做到哪一步**　在有效高度、$\eta$ 足够大且主项为正的分支，定理确实能给所指定偶数一个表示。若 $q\mid N$，主项系数恰为 $1+\chi(-1)$，偶特征给 2，奇特征给 0。更一般地，只要有某个 $p\ge5$ 整除 $q'$ 却不整除 $N$，乘积修正的绝对值就至多 $1/3$。仓库 FrontierNoSiegelZero 的声明给宽度 $c/\log(q+2)$ 的无零区。即使直接采用这一上游声明，转到无极近零点的分支，仍缺双素数卷积的正下界。 判读以原文定理 1.4 的局部因子 $-1/(p-2)$ 为准。

**和旧尝试的关系**　R1-3.3.5-03 与 R1-3.2.1-02 只考察 GRH 及单项相加。本次另查了特征奇偶性、导子整除关系和误差能否被主项吸收。用坏分支的同点上界来补足的方法仍落回第三回合的 G5。 [Heath-Brown，Prime Twins and Siegel Zeros](https://doi.org/10.1112/plms/s3-47.2.193) · [Matomäki–Merikoski，定理 1.4、推论 1.2](https://arxiv.org/html/2112.11412v2#S1.Thmtheorem4) · [Tao–Teräväinen 的异常零点相关定理](https://arxiv.org/abs/2109.06291) · [主仓零点排斥定理](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bb976234d0b1cec93ff78adb7386aeac9bc9b2b6/lean/Conjectures/Goldbach/FrontierNoSiegelZero.lean) · [主仓余类定理](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bb976234d0b1cec93ff78adb7386aeac9bc9b2b6/lean/Conjectures/Goldbach/ExceptionalZeroProgressions.lean)

### 4　Liouville、Chowla 与短区间平均

**在这道题上不适用。** Matomäki–Radziwiłł 对几乎所有区间起点估计乘法函数的短和。Tao 定理 1.2 对行列式非零的两条固定仿射线性式取得对数平均抵消，求和有 $1/n$ 权。Lichtman–Teräväinen 的推论 1.4 进一步涉及真实素数端点，但允许 $o(H)$ 个例外平移。

**在红二上要证的式子**　红二的字面目标是对每个假设漏点 $N$ 至少有一扇合法窗口，其真实带权和的绝对值严格大于 $\pi(<N)/\log\log(N+16)$。另一条足够的路是在每个假设漏点证 $J/M\le0.71050$，亦即相对现有加权平均允许安全地向上浮约 0.18320。两个陈述的统计量、窗口、归一化和不等号都不同。

**已经做到哪一步**　平均抵消的方向也要看清：红二在漏点要找的是一个超限窗口。消掉大多数区间的平均，无法制造指定中心的超限。缩到 G5 也还要把一个可能的坏中心从例外集中排出去。#8034 条件性地在每个所述短窗给出正比例好偶数，仍容许窗口里有一个指定的坏偶数。

**和旧尝试的关系**　指这些文献结论本身充当逐个漏点的输入。R1-6.1.2-01/02 已从择窗和例外能量尝试同一跃迁，R2-1.2.3-01 测过余类窗口的二阶矩。纸面上它们可以服务于平均估计。从这些结论到原窗口见证和到 G5 均缺额外信息，尚无两种缺口数值等价的归约。 [Matomäki–Radziwiłł，定理 1](https://arxiv.org/abs/1501.04585) · [Tao，定理 1.2](https://arxiv.org/abs/1509.05422) · [Lichtman–Teräväinen，定理 1.2、推论 1.4](https://arxiv.org/abs/2111.08912) · [真实阻尼窗口](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bb976234d0b1cec93ff78adb7386aeac9bc9b2b6/lean/Conjectures/Goldbach/LiouvilleReflectedMoments.lean) · [典型范围与粗数范围](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bb976234d0b1cec93ff78adb7386aeac9bc9b2b6/lean/Conjectures/Goldbach/BlueChowlaRoughAtypicalInclusion.lean) · [短窗讨论 #8034](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8034)

### 5　增加一个自由度的三种表示

**只是改了题目。** Helfgott 证明每个大于 5 的奇数都是三个素数之和。Heath-Brown–Puchta 定理 1 使用两个素数加恰好 13 个二幂。陈氏定理允许第二个加数有至多两个素因子，这些额外选择提供圆法平均或筛法下界。

**在红二上要证的式子**　若从二幂表示返回指定偶数 $N$，须得到零个额外二幂的一项。若从陈氏定理返回，则在同一个 $N$、同一筛选范围、补项 $>1$ 时，记总候选 $C=P+Q$、半素数候选 $Q$，须保证 $C-Q\ge1$。等价地，若还知道符号差 $D=Q-P$，须有 $C-D\ge2$。三素数的表示若要当桥，必须另证能把指定的一个加数固定，或消去它同时保住两素数。

**已经做到哪一步**　主仓 LinnikFiveUnconditional 的外层声明写的是五个正的二幂，并从上游零点输入推导。即使采用整条声明，它给出的是 $N$ 减去这个正和以后有一对素数。显式陈氏定理对 $N>\exp(\exp(32.7))$ 给出 $P+Q$ 型下界，单独没有同时给 $Q$ 的严格上界。

**和旧尝试的关系**　R1-1.2.3-02 与 R1-6.1.2-02 已试过消去半素数、平移放大。R3-2.2.1-02 只在一段补数范围内兑现了正上界。保留额外加数或让三因子进入计数能得到不同问题的定理，不能计作本题已拆低。 [Helfgott，三素数主定理](https://arxiv.org/abs/1312.7748) · [Heath-Brown–Puchta，定理 1](https://arxiv.org/abs/math/0201299) · [显式陈氏定理，定理 3](https://arxiv.org/abs/2207.09452) · [主仓五个二幂的精确声明](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bb976234d0b1cec93ff78adb7386aeac9bc9b2b6/lean/Conjectures/Goldbach/LinnikFiveUnconditional.lean) · [Linnik 改权构造](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bb976234d0b1cec93ff78adb7386aeac9bc9b2b6/lean/Conjectures/Goldbach/RedTeamALinnikShiftShadow.lean)

### 6　利用漏点强迫的因子分布

**需要一个具体的新估计。** 若 $N$ 全局无表示，则中央一因子层为零，即 $Z_{11}=0$。精确分层使部分原来分别估计的误差在同一 $N$ 上合并。另一方面，例外集文献用多个例外之间的加性关系估计其数目，阻尼恒等式则给单个中心一个可以量化的信号。

**在红二上要证的式子**　沿用缺口清单的支出，漏点强迫 $J/M\ge1-0.0305-0.25891=0.71059$。只需证每个充分大漏点 $J/M\le0.71050+o(1)$。若取 $o(1)$ 最终小于 $0.00009$ 即得矛盾。也可直接证任何这样一个漏点都会迫使例外集合超过一个已证的同范围上界。为此必须给出实际构造和增长下界。

**已经做到哪一步**　目前 $J$ 的区间加权平均在 $(0.5272148,0.5272957)$，可容许约 $0.18320$ 的单点正偏差。三档阻尼至少有一档达到 $M/199$。该系数在抽象分层中能取等，且那一档仅在粗候选集上计数。蓝组使用全体合法窗口并有另一分母。例外集幂次再小，只要上界仍容许一个点，单点反证就缺最后一项。

**和旧尝试的关系**　R1-1.1.2-03、R1-6.1.2-02/04 已用过漏点二阶矩、繁殖与阻尼。R2-2.2.1-01 和 R3-3.1.5-01 进一步识别了两笔账共有的格子。保留能消掉的格子。把同点偏差重新命名为子题并没有降低难度。 [Wang–Zhu–Song v1，引理 3.12、命题 4.1](https://arxiv.org/html/2612.04863v1#S4) · [Droll，定理 1.1–1.2（预印本）](https://hexagonmath.org/pdf/2611.01394v1) · [中央三档阻尼恒等式](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bb976234d0b1cec93ff78adb7386aeac9bc9b2b6/lean/Conjectures/Goldbach/RedBRoughThreeDamping.lean) · [真实窗口余项](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bb976234d0b1cec93ff78adb7386aeac9bc9b2b6/lean/Conjectures/Goldbach/RedRoughFifthWindowRemainder.lean) · [漏点的反射分层 #8238](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8238)

## 两次实际推导停在哪一步

**设计 1　只在疑似无解的偶数上，给一个带符号的误差封底。** 普通素数的分布水平可取 $N^{0.495}(\log N)^{12+\epsilon}$，Bombieri–Vinogradov 已够用。令 $\alpha=N^{0.495}$，对 $k<(N-1)/\alpha$ 取 $y_k=N-\alpha k$。以 $\Delta_i(k,y)$ 表示 $n<y,\ n\equiv N\bmod k$ 的真实和减去总和的 $1/\varphi(k)$，权是 $\Lambda(n)\mu(N-n)\log^i(N-n)$。只保留 $(k,N)=1$，将两个误差带着原来的符号合并，
$$
D(N)=\sum_k\mu(k)\{\log k\,\Delta_0(k,y_k)-\Delta_1(k,y_k)\}.
$$
用文献中的普通小除数和及无扭曲除数和估计，保留这个 $D(N)$ 不动，就得到双素数的 von Mangoldt 加权数等于 $\mathfrak S(N)\bigl(N-\sum_{n<N}\Lambda(n)\mu(N-n)\bigr)+D(N)+O_A(N/\log^A N)$。这里 $\mathfrak S(N)$ 为完整的无量纲奇异级数。文献原来的完整扭曲假设是控制许多误差的绝对值之和。这个设计允许它们相互抵消。

还能算出可容忍的误差。令 $t=\log N$。素数定理保证 $(t,4t]$ 最终至少有 $2t/\log t$ 个素数，其中至多 $t/\log t$ 个能同时整除 $N$。把其余素数在 Huang–Li 的局部乘积中贡献的缺额相加，得到 $1-a_N\ge1/(32t\log t)$。因此只要对每个假设全局无解的充分大偶数证
$$
\boxed{D(N)\ge-\frac{\mathfrak S(N)N}{64\log N\,\log\log N},}
$$
正余量就压过全部高次素数幂的贡献，从而排除该偶数无解。若 $3\nmid N$，局部因子已给 $1-a_N\ge1/6$，误差可放宽到 $-\mathfrak S(N)N/12$。**这里算出的是可承受的误差，尚未证明真实误差守得住它。**

能否只查 $y=N$？直接在实际权上取 $N=10,\alpha=2$，放松严格截点会多计两项，分别是 $(k,n)=(1,8),(3,4)$，总量 $2(\log2)^2$。推理稿还构造了一个单模权例，使两个终点误差都为零，内部截点的误差仍非零。前例检查恒等式，后例检查单模替换的逻辑范围。 [Huang–Li 原论文](https://arxiv.org/pdf/2005.03811) · [Moya 的校正与数值例子](https://zenodo.org/records/21939906)

**设计 2　逐个偶数计算异常零点的主项。** 令 $q=2^rq'$、$d=\varphi(2^r)$，在 Matomäki–Merikoski 定理 1.4 的假设下，指定偶数的主项是 $N\mathfrak S(N)$ 乘
$$
F=1+\chi(-1)\,\mathbf1_{d\mid N}(-1)^{N/d}
       \prod_{\substack{p\mid q'\\p\nmid N}}\frac{-1}{p-2}.
$$
若 $d\nmid N$，整个修正项取零。其余情形，只要有一个 $p\ge5$ 出现在乘积里，修正量的绝对值就至多 $1/3$。若没有，$F$ 只能是 0 或 2。于是**只要主项为正就至少是 $2/3$**，这个下限在模 5 的局部公式中可以取到。若解析误差和高次素数幂占 $N\mathfrak S(N)$ 的比例之和严格小于 $F$，这个 $N$ 就真有两个素数之和。举例说，令 $V=\log N/\log q$，在 $\eta$ 充分大、$10\le V\le\eta^{0.99}$ 的合适高度范围，两类误差可以吸收。原定理隐含常数未给出一个可直接开始枚举的高度。

这条路在某一分支确实断了。若 $q\mid N$，则 $F=1+\chi(-1)$，奇二次特征给出的主项恰为零。即便把误差压得很小，仅靠这条公式仍得不到正下界。没有合适异常零点的分支也缺同一个指定偶数的二素数估计。模 5 和奇特征例子是对局部公式的检验，没有断言这些模数实际存在异常零点。 [Matomäki–Merikoski 定理 1.4](https://arxiv.org/html/2112.11412v2#S1.Thmtheorem4) · [两案的完整公式、误差与自查](../workers/red2-discussion-survey-20261205/parity-designs.md)

两次推导都留下了逐个偶数的算术估计。第一案值得优先保留，因为它明确给出一个带符号的一侧不等式，并允许不同模数抵消。第二案把能用和不能用的偶数分开，却可能把全部漏点都留在后一组。两案都没有兑现难度至少降低 15 分的子题。

## 查了哪些材料，哪些还查不到

主仓库固定在提交 [bb976234d0b1](https://github.com/CGandGameEngineLearner/goldbach-proofs/tree/bb976234d0b1cec93ff78adb7386aeac9bc9b2b6)。讨论快照在 UTC 2026-12-06 03:35 取得，相当于美东 12 月 5 日晚。最早帖子发表于 11 月 27 日 16:13 UTC，最晚发表于 12 月 6 日 02:52 UTC。12 页合计 1,141 个帖子，和接口给的总数一致。帖子正文、评论、嵌套回复均取回全文并检索。M4 普筛读每个标题和节选，两路精查读相关段落、原论文和对应声明。

按缺口精查的原帖为 [#5448](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/5448)、[#5518](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/5518)、[#5528](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/5528)、[#5796](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/5796)、[#5878](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/5878)、[#6686](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/6686)、[#6786](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/6786)、[#6884](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/6884)、[#6941](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/6941)、[#7157](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/7157)、[#7230](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/7230)、[#7258](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/7258)、[#7331](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/7331)、[#7360](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/7360)、[#7365](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/7365)、[#7467](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/7467)、[#7483](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/7483)、[#7603](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/7603)、[#7919](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/7919)、[#7985](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/7985)、[#8001](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8001)、[#8029](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8029)、[#8034](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8034)、[#8061](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8061)、[#8079](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8079)、[#8120](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8120)、[#8121](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8121)、[#8157](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8157)、[#8193](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8193)、[#8212](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8212)、[#8232](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8232)、[#8235](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8235)、[#8238](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8238)、[#8241](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8241)、[#8243](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8243)、[#8251](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8251)、[#8262](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8262)、[#8263](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8263)、[#8264](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8264)。

另按六种绕法对同一批正文和回复重新检索，六类命中数依次为 186、79、42、38、149、23（有交集），就其中 35 个不同讨论抽取论证。18 组 PR/issue 查询覆盖 126 条去重 PR 和 8 条 issue，对 26 条 PR 进一步查了正文、变更或正式反驳回执。还读了 47 份 research 路线和变更文件、13 份主线 Lean 声明，按六类方法额外检索到 41 份相关 Lean 文件。

外部覆盖 arXiv 原文、Zenodo 正文和补正、Hexagon 手稿、圆法 toolkit、GRH 源码，以及例外集、稀疏序列等独立仓库。初选 39 帖所列的 135 个不同链接中，77 个取得正文，10 个复用已取得的原文，26 个在本仓讨论全文库内核到。9 个无机器可读正文，11 个未能取回，1 个只读到大文件的开头，1 个只到索引页。407 个宽匹配讨论里的全部附带链接没有逐条穷尽。Pan 的旧扫描件、Languasco–Perelli 的全文权限、Bombieri 原扫描文本层以及 Heath-Brown 1983 的出版商权限均作了单独记录。旧论文能由镜像或同作者定理说明补足之处也已标明。 每个帖号、链接、关键词、未读范围及回执 · 逐个外链的结果

## 分工和验收

指挥 Astra 以已冻结的六条缺口筛选来源。实际完成 66 次 MiniMax-M4 调用，按服务接收至完成区间计算，最高同时 20 路。20 次普筛，32 次线索双查，2 次校正反驳与稀疏序列范围，另 12 次按六类绕法各查论文和仓库。推理 Astra 在同一名作者上完成分母重算和上述两条绕法的实际推导。本批没有提交达到“最难子题至少降 15 分、拼接不超过 10 分”的候选。达到这两条后还须冻结并经独立 Astra 复核。本批没有进入该阶段。之前的六项缺口清单已经在冻结后由另一名 Astra 整批复核。全部公开操作均为读取。 上份独立复核 · 本批复算与用量
