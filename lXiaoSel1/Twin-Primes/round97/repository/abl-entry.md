# R97r-Y · 新入库 ABL：过半级的真素有号合计，接不上原近根号余商门

**结论：PARTIAL / 停。** 本轮深查一个真接口：Assing–Blomer–Li 的固定类有号 AP 求和。它不是只给有限恒等式，素轴和 \(H=\mathfrak S_2X/(\log X)^2\) 的误差尺度确实匹配；**首先不匹配的是在每个真实素数 \(z=n+h\) 上仍须读取 \((z-h)/q\) 的精确因子阶和粗支撑**。不改 R97ℓ 的权，不把原样本放松所得的好误差扣回原账，也不新增 B55 一类投影。

## 1. 源与实际调用

- [社区 PR #10613](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/10613)，公开记录合并于 2026-12-13 11:32:52 UTC；本次取合并树 `5879caf506b1a95698e529f04325f698f4855b5e`，原证明头 `463b828a12eec9a969ac6ea80fbb0d7e6f6ed9b1`。以下为静态原源码与实际调用审查、另读论文；没有重跑 Lean 或作传递公理审计。
- 最有用的不是最终 \(\tau\) 卡，而是 [APEndLimit:59–81](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/5879caf506b1a95698e529f04325f698f4855b5e/lean/Conjectures/Goldbach/AssingBlomerLi2021UniformTitchmarshDivisorAsymptotic/APEndLimit.lean#L59-L81) 的 `TDAP.settle`（blob `8da872fef4be60091bf6004c0926cd7216eb21c0`）。它的唯一证明参数是 `ProjectedBound`，**在** [TDEstimates:92–151](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/5879caf506b1a95698e529f04325f698f4855b5e/lean/Conjectures/Goldbach/AssingBlomerLi2021UniformTitchmarshDivisorAsymptotic/TDEstimates.lean#L92-L151) 确实以 `TDAP.settle TDAP.Mesh.projected_bound` 实传，不是未解假设；同文件 124–151 取区间端点差。[APMeshJoin:20–31](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/5879caf506b1a95698e529f04325f698f4855b5e/lean/Conjectures/Goldbach/AssingBlomerLi2021UniformTitchmarshDivisorAsymptotic/APMeshJoin.lean#L20-L31)（blob `6ea4205df5efb905395cd4112e533d74033f13f3`）以 `sharp_of_smooth smooth` 结案；`smooth` 调 `tri_pay (tri_ker (tri_piece (tri_log tri_raw)))`、`bi_pay`、`edge`、`von_of_boxes all_boxes`、`medium`、`large`。[APMeshSharp:134–169](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/5879caf506b1a95698e529f04325f698f4855b5e/lean/Conjectures/Goldbach/AssingBlomerLi2021UniformTitchmarshDivisorAsymptotic/APMeshSharp.lean#L134-L169) 将 taper 和去共因子的代价还给 `projected`；[APNearSum:10–21](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/5879caf506b1a95698e529f04325f698f4855b5e/lean/Conjectures/Goldbach/AssingBlomerLi2021UniformTitchmarshDivisorAsymptotic/APNearSum.lean#L10-L21) 定义 `ProjectedBound` 为**完整过滤模数和**。
- 最终 `Conjectures.Goldbach.AssingBlomerLi2021UniformTitchmarshDivisorAsymptotic` [主文件 12–52、63–66](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/5879caf506b1a95698e529f04325f698f4855b5e/lean/Conjectures/Goldbach/AssingBlomerLi2021UniformTitchmarshDivisorAsymptotic.lean#L12-L66) 通过 `TDiv.constants` 与 `TDiv.both` 返回普通 \(\Lambda(z)\tau(z-a)\)（\(a\in\mathbb N,\,1\le a\le X/2\)）及反射 \(\Lambda(z)\tau(N-z)\) 两个公式。[TDLimit:42–49](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/5879caf506b1a95698e529f04325f698f4855b5e/lean/Conjectures/Goldbach/AssingBlomerLi2021UniformTitchmarshDivisorAsymptotic/TDLimit.lean#L42-L49) 的 `integrated` 才调 `rect_bound` 等账。反射 \(N-z\) 不是 \(z+2\)；两符号应分别用有号 \(a\in\mathbb Z\) 的 `settle`。
- 原著 [arXiv:2005.13915v1 pp.3–4, Theorem 2.1](https://arxiv.org/pdf/2005.13915v1#page=3)，[刊本 Adv. Math. 393 (2021), 108076](https://doi.org/10.1016/j.aim.2021.108076)，给 \(\sum_{q\le Q,\ q\equiv c_0(c),\ (q,a_1a_2)=1}\) 的有号误差 \(O_{C,A}(x(\log x)^{-A})\)。无条件 \(Q\le x^{1/2+\delta},\ |a_1|\le x^{1+\delta},\ |a_2|\le x^\delta,\ c,d\le(\log x)^C,\ d\mid c^\infty,\ (c_0,c)=(d_0,d)=1\)，素轴 \(z\equiv a_1\overline{a_2}\pmod q,\ z\equiv d_0\pmod d\)；正文 pp.3–4 另列 GRH 扩张，勿混。Lean `settle` 与其**共同**的直接代入是 \(a_2=1,d=1\)：Lean 自己给固定 \(\delta=10^{-10}\) 及 \(c\le x^\delta\) 的这条单分式情形（[APEndLimit:8–10](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/5879caf506b1a95698e529f04325f698f4855b5e/lean/Conjectures/Goldbach/AssingBlomerLi2021UniformTitchmarshDivisorAsymptotic/APEndLimit.lean#L8-L10)、[APEndLimit:59–81](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/5879caf506b1a95698e529f04325f698f4855b5e/lean/Conjectures/Goldbach/AssingBlomerLi2021UniformTitchmarshDivisorAsymptotic/APEndLimit.lean#L59-L81)），不把 Lean 的 \(c\) 区间说成原文无条件的完整分式版。

## 2. 确实可付的同轴小代入

固定 \(h=+2\) 或 \(h=-2\)，令 \(y=X+h,\ x=T\in(y,2X+h]\)，\(a=h,c=2,c_0=1\)，取 \(Q_1=\sqrt X,\ Q_2=1.01\sqrt X\) 并按 `settle` 向下取整。对充分大 \(X\)，各端点满足 \(Q_2\le T^{1/2+10^{-10}}\)，\(|a|=2\le T^{1+10^{-10}}\)，\(c=2\le T^{10^{-10}}\) 且 \((1,2)=1\)；模数皆为奇数。论文取 \(a_1=h,a_2=1,c=2,c_0=1,d=1,d_0=1\) 也可，区间差取两次前缀。原样本对应 \(z\equiv h\pmod q\)；在真素上 \(z>q\) 因而素轴单位条件自动成立。

对任意 \(A>0\)，上述和在全部共同端点 \(T\) 上，\(\Lambda(z)\) 尺度误差 \(O_A(XL^{-A})\)，\(L=\log X\)。去 \(j\ge2\) 的素幂 \(z=p^j\)：一枚 \(z\) 的命中模数至多 \(\tau(z-h)=X^{o(1)}\)，主项绝对和至多 \(\sum_{q\le Q_2}1/\phi(q)\ll L^{O(1)}\)，故总耗 \(X^{1/2+o(1)}\)。再对统一的 \(1/\log z\) 分部求和，得到两方向**分别**的
\[
 \sum_{\substack{q\in[\lfloor Q_1\rfloor,\lfloor Q_2\rfloor]\\q\ {\rm odd}}}
 \left(\#\{X+h<z\le2X+h:\ z\in\mathbb P,\ z\equiv h\pmod q\}
       -\frac{\#\{X+h<z\le2X+h:\ z\in\mathbb P\}}{\phi(q)}\right)
 \ll_A XL^{-A-1}+X^{1/2+o(1)} .
\]
取 \(A>1\) 即 \(o(H)\)。可在常数个模区间间改符号后合并；这**不**是允许任意逐模权的 TV，也不是固定模内允许任意逐素数权。本例只核正面接口，不把这片已知的无条件有号 AP 账作 R97 新收益。

## 3. 原权逐项代入，首个失败点

用 [R97ℓ §1–2](../lead/annulus.md) 的固定阶 \(k\) 和原真 \(\mathcal D_k\)。一条原标记 \(t=\prod_{i\in S}p_i\mid n\)，\(u=1/2-\log_n t>0\)，平方半径仍是 \(u/4\)。展开原平方，两子除数 \(d,e\mid n/t\) 以 \(\mu(d)\mu(e)\) 配权，且非零必须 \(d,e<n^{u/4}\)。令 \(j=[d,e]\)、\(q=tj\)，逐项得到
\[
        q\mid z-h,\quad q\le n^{1/2-u/2},\qquad
        v=(z-h)/q.
\]
这是真门内的精确关系，没签独立性。原阶窗 \(w=\log(1/(2u))\le16k/5\)，因此 \(u\ge\tfrac12e^{-16k/5}\)，在先固定 \(k\) 的极限，模数上界甚至有固定半级余。对每个已确定的 \(t,d,e\)，仍要检查
\[
 \mu^2(qv)=1,\quad k+2\le\Omega(q)+\Omega(v)\le80k,\quad
 P^-(qv)>(qv)^{e^{-14k}},
\]
以及原 \(b(x|_t)\)、窗端和两个以 \(\log_{qv}\) 归一的斜坡。若先冻结连续坐标和端点，即使赠送任意 \(q\)-系数，**剩下的 \(v\) 测试仍留在真素 \(z\) 的内和**。对应源码 [APDefs:28–34](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/5879caf506b1a95698e529f04325f698f4855b5e/lean/Conjectures/Goldbach/AssingBlomerLi2021UniformTitchmarshDivisorAsymptotic/APDefs.lean#L28-L34) 与 [APNearSum:10–21](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/5879caf506b1a95698e529f04325f698f4855b5e/lean/Conjectures/Goldbach/AssingBlomerLi2021UniformTitchmarshDivisorAsymptotic/APNearSum.lean#L10-L21) 的 `original`、`projected` 都只有内权 \(\Lambda(z)\)，q 外只许可区间、共素性和固定单位余类。对 \(v\) 写精确 \(\Omega\) 或按所有未见因子 Möbius 展开会要求更长交模；定理本身不提供这种扩张。分部只处理连续端点或受控总变差，不能把这条逐点算术门当成光滑函数。

看似可插核的 `von_of_boxes` 并非例外：[APMeshHB:199–206](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/5879caf506b1a95698e529f04325f698f4855b5e/lean/Conjectures/Goldbach/AssingBlomerLi2021UniformTitchmarshDivisorAsymptotic/APMeshHB.lean#L199-L206) 对一般 \(K\) **须传入** `EdgePay x K` 与 `RectPay x D K`；[APMeshCore:11–15](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/5879caf506b1a95698e529f04325f698f4855b5e/lean/Conjectures/Goldbach/AssingBlomerLi2021UniformTitchmarshDivisorAsymptotic/APMeshCore.lean#L11-L15) 的 `SmoothPay` 只填指定的平滑 `kernel`，[APMeshJoin:20–31](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/5879caf506b1a95698e529f04325f698f4855b5e/lean/Conjectures/Goldbach/AssingBlomerLi2021UniformTitchmarshDivisorAsymptotic/APMeshJoin.lean#L20-L31) 20–29 实际证明的也只是那组支付。若换 \(K(z)\) 为原带 \(v\) 门的核，首先就缺这两个支付，不能靠 HB 展开本身。原论文 [Prop. 4.1–4.2](https://arxiv.org/pdf/2005.13915v1#page=13) 的任意系数是 \(z=mn\) 的两条分离轴 \(\alpha_m\beta_n\)，外 \(q\) 按预定区间/类（4.2 是平滑 cutoff），\(N\le x^{1/4+\eta}\)。它不是任意联合系数 \(\alpha_m\beta_n F((mn-h)/q)\)；把真素 z 自身放进 \(mn=z\) 只能有一腿 1，也不是这里可自由选择的双线性块。论文 [Theorem 2.2](https://arxiv.org/pdf/2005.13915v1#page=4) 的 \(\chi_1*\chi_2\) 只放周期因子，不会读出这个原秩门或其原符号。

远项 [R97r-X (3)](far-fourier.md#2-真单位中心两个边际与最高交叉精确分离) 不再另做：真实最高本原导子 \(D=gpqr\asymp X^{.72+o(1)}\) 已超 `settle` 的明示上端；即使暂送模数范围，原逐素余门仍缺。[APCrossEntryBound:11–24](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/5879caf506b1a95698e529f04325f698f4855b5e/lean/Conjectures/Goldbach/AssingBlomerLi2021UniformTitchmarshDivisorAsymptotic/APCrossEntryBound.lean#L11-L24) 的 `cross_bound` 是特定 Kloosterman 核 \(K(R,l,\sigma n,c)\) × 光滑 profile，并假定左矩 \(\operatorname{Re}\,\mathrm{left}\le B\)；任意 \(b(n)\) 指该核上的时刻系数，不是把真 \(P(z)w(z-h)\) 和三个高导子私轴直接放进去。没有新入账的远频带。

**这一轮的停止线：** 新入库工具可忠实处理同一 \(n+h\) 真素、整区间模误差的有号合计；不能处理保留原余商因子信息的合计。R97ℓ 原平方一阶符号未付，R97r-X 高阶矩未付。这个判断只针对所钉接口，不推断所有文献都不可能。
