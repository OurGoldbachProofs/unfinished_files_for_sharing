# R78 · Du 异号双线性型：窗口、真粗层、固定移位三件不同的事

[原稿 v1，2026-12-13](https://hexagonmath.org/pdf/2612.01583v1) SHA-256 59442f7b575f0cf3480fab7f8dd1ef712991ebeb03351e2d2b448b3e233c80cd。
[Lean 树 v0.8.1-extensions](https://github.com/429349613/fq-char2-superpoly-chowla/tree/21f9b7e827229ff938414662d97f7f09ed7caec0/lean/SuperPolyChar2)，以下 .lean 位置相对该链接。Git 树未截断，1,004 个文件、904 个 .lean；下载源 ZIP 后在内存中对树逐 blob 核 Git SHA-1。静态审目标声明与直接调用，不运行上游代码、Lake、Lean 或核验器。未全审依赖库，不能把未见显式假设说成独立形式化验讫。

## 1. 可直接定位的 Type II 估计

论文 p.4 Thm 1.4 对每个固定有限特征二域 K、q=|K|，对每个 f∈{μ,λ} 存在 c>0，对所有充分大 N、一切 A+B=N，B≥1，g=N−3B≥⌊√N⌋，一切 0≠h、deg h<N 或 deg h=N+1，一切独立复系数 |α(a)|,|β(b)|≤1，
\[
  |\mathbb E_{\deg a=A,\,\deg b=B}^{\rm monic}\alpha(a)\beta(b)f(ab+h)|
      \le q^{-B/2}+q^{-cg}.
\]
精确整数端为 B≤⌊(N−⌊√N⌋)/3⌋，不是筛深 z。两个指数 c 可向小取共同值。真素 a,b 的指标允许作权；一般依赖两者的联权不属于这一条。尤其 α,β 分别取首一不可约指标、B,N−3B 都是 N 的固定正比时，除以 I_A I_B/q^N ≍1/(AB)，仍有幂省的 **符号平均**，不是 ab+h 不可约的计数。

* Part40dMovingBilinearClosure.lean:22–24 定义 SuperPolyChar2.Part40d.weightedShift，正是上述两个平均。Part45ahThirdEndpoints.lean:9,19–23 定义 SuperPolyChar2.Part45ah.GapThird；:158–162 的 field_mobius_gap、field_liouville_gap（同命名空间）类型只需 [Field K] [Fintype K] [CharP K 2]，无外置分析估计。:11–15,150–155 别有固定 ε 版 FieldThird，勿混。
* 两条 proof body 实传 scaleDegree 不变性、Part44x.field_{mobius,liouville}_quarter (ε=1/36) 及 Part45af.wide_{mobius,liouville} 给 gap_third_of_wide (:26–61)，在 2N≤9B 与反面拼接。Part44xFieldQuarter.lean:38–45 取 Part42u.field_mobius / Part42aa.narrow_liouville 及 Part44v.retained_wide_*；Part45afClassDecay.lean:148–185 调 lift_core 与 Part45ab.primitive_*_class (Part45abPrimitiveDecay.lean:154,171 起)，其中 μ 端 :164–167 为 from_signed、Part45aa.mobius_all_pairs、Part45ae.mobius_error_bound。此处不是仅凭 import 推断。
* AxiomsCheck.lean:366–367,1521–1524 是打印指令，非结果。lean/lakefile.toml:11–20 固定 mathlib fc4f59e577feb1a4956671bc04ac18aaaf8cd842、Char2Chowla 14025b636c5397ba9719350473e1b0e2361b17de。对本库 .lean 静态筛选未见明显新增 axiom、sorry 证明；并不因此担保所有分支无条件。

## 2. 两种不同的粗层量词

1. **固定 h、亚线性筛深。** p.1 Thm 1.1 在全部 I_n 个真素 P 上的有号均值 O((log n)²/(n loglog n))，绝对误差仍大于 2^n/n² 的素对预测尺度。p.2 Thm 1.3 对每一 z→∞，z=o(n)，在 Q∤h、|Q|≥4、deg Q≤z 的 Q 均不整除 P+h 条件下，余量约 I_n V_h(z)≍I_n/z，μ 和 λ 条件均值均趋零。q=2,h=T(T+1) 时两个线性因子已自动排除；因此这一特例确是真粗层。Remark 1.1 明言不是素对结论。若是 min deg P_i>n/3，因次数之和 n 则 Ω(P+h)≤2，λ=-1 才等价于不可约；z=o(n) 不给它。亚线性层即便有趋零误差也不能用来外推此时的主项。
2. **线性筛深、移位依概率。** Part53GeneralPooledLimit.lean:322 的 strictCut(u,n)=⌊n/u⌋+1；Part53GeneralBoxNormalization.lean:17–25 的 shiftedProfile 在 P∈I_n 上逐个对 P+h 施加严格粗度并加权。ExtensionRough.lean:23–25,212–240 中 SuperPolyChar2.ExtensionRough.strict_profile_limit 调 quotient_limit、finite_limit 与 infinite_relative；strict_unsigned_limit、strict_moebius_limit、strict_liouville_limit 对固定 u>1，除以 𝔖(h)2^n/n² 后分别趋 uω(u)、−ρ(u−1)、−ρ(u−1)。但 Concentrates 是 **全体可容非零 h 中偏离固定 ε 者占比趋零**；Part53InfiniteSingular.lean:159 去零，域为 deg h<n 且 T(T+1)|h。给定 h=T²+T 每阶只占 1/(2^{n−2}−1)，可逐阶落入例外集。特别 1<u≤2 粗层已限于不可约，仍只得几乎所有 h，不是固定 h。
3. [OurGoldbachProofs/anon-manuscript 17，Theorem C](https://github.com/OurGoldbachProofs/anon-manuscript/blob/66d7489e5d813a3902999a437c9fa6b7950aa173/17-small-q-fq-twin-primes-and-goldbach/paper/main.tex#L1534-L1538) 同样不够：n/2<m≤n 时异常 admissible targets O(n³ 2^{3n/2−m})，m=n 降为 O(n³2^{n/2})，远非 <1。[Conn 2612.01091v1](https://hexagonmath.org/pdf/2612.01091v1) 固定非零 h 真素对渐近须 q≥2¹⁹；[Lichtman 2612.01398v1](https://hexagonmath.org/pdf/2612.01398v1) 定理1为大奇特征域。以上均非 F₂ 固定 h 全部大次数定理，也不反证此猜想。

## 3. 转移边界

p.3 Remark 1.2 特征二恒等式 F=F₀²+TF₁²、F′=F₁² 及固定导数层上局部三次加性字符是形成真相消的输入；两个 D 次素模对次数≥2D 的整层有精确联合补全。整数没有这个导数层，也不能把普通 CRT 有端点余数的计数当成精确均值。二进制映射不保运算：T⁴+T³+1 与其加 T²+T 后都无二元根、也均不被 T²+T+1 整除，故四次都不可约；映为 25 与 31，差 6 且 25 合数。可以借的是 **提出** μ/λ(ab±2) 的独立权 Type II 命题，再用真素支持及余区间单独结算；不能把 q^{-cg} 直接代入整数。上传图中的“公认同一难度”属于评价，无等难归约。本文只区分已定位的主张。

## 4. 直接针对 T²+T 的库内固定差链：已过哪一道，哪两道还没有过

以下是同一固定版本源代码比论文 p.4 的窗口更接近原图之处，**不是** Theorem 1.4 的重述。

- Part54CStripBinaryBox.lean:10 取 shift=X²+X。Part54CActualTransition.lean:13–15 的 shiftedChen 为实际陈权 W 乘 λ。Part55ChenWeighted.lean:12–16、Part55ChenThreshold.lean:23–31,69–77,228 规定 W=lower−½∑_{p∈band(G)}upper(G,p)，band 取整度数 [⌊.098n⌋,⌊.386n⌋)，普通级 ⌊.5207n⌋；Part55OrdinaryActualTables.lean:47–61 给一组确定 support，upper 支用级扣 deg p。这里不是不带权的 μ/λ 均值。
- Part54CScheduledTransition.lean:13–23,26–35 定义 E_n=|∑_{P∈I_n}W(P+h)λ(P+h)−scheduled sieve sum| 并证 E_n≤stripMass+2·tripleMass。 [SuperPolyChar2.Part54CActualTransitionEnd.actual_chen_transition](https://github.com/429349613/fq-char2-superpoly-chowla/blob/21f9b7e827229ff938414662d97f7f09ed7caec0/lean/SuperPolyChar2/Part54CActualTransitionEnd.lean#L13-L31) 无外置分析前提，调用 weighted_zero_mode_upper (Part54CStripConcreteMain.lean:31–40)、Part54CStripErrorComplete.eventual_box_error 及 actual_transition_from_main_and_error，得 n²E_n/2^n→0。注意小的是**差值**，不是任一被减项。
- [SuperPolyChar2.Part55ThresholdOrdinaryFinal.fixed_shift_twin_at_5207](https://github.com/429349613/fq-char2-superpoly-chowla/blob/21f9b7e827229ff938414662d97f7f09ed7caec0/lean/SuperPolyChar2/Part55ThresholdOrdinaryFinal.lean#L14-L34) 需要 h≠0 且范数2的素全整除 h，以及两个**明列外部假设**。令 S_n=e^γ I_n·localSieveProduct(⌊.098n⌋,h)，见 Part55ActualSwitched.lean:20–21。第一项 ordinaryBV5207 要求对所有充分大 n，actualTables 的指定 support 上，逐 m 的 |# {P≡−h mod m}−I_n/φ(m)| 的总和 ≤ S_n/200000，见 Part52PrimeDiscrepancy.lean:13–15。第二项 sameShiftSignedLiouville 要求对所有充分大 n，∑_{P∈I_n}W(P+h)λ(P+h)≤S_n/100000（单侧）。在此二者下才推出所有充分大次数的素对数 ≥ S_n/50000 且非空。:27–29 的 profile_limits 和 actualMainMass_of_profileLimits 没有消灭这两个参数。README.md:33,37 明示障碍。#print axioms 也不会把定理普通前提报告为公理。
- 与整数工作可类比的是“有号过渡损失 / 被过渡的有号主项 / 普通级分布”分账。即使第一项误差达到 o(H)，后两道仍要独立证明。此主项与 R77 的一侧粗层有号量不是同一权。
