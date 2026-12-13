# R82 · Du 在二元固定移位上的实际终点和研究分支

2026-12-13，按题目 \(h=T^2+T\)，\(N_n=\#\{P\in\mathcal I_n:P+h\text{ 不可约}\}\)，\(\mathcal I_n\) 为 \(\mathbb F_2[T]\) 上首一 n 次不可约多项式。数的是有序起点。题意是每个充分大的 n 均有 \(N_n>0\)，不是平均、无穷子列或只需至多四因子。**新研究分支已有一个真正低于素对尺度的无权有号估计，仍没有从它推出该题。**

核验范围：[作者仓](https://github.com/429349613/fq-char2-superpoly-chowla) 的远端 HEAD、公开分支及标签，按提交读取 Lean 源声明、关键定义与调用；不运行仓内软件或 Lean，不声称完成了独立内核重建。§§2–3 的“无外置前提”指相应定理签名中无未证分析假设，不是对全部上游定理的再证明。比较 [根席发布版审页](du-v090-root-audit.md)。

## 1. 版本图和条件（复核时）

远端 `git ls-remote --symref` 见下。所有文件行号在对应提交。Lean 短文件名默认指 `lean/SuperPolyChar2/*.lean`，声明前缀 `SuperPolyChar2`。

- `research/verified-extensions-20261212` 同 v0.8.1-extensions，`21f9b7e827229ff938414662d97f7f09ed7caec0`。[Part55ThresholdOrdinaryFinal:18–29](https://github.com/429349613/fq-char2-superpoly-chowla/blob/21f9b7e827229ff938414662d97f7f09ed7caec0/lean/SuperPolyChar2/Part55ThresholdOrdinaryFinal.lean#L18-L29) 明带 `ordinaryBV5207`、`sameShiftSignedLiouville`。取实际陈氏表、真移位；条件满足才有 `scale/50000` 和非空。`profile_limits` 付的是主项，二条件仍传给 `fixed_shift_of_actual_main_mass`。[Part54CActualTransitionEnd:13–31](https://github.com/429349613/fq-char2-superpoly-chowla/blob/21f9b7e827229ff938414662d97f7f09ed7caec0/lean/SuperPolyChar2/Part54CActualTransitionEnd.lean#L13-L31) 无条件控制切换误差，不是控制减数本身。Part53 对几乎所有 h 的结论容许逐 n 漏掉这一个 h。
- HEAD → `main` = v0.9.0 解引用后 `b043e1bbab75e5b879cc5148f8a2e52795516a6a`，附注标签对象 `d9d9e0bb8a7df4e4289a313cebb1875b14f7ace2`。给了另一条归约（不是证明了 Part55 两条件）。见 §2。
- `research/part61-graph-volume` [5e99d8fbb0dda1a686acf6e9373fbe49d7cdc173](https://github.com/429349613/fq-char2-superpoly-chowla/tree/5e99d8fbb0dda1a686acf6e9373fbe49d7cdc173)。[Part59RelativeSign:38–40,84ff](https://github.com/429349613/fq-char2-superpoly-chowla/blob/5e99d8fbb0dda1a686acf6e9373fbe49d7cdc173/lean/SuperPolyChar2/Part59RelativeSign.lean#L38-L40) 需 \(q\ge16384\) 与 ProgressionBound、SignProfiles；[Part60MarkedDivisors:125–127](https://github.com/429349613/fq-char2-superpoly-chowla/blob/5e99d8fbb0dda1a686acf6e9373fbe49d7cdc173/lean/SuperPolyChar2/Part60MarkedDivisors.lean#L125-L127) 需 \(q\ge8192\) 与 LambdaProgressions、MobiusProgressions、DeepProfiles；[Part61GraphVolume:68–98](https://github.com/429349613/fq-char2-superpoly-chowla/blob/5e99d8fbb0dda1a686acf6e9373fbe49d7cdc173/lean/SuperPolyChar2/Part61GraphVolume.lean#L68-L98) 中 `fixed_quadratic_of_inputs` 经 `quadratic_data`、`graph_existence` 仍需 \(q\ge4096\) 与 ShortProgressions、HookProgressions、RationalProfiles。先不论三项是否能证，\(q=2\) 已不合。扩域中有点也不保证这个点定义在基域。
- `research/part62-binary-prime-shift` [ce6f569690eebd76a43709d0699058fd60fcdf6a](https://github.com/429349613/fq-char2-superpoly-chowla/tree/ce6f569690eebd76a43709d0699058fd60fcdf6a)，接 5e99d8f；不在本次发布标签。§3。
- `research/elliott-char2-sharp` [a0d31d5730f72a89b7f5f252ae0867c901c34ee4](https://github.com/429349613/fq-char2-superpoly-chowla/tree/a0d31d5730f72a89b7f5f252ae0867c901c34ee4) 时间更晚，但提交链是 b043e1b → cada0dd → a0d31d5，**不是** Part62 后继。所列分支未见 Part63+。§4。

## 2. 发行版中“严格”二字的数学价

[Part58WallDefs:12–29](https://github.com/429349613/fq-char2-superpoly-chowla/blob/b043e1bbab75e5b879cc5148f8a2e52795516a6a/lean/SuperPolyChar2/Part58WallDefs.lean#L12-L29) 取 \(L=\lfloor9n/20\rfloor\)、\(\mathfrak S=\mathrm{singularSeries}(h)\)；短部 \(U(F)=\sum_{a\mid F,\deg a\le L}\mu(a)(n-\deg a)\)，长部 \(\Lambda-U\)。[Part58WallQuad:11–23](https://github.com/429349613/fq-char2-superpoly-chowla/blob/b043e1bbab75e5b879cc5148f8a2e52795516a6a/lean/SuperPolyChar2/Part58WallQuad.lean#L11-L23) 的 \(T_>\) 是首一 \(ab+h=cd\)、\(\deg(ab)=\deg(cd)=n,\ \deg a,\deg c>L,\ \deg a+\deg c>n\) 上的 \(\mu(a)\mu(c)\deg b\deg d\) 总和。

- [Part58BV:129–136](https://github.com/429349613/fq-char2-superpoly-chowla/blob/b043e1bbab75e5b879cc5148f8a2e52795516a6a/lean/SuperPolyChar2/Part58BV.lean#L129-L136) `squarefree_mangoldt_bv_all` 要 \(20R\le9n\)，每个平方自由模各选一个类，非单位类主项为零。Part58CRTMixed:174–184 用 A=1、R=L 和同 h。Part58MixedIdentification:257、Part58CRTPair:171–172 分别接 `mixed_identification`、`pair_euler`，后者经 `pair_euler_of_support pair_cum_support`。Part58WallBridge:76–107 以 `mixed_main + mixed_flip_main − UU_main + Tle_small` 做 \(S+S-S+0\)。
- [Part58SingleWallReduction:22–59](https://github.com/429349613/fq-char2-superpoly-chowla/blob/b043e1bbab75e5b879cc5148f8a2e52795516a6a/lean/SuperPolyChar2/Part58SingleWallReduction.lean#L22-L59) `normalized_remainder` 调 `normalized_remainder_of_euler`，再由 `power_error_tendsto`、`Tgt_eq_quadrupleWall` 得 `twins_minus_wall`：
\[
 \frac{n^2N_n-T_>(n)}{2^n}\longrightarrow\mathfrak S .
\]
所以 \(\liminf T_>/2^n\ge-\mathfrak S\) 自动成立；**严格**大于等价于 \(\liminf n^2N_n/2^n>0\)。最后 `Part58SingleWallReduction` 通过 `twins_of_remainder` 要求这个严格条件，结论只写最终非空。反过来单凭非空不提供自然尺度正下界（抽象数列 \(N_n=2\) 即示量词差异，非实际多项式计数反例）。
- [Part58BExceptions:65–84](https://github.com/429349613/fq-char2-superpoly-chowla/blob/b043e1bbab75e5b879cc5148f8a2e52795516a6a/lean/SuperPolyChar2/Part58BExceptions.lean#L65-L84) `weighted_arithmetic_exception_screens` 以八项上界相加：square、左右 cofactor、odd、QTwo zero、QTwo powerful、small rows、dividing-left；总量 \(o(2^n)\)，非全余量。另 [Part58BExceptionOrbits:226–249](https://github.com/429349613/fq-char2-superpoly-chowla/blob/b043e1bbab75e5b879cc5148f8a2e52795516a6a/lean/SuperPolyChar2/Part58BExceptionOrbits.lean#L226-L249) `fourth_power_activity_decay` 调 `binary_activity_decay`，对整个 \(\deg a<J\) 空间，元素 \(F+M^2a^4\) 被指定素整除且命中总次数至少 s 的比例至多 \(2^{-\delta n/2}\)，需指定素总次数 \(\le kn\)、对 M 为单位且 \(\min(J,s)\ge\delta n\)。这不是已经接通最后极点冻结后的轨道，更不是好纤维上的符号抵消。清洁的 `#print axioms` 也不删除函数显式参数。

## 3. 未发标签的 Part62：无外置假设，确实低一阶

[Part62Base:18–88](https://github.com/429349613/fq-char2-superpoly-chowla/blob/ce6f569690eebd76a43709d0699058fd60fcdf6a/lean/SuperPolyChar2/Part62Base.lean#L18-L88) 硬编码 \(K=\mathbf F_2,\ h=T^2+T\)，`SignFn f` 仅 \(f=\mu\) 或 \(f=\lambda\)。[Part62BinaryPrimeShift:24–35](https://github.com/429349613/fq-char2-superpoly-chowla/blob/ce6f569690eebd76a43709d0699058fd60fcdf6a/lean/SuperPolyChar2/Part62BinaryPrimeShift.lean#L24-L35) 实际组装为：

1. `screened_cross_bound := cross_of_fixed fixed_cells`；
2. `rough_center_bound := center_of_bounds third_bound bare_bound (marked_contrast screened_cross_bound) truncation_error`；
3. `balanced_prime_bound := pair_of_center third_bound rough_center_bound`；
4. `binary_prime_bound := prime_of_outer (outer_of_third third_bound) balanced_prime_bound`。

[同文件 50–100](https://github.com/429349613/fq-char2-superpoly-chowla/blob/ce6f569690eebd76a43709d0699058fd60fcdf6a/lean/SuperPolyChar2/Part62BinaryPrimeShift.lean#L50-L100) `binary_signed_rate` 的 C 在两符号前取定；不需也没有对所有移动 h 一致。`mobius_liouville_binary_prime_shift` 与 `binary_signed_below_prime_scale` 给
\[
 A_f(n)=\frac{1}{\#\mathcal I_n}\sum_{P\in\mathcal I_n} f(P+h),\qquad
 |A_\mu|+|A_\lambda|\ll\frac{(\log n)^{15}}{n^2},\qquad n(|A_\mu|+|A_\lambda|)\to0.
\]
因 \(n\#\mathcal I_n/2^n\to1\)（Part46m2.prime_ratio_one），未归一化总和
\(O(2^n(\log n)^{15}/n^3)=o(2^n/n^2)\)，确比素对预期数量低一阶对数幂修正。**但是此总和不是素对数。** [Part62Composite:20–26、58–86](https://github.com/429349613/fq-char2-superpoly-chowla/blob/ce6f569690eebd76a43709d0699058fd60fcdf6a/lean/SuperPolyChar2/Part62Composite.lean#L20-L86) 定义 \(C_f=\sum_{P\in\mathcal I_n,\ P+h\ {\rm reducible}} f(P+h)\)。`composite_split` 用不可约处两符号均为 \(-1\)，`composite_tracks_twins` 再接 `signed_component_zero`，`composite_minus_wall` 合 `twins_minus_wall`：
\[
 C_f-N_n=\#\mathcal I_n A_f,\qquad
 n^2(C_f-N_n)/2^n\to0,\qquad
 (n^2 C_f-T_>)/2^n\to\mathfrak S .
\]
正负余项在合数样本内仍可抵消。任意正奇次同点幂 \(\lambda^{2m+1},\mu^{2m+1}\) 仍是原符号，正偶次幂为 1、平方自由指示；即使掌握同点全部混合矩，平方自由三素与一次不可约都是 \((\mu,\lambda)=(-1,-1)\)，不由符号本身可区分。这里并非断言各次移位联合矩均有上述估计。

**实代 R81 权的障碍。** 令 \(u=\lceil\log_2n\rceil,\ b=u^2,\ s=\lfloor n/u^3\rfloor,\ H=\lfloor n/10\rfloor\)，\(n/2-4u^4<m\le n/2\)（按代码取整）。[Part62Mid:47–75](https://github.com/429349613/fq-char2-superpoly-chowla/blob/ce6f569690eebd76a43709d0699058fd60fcdf6a/lean/SuperPolyChar2/Part62Mid.lean#L47-L75) `marked_contrast` 控制
\[
 \sum_{F\in\mathcal M_n}1_{\exists\,D\mid F\text{ 不可约},\,b\le\deg D<s}
 f(F)\bigl(\widetilde T_m(F+h)-\widetilde T_H(F+h)\bigr)\ll 2^n/n^5.
\]
\(\widetilde T_j\) 是 j 次除子和，除子及补因子各乘一次截断粗权，并非 \(W_+\)。R81 的函数域对照
\(W_+(F)=1_{P^-(F)>.161n}(1-\tfrac12 \#\{D\mid F\ \mathrm{不可约}:.161n<\deg D\le.46n\})_+\)
以最小素次数为粗限。足够大 n 时 \(s<.161n\)，故带标记指示在其支撑上恒零；若 \(F+h\) 不可约，两个正次数层也均为空。`BareBound` 只界另一端可拆成两正次数粗因子的非负和，不包含该不可约端。`ThirdBound` 允许任意短轴权，但要求先有分解，且被评估的是未另加粗权的 \(f(AB+h)\)。三处均不能原样得到 \(W_+(F)\lambda(F)\,1_{\mathcal I_n}(F+h)\) 的估计。

## 4. Elliott 旁支及另外几个易误读的结果

- [ElliottRowTransfer:155–202](https://github.com/429349613/fq-char2-superpoly-chowla/blob/a0d31d5730f72a89b7f5f252ae0867c901c34ee4/lean/SuperPolyChar2/ElliottRowTransfer.lean#L155-L202) 的 `prime_rows_walsh` 调 `ExtensionThreshold.uniform_dilated_walsh`、`lift_row`、`no_collision`、`apply_masks`；`pair_walsh` 特化两行，需不同的同次不可约 P、Q，次数 \(\le m/9000\)，平均变量 A 跑首一 m 次全层，控 \(\mu(PA+h)\mu(QA+h)\) 与加性特征。不是两个素数指标。另 [PROOF.md §§1–2,11](https://github.com/429349613/fq-char2-superpoly-chowla/blob/a0d31d5730f72a89b7f5f252ae0867c901c34ee4/docs/elliott/PROOF.md) 的极值论断是数学手稿，作者没有宣称端到端 Lean 验证。任意有界乘性 g 与 k 个互异非零移位符号之积按全首一度层归一，界为 \(O_k(1/n)\)，对应 \(O_k(2^n/n)\) 而非 \(o(2^n/n^2)\)。定理 2 的移位因子还要求所有次数大于 \(b=o(n)\) 的不可约处为 −1。仅在 n 次素上令 g 跟随 \(\lambda(P+h)\)，其余素取零再完全乘性延拓，n 次层即可得相关 \(\#\mathcal I_n/2^n\sim1/n\)；故任意 g 一致版不可能全面降到所需尺度。
- [cyanseek 固定修订](https://gist.github.com/cyanseek/95fdfd64bb80f526b430c8dde293d1b9/24115b16d9e2fe20310e192ac09530165123a578) 的 `F2tBinaryPrimeDensity.lean` 1535–1551、1579–1589、1592–1619 分别是许多短 h、对数次数 h 的真素对正量和指定 h 的**上**界。`F2tUniformAlmostPrimes.lean` 1345 的固定移位工具只给两端至多四因子。[行级对照](../../round79/repository/f2-gist.md)。
- CappuChira：[固定 h 真素对稿 150–154](https://github.com/CappuChira/fq-goldbach-twins-bihomogeneous/blob/8de642d911617cb55ac9e70fa51f6819d926d985/paper/main.tex#L150-L154) 要奇素数幂 \(q\ge6,044,486\)；[素权 Chowla 129–142](https://github.com/CappuChira/fq-prime-weighted-chowla/blob/eebb89243f374dfc9ad4683f89446a39e60f2bf8/paper/main.tex#L129-L142) 也要够大的奇素数幂；[二特征稿 138–154](https://github.com/CappuChira/fq-char2-full-chowla-collapse/blob/03a02ca52a0803bdcc7486e4851c4c78e078e468/paper/main.tex#L138-L154) 的“prime fibre”是导数纤维参数 P 不可约，内部 \(F_0^2+TP^2\) 没有不可约条件。这是逐份核对相关陈述的适用范围，不评价论文全部证明。

整数上可借截断恒等式和误差预算，不能搬运有限域消去：\(F_0^2+TF_1^2\) 以及四次幂的加性依赖特征二，移位 \(+T^2+T\) 的系数运算无进位。即使只看二进制编码，两个无一次因子又不被唯一二次不可约式整除的四次式 \(T^4+T^3+1\)、\(T^4+T^3+T^2+T+1\) 都不可约，编码却是 25 与 31，既不是两个素数，也不差 2。以上不否定重新建立整数估计的可能性。
