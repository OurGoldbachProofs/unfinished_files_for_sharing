# R50 · Eight short primes in the absolute-row theorem

**Scope.** Paper argument using and modifying [Hughes v1, arXiv:2612.15815](https://arxiv.org/html/2612.15815v1), not his stated theorem at small K. The object is an actual shifted prime with a **multiplicative** coefficient; K=8 does not include the coefficient 1. We use only the shifted-\(\Lambda\) half, not a general bounded multiplicative input.

## 1. A local rectangle

Put \(L=\log x,\ \nu=\pm2,\ K\in\{8,10\}\). Use the bands and upper cutoff of [R47 thin-transfer](../../round47/correlation/thin-transfer.md) §§1–2 with the following changes:
\[
 \vartheta=.002,\quad \kappa=.001,\quad Z_*=\exp(L^{1-\kappa}),
 \quad U=x^{1/5},\quad b=.001,\quad
 L^{-b}\le V_i=\sum_{p\in\mathcal P_i}1/p\le1,\quad V=\prod_i V_i .
\]
The prime sets lie in \((e^{w_i},e^{2w_i}]\), \(w_{i+1}\ge16w_i,\ 2w_K\le L^\vartheta,\ w_1\le L^\kappa\), and \(\mathfrak f=e^{w_1}\) exceeds every fixed power of L eventually. Let \(\mathcal A\) be the K-fold products from these sets. Take arbitrary complex 1-bounded \(\xi(A),\gamma(h)\) supported on \(\mathcal A\cap(C,2C]\) and on at most \(O((x/C)L^{-\delta})\) integers h respectively, \(0\le\delta\le3\). Require that **every pair** of support points satisfies \(x<Ah-\nu\le2x\). Use \(\Lambda_w(n)=1_{P^-(n)>w}\prod_{\ell\le w}(1-1/\ell)^{-1}\) (prime product), \(w=L^{B_0}\) with \(B_0\) sufficiently large and fixed. Then
\[
 \left|\sum_{A,h}\xi(A)\gamma(h)(\Lambda-\Lambda_w)(Ah-\nu)\right|
     \ll x V L^{1+\kappa-\delta/2-E_*/2},
 \qquad E_*=\begin{cases}3.40&K=8,\\4.38&K=10.\end{cases}                 \tag{1}
\]
This includes the sum of absolute discrepancies in A (one common h-test) by choosing phases. The proof saves the full rough support, the count of dyadic common divisors, and Perron loss; it does **not** drop the \(2R\)-th root on the localization cost or the square root in the h-test.

**Parameter audit.** Set \(j=.98,\ r=.986,\ J=\lfloor L^j\rfloor,\ R=\lceil L^r\rceil,\ A_0=K+E_*+10\). Reapply the proofs of [R47 sparse-operator](../../round47/lead/sparse-operator.md) and [R48 slope-net](../../round48/lead/slope-net.md) §§2–4 rather than their large-K statements. The only numerical large-K use there is making the register bound work: the empty-excitation cost is \(O_K(L^{bK+\vartheta-A_0})\); a nonempty change on at least one side has Schur norm at most
\[
 O_K\left((L^{bK}KR(J+1)^{-K})^{1/2}\right)+O_{K,D}(L^{-D})
\]
for any fixed D, preserving cost 1 on an unchanged side. This uses the raw and comparison bounds separately. Indeed \((j-b)K-r=6.846,8.804\), respectively, both strictly above \(2E_*\). The same-list diagonal moments are bounded by \(L^{-2RE_*}\), by summing the squared initial norms. The single slope net over nonempty paths has log cost \(O_K((1+J+R)(L^\vartheta+\log L))=o(L)\); all residues and boundaries satisfy the same condition. Hence the arithmetic comparison error \(x^{-1/4000}\) is absorbed since \(R\log L=o(L)\). Also \(j+\vartheta+\kappa<r,\ r+\vartheta<1\), giving the required short-state bound below. In all these estimates the edge is multiplied as in [R49 tensor-rows](../../round49/repository/tensor-rows.md) §2 by \(\xi(B)\overline{\xi(A)}\) on replacing B by A. This inserts two diagonal contractions in the ordered-list block, not a multiplicative assumption.

## 2. Total endpoint mass before removing the trace

By R47 thin-transfer §2 the Type I part and its model match to any prescribed fixed log precision after increasing \(B_0\). This part is unnormalized, with rough cutoff \(Z_*\), Rankin cutoff \(x^{1/100}\) and largest modulus \(U^2 x^{1/100}<x^{9/20}\); \(L^\kappa\gg_D D\log L\) suffices. Use precision 30, for instance. In [Hughes §3](https://arxiv.org/html/2612.15815v1#S3) only the rough Vaughan Type II term remains. Its two coefficients on \(m\sim M,\ k\sim N'\) are
\[
 \alpha_m=1_{m>U}1_{P^-(m)>Z_*}\mu(m),\quad
 \beta_k=1_{k>U}1_{P^-(k)>Z_*}\sum_{a\mid k,\ a>U}\Lambda(a).
\]
In particular \(|\beta_k|\le\log k\ll L\). With \(X'=MN'\asymp x,\ M,N'\ge x^{1/6}\) the ordinary upper-bound sieve for rough integers gives
\[
                \sum_{m,k}|\alpha_m\beta_k|^2
     \ll (M/\log Z_*)(N'L^2/\log Z_*)=X'L^{2\kappa}.                    \tag{2}
\]
Indeed \(Z_*^4<\min(M,N')\) eventually and each full dyadic interval has the elementary counting remainders \(O(1)\). There are \(O(L)\) dyadic pairs since each M allows \(O(1)\) choices for \(N'\). In \(mk+\nu=Ah\) the outer rectangle already imposes the cutoff on mk, so **no Perron kernel** is needed. Only \(O(1)\) smooth bands \(A\asymp Y\) meet \((C,2C]\).

Use [Hughes §8, (8.1)–(8.12)](https://arxiv.org/html/2612.15815v1#S8) with the R49 edge convention. For each such Y the Cauchy estimate on h is \(|T_Y|^2\ll(x/Y)L^{-\delta}V^2 Q_Y^\xi\), where \(Q_Y^\xi\) already contains \(V^{-2}\). Use the states, primitive rectangle \([d_0YM,16d_0YM]\times[N',2N']\), and \(C_*^2=\prod_i (J+1)!V_i^{-(J+1)}\) of (8.3). The unphased endpoint f there is \(\alpha_{P_1/\prod G}\overline{\beta_{P_2}}\). **Sum over dyadic \(d_0\) before Hölder**:
\[
 \sum_{d_0}\frac{\|f_{d_0}\|_*^2}{d_0}
 \ll Y C_*^2 \sum_G\frac1{\prod G}\sum_{m,k}|\alpha_m\beta_k|^2
 \ll Y X' L^{2\kappa}.                                                 \tag{3}
\]
For a nonzero endpoint, \(P_1=m\prod G\) forces \(\prod G\asymp d_0Y\), so each tuple of unordered lists occurs in only \(O(1)\) dyadics. The factorial cancels upon summing unordered lists. Dropping primitivity for the upper bound is harmless.

Write \(f_i,h_i\) for the interval restriction and the bounded-overlap neighboring restriction as in (8.11), retaining the implicit \(d_0\) index. With measure \(1/d_0\) over **both** indices, the pairing sum is bounded by Hölder applied to
\[
       \|h_i\|_*\ \|f_i\|_*^{1-1/R}
       (C_*^2\,\mathrm{tr}_i\,\#_i\,\sup|f|^2)^{1/(2R)} .
\]
Its first two factors cost \(O((YX'L^{2\kappa})^{1-1/(2R)})\) together by (3). The last costs \(O((LYX'L^2)^{1/(2R)} L^{-E_*})\), because (8.10) gives \(C_*^2\sum_i \mathrm{tr}_i\ll d_0YX' L^{-2RE_*}\) per dyadic, there are \(O(L)\) choices, and
\(\log\#_i\ll_K \log(2d_0Y)+J\log L\ll_K L^{j+\vartheta}+J\log L=o(R)\).
The extra factors raised to \(1/(2R)\) are bounded. Thus the total cost is \(O(YX'L^{2\kappa-E_*})\).

Reversing the normalization, division by \(d_0\) turns the factor \(d_0/D\) into \(1/D\) for the common product D; the ordered harmonic draws sum to 1 **across** the dyadics, as in (8.12). The cost just obtained is therefore for the normalized \(Q_Y^\xi\) minus its major part. Exceptional endpoints, collisions, common primes and zero determinant are negligible as in R47 thin-transfer §3: every fixed log loss, including \(V^{-2}\), is absorbed by \(\mathfrak f^c\) for fixed \(c>0\). The major part admits arbitrary log savings by R49 §2, freezing all but one band before Minkowski in (8.15); the extracted price is at most \(L^b\), and both variables are rough. Consequently \(Q_Y^\xi\ll X'Y L^{2\kappa-E_*}\). Taking the Cauchy square root and summing \(O(L)\) pairs proves (1).

## 3. An eight-factor simultaneous prime-row law

Let \(Z\) now denote the **height**, \(L_0=\log Z,\ \alpha=.0005,\ Y_i=\exp(16^{i-1}L_0^\alpha)\). For K=8 use all primes in \((Y_i,Y_i^2]\), or all in \((Y_i,2Y_i]\) in every band. The band hypotheses hold uniformly at every scale \(x\asymp Z\) by Mertens and the prime number theorem. For the full bands give A probability \(1/(AV)\); in the all-dyadic case use this or ordinary counting, since all A are within a bounded ratio.

There is a single exceptional set of mass \(o(1)\), outside which **both** signs \(s=\pm2\) and **all** subintervals \((U_1,U_2]\subset (Z,2Z]\) of length at least \(Z L_0^{-.04}\) satisfy
\[
 \#\{q\ \mathrm{prime}:U_1<Aq\le U_2,\ Aq+s\ \mathrm{prime}\}
 =(1+o(1))\,\mathfrak S(A)
       \int_{U_1/A}^{U_2/A}\frac{dt}{\log t\log(At+s)},                 \tag{4}
\]
where \(\mathfrak S(A)=2\prod_{\ell>2}(1-(\ell-1)^{-2})
\prod_{\ell\mid A}(\ell-1)/(\ell-2)\) (prime products). The count of prime partners need not be attained by the same q across the two signs.

Partition the whole height interval into \(\lceil L_0^{.06}\rceil\) equal chunks. Group \(C<A\le C(1+\Delta')\) geometrically with \(\Delta'=L_0^{-.08}\); there are \(O(L_0^{.0805})\) relevant C. For one chunk \((u,v]\), use the two **common** prime-q intervals
\[
   \left(u/C,\ v/(C(1+\Delta'))\right],\qquad
   \left(u/(C(1+\Delta')),\ v/C\right].
\]
They sandwich the desired test in the whole A-group. Both have length \((v-u)(1+O(L_0^{-.02}))/C\), and every pair in the rectangle lies in the range of (1) with \(x=u(1-L_0^{-.06}/5)\). Prime counting gives \(\delta=1.06\). Apply (1) with the phase of each individual discrepancy, separately for each chunk, group, rectangle and sign.

For each row the model on either q-interval I is
\[
 \sum_{q\in I,\ q\ {\rm prime}}\Lambda_w(Aq+s)
 =\mathfrak S(A)\int_I\frac{dt}{\log t}+O((Z/C)L_0^{-10}).
\]
As in R49 tensor-rows §4, sieve by adjacent Bonferroni orders near \(100\log L_0\); the factorial tail is smaller than any fixed inverse log power and the products of primes are at most \(\exp(O((\log L_0)^2))\). Apply prime Bombieri–Vinogradov with maxima over reduced classes and endpoints to q, of scale \(Z^{1-o(1)}\). The prime 2 excludes nothing; each odd prime not dividing A excludes one reduced class. The local tail is \(O(1/w+K/Y_1)\). Proper powers in the actual output are negligible even at a fixed A by the bound \(O(\sqrt Z L_0^2)\) in log weights.

Normalize each absolute log-weight discrepancy by \(Z L_0^{-1.06}/A\) and average with \(1/(AV)\). Sum over all groups, chunks and both tests. The contribution from (1) is
\[
 \ll L_0^{1+.53+.001-1.70+.0805+.06}=L_0^{-.0285}.
\]
The model and proper-power errors are negligible on this scale. Markov's inequality gives one exceptional set of vanishing mass. Outside it every chunk satisfies the asymptotic, since the two test integrals differ by relative \(O(L_0^{-.02})\) and \(\log(Aq+s)=L_0+O(1)\). At arbitrary endpoints bracket the interval by unions of chunks, changing the required main term by relative \(O(L_0^{-.02})\). This proves (4).

## 4. Ten short factors and two power-size partners

In [R49 harmonic](../../round49/lead/harmonic.md) §§1–3 take \(K=10,\ \beta=.04,\ J_{\rm size}=L_0^{.0005}\) in place of its size parameter J, keeping any \(0<c<1/2\). Its conclusions (1) and (2) hold with these replacements. In particular there is a set of **eleven-factor** squarefree common multipliers a with \(\sum_a1/a\gg_c1\) and both signs, each having \(\gg_c Z/(aL_0^{2.04})\) partners y as there, \(a,y\in(Z^c,Z^{1-c})\).

Here is the necessary change in the proof. Use the full bands of §3 here, restricted to \(t_i\equiv1\bmod W\) as in R49 harmonic, so \(V\asymp_W1\). Write \(H=Z L_0^{-.04},\ x_H=Z+H/3,\ \Delta=(\log x_H)^{-.04}/100\). The multiplier mesh \(C<A\le C(1+\Delta)\) costs \(O(L_0^{.0405})\) groups. Keep the same \(P\)-cells from \(x_H^{1/2-2t}\) to \(x_H^{1/2-t}\) and \(Q=x_H/(CP)\). At fixed C,P and pair of classes, take the indicator of \(h=pq\); the two scales are disjoint, so it is 1-bounded. The count is \(\asymp_{W,t}(Z/C)L_0^{-2.08}\). Every A,h in these cells gives \(x_H<Ah\le x_H(1+\Delta)^3\); use (1) at \(x=Z+H/4\) to include both shifts, with \(\delta=2.08\). In the normalized mean over A with \(1/(AV)\) the cost, after summing C and averaging over P, is
\[
         \ll L_0^{1+1.04+.001-2.19+.0405}=L_0^{-.1085}.
\]
This is the absolute row error. The model is still evaluated per A and cell as in R49 tensor-rows §3: condition on one long prime and use the same Bonferroni and prime BV estimates on the other now with the fixed additional W, both variables being on power scales. Thus R49 harmonic (4) holds; proper powers again cost at most \(O(\sqrt Z L_0^2)\) per row.

The remaining steps of R49 harmonic §3 are unchanged: \(A=Z^{o(1)}\) with \(G(A)=1+o(1)\) and the arbitrary-subset price of [R49 near-half](../../round49/correlation/near-half.md) is strictly below 4. Failure of joint high degree at a positive fraction in every vertex class would force all four correct-color products to exceed \(1/4\), impossible by multiplication. Each successful (A,P) contributes \(\gg\Delta/(AL_0)\); the number of P-cells is \(\asymp_t L_0/\Delta\). Factorization and the separated scales recover the selected vertex and the cell, so there is no repeated multiplier cost. This is **not** an assertion of opposite outputs for the same partner y, nor the twin prime conjecture.
