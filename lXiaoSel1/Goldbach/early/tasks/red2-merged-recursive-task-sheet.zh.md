# 哥德巴赫红二的已解部分与逐点拆题单

2026 年 12 月 5 日。本文供接手 L-goldbach-liouville-red2-missed-target 的研究者使用。优先研究同一个偶数上的两项计数。一项是中央粗筛集合中的半素数补数，另一项是三个互异素因子中前两者乘积较大的补数。三个已有定理已经处理了其余合数项。一条联合上界足以推出充分大偶数的双素数表示。下文给出该上界、已有答案、能单独领取的经典步骤和仍需新估计的部分。[红二冻结原题](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bc079c289aeb68e72d51cefb41f71dac3a6fd677/research/problems/goldbach/routes/rough-fifth-parity/tasks/L-goldbach-liouville-red2-missed-target.json) · [上一版 A、B、C 的完整符号和经典引理卡](red2-abc-classical-lemmas.zh.md)

## 一、固定同一个偶数，先扣除已有答案

对充分大偶数 \(N\) 取真实素数集合
\[
\mathcal C(N)=\{p\in\mathbb P:N/3<p<2N/3,\ n=N-p>1,\ P^-(n)^5>N\}.
\]
记 \(M=|\mathcal C(N)|\)，\(B_j=\#\{p\in\mathcal C(N):\Omega(N-p)=j\}\)，\(P=B_1\)。\(P^-\) 为最小素因子，\(\Omega\) 按重数计。每个补数至多四个素因子。对三因子补数，有重复素因子的计入 \(D\)，互异因子按 \(u<v<w\) 排列。当 \((uv)^{12}\le N^5\) 时计入 \(T_0\)，当 \((uv)^{12}>N^5\) 时计入 \(T_h\)。于是
\[
P+B_2+B_4+D+T_0+T_h=M .
\]

| 已有答案和贡献者 | 对这个集合实际证明了什么 | 题单处理 |
|---|---|---|
| YukimiNan，四因子上界 | 对每个充分大偶数，\(B_4\le M/20\)，包括重因子 | 旧 A②+B② 只需平方自由四因子数 \(\le M/12\)。此合并题已覆盖，接入难度 5/100。[定理原文](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/55e72374e57f7f17b7fd947f481b090706a33344/lean/Conjectures/Cuts/Task8d07a28158b09287eb165feb.lean#L1671) |
| Suzukitakeko，小乘积三因子 | 对每个充分大偶数，\(T_0\le M/20\)，等号边界归小乘积侧 | 使用计数上界的路线可以整体扣除此区。旧 C① 要求任意精度的模型余项，仍是更强的单独问题。[定理原文](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/493b5e81324800c57fce3a98d21293e1f85d5555/lean/Conjectures/Cuts/Task9a36d10665c8c73aa181120c.lean#L2366) |
| MoriAss，非平方自由上界 | 任给 \(\varepsilon>0\)，充分大以后，整个 \(\mathcal C(N)\) 中的非平方自由项至多 \(\varepsilon M\) | \(D\) 是其子集。二因子平方数也可用同一结论。多处使用时分别选定误差份额。[定理原文](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/3522d472eb32db7bb29f019729cd91656ade0e77/lean/Conjectures/Cuts/Task8abdb25a2b9c6aa06ea8ab0c.lean#L37) |
| SaladDay，带局部因子的质量下界 | 令 \(D_N=\prod_{\ell\mid N,\ \ell>2}(\ell-1)/(\ell-2)\)，积取素数，\(W_N=ND_N/\log^2 N\)。存在固定 \(c>0\) 使 \(M\ge cW_N\) | 可将 \(o(W_N)\) 换成 \(o(M)\)，也保证 \(M>0\)。固定数值 \(16/15\) 的下筛任务另见第三节。[定理原文](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b301a6be695a57617e46215bc647d2fffd60cf42/lean/Conjectures/Cuts/Task5c514d8d7d64531c61763ac6.lean#L407) |

**留下的一个充分条件。** 取 \(D\le M/300\)。上表三类合数共用 \(15/300+15/300+1/300=31/300\) 的份额。因此，只要在每一个充分大的假设漏点证明
\[
                     B_2+T_h\le \frac{22}{25}M ,
\]
就有 \(P\ge(300-264-31)M/300=M/60>0\)，与漏点矛盾。若此上界在每个充分大偶数上成立，则每个这样的偶数都有 \(P\ge M/60\)。前一个假设只要求排除漏点，由它不能推称每个偶数都有该定量下界。这一区别也适用于下列预算。完整冻结红二从 \(N=4\) 起量化，其有限段仍需对接。[冻结声明](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bc079c289aeb68e72d51cefb41f71dac3a6fd677/research/problems/goldbach/routes/rough-fifth-parity/tasks/L-goldbach-liouville-red2-missed-target.json) · 本地 Lean 条件推导 · 内核输出

| 可替代的逐点输入 | 谁已经回答 | 如何使用 |
|---|---|---|
| \(B_2\le19M/30,\ T_h\le37M/150\) | 两项均未找到同支撑逐点答案 | 两常数相加恰为 \(22/25\)。 |
| \(B_2\le11M/20,\ T_h\le33M/100\) | 第一项是主站已列未解题。第二项可由已有的未解大乘积题推出 | 可放宽三因子要求。把第一项的常数单独用在 \(\Omega=2\) 全层。[二因子原题](https://www.goldbach.tech/api/task?lemma=L-goldbach-cut-8a774267dac296d72df153ce) · [大乘积原题](https://www.goldbach.tech/api/task?lemma=L-goldbach-cut-a44fe3d7814ead8dcf4dfb67) |
| \(B_2\le19M/30,\ T_h\le(1/4-\delta)M\)，某固定 \(\delta>0\) | 大乘积的这一精确形式已有未解题 | 取 \(D\le\delta M/2\)，得 \(P\ge(1/60+\delta/2)M\)。无需预设该题的 \(\delta\ge1/300\)。[大乘积原题](https://www.goldbach.tech/api/task?lemma=L-goldbach-cut-a44fe3d7814ead8dcf4dfb67) |

**一个容易引用错的常数。** 在另一条路线中，若 \(L=\sum_{p\in\mathcal C}\lambda(N-p)\le M/2\)，则由 \(2P=M-L-2B_3\) 推正性需要 \(B_3<M/4\)。\(B_3< M/2\) 给不出正性。讨论 #8079 的独立核对也指出正文与正式不等式的这个差异。本文的 \(22/25\) 来自六个不交计数的恒等式。[讨论与更正](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8079#discussioncomment-20134162) · [桥恒等式](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bc079c289aeb68e72d51cefb41f71dac3a6fd677/lean/Conjectures/Goldbach/RoughFifthBridge.lean)

**为什么联合题仍评 100/100。** 给定上表已证事实，“每个充分大的漏点都满足这个联合上界”与“充分大时没有漏点”逻辑等价。一个方向由上述矛盾给出，另一个方向因为没有漏点而成立。要求在所有充分大偶数上证明这个联合界还会给出定量表示数。拆题的收益在于消去已有人完成的部分，并允许二、三因子共享余量。单独的二因子界 \(11M/20\) 评 95，放宽到 \(19M/30\) 评 90。单独的 \(T_h\) 界中，\(37M/150\) 和 \((1/4-\delta)M\) 各评 90，\(33M/100\) 评 85。三行中每一整对条件都足以推出父目标。各项的下一层分解见第二至四节。

## 二、原来 85 分及以上的题怎么拆

难度为 Astra 对**剩余数学工作**的主观估计，以无条件强哥德巴赫为 100。已知引理的接入、固定范围形式化和新逐点估计分别评分。缩小区间只改变待证陈述，评分不会因区间变短自动下降。下表中仍达 85 分的估计在第四节继续分成小模数、两种因子长度和二阶矩的具体工作。

沿用旧 A、B 卡的记号，六次根粗筛取 \(P^-(N-p)^6>N\)，条带再要求 \(P^-(N-p)^5\le N\)。\(F_2^{\rm bal}\) 是其中 \(N-p=rs,\ r<s,\ r\ge N^{499/1000}\) 的平方自由二因子数。第三节允许变动的端点 \(\beta\) 用于新的计数路线，与这个固定端点分开核算。

| 原题与评分 | 第一次拆分及可复用部分 | 仍需研究的子题及评分 |
|---|---|---|
| A①，95。去掉近平衡半素数后比较平方自由二、三因子 | 沿用旧卡，\(F_j\) 数六次根粗筛的平方自由 \(j\) 因子项，\(S_j\) 数其中五至六次根之间的首因子条带，\(G_j=F_j-S_j\)。令 \(Z=S_3-S_2\)，则 A① 左端为 \(G_2-F_2^{\rm bal}-G_3-P-Z\)，B① 左端恰为 \(Z\)。有限分割 15，端点剥离 35。合并判断时条带逐项相消 | 若目标是父题，可直接研究第一节的无符号联合上界。若要分别交付旧 A①、B①，就需分别控制条带的两个方向。中央半素数主体 90，真实素数源上的有号比较 95。[六张原卡](red2-abc-classical-lemmas.zh.md) |
| B①，85。\(Z\le M/8\) | 第一片 \(N^{1/6}<s\le N^{11/60}\)，第二片 \(N^{11/60}<s\le N^{1/5}\)，\(s=P^-(N-p)\)。各自按唯一最小素因子展开，平方自由时保留 \(+1\) 的三因子项和 \(-1\) 的二因子项。重编号 25。允许两片互补，只需单边上界之和 \(\le M/8\) | 两片的有号余项各约 85。PR #8236 提出逐二进带的 Möbius 负部界，对应完整 B（包括四、五因子项）。即使该提案通过，也要补条带四、五层才能单独推出 B①。[Buchstab 接口](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/blob/1958535655a8395b99eabe52f659283f05d7565f/lean/GoldbachCircleToolkit/BuchstabLevelKit.lean#L459) · [逐带提案](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/8236) |
| C②，85。\(u^4\le N,\ N^{5/12}<uv\le N^{1/2}\) | 先以 \(uv=N^{11/24}\) 分段，端点归左。排序、端点和模型主项为已有经典程序，分区接入 25。原题用真实计数减去系数 1 的模型 | 两片合计需任意 \(\varepsilon M\) 的单边余量。小模部分见第四节。固定 \(N\) 的两片相关估计约 85。[已有同区域工单](https://www.goldbach.tech/api/task?lemma=L-goldbach-blue-rough-fifth-early-switch) |
| C③，90。\(u^4\le N,\ uv>N^{1/2}\) | 以 \(uv=N^{9/16}\) 分段，端点归左。先对接 \(6/5\) 倍模型，再估算真实素数的超额。模型积分与源素数误差为两个不同交付物 | 按段计算模型及整数端点 50；两片联合的单边余项 90。沿用主站的非均衡乘积题。[已有同区域工单](https://www.goldbach.tech/api/task?lemma=L-goldbach-blue-rough-fifth-skew-product-switch) |
| C④，90。\(u^4>N\) | 以 \(u=N^{7/24}\) 分段，端点归左。保持 \(u<v<w\)，自动有 \((uv)^2>N\)。单独计重根会重复第三节已剥离的工作 | 计数嵌入 25，平滑主项 50；剩余两个大因子均衡区的逐点相关估计 90。上游讨论有对现有筛法常数损失的计算，未给逐点定理。[已有同区域工单](https://www.goldbach.tech/api/task?lemma=L-goldbach-blue-rough-fifth-balanced-product-switch) · [常数审查](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8157) |

原 C① 为 80 分。本文的计数路线直接取 \(T_0\le M/20\)，不要求完成它。A② 原为 80，B② 原为 70。两项分别的更强断言保留原评分；合并后已有四因子解。第一层 A、B、C 的 95、85、90 是整题评分，表内各项不能相加。[原题与评分](red2-abc-classical-lemmas.zh.md)

在第一节的直接计数路线中，把 C②、C③、C④ 的真实计数依次记为 \(X_2,X_3,X_4\)。三个范围互斥且穷尽 \(T_h\)，因为 \(u>N^{1/4}\) 时必有 \(uv>N^{1/2}\)。因此 \(T_h=X_2+X_3+X_4\)。走 \(33M/100\) 的方案，只需三项上界之和不超过它，容许某一项用掉另一项省下的余量。旧三张切换题则要求每一项分别贴近给定模型。直接计数与旧任务的验收条件应在派题前选定。

## 三、半素数的两端与重复工单

写 \(N-p=rs,\ r\le s\) 为素数，\(N^{1/5}<r\)。对于给定的 \(M/300\) 总容差，有三块可各取 \(M/900\)。

1. 平方 \(r=s\) 用 MoriAss 的非平方自由定理。
2. \(N^{1/3}<r<N^\alpha\) 的薄带可去。STARDUSTLC666 的定理允许先选任意 \(\varepsilon W_N\)，再取固定的 \(\tau_0\in(1/3,1/2)\)。在其 \(r^3>N\) 支撑中，\(r<N^{\tau_0}\) 全落在定理控制的坏集。用 \(M\ge cW_N\) 并选 \(\alpha=\min(\tau_0,17/48)\)，就有 \(1/3<\alpha<3/8\)。[薄带原文](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/33d5356296412289e9c1a601c6636d5c3541e63a/lean/Conjectures/Cuts/Task1b1d7492874f3d9947e00bc7.lean#L579) · [质量下界](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b301a6be695a57617e46215bc647d2fffd60cf42/lean/Conjectures/Cuts/Task5c514d8d7d64531c61763ac6.lean#L407)
3. \(r\ge N^\beta\) 的互异半素数也可去，\(\beta\in(3/8,1/2)\) 充分接近 \(1/2\)。仓库的陈氏切换定理给上界 \((8\log((1-\beta)/\beta)+\eta)C_2W_N\)，其中 \(C_2\) 是孪生素数常数。固定端点参数 \(1/20\)，中央素数满足截断条件。若共同素因子整除 \(rs,N\)，它必等于 \(p\)。中央条件继而迫使 \(N=2p\)，与 \(rs=p\) 为合数矛盾。先取 \(\beta\)，再取小的固定 \(\eta>0\)，可把上界压到 \(M/900\)。此论证只给一个合适的 \(\beta\)；要指定 \(\beta=0.499\) 并给相应的固定份额，还要显式质量常数。[陈氏切换核验版本](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/09857a7485b186bb8109a37c651a96613a3351cb/lean/Conjectures/Goldbach/ChenG3SwitchedUpper.lean#L9886)

因此 \(B_2\) 剩余三段恰是 \(N^{1/5}<r\le N^{1/3}\)、\(N^\alpha\le r<N^{3/8}\)、\(N^{3/8}\le r<N^\beta\)，均取 \(r<s\)。如需分别交题，三段可以在 \(r=N^{1/4},\,N^{(\alpha+3/8)/2},\,N^{(3/8+\beta)/2}\) 处各再分两片，端点归左。交付三个同分母的单边上界即可互相补余量。比如走 \(11M/20\) 方案，三段预算之和至多 \(164M/300\)，另留 \(M/300\) 给上述三块。尚无来源证明这个总额。两个中高段已有重叠工单，目标分别是 \(13M/100\) 和 \(26M/100\)。两者都不包括第一段。[中段工单](https://www.goldbach.tech/api/task?lemma=L-goldbach-cut-5ce05f31975318305a6ac258) · [高段工单](https://www.goldbach.tech/api/task?lemma=L-goldbach-cut-7c5686ed315ecc9eea9db24c)

**查到的重复工作。** 公开 PR #8236 提出三道与本地卡接近的任务。① 显式下筛卡使用 \(H=2\Theta=2C_2 W_N\)，其 \((4/3)\log(3/2)\,H\) 恰等于本地卡 3 的 \((8/3)\log(3/2)\,\Theta\)，任意正误差可重标。② 四盒模型卡把分区模型加总到 \(0.158H\)，与本地卡 6 的离散主项定价重合，真实素数指示与模型的差额另计。③ 逐二进带题要求解析上界，比本地卡 2 的带权恒等式多一个数学输入。此次读取时 PR 为 open，主站相关新增题详情尚未上线。同一数学目标留给现有提案，题单保留引用。[PR 的题面改动](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/8236/files) · [六张本地卡](red2-abc-classical-lemmas.zh.md)

## 四、把真正的逐点难题再拆一层

本节只处理第二、三节中的真实素数计数。它说明哪里能用经典文献得到独立交付物，以及归约完毕后还须证明什么。令 \(\mathcal D\) 为上述任一具体分区，\(t=r\) 或 \(t=uv\)，最后一个因子为素数 \(w\)。保留原排序、中央区间、粗筛限和各自的严格端点，待数的指示函数为 \(1_{\mathbb P}(N-tw)\)。有号问题用相应分区之差。

| 子题 | 要交付的经典引理或具体估计 | 已有答案、难度 |
|---|---|---|
| 1. 移动端点及素数幂 | 对固定 \(t\) 写出 \(w\) 的真实区间。把 \(1_{\mathbb P}(m)\) 换为 \(\Lambda(m)/\log m\)，\(m=N-tw\)。每个素数幂 \(m=\ell^k,\ k\ge2\) 对本区至多一次，因 \(N-m\) 的排序分解唯一。误差 \(O(\sqrt N\log N)=o(M)\) | 经典计数与唯一分解给出纸面证明，待接入各区域，25。Moya 的换序勘误说明保留移动端点的必要性。[Zenodo 原文](https://zenodo.org/records/21939906) |
| 2. Vaughan 恒等式与小模数替换 | 取 \(U=V=\lfloor N^{1/16}\rfloor\)。在 \(m>V\) 使用下式。前两项中 \(d\le UV\le N^{1/8}\)。对指定的 \(t\)，\(d\mid N-tw\) 化为 \(w\equiv N\bar t\bmod d\)。若 \((d,N)>1\)，真素数 \(w>d\) 排除了该项。对 \((d,N)=1\) 用最大端点 Bombieri–Vinogradov 和 Abel 分部求和 | 点值恒等式、最大端点 BV、Abel 已各有源码。在本文有限个区上的统一实例是经典推导，接线约 60，未单独跑 Lean。[Vaughan 点值恒等式](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/blob/1958535655a8395b99eabe52f659283f05d7565f/lean/GoldbachCircleToolkit/PrescribedResiduePacketsAC.lean#L422) · [最大端点 BV](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bc079c289aeb68e72d51cefb41f71dac3a6fd677/lean/Migrated/lixiang90/AnalyticNumberTheory-Lean/AnalyticNumberTheory/PrimeDistribution/BombieriVinogradovPrimeCounting.lean#L138) · [Abel](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bc079c289aeb68e72d51cefb41f71dac3a6fd677/lean/Conjectures/Goldbach/AbelTotalVariation.lean#L3) |
| 3. 小模数的主项和常数 | 对前两项，把 \(w\) 的素数和换成 \(\varphi(d)^{-1}\int f(w)\,dw/\log w\)，保留原端点和符号。输出每区的显式主项、总容差及其与模型的差。四盒模型可参照 PR #8236 的归一化 | 有积分形式和上游提案。完成本区统一常数的工作约 65。不能在真实计数中直接代入一个算过的积分。[四盒原始提案](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/8236/files) · [线性筛常数来源，定理 6](https://arxiv.org/html/2207.09452v6#Thmtheorem6) |
| 4. 剩余双线性和，按长度分 | 对下式最后一项写 \(m=ah,\ k=\min(a,h)\)。分别估 \(k\le N^{1/3}\) 与 \(k>N^{1/3}\)，并在每段保留 \(k=a\) 或 \(k=h\) 的系数位置。给出每个固定 \(N\) 的有号界，加上第 3 项后据预算验收。B① 的两片需保留相反的符号 | 非均衡段约 85，均衡段约 90–95。两段都可做下面的二次拆分。本次原文检索未找到能把数值预算付清的逐点答案。[Ford–Maynard 的输入范围](https://arxiv.org/abs/2407.14368) · [平衡区研究讨论](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8157) |

上述 Vaughan 分解可直接展开核对，\(\Lambda\) 为 von Mangoldt 函数。
\[
\Lambda(m)=
 \sum_{\substack{d\mid m\\d\le U}}\mu(d)\log(m/d)
 -\sum_{\substack{ab\mid m\\a\le U,\ b\le V}}\mu(a)\Lambda(b)
 +\sum_{\substack{ah=m\\a>U}}\mu(a)\sum_{\substack{b\mid h\\b>V}}\Lambda(b).
\]
由 \(\log=1*\Lambda,\ \mu*1=\mathbf1_{\{1\}}\) 即可检查符号。每项均须除以 \(\log m\)。小模数替换所需的尺度也能核对。在 \(t\asymp T\) 上，\(w\) 的高度 \(Y\asymp N/T\gg N^{1/3}\)；两因子情形的下限更高。前缀素因子大于 \(N^{1/6}\)，故 \((d,t)=1\)。固定区间内至多 \(O(T)\) 个前缀，区间权 \(1/\log(N-tw)\) 和 \(\log((N-tw)/d)/\log(N-tw)\) 的总变差有界，二重除数系数的绝对值至多 \(\log d\)。因为 \(N^{1/8}\ll\sqrt Y/\log^B Y\)，最大型 BV 的任意对数节省付得起前缀数、系数和二进分段，误差为 \(o(M)\)。这一步留下可计算的主项和待估计的最后一个双线性和。[最大端点 BV 的源码](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bc079c289aeb68e72d51cefb41f71dac3a6fd677/lean/Migrated/lixiang90/AnalyticNumberTheory-Lean/AnalyticNumberTheory/PrimeDistribution/BombieriVinogradovPrimeCounting.lean#L138)

**给第 4 项两个长度段的二次拆分。** 在每个二进矩形 \(k\asymp K,\ h'\asymp L,\ K\le L,\ KL\asymp N\) 中，此处 \(h'\) 表示较长因子。把该段写为 \(\sum_k v_k\sum_{h'}Y_{kh'}\)。未中心化的真实项满足 \(|v_k|\ll\log N,\ |Y_{kh'}|\ll1\)，因为一组 \(k,h'\) 唯一决定 \(N-kh'\) 的排序分解，且 \(\sum_{b\mid m}\Lambda(b)=\log m\)。若使用有界的中心化权，先把减去的主项明确加回。

- **对角项与近距、大公因子项，40 分。** 对外层 \(k\) 用 Cauchy。相同列的对角项取平方根后每格至多 \(O(K\sqrt L\log N)\)。不同列 \(z,z'\asymp L\) 中，\(0<|z-z'|\le L/\log^{16}N\) 或 \((z,z')>\log^{16}N\) 者共 \(O(L^2/\log^{16}N+L)\) 对。后者用 \(\sum_{d>\log^{16}N}(2L/d)^2\) 即得。至多 \(O(\log^2 N)\) 个格的这部分总成本 \(O(N^{3/4}\log^3 N+N/\log^5 N)=o(M)\)。这是数据幅度和整数计数的经典推论，只解决二阶展开中的这些项。
- **远距、小公因子，非均衡段约 85、均衡段约 90–95。** 写 \(z=gb,\ z'=g(b+s)\)，余下 \(g\le\log^{16}N,\ (b,s)=1,\ |s|>L/(g\log^{16}N)\)。可把 \(g=1\) 与 \(2\le g\le\log^{16}N\) 分给两人，分别交付带原权、原支撑、同一 \(N\) 的上界和显式余量。现有源只剥掉前一条列出的部分。尤其当 Möbius 系数在外层时，盲取绝对值会丢失它的相消；原始二阶和可能有主项。这里没有依据再把剩余部分评到 85 分以下，也没有把未中心化的远距和假设为小。任何候选解都要把主项加回第 3 项，实际通过第一节的预算才有父题意义。[一般筛的反模型](https://hexagonmath.org/2611.00798v1) · [固定目标的第三方分析](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8238#discussioncomment-20164362)

## 五、外部成果到底能回答哪一题

| 一手来源 | 对本题能用到哪一步 |
|---|---|
| Huang–Li，arXiv:2005.03811v2；Moya，Zenodo 21939906 | 普通 Elliott–Halberstam 与 Möbius 扭曲版本的分布水平之和大于 1，在原文的参数和统一截断假设下给出充分大偶数的**条件** \(1+1\)。Moya 指出交换求和后端点是 \(n<N-\alpha k\)，原来的统一截断假设可控制它。只掌握终端 \(y=N\) 要另估尾项。两篇都没有给出本文 \(B_2+T_h\) 的无条件界。[Huang–Li](https://arxiv.org/abs/2005.03811v2) · [Moya](https://zenodo.org/records/21939906) |
| Ford–Maynard；Hexagon 的 Hooley 扭曲筛研究 | 前者从给定的 Type I、Type II 估计推素数质量。后者给一般无素数序列的例子，满足其 Type I 水平 \(1/2\)、Type II 范围 \(\nu<1/30\)、扭曲水平 \(\alpha<4/15\)。可用来淘汰只使用这些通用条件的推理；这些序列不能充当真实 Goldbach 漏点。[arXiv 原文](https://arxiv.org/abs/2407.14368) · [Hexagon 原文](https://hexagonmath.org/2611.00798v1) |
| #8238，Zouge Mathematics | 文中报告了仅计重复命中的粗合数与表示数之间的纸面近似，并给出一种区分真源和改权源的 Möbius 加权统计。其评论明确留下对每个 \(N\) 的单边界。可借其模型检验第 4 项是否真的使用了素数源，团队注明未形式化。[主帖与有号统计](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8238#discussioncomment-20164362) |
| yizhishanyao 的平衡粗因子例外集定理，主站已通过 | 对 \(X\) 尺度的偶数，除 \(O(X^{1-\delta})\) 个例外外，给出带最小因子截断的半素数与素数表示数的比较。其素对计数在全区间，半素数的门槛是 \((N-p)^{1/(1+e)}\)。使用时既要处理例外中心，也要接上中央五次根支撑。[验收源码](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/ed5fe901fbb62cf29d73c0010aa195bba630fca3/lean/Conjectures/Goldbach/BalancedRoughSmallFactorException.lean#L1361) |
| SocraLee 的无配对支撑定理，主站已通过 | 其输入是一个给定集合 \(E\)，结论构造一个内部无配对的子集 \(U\subseteq E\)，并近似保留若干分层计数。这给出检验筛法信息强弱的真实工具。要反驳冻结红二，见证必须是没有双素数表示的真实偶数，选出无配对子集不能提供这个见证。[验收源码](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/ff0a20b30cf096b65c2e39958b3993c171c71655/lean/Conjectures/Goldbach/RedARoughFactorFiberShadow.lean#L2018) |
| #8034，中央五次根的短区间平均 | 作者在所述 Dirichlet GRH 条件下，给出短窗内满足三因子上界的目标比例。即使每段都有很多好中心，某个指定中心仍可落在坏集内。此结论只用于判断量词。[短窗原文](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8034) |

## 六、查证记录与交接

主仓库取 bc079c289aeb68e72d51cefb41f71dac3a6fd677，工具库取 1958535655a8395b99eabe52f659283f05d7565f。主站逐题状态、已核验模块摘要和声明对应核对。陈氏切换按其原验收提交核对。ProofMesh 的这道原题本次读取为 ACTIVE，只有 1 个 OPEN 根节点，未出现待审拆题提案。GitHub PR #8236 有独立的状态。公开检索的范围包括 arXiv、Zenodo、Hexagon、GitHub 的主仓、工具库、PR 与 Discussions。私下流传或尚未公开的材料未计入已有答案。冻结记录 · [主站已核验模块索引](https://jenkins-hook.goldbach.tech/verified-imports.json) · [主站原题状态](https://www.goldbach.tech/api/task?lemma=L-goldbach-liouville-red2-missed-target)

M4 两路独立阅读论文，两路独立核对仓库，另有两路重算预算。各组首次答卷完成后，分别交换文本，再据原文验对。检索词由 M4 提出，本地通道取回原始论文和仓库声明交回 M4 阅读。Astra 主控处理数学归约、常数和评分。新归约的六条条件不等式在本机 Lean 4.36.0 通过，所列公理仅 propext、Classical.choice、Quot.sound。预算复核中仍有答卷把固定路线的重复层份额放大一倍，有一处速记还漏写了质量因子。按原定理，固定路线直接取 \(\varepsilon=1/300\)，自适应路线取 \(\varepsilon=\delta/2\)，余量为 \(\delta M/2\)。二者均按此写入题单。37 次 M4 请求中有 5 次达到输出上限；三组互审均有两份完整的交叉答卷，截断答卷未作通过依据。本地整理未登记新工单。M4 往返与核验记录 · Lean 输出
