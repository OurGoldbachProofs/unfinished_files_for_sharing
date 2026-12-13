# R79 | 二元域的固定移位：原文、数量级与一次真实整数代入

单独补充 [Du 的源核](../../round78/repository/du-char2.md)。**不同来源，不是 Du 的引理。** 本稿把两份作者随附 Lean 结果、已看到的校验记录、与本项目自行改写的整数推论分开。结论：能搬的是一个双端粗数的非负下界及局部基变换；不能搬的是固定双不可约下界。不声称改进既有整数粗数下界或解决有号项。

## 1. 源码与真量词

[cyanseek gist，24115b16d9e2fe20310e192ac09530165123a578](https://gist.github.com/cyanseek/95fdfd64bb80f526b430c8dde293d1b9/24115b16d9e2fe20310e192ac09530165123a578)，最后更新 2026-12-12 18:36:54 UTC。令 \(H=T^2+T\)，下文多项式均在 \(\mathbf F_2[T]\)，\(\Omega\) 是 normalizedFactors.card（计重），自然数除法向下取整。不要把该 H 与整数正规化混淆。

**F2tUniformAlmostPrimes.lean**:1373–1407，Conjectures.Goldbach.F2tUniformAlmostPrimes，末三行明确调用 UniformRoughSieve.Fixed 下的 many_rough、uniform_rough、prescribed_twins、uniform_twins、uniform_goldbach，非单凭 import 猜测。

* :916–927、:1332–1341：任意 \(H\mid h\)、\(D>0\) 和 \(5D+2k\le m+2\)，次数 m、两端 \(x,x+h\) 的不可约因子次数均 \(>D\) 的 x 至少有 \((k+1)2^m/[8(2D+k)D^2]\)。只要求 \(5D\le m+2\) 则至少 \(2^m/\min(16D^3,2^{39}D^2)\)。此时不另行假设 \(\deg h<m\)，故不能自动说两个次数都等于 m。
* :642–649 prescribed_twins：指定 \(h=H\)，每 \(n\ge3\) 至少一对各自 \(\Omega\le4\)。:1345–1353 uniform_twins：**每个 \(n\ge5\)，每个 \(H\mid h,\ \deg h<n\)**，两端均次数 n，所有不可约因子次数 \(>\lfloor n/5\rfloor\)，且各自 \(\Omega\le4\)，至少
  \[
  \frac{2^n}{\min(16\lfloor n/5\rfloor^3,2^{39}\lfloor n/5\rfloor^2)}
  \]
  个 P。证明调 uniform_rough 及 four 两次。名字 twins 不表示不可约。:1355–1368 是两端次数差一的**和**表示。
* 实用的上游量：:298–308 的局部坏类、正交化与分段线性系数，:371–379 surplus_lower，:465–478 orthogonal、proj，:695 norm、:750 signed_le；:969–998 score_nn/score_sum 结合 signed_le、surplus_expand、proj、norm。:1117–1158 rebate，:1223–1278 合并两素形成 aggregate_large；:1279–1314 many_survivors_large 把 score_sum、aggregate_large 与 total_le 组合到 \(2^{39}D^2\)。它计所有通过小因子筛的项，没有不可约相位抽取。

**F2tBinaryPrimeDensity.lean**:1626–1651，Conjectures.Goldbach.F2tBinaryPrimeDensity。末两行调用 BinaryGoldbach.many_strong_goldbach 与 BinaryGoldbach.Twin 的三个结果：

1. :1535–1551 many_short_twins：\(n\ge4,\ t<n,\ 2(n+4)\le2^t\)，存在至少 \(2^t/(128\cdot192^4)\) 个非零 \(H\mid h,\deg h<t\)，每个有至少 \(2^n/[4(n+4)^2]\) 个真双不可约。由 effective_card 与 twin_shift_admissible 取出好 h；**不能把存在的大集合换成特定 h**。取 \(t=3\) 隔离二次 H 会违反 \(2(n+4)\le 2^t\)。
2. :1579–1589 logarithmic_twins：\(n\ge6\) 时把次数界放在 \(\lfloor\log_2(n+4)\rfloor+1\)，至少 \((n+4)/(64\cdot192^4)\) 个可用 h，仍会移动。
3. :1592–1619 prescribed_shift_upper：对 \(n\ge4\) 的**固定** \(h=H\) 真双不可约是**上界** \(\#T\le73728\cdot2^n/(n+4)^2\)。由上界 upper 再以 \(\sigma(H,\lfloor n/16\rfloor)=1\) 特化。零个同样满足，不可反读为存在性。

源码 SHA256 分别为 21b0bcb49a7f4eb33ccc934c055085efb42ecf2b744e93793fe1b79f80b3eb2c、28db6125dc4f01a50ed7c398f21f7265e05bd54e05b925e653208f8743b778d3，与 uniform-replay.log 及 verification.json 的哈希匹配。作者随附 uniform-replay.log、support-checklemma.log 分别报 312、307 个常量重检及 propext、Quot.sound、Classical.choice；占位词静扫无直接 sorry/axiom/admit。这里**未重跑 Lean**，没有独立认证日志或覆盖全部证明体。

## 2. 可移植的是线性斜坡及方均值，非不可约性

以下不是 gist 中对整数的主张。直接对整数重新证明，展示能到什么量。取
\[
 H_X=\mathfrak S_2 X/(\log X)^2,\quad
 Y_a(n)=1_{P^-(n)>X^a},\quad
 \mathfrak S_2=2\prod_{p>2}(1-(p-1)^{-2}).
\]
让 n 走 \(X<n\le 2X\) 的奇数，\(S=\{2<p\le X^a\}\)。对 \(p\in S\) 定义
\[
 u_p=\log_X p,\quad e_p(n)=1_{p\mid n(n+2)},\quad
 \rho_p=2/p,\quad \phi_p=(\rho_p-e_p)/(1-\rho_p),\quad w_p=\rho_p/(1-\rho_p).
\]
在完整奇 CRT 模型，\(e_p\) 独立，\(\phi_p\) 均值零、二矩 \(w_p\)，各素两根相异。记 \(\phi_t,w_t\) 为在 \(t\subset S\) 上的乘积，\(\ell_t=\sum_{p\in t}u_p\)，\(r_t=(b-\ell_t)_+\)，
\[
 f=\sum_t r_t\phi_t,\qquad h=\sum_t r_t w_t,\qquad Z=\sum_t w_t=\prod_{p\in S}(1-\rho_p)^{-1}.
\]
\(f=h\) 在全部合法位置，故点态
\[
 Y_a(n)Y_a(n+2)\ \ge\ (1-\sum_{p\in S} e_p(n))\, f(n)^2/h^2.                \tag{1}
\]
此式**没有**把失败项删掉，它们非正。乘 \(e_p\) 后 \(\phi_t\) 的系数为 p 在 t 外时 \(\rho_p(r_t-r_{t\cup\{p\}})\)，在 t 内时 \((1-\rho_p)(r_t-r_{t\setminus\{p\}})\)，由 \(e_p\phi_p=-e_p\) 直接得到。因此对 \(r_t>0\)，\((1-\sum e_p)f\) 的 \(\phi_t\)-系数恰为
\[
 U_t=b-\sum_{p\in S}\rho_p u_p+
 \sum_{p\notin t,\ p\in S}\rho_p(u_p-r_t)_+.                               \tag{2}
\]
这正是原稿 surplus_lower 的整数版本，保留了最后一笔 rebate。

整数短周期必须付费。每个 \(\phi_t\phi_{t'}\) 或再乘一个 \(e_p\) 在相应奇模上的绝对值总和至多 \(6^{\omega(q)}\)：对只出现一次、两次的素局部和分别为 4 和 \(2+4/(p-2)\le6\)，乘指标不会放大，单独的新素为 2。故每项以 \(X/2\) 乘周期均值替换时误差 \(X^{o(1)}\)。有非零斜坡的 t 不超过 \(X^b\) 个（唯一平方自由乘积），而 e 有 \(O(X^a)\) 项。固定 \(b>0,\ 2b+a<1\) 时，总误差 \(O(X^{2b+a+o(1)})=o(H_X)\)，因 \(h\ge b\)。故 (1) 的实际下价是
\[
 \sum Y_a(n)Y_a(n+2)\ \ge\ \frac{X}{2h^2}\sum_{t:r_t>0}r_tw_tU_t-o(H_X).
\]
Mertens 给 \(\sum\rho_pu_p=2a+o(1)\)，\(Z^{-1}\sim2\mathfrak S_2 e^{-2\gamma}/(a\log X)^2\)。用 \(h\le bZ\)，在 \(2a<b\) 得到
\[
 \liminf H_X^{-1}\sum Y_a(n)Y_a(n+2)
 \ge (1-2a/b)e^{-2\gamma}/a^2 .
\]
例如 \(a=.170,b=.4149\) 时 >1.96。这个支撑下界不强于所有既有工具。

## 3. 临界 .2 可以靠返还保正，仍只付双粗

在 \(a=.2\) 取 \(b=.4-10^{-9}\)，此时仍有严格的 \(2b+a<1\)。在权 \(w_t/Z\) 下各素独立入 t，概率 \(\rho_p\)。只数如下 t：任取 \(u_p\le.005\) 的小部但要求 \(\ell_{\rm small}\le.02\)；另恰两素在 \(.14<u_p\le.15\)，无其他。小部总权 / Z 趋 \((.005/.2)^2\)，其条件期望成本 \(.01+o(1)\)，故截断后至少保 .48 比例。无序双标权和趋 \((2\log(15/14))^2/2>.008\)，两标重合可忽略。所选组总 \(w_t/Z\) 至少 \(.48\cdot.008/1700\)。这些 \(t\) 满足 \(.079<r_t<.12\)，在 (2) 的返还下界为
\[
 2\int_{.12}^{.2}(u-.12)\,\frac{du}{u}+o(1)>.028
\]
（只排除两枚不同的大素，费用 \(o(1)\)）。对其余 t 仅用返还非负，并用 \(h/Z\le.4\)，则 \(\sum r_t w_t U_t /Z\) 在极限下界至少
\[
 -.4\cdot10^{-9}+.079\cdot .028\cdot .48\cdot .008/1700.
\]
故除 \(H_X\) 的双粗数 liminf 大于 \(2\cdot10^{-7}\)。这是故意保守的简单证书，不声称与 [R24](../../round24/lead/rough-pairs.md) 的双粗强得多的下界竞争。

## 4. 为什么未付 RCI / Fourier

* 在固定的双端粗支撑内，每个 \(e_p=0\)；整个 \(\phi_t\) 空间限制后仅剩常数。故任何线性组合或多项式组合在该支撑上常值，不能按 \(\Omega\) 或哪一端是真素区分符号。把 b 用到超过上述 CRT 范围还另需处理真实截断误差。
* 两个位置筛至 \(X^{.2}\) 不能将 (1) 改成不可约相位；例如层 \(k=2,l=2\) 与 \(k=l=1\) 都给相同测试值。对真实双粗支持，无一新的非平凡有号 Fourier 模由此估出。R79 校准参考 [W](../lead/calibrated.md) 还需把复合参考和真粗合数组对同一 A 作**一侧**速率比较，而 (1) 的右端没有 \(A(n)=1_{\mathbb P}(n+2)\)。
* 仅作普通整数双端证书，\(a=.2593,.302\) 均无法令 \(b\ge2a,\ 2b+a<1\)。这说明上面直接均匀价停止，而不是说任何新斜坡或新分析都不可能。即使另证非负双粗，仍非原 \(+2\) 真有号门。
