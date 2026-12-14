# R88 · 三份公开材料与可实代部分（文献席）

先看 [R88d 新组合](compensated-shadow.md)，再看 [工具增量账](../../round86/literature/shared-tool-trials-3.tsv)。以下是只读源码/原稿抽核，不是运行 Lean，也不是独立重证整份上游。

## 1. gewure/parity 的两个不同结论

[固定 master 提交](https://github.com/gewure/parity/tree/96361ccb4daa96da4f054193d67df91a2519cb7a)，核自 git ls-remote；冻结副本与远端 SHA 一致。

1. [twin-shadow 探索稿](https://github.com/gewure/parity/blob/96361ccb4daa96da4f054193d67df91a2519cb7a/research/explore/twin-shadow/note.md#L9-L46) 给**抽象序列**的奇模 \(1/\phi(d)\) 密度。\(3\mid n\) 时 \(n+2\) 未必合成，局部密度是 \(1/2\)，非 \(1/3\)。[TwinShadow.lean:14–22](https://github.com/gewure/parity/blob/96361ccb4daa96da4f054193d67df91a2519cb7a/research/lean/Parity/Parity/TwinShadow.lean#L14-L22)，blob c82cc18f，仅有 **Parity.twin_density_ratio**：实数 p 不等于 0,1,2，化简一个有理式。证明用 field_simp 和 ring，既没有真正的 P，也没有全局估计。其余层级差异及可补性见 R88d §1 表。
2. [2612.01296v1 Theorem A′、Proposition B，第5页](https://hexagonmath.org/pdf/2612.01296v1#page=5)，对应 [main.tex:246–372](https://github.com/gewure/parity/blob/96361ccb4daa96da4f054193d67df91a2519cb7a/research/paper-joint-barrier/main.tex#L246-L372)，blob ba72eb42。这里是**平坦** \(1/d\)；A′ 是构造反例，B 用全部普通水平与一个固定幂的有号水平推出素数主项。A′ 原稿为单个序列，给 \(x^{1/(7\log\log x)}\)；R88d 以单个 dyad 提高检测分辨至 \(Z=X^{1/(3\log\log X)}\)，不能把两种量词的数字径直排序。
3. [TwoScale.lean:38–75](https://github.com/gewure/parity/blob/96361ccb4daa96da4f054193d67df91a2519cb7a/research/lean/Parity/Parity/TwoScale.lean#L38-L75)，blob 7bfe5597。代 \(y_1=\lfloor Y\rfloor,y_2=\lfloor Z\rfloor,\alpha=c\)。**Parity.twoScale_bounds** 用 \(0\le\alpha\le1\) 给 [0,2]；**Parity.twoScale_prime** 对所有 \(p>y_1\) 素数为 0；**Parity.twoScale_sign_sum** 对 \(y_2\le y_1\) 展开 Liouville 和。[行153–221](https://github.com/gewure/parity/blob/96361ccb4daa96da4f054193d67df91a2519cb7a/research/lean/Parity/Parity/TwoScale.lean#L153-L221)：**Parity.twoScale_moebius_sum** 在 186 行实调 **Parity.moebius_mul_liouville**，后者给 \(\mu\lambda=\mu^2\)；**Parity.twoScale_eq_one_of_small_prime_dvd** 对 \(n\ne0,q\mid n\) 素数 \(q\le y_2\) 给 1。以上恒等式没有 \(W(n+h)\)、真素轴或误差。R88d §3 自证带 W 的版本，并用真 q 作为输入核验大型素商。原稿 [497–510 行](https://github.com/gewure/parity/blob/96361ccb4daa96da4f054193d67df91a2519cb7a/research/paper-joint-barrier/main.tex#L497-L510) 明示基本筛引理和 PNT 不在其这些形式化结果内。
4. **真轴可直接试的一步**：R88d §4 对 \(h=\pm2,\delta=1/4,u=200,r_0=6\)，取 [LD2 (5)](../../round86/long-divisors/rough.md) 的上权，所用 \(d\le X^{(4r_0+4)/u}=X^{.14}\)。对 \(\sum J_{X^{.005}}(n)\mu(n)P(n+h)\)，替换成这些短模上的同一有号量，总误差上限
\(200e^{-\gamma} b_6/(1-b_6)<6.6\cdot10^{-9}\) 个 H，由 \(b_6<5.8\cdot10^{-11}\) 即得。**被替换后的和仍未估**。把小替换价再加给原来正项会重复记账。只知不带 \(\mu\) 的 BV，不能购买这个残差。若只知全域一个模 \(d=1\) 的符号消去，R88d 表也通过它。

## 2. Pintz 的移动偶位

[2612.01708v1，第1页 Theorem A/B](https://hexagonmath.org/pdf/2612.01708v1#page=1)，对照 [main.tex:49–61](https://github.com/gewure/parity/blob/96361ccb4daa96da4f054193d67df91a2519cb7a/research/paper-pintz-maynard/main.tex#L49-L61)，blob 0beee9d0。A 是**存在某一个**偶 \(0<|d|\le12\)，对无穷多素 p 有 \(\lambda(p+d)=-1\)；不是对任意给定偶 d，也不是随每个 p 可直接指定的 +2。正 d 版界 14。A′ 是 \(\{\pm2,\pm4,-8\}\) 中之一或极限小间距 \(\le12\) 的二选一，非无条件间距 12。B 强化因子下界，但为某个 \(0<|d|\le16\) 与某个有界奇数 b，非指定 b=1。即使 d=2，\(p=103,p+2=105=3\cdot5\cdot7\) 说明负号本身不是真素性。它不是对 B 的渐近反例。

[PintzMaynard.lean:249–274](https://github.com/gewure/parity/blob/96361ccb4daa96da4f054193d67df91a2519cb7a/research/lean/Parity/Parity/PintzMaynard.lean#L249-L274)，blob 37c9c15d。**Parity.theoremA_of_weightedPositive** 实调 **Parity.hyp_of_weightedPositive** 和 **Parity.theoremA_of_hyp**，后者 [76–78 行](https://github.com/gewure/parity/blob/96361ccb4daa96da4f054193d67df91a2519cb7a/research/lean/Parity/Parity/PintzMaynard.lean#L76-L78) 调 **Parity.exists_shift_of_hyp**。正式前提 **Parity.hyp_weightedPositive** 对 \(H=\{0,2,6,8,12\}, r=4\) 是任给 \(N_0\) 存在 \(N\ge N_0\) 和非负 w 使 \(\sum_{N<n\le2N}w(n)\,\mathtt{pmF}(H,r,n)>0\)。**不是**这里已经形式化了解析正性。固定差拉回的布尔主项障碍已经单独试过，见 [R77 第3项](../../round77/lead/replacement.zh.md)。

## 3. Du：新原稿与较新研究分支分算

[2612.01583v1，第1页 Theorem 1.1](https://hexagonmath.org/pdf/2612.01583v1#page=1)：任意固定 2 幂 q 和非零固定多项式 h，在每个次数 n 的**真首一不可约** \(P\in\mathcal I_n\) 上，\(f=\mu,\lambda\) 的 \(f(P+h)\) 平均 \(O_{q,h}((\log n)^2/(n\log\log n))\)。因 \(\#\mathcal I_n\sim q^n/n\)，未归一化误差相对于 \(q^n/n^2\) 是 \(O((\log n)^2/\log\log n)\)，**所给界不能证明低于这条线**。[第2页 Thm 1.3](https://hexagonmath.org/pdf/2612.01583v1#page=2) 要 \(z\to\infty,z=o(n)\)，筛去 \(\deg Q\le z,Q\nmid h,|Q|\ge4\)；\(q=2\) 时除非 \(T(T+1)\mid h\)，不能当完整小因子筛。固定 \(z=.161n\) 不满足条件。[第4页 Thm 1.4](https://hexagonmath.org/pdf/2612.01583v1#page=4) 要 \(N=A+B,B\ge1,N-3B\ge\lfloor\sqrt N\rfloor\)，独立有界权，\(0\ne h,\deg h<N\) 或 \(\deg h=N+1\)，归一化上界 \(q^{-B/2}+q^{-c(q)(N-3B)}\)。\(A=B\) 已不在范围，\(.161N\) 小轴虽可能在范围，符号来自特征2导数平方和三次字符，不是整数上的真素判定。

对照 [ce6f5696 Part62BinaryPrimeShift.lean:24–90](https://github.com/429349613/fq-char2-superpoly-chowla/blob/ce6f569690eebd76a43709d0699058fd60fcdf6a/lean/SuperPolyChar2/Part62BinaryPrimeShift.lean#L24-L90)，已本地读取该提交源码。**SuperPolyChar2.Part62.mobius_liouville_binary_prime_shift** 调 **binary_signed_rate**，其由 **binary_prime_bound** 经 **balanced_prime_bound**、**rough_center_bound**、**screened_cross_bound** 等组装。此处只为 \(\mathbf F_2,h=T^2+T\)；共同常数在选 \(\mu\) 或 \(\lambda\) 前固定。平均 \(O((\log n)^{15}/n^2)\)，总和相对 \(2^n/n^2\) 为 \(O((\log n)^{15}/n)=o(1)\)。**参数更窄，精度更高，靶量仍为全域有号平均而非素对数**。在特征 2 直接写整数 +2 会成为零位移；\(T^2+T\) 不是它的逐项同态像。完整分支与常量审查见 [R82](../../round82/lead/du-research-branches.md#3-未发标签的-part62无外置假设确实低一阶)。

## 4. 原始 PDF 存档指纹

|版本|页数|本次下载 SHA-256|
|---|---:|---|
|2612.01296v1|9|7dd7c26a5b3824d21f5a975d574915ad5ce45183e0952771075e528791f26c46|
|2612.01708v1|7|59bd1ec2a3bebdadfa80a6a4faddaa77ec2cc5a631895b647107a876147395ae|
|2612.01583v1|30|59442f7b575f0cf3480fab7f8dd1ef712991ebeb03351e2d2b448b3e233c80cd|

分析只涉及上述具体定理和转用，未声称对所有上游证明逐行审完。
