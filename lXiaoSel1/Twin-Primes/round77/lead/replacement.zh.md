# R77｜三次原文替换测试：差二需要哪一项

记 \(H=\mathfrak S_2 X/\log^2 X\)，\(Y=1_{P^->X^{1/5}}\)，\(f_z=Yz^{\Omega}\)，\(B\) 为 \(X<n\le2X\) 中真孪生数除以 H。以下是对原文命题的**代入检验**，非上游论文或 Lean 工程的独立验收。

**待替换的唯一量。** [同权核算](fifth.md)保留了四素层，五素端点损失为 \(o(H)\)。记
\[
 I_X=-\frac1H\,\Im\sum_{X<n\le2X} f_i(n)f_i(n+2).
\]
这就是双粗条件下两端总因子数模四余 3 减去余 1 的归一差。算得 \(I_X+2B>1.90850\)（充分大 X），故 **\(\liminf I_X\le1.908\) 即够**。不要求模长小，未证这一单边估计。另一个备选是 \(\Im[f_{-1},f_i]\le1.0526\) 沿一列成立，方括号为双向平均除以 H。

1. **00 的一般 Elliott 可输入，统一加强反而不成立。** [UnconditionalMain.lean:80–118](https://github.com/OurGoldbachProofs/anon-manuscript/blob/66d7489e5d813a3902999a437c9fa6b7950aa173/00-all-scales-eps-elliott/lean/AllScalesEPSElliott/UnconditionalMain.lean#L80-L118)，令 \(h=2,l=1,z=X^{1/5}\)，以相同 z 作 \(2X,X\) 两个前缀差，两函数均取 \(i^\Omega\)。一般版两边 \(\log^2 z\) 约掉；[误差定义](https://github.com/OurGoldbachProofs/anon-manuscript/blob/66d7489e5d813a3902999a437c9fa6b7950aa173/00-all-scales-eps-elliott/lean/AllScalesEPSElliott/Stage2Elliott/MainTheorem.lean#L50-L65)中单是 \((\log X)^{-\beta/A}\) 项乘回 \(\log^2 X\) 就不足（[实参核算](../../round76/repository/ogp/00-bridge.md)）。强版限第一端为 \(\lambda,\mu\)，且[所证范围](https://github.com/OurGoldbachProofs/anon-manuscript/blob/66d7489e5d813a3902999a437c9fa6b7950aa173/00-all-scales-eps-elliott/lean/AllScalesEPSElliott/Stage2Elliott/RoughNumberElliott.lean#L172-L193)是 \(z\le\exp((\log X)^{c_z}),\,c_z\le1/256\)。若保留其对任意第二函数一致的量词，只把 z 推至固定幂，将与下界矛盾：在素数 \(X<p\le2X+2\) 上置 \(g_X(p)=\lambda(p-2)\)，其余素数上置零，完全乘性延拓。则 \(\lambda(n)g_X(n+2)\) 的双粗和**恰为**粗素命中数 \(>2.3697H\)，因合成的支撑超过 \(X^2\)。取 \(z=X^{.265}\) 同理仍 \(>.91644H\)。[加强反例](stability.md)：甚至能固定同一个 \(g\)，取模一且只在倒数和任意小的一批素数上偏离 \(i^\Omega\)，仍沿稀疏尺度失败。所缺必须缩小函数族或保留主项。

2. **Lü–Wang–Wu 可换恒等式，不可换消去。** 对 [v2 (2.1)–(2.5)](https://arxiv.org/pdf/2610.20242v2#page=4) 的 Vaughan 恒等式取测试 \(F(n)=\lambda(n+2)Y(n+2)\)；只在恒等式中把 \(R_Z\) 换成 Y，\(U=V=X^{1/5}\)。于是 \(T_1=\sum Y(n)F(n)\log n,\ T_2=0,\ T_3=\sum_{dr=n,\ d,r>1}\mu(d)Y(n)F(n)\log r\)（外求和仍在 dyad），因每个保留素因子 \(>V\)。在每个粗合数非素幂上 \(T_3\) **精确抵消** \(T_1\)。若在 (2.5) 也作此替换，取 \(D=X^{.3},\chi=1,t=0\)，区间内幸存的只有真素，左边为 \(\asymp D/\log D\)，故任意对数省为假。[§6 的平方自由替换](https://arxiv.org/pdf/2610.20242v2#page=71)在粗端确可用：换 \(\lambda\) 为 \(\mu\) 至多损 \(O(X^{.8})\) 个整数，却不给符号。二者均未估计 \(I_X\)。

3. **Pintz–Maynard 正加权不能锁住距离。** [Reichardt，Prop. 1，pp. 2–3](https://hexagonmath.org/pdf/2612.01708v1#page=2) 的期望式为 \((\theta/2-\delta)\sum_i J_i/I\) 对 \(1/2\)，\(\theta<1/2\)。即使容许任意多个偏移 \(r_j\)，若仅靠布尔点态测试
\(\sum_i a_i P_i-\sum_j b_j1_{\lambda_j=+1}>0\)
强迫某一对 \(P_i=1,\lambda_j=-1,\ |h_i-r_j|=2\)，其中 \(a_i,b_j\ge0\)，各 \(h_i\) 互异且如原文 \(r_j\notin\{h_i\}\)，则只开第 i 个素数位、仅把它的邻位设为正，必有 \(a_i\le\sum_{j:\,|h_i-r_j|=2} b_j\)。所以 \(\sum_i a_i\le2\sum_j b_j\)。逐坐标 Cauchy 给 \(J_i\le I\)（单纯形纤维长度不超过一），原均值方法的主项至多 \((\theta-2\delta-1/2)\sum b_j<0\)（非零测试）。这甚至不能按此模板强迫正确位置的奇因子数，更不能强迫真素。限制只及上述权与布尔推理，不排除新联合信息。
