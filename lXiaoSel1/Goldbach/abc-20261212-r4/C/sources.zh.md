# C：逐目标 Goldbach 的公开来源与两个消费者

2026-12-12（纽约）；限时定向查阅，复用 [上轮公开检索](../../dual-v2-20261211-r2/C/public/goldbach-prior.md) 与 [古典馆藏核查](../../dual-v2-20261211-r2/C/library/evidence.zh.md)。主仓源码只读、未编译或重放；期刊/预印本声称和平台合入均不等同本项目独立接收。对每个充分大的偶数的量词与平均结果严格区分。

## 判断与排序

**消费者 1（直接面向 \(1+1\)）：** 中央五次根粗筛真实集 \(C_N\) 的符号桥、平方因子误差和三因子成本；将新合并的最小素因子分解用于相同窗口，目标是一个同 \(N\) 的单侧 \(\mu\) 估计。**消费者 2（改善 \(G(a)\)）：** 在现有 B167/本轮正部积分基础上，逐标签测试 Wang–Zhu–Song 二次标记或其四标记上界是否仍有严格、无重叠的净收益。这是两个分离的实际消费者；目前没有发现即插即用地跨过其未证解析输入的新来源。

项目目前的精确纸面数值是 [C 组核算](../../dual-v2-20261211-r2/C/synthesis.zh.md) 所述 \(G(83933/49374)=G(1.699943289990683\ldots)\)，在原 Guo 等解析输入下对 \(N\ge E_7(14000)\) 有 \(D_{34559/49374}>1.4\cdot10^{-7}H_N\)。该纸面推导未在本次重审或 Lean 接收；它**大于** 1.699943，不能说已得到 \(G(1.699943)\)。原文 [Guo 等 v1 定理 3.12](https://arxiv.org/html/2612.04463v1#S3.SS4) 公布 \(G(1.699998)\)，而按指数和、作者、因子比例检索本次没有找到比项目精确数值更小的公开结果；不是穷尽或优先权结论。

## 消费者 1：真实粗窗的点态分解及其缺口

以 \(C_N=\{p\in(N/3,2N/3):p\text{ prime},\ m=N-p>1,\ P^-(m)>N^{1/5}\}\)，\(M=|C_N|\)、\(P=\#\{p\in C_N:m\text{ prime}\}\)、\(T_3=\#\{p\in C_N:\Omega(m)=3\}\)、\(L_\sigma=\sum_{p\in C_N}\sigma(m)\)。已定位的主仓 [RoughFifthBridge](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/9785123f2f6b123b636d2fb719e764574d4af44c/lean/Conjectures/Goldbach/RoughFifthBridge.lean#L46) 给固定 \(N\) 的 \(2P=M-L_\lambda-2T_3\)；[RoughFifthSquareError](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/9785123f2f6b123b636d2fb719e764574d4af44c/lean/Conjectures/Goldbach/RoughFifthSquareError.lean#L84) 允许用 \(L_\mu\) 代替，损失 \(O(N^{4/5})=o(N/\log^2N)\)。结合 [先前同支持核查](../../dual-v2-20261211-r2/C/repo/audit.md)，只要对每个充分大偶 \(N\) 真正得到 \(M-L_\mu-2T_3\ge\eta H_N\)（固定 \(\eta>0\)，同一归一化），就可推出 \(P>0\)。该不等式仍是待证输入。

2026-12-11 合并的 [Red2RoughMobiusLeastFactorStrict](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/ab7fc10b652b5476e4de631692169507fb73f048/lean/Conjectures/Goldbach/Red2RoughMobiusLeastFactorStrict.lean) 对每个自然数 \(N,z\) 给**全 \(p<N\) 支持**的精确分解：粗补项的 \(\sum\mu(N-p)\) 等于单位补项数减粗素数补项数，再减 \(q>z\) 素数、\(m\ge2\)、\(q m<N\)、\(N-qm\) 素数及 \(P^-(m)>q\) 上的 \(\sum\mu(m)\)。重复最小因子因 Möbius 值零排除。要接上述中央窗，须在求和两边同时加入 \(N/3<N-qm<2N/3\)，检查映射和端点；原顶层本身没有这个区间。分解把未知奇偶量重写为真实反射型双变量求和，并**未**给其大小或符号。

[Red2RoughSelectorMobiusInversion](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/ab7fc10b652b5476e4de631692169507fb73f048/lean/Conjectures/Goldbach/Red2RoughSelectorMobiusInversion.lean) 对任意 \(N\)、\(P>0\)、实函数 \(f\)，精确将 \(\sum_{d\mid P}\mu(d)\sum_{p<N,\ d\mid N-p} f(N-p)\) 等于 \(\sum_{p<N,\ (N-p,P)=1}f(N-p)\)。这是一项可重用代数恒等式；对于到 \(N^{1/5}\) 的完整 primorial，除数范围和权总变差远超现有小模前缀界，不能因此得到符号抵消。两模块分别位于 [#9987](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/9987)、[#9985](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/9985) 合并批次；标的是平台记录的模块结果，未本地验算 axiom 闭包。

[Aquila, 2026-12-10, Theorem A 与 §§9–10](https://hexagonmath.org/pdf/2612.00985v1#page=1) 对每个偶 \(N\)、固定 \(\theta<1\)、平方自由 \(k\le N^\theta\) 及 \((k,N)=1\)，估计 \(\mu(N-p)\) 或 \(\lambda(N-p)\) 在 \(p\equiv N\pmod k\) 和指定小模余类的最大前缀和；所声称的对数节省指数 \(c<1/10\)，或附加仿射输入时 \(c<1/2\)。它依 QRH 和文中 H2′、部分情形额外仿射行列式条件，不能仅从 GRH 导入。原粗筛推论阈值是 \(\exp((\log N)^t)\)，不是 \(N^{1/5}\)，且奇素因子总数可以为 3、5 等。对一个多项式 dyad 的 \(O(N/\log^c N)\) 量级也弱于 \(H_N\asymp N/\log^2N\)。论文 §10 的 forcing 桥更要求 Hypothesis 2 的 (P1) 样条数值、(P2) 因子分布与 (P3) hinge 局部化，及真实行 \(\limsup B_N<0.000585062\)；这些是额外假设，论文自己说明这只是测量单点缺口，不是关闭途径。

## 新近合并的 Chen 工具与量词

查询时 2026-12-12 主仓先读 \(\texttt{ab7fc10b652b5476e4de631692169507fb73f048}\)，随后 `git ls-remote` 报 main 前移至 [9785123f2f6b123b636d2fb719e764574d4af44c](https://github.com/CGandGameEngineLearner/goldbach-proofs/tree/9785123f2f6b123b636d2fb719e764574d4af44c)；后者不是已完整差异审计的快照。相关代码均固定上一个已读 SHA，平台 CI 记录与重新执行分开。

[PR #10072](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/10072) 12 月 12 日合入的 [PortPointwiseChenSwitch](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/ab7fc10b652b5476e4de631692169507fb73f048/lean/Conjectures/Goldbach/PortPointwiseChenSwitch.lean#L7) 是单整数权不等式：任意 \(m>0,1\le y\)，若其素因子均 \(>z\) 且 \(m<y^3\)，取中因子 \(z<q\le y\) 和平方因子惩罚定义 `coeff`，则 `coeff` 不超过平方自由、至多两个不同素因子的指示函数加上符合 \(m=qrs,\ z<q\le y<r,s,\ r\ne s\) 的三素数指示的一半。它是可在每个 \(m=N-p\) 上求和的筛切换**代数件**；要推出真实筛质量，仍需相同窗口的正加权主项、三素数上界、平方边界及点态分布。

同批相关的 [PortConcreteChenPrimeDeduction，#10070](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/ab7fc10b652b5476e4de631692169507fb73f048/lean/Conjectures/Goldbach/PortConcreteChenPrimeDeduction.lean#L18) 对 \(1\le z<y\)、\(N\le e^b<zy^3\)，在 \(p<N,(p,N)=1\) 上用 \(\log p(1-p/N)\) 或再乘 \(p/N\) 的非负权，界定带平方惩罚的筛系数和减去明确三素数项，不超过素数或两个不同素数乘积补项的加权和。这仍未提供该左侧正下界，且 \(P_2\) 包含两个素数的乘积，不能称为 Goldbach。另 [#10061](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/10061) 的元数据明确部分有限 Chen 范围有两段空缺；[#10071](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/10071) 的全域 handoff 保留 \(4\cdot10^{18}\) 以内的二元 Goldbach 有限验证前提。

[RoughSemiprimeNextSixBands，#9989](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/ab7fc10b652b5476e4de631692169507fb73f048/lean/Conjectures/Goldbach/RoughSemiprimeNextSixBands.lean#L1) 对每个 \(j=204,\ldots,209\)，存在阈值，使所有其后的偶 \(N\) 中，\(C_N\) 里满足 \(N-p=qr\)、\(q\le r\)、\(N^j<q^{1000}\le N^{j+1}\) 的数量至多 \(0.039|C_N|\)。这是**每个带各自**的上界，六个带相加最多由此得 \(0.234|C_N|\)，不是六带合计 0.039。其证明调用三个导入结果；其中 [Dep002](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/ab7fc10b652b5476e4de631692169507fb73f048/lean/Conjectures/Goldbach/RoughFifthSemiprimeFirstBand201/Dep002.lean#L1895) 使用 `GrhProgressionError` 和 Dirichlet 零线接口，且其统一上界量词把 \(e,b,\sigma\) 放在 \(X_0\) 之后；必须核查这一强统一性和依赖忠实度，不把它当作已独立验收的无条件经典筛。六个短带只覆盖 \(\log_N q\in(.204,.210]\)，余下半素数带和三素数仍未付款。

## 消费者 2：二次权是否能改善精确指数

[Wang–Zhu–Song, arXiv:2612.04863v1, Theorem 1.1、§§3–7](https://arxiv.org/html/2612.04863v1#S1)，2026-12-03：作者声称对于每个充分大偶 \(N\)，\(D_{1,2}>1.98819H_N\)，及 \(D_{.745928}>H_N/400000\)；因子条件是 \(r=1\) 或素数、\(r\le q^{.745928}\)，故得到 \(G(1.745928)\)。主要新工具是将 \(\binom{v_2}{2}\) 加入 Chen 权，\(v_2\) 计素因子指数在 \([31/200,25/128)=[.155,.1953125)\) 的项，并用四标记 Buchstab 赔付高秩项，作者数值 \(L>5.20025515, J<.473563690, K=6.78273257\)。这是有明确数值的可测试权形，但当前两项下界均弱于已有项目数值，且是对相同物理计数的不同下界，**不能相加**。

更关键：在中央五次根粗集上所有素因子都 \(>N^{.2}\)，所以论文此 \(v_2=0\)，二次奖励恒为零；它不能直接改善消费者 1 的阻尼粗窗。若尝试消费者 2，应回到 Guo 权的真实 \(\log_N\) 标签格，先求二次标记在 \(P_2\) 与高秩项各自的逐项改变量；同一格重新选择成本，只在原成本与新成本中取小，重算四标记的分布条件和非负性，并验证新余量比原 \(1.4\cdot10^{-7}H_N\) 大。未做该重新积分，不预报指数提升。该稿称相对既有分析结果完成 Lean 验证，本次未检验所有公理及输入是否被忠实接入。

## 其他近源和失配

[Aquila 2026-12-11 Thm 2、Prop 1](https://hexagonmath.org/pdf/2612.01170v1#page=2) 声称逐偶 \(N\)、\(.915\le u\le1\)、\(Y=N^u\)、\(I\subset[Y/4,3Y/4]\)、\(|I|\ge Y^{.99999}\)，以及原文限制的小模剩余类上，有正比例的 \(p\in I\)，使 \(N-p\) 平方自由、\(\Omega\le2\)、\(P^-\ge N^{.093}\)。可取 \(u=1,I=(N/3,2N/3),q=1\)，但因子门槛 .093 低于 .2，也不能证明补数为素数。Prop 1 的 \(.513\) 筛水平只适用于其具体下筛和标记上筛权、选定的模数范围和均匀性，不能替换为任意 \(\mu\) 权或五次根粗支撑；尚未对非常窄的指数余量做独立审计。

[Gou–Wang–Xu, arXiv:2611.18825v1](https://arxiv.org/html/2611.18825v1#S1.SS2) 的逐偶 \(N\) Goldbach 主项依 Dirichlet GRH **和**独立的 Dirichlet 2/2 比率猜想幂节省；[Li–Liu 2026-12-10](https://hexagonmath.org/2612.01076v1) 需 GRH 加谱假设 S；都不是 GRH 单独结论。例外集与平均均方结论不排除单独漏掉的 \(N\)。

## 检索记录与缺口

检索 GitHub 主仓及 PR 的 `chen`, `rough`, `damped`, `moebius`, `dyadic`, `1.699`；arXiv `Goldbach Chen` 按新提交排序及 Guo、Wang 的固定版本；Hexagon 真实补项、粗筛及谱条件原文；复用本地馆藏 Iwaniec 1980、Pan 1980/1982、Ng 1984 与 Bredikhin–Yakovleva 1975 的 [精确页码笔记](../../dual-v2-20261211-r2/C/library/evidence.zh.md)。Zenodo 的 [24925633](https://zenodo.org/records/24925633) 本次访问失败，未核其全文；Hexagon 2612.01320 原链接亦不可访问，编号可能与其他索引系统重复，不能把检索结果误当所需 Goldbach 稿。作者谱线与新近 PR、未索引修正、所有非英语旧文及平台实时裁决未穷尽；没有查询或修改账号，没有提交、发帖或运行 Lean。
