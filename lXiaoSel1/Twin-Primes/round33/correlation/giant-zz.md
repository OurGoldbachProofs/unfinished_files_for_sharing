# R33 · Eliminating giant labels from the linear ZZ test

**This is a paper reduction with explicit errors, not a lower bound on the signed discrepancy.** It removes all selected divisors having a prime factor above the square root. Events with a large prime in the actual pair are still counted. In particular one must change the price; discarding those moduli from the old test is not justified.

## 1. The three tests and the price change

Use [R32 ZZ §§1–2](../../round32/correlation/zz-linear.md) throughout: one physical shift \(h=\pm2\), the same V, H, \(Z=C+L_{\rm wit}/2,\ 1.95080<z=m(Z)<2\), \(a=.144,b=.272\). For a list A of prime exponents write \(s_A=\sum_{x\in A}x\). In the formula \(Z(A,p)\) below apply **the original Z factor tests** to the completed unit partition \((A,p)\), with p a real exponent, not a prime. Weights on null ties may be assigned arbitrarily. Write B for the former leave-one-out weight. For A with entries in \((\sigma,1/2]\), \(s_A\le1\), define
\[
 B^*(A)=
 \begin{cases}
 B(A),&s_A\ge1/2,\\
 \displaystyle\frac{Z(A,1-s_A)-\sum_{x\in A}xB^*(A\setminus x)}{1-s_A},
        &s_A<1/2.
 \end{cases}
 \qquad
 \Psi^*(D)=\sum_{A\subseteq D}(-1)^{|A|} B^*(A).                       \tag{1}
\]
In particular \(B^*(\varnothing)=0\). The recursion is on indexed lists; there is no change to either term of the physical discrepancy
\[
 R_{h,\sigma}(d)=\sum_{\substack{d\mid m\\P^-(m)>X^\sigma}}
 V(m/X)\big(Z(m+h)/H-z\log X/X\big).
\]
For a squarefree d let D be its list of prime exponents to base X. Set
\[
 \mathcal Z^{\rm g}_h=
 \sum_{\substack{X^\rho<d\le X^{1-\sigma},\ \mu^2(d)=1\\
                  X^\sigma<P^-(d),\ P^+(d)\le\sqrt X,\ \Omega(d)\le n}}
 \mu(d)(1-s_D)\Psi^*(D)R_{h,\sigma}(d).
\]
With the following **separate fixed** parameter choices we have
\[
  \limsup_{X\to\infty}|[Z,Z]-z^2-\mathcal Z^{\rm g}_h|<\epsilon_Z .    \tag{2}
\]

| \(\sigma\) | \(\rho\) | n (all factors) | initial Bonferroni degree r | density M | \(\epsilon_Z\) |
|---|---|---|---|---|---|
| .003 | .42 | 25 | 10 | 6 | .000412 |
| .003 | .42 | 33 | 10 | \(2\cdot10^7\) | .000293 |
| .0002 | .49 | 40 | 16 | 6 | .000000056 |

M refers to [R32 (6)](../../round32/correlation/zz-linear.md); the 33-label row does not use W for (2). The same bounds hold for the average of the two orientations. The low cutoff and degree pay for an exact rough cofactor requirement rather than replacing that requirement in the observation. All tests apply to genuine integers and the V normalization of batch 05.

## 2. Why the giant disappears

For a partition U of 1 let \(U_0\) keep only entries at most \(1/2\). Off null ties,
\[
 \sum_{D\subseteq U_0}(-1)^{|D|}(1-s_D)\Psi^*(D)=Z(U).              \tag{3}
\]
Indeed expand by A. The alternating difference over the leftover eligible entries vanishes unless zero or one of them remains. With no giant, the zero-leftover term vanishes as well, and every single omission leaves total at least \(1/2\); this gives R32 (4) unchanged. With giant p the left side equals
\(pB^*(U_0)+\sum_{x\in U_0}xB^*(U_0\setminus x)\), which is exactly the second branch of (1), rearranged. In particular for \(s_D<1/2\) the same expansion, or summing the recursion with alternating signs, gives
\[
 (1-s_D)\Psi^*(D)=\sum_{A\subseteq D}(-1)^{|A|}Z(A,1-s_A).           \tag{4}
\]
All lists at fixed \(\sigma\) have bounded length and the recursive denominators exceed \(1/2\). Thus (3) transfers to the same weak-limit measures as R32 §3. Only the extra hyperplanes at \(1/2\) and the tests on completed lists have been introduced; the latter are also piecewise continuous with null boundaries (the completion is a giant, not a possible designated small label). The prime atom has both sides zero. The arithmetic replacement of total \(1+O(1/\log X)\) by one, negligible repeated prime powers, smooth shifts and endpoints are as there. It remains to pay only the low moduli and the high number of selected factors.

## 3. Absolute price and low-modulus payment

Use free lists \(d{\cal N}_\sigma=\prod dx_i/x_i\) divided by their length factorial, including the empty atom, with all entries above \(\sigma\). Split the recursion at total \(1/2\). Below that threshold a term starts at a seed A with weight \(Z(A,p)/p,\ p=1-s_A>1/2\). Each successive insertion of \(u_i\) multiplies its absolute weight by \(u_i/(p-\sum_{k\le i}u_k)\). As the inserted indices are ordered, splitting the list into the seed and the insertions cancels just the insertion factorial. After reciprocal cancellation their h-fold integral is at most
\[
 \int_{1/2<v_h<\cdots<v_1<p}\prod_{i=1}^h\frac{dv_i}{v_i}
       =\frac{\log^h(2p)}{h!},\qquad v_i=p-\sum_{k\le i}u_k.         \tag{5}
\]
The seed integral is exactly the ordinary mass of Z lists with a giant, by eliminating the unique giant in the unit partition measure. The remaining branch has integral at most z by nonnegativity and R32 §2. In fact it counts **only the no-giant mass** because A has no giant and the omitted coordinate \(1-s_A\le1/2\). Hence
\(\int|B^*|\,d{\cal N}_\sigma\le2z\), using \(\exp(\log(2p))\le2\) for the first branch.

For both rows with \(\rho=.42\), use (4): the seed integral of \(Z(A,p)\) is at most z, and \(s_A\ge.144\) on nonzero seeds. All other selected entries are at most \(.42-.144=.276\); their free-list mass is at most \(.276/\sigma\). The absolute harmonic integral of the low coefficients \((1-s_D)\Psi^*(D)\) is therefore at most \(.276z/\sigma\). For the last row use instead \(2z/\sigma\) by (5) and splitting off arbitrary unused labels; this latter bound works even on an enlarged set of selections of total at most one.

In [R32 §3](../../round32/correlation/zz-linear.md) take degrees \(r+2i\), plus one for the lower correction, giving extra modulus at most \(X^{(2r+6)\sigma}\). Both \(.42+26(.003)\) and \(.49+38(.0002)\) are below .499. The relative product cost on each side is
\(\Delta_r=2.1(.7)^{r+1}/(r+1)!\), by the same geometric majorant on successive block errors. The two main factors are \(z e^{-\gamma}/\sigma\) in the limit. Thus the total low cost is at most
\[
 \frac{\Delta_r}{\sigma^2}
     \begin{cases}8\cdot .276&\rho=.42,\\16&\rho=.49.\end{cases}       \tag{6}
\]
This is a bound on the absolute value of the **sum**, not on the sum of the individual absolute discrepancies.

## 4. High selection counts

Use R32 §4 with \(T=20,\ J_c=\int_c^1 e^{-Tx}dx/x\), \(\mathcal R_l(t)=t^l/(l!(1-t/(l+1)))\), \(P_s=\exp(T(1-s))\), \(j=J_\sigma\). As there, pay the complementary density \(1/\sigma\) and \(1-s_D\le P_{s_D}/(\mathrm eT)\), where \(\mathrm e=\exp(1)\). The total contribution with \(|D|>n\) is bounded in absolute value by
\[
 \frac{M}{\mathrm e T\sigma}(A_0+A_1+A_2+A_3),                          \tag{7}
\]
where
\[
\begin{aligned}
 A_0&=1.724 P_{.5}\mathcal R_{n-2}(j),\\
 A_1&=\tfrac43(.131)\max\{P_{.372}\mathcal R_{n-2}(j+J_{.020}),
  P_{.448}\mathcal R_{n-4}(j+J_{.020}),
  P_{.552}\mathcal R_{n-4}(j+J_{.0125})\},\\
 A_2&=1.724\max\{P_{.144}\mathcal R_n(j+.54),
                      P_{.416}\mathcal R_{n-1}(j+.16)\},\\
 A_3&=.131\max\{P_{.372}\mathcal R_{n-2}(j+J_{.046}+.23),
                        P_{.448}\mathcal R_{n-4}(j+J_{.046}+.10)\}.
\end{aligned}
\]
Here the coding is by **which contribution is charged**, not a disjointness assertion about physical label lists:

* On the old branch, C supports at most three indices of A with \(s_A\ge.5\); this is \(A_0\). For L charge its \(k+1\) witness indices (\(k=2,4\)) first. Their combined unweighted harmonic volume is at most .131, and the weight per witness at most \(4/3\), by R32 §4. Their exponent sum s is at least .372 or .448, respectively. It also satisfies \(s+2r_k\ge u+t(u)\ge.592\), with \(r_k\) the last label. If \(r_k\le.020\) use \(s\ge.552\) and at worst five witness indices. Otherwise all further factors inside A exceed .020. Outside A the extra indices need only exceed \(\sigma\). This proves \(A_1\).
* For C on the recursive branch the seed has one or two indices, since a giant has already been reserved. With two there must be a mark and a factor above b, hence seed total at least .416, while with one it is at least .144. Their combined seed mass is at most 1.724. The insertion costs (5) supply exponential parameters at most .16 and .54 respectively. Ignore the damping on those insertions. The remaining indices outside the recursion have parameter j. The binomial theorem combines exponential parameters, giving \(A_2\).
* For L on that branch the seed contains every witness index, since the giant is never a witness index. Here \(s<.5\) forces \(r_k>.046\). The seed weight per witness is \(1/(2p)\le1\). The other seed indices exceed .046. The same lower sums .372 and .448 give \(\log(2p)\le.23\) and .10 respectively. This yields \(A_3\), again using the **combined** witness volume and taking a maximum. The denominators in the insertion factors do not create an extra \(1/p\) at each stage because (5) has already paid them.

The directed [giant_zz.py](giant_zz.py) takes \(J_{.003}<2.30,\ J_{.0002}<4.98,\ J_{.0125}<1.05,\ J_{.020}<.703,\ J_{.046}<.252\), by upward left sums of mesh \(10^{-5}\) using \(e^{-Tk/N}\le(N/(N+T))^k\). Costs (6) and (7) respectively, rounded upwards:

| n | low | high |
|---|---|---|
| 25 | .000255211 | .000155832 |
| 33 | .000255211 | .000036895 |
| 40 | .000000005494 | .000000049644 |

This proves (2).

## 5. Compatibility and the outstanding signed estimate

For the first row and the [old 25-label test](../../round32/correlation/zz-linear.md), at the same X and V,
\[
 \limsup_X|\mathcal Z^{\rm g}_h-\mathcal Z_h|<.002512 .
\]
Indeed both approximate the **same** \(ZZ-z^2\); they are not additive gains. The same comparison by adding the two errors applies to the other rows even with distinct fixed presieves. No assertion that the deleted giant terms of the old formula have small absolute mass is involved.

For [R33 merged pricing](../lead/merge.md) take \(e=.0002\), density 3.269 and write \(\xi\) for the **separate** tending-to-zero cutoff of its prime test. With the same V, write \(\overline{\mathcal D}^{\rm m}_\xi\) for its bidirectional average and fix either direction of ZZ. We get
\[
 5.25\limsup_X PP\ \ge\
 \limsup_{\xi\downarrow0}\limsup_X
     (\mathcal Z^{\rm g}_h+\overline{\mathcal D}^{\rm m}_\xi)
   +1.9508^2-\epsilon_Z-3.6099879500324+.13035 .
\]
In the 25- and 40-label versions, joint signed lower bounds of \(-.3255\) and \(-.3259\) on the displayed iterated upper limit would respectively suffice. In both, all selected moduli have no prime above \(\sqrt X\) and are at most \(X^{.9998}\); the prime test counts only selected labels above .001 toward its cap of 40, unlike the fixed ZZ cap. **No such signed estimate is proved.** This implication requires common scales and does not add different subsequential maxima.
