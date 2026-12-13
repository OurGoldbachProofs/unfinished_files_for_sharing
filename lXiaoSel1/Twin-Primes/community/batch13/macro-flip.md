# FL. Can a small factor reverse the only productive big-prime class?

**Status.** Research question; (1) is **open here**, not a theorem. Sections 2–4 give a conditional implication, a sharp obstruction for a relaxation, and a binary stress test. None asserts a new bound on gaps between primes.

## 1. A single statistic on actual integers

For integers \(m\ge1,\ X\to\infty\) write \(L=\log X,\ Y_i=L^{m16^{i-1}}\), \(1\le i\le m\). Draw independent uniform primes \(t_i\equiv1\bmod3\) in
\((Y_i,(1+.01/m)Y_i]\), writing \(e=\prod_i t_i\). For \(v\in\{+1,-1\}\) take the uniform measure on primes q congruent to v modulo 3 in \((X,1.1X]\); put
\[
 F_v(e)=L\Pr_q(eq-2v\text{ prime}),\qquad \theta=.01 .
\]
All cells are nonempty once X is sufficiently large for fixed m. Put \(H(e)=v\) if exactly one sign has \(F_v(e)\ge\theta\), namely v, and put \(H(e)=0\) otherwise. Choose i uniformly and independently, replace just \(t_i\) by a fresh draw in the same cell (equality allowed), and call the result \(e'\). Is
\[
 \liminf_{m\to\infty}\liminf_{X\to\infty}\Phi_{m,X}\le .10,
 \qquad \Phi_{m,X}:=\Pr(H(e)H(e')=-1)?                                  \tag{1}
\]
The order of limits is part of the problem. In particular, simultaneous growth of m and X does not suffice.

**Payoff.** An affirmative answer gives
\[
 \limsup_m\limsup_X
  \Pr_e\!\left(\min(F_+(e),F_-(e))\ge\theta\right)>.0255 .             \tag{2}
\]
For arbitrarily large fixed m and unbounded X this gives \(>.0255\) of the **distinct** e. Each supports \(\gg X/L^2\) primes q of **each** prescribed class with the indicated hit. Unique factorization applies to these eventually disjoint cells. The same e is squarefree with exactly m prime factors, all tending to infinity, and \(\log e=m(16^m-1)\log L/15+O(1)\). Thus both partners are at the **only** power scale, replacing q while keeping the **whole polylogarithmic factor** fixed. This is not the two-power-pool problem [SV](../batch12/same-pool.md) or the either-end replacement proved [here](common-anchor.md). The q's differ modulo 3; for a fixed e even the two resulting prime outputs are separated by at least \(e-4\). This is an approach to identifying persistent signs, not a proof for multiplier 1.

## 2. True inputs: slice means and uniform cap

Write \(D=3\prod_{\ell>3}(1-(\ell-1)^{-2})\), with products over primes unless indicated. Then \(D\ge9/4\), by comparison with the product of \(1-j^{-2}\) over **all integers** \(j\ge4\). Uniformly in e and either v, as X increases at fixed m,
\[
                      0\le F_v\le4D+o(1).                             \tag{3}
\]
Indeed for \(\ell>3,\ell\nmid e\), exactly one reduced q-class modulo \(\ell\) is forbidden. Primes dividing \(6e\) cause no exclusions. For squarefree d composed of eligible primes the count of q's with \(d\mid eq-2v\) thus has density \(1/\varphi(d)\) relative to the cell. This is one reduced class modulo \(3d\) by CRT. Use [the maximum-over-classes version of BV just after (1.1)](https://arxiv.org/html/2505.00653v2#S1.E1) at both endpoints for the sum of absolute remainders up to \(y=X^{1/2}L^{-B_1}\) with \(B_1\) sufficiently large. Replacing the reference count by the true q cell count costs at most its fixed-modulus PNT error times \(O(L)\). The omitted prime divisors of e change the sieve product by \(1+O_m(L^{-m})\) and the dimension sum by \(o_m(1)\) since \(\sum_{\ell\mid e}\log(\ell)/\ell\ll_m L^{-m}\log L\). Apply [the dimension-one upper sieve, R1 §1](../../round01/sieve/r1-bv.md) at \(z=\sqrt y\), with \(F(2)=e^{\gamma}\). Its product is \((D+o(1))e^{-\gamma}/\log z\). All actual prime outputs exceed z. This proves (3).

For every sufficiently large fixed m there is a fixed integer K **independent of m** such that for each K-subset T of the indices,
\[
                   \mathbb E\left|\mathbb E_{t_T}F_v-D\right|^2=o(1).
                                                                         \tag{4}
\]
Use [Hughes v1, Theorems 12 and 36, second estimate](https://arxiv.org/html/2612.15815v1#S10) as in [R43 §2](../../round43/lead/one-change.md) with \(A=50,c=2,\vartheta=1/3,\kappa=1/20,\ \nu=2v\), at \(x=X\prod_iY_i\). The start \(m\log L\) exceeds \(C_\flat\log\log x\) once m exceeds \(2C_\flat\); it is below \((\log x)^\kappa\). The bands are separated by the required factor 16. Use the multiplicative indicators of the K chosen cells and an arbitrary bounded outer phase on the remaining product including q, which recovers all remaining coordinates. The tuple count is \(\gg_m x/[L(\log L)^m]\). All shifted outputs lie in \((x,2x]\) except at most two distinct boundary integers; for a given v each determines its tuple. Proper powers cost \(O(x^{1/2}\log^2 x)\). Thus the theorem gives an absolute-mean replacement by the short-sieve model even before averaging q. The factor \(\log(eq-2v)\) on primes may be replaced by L with relative error \(O_m(\log L/L)\), using (3).

For clarity the model is \(T(N)=1_{P^-(N)>w}\prod_{\ell\le w}(1-1/\ell)^{-1}\) with \(w=L^{B_2}\), a fixed power chosen above the Hughes minimum; take m large enough that every \(t_i>w\). Its average on q for either shift is \(D+o(1)\), uniformly in e. Use both Bonferroni truncations around \(100\log L\) on the forbidden classes at \(3<\ell\le w\). The moduli \(3d\) are \(X^{o(1)}\); BV as above applies, and the independent main term's omitted elementary symmetric sum of degree j is bounded by \((\sum_{\ell\le w,\,\ell>3}1/(\ell-1))^j/j!\). This is negligible at the truncation even after the \(O(\log w)\) normalizer. Averaging q and (3) now yield (4) from absolute mean convergence.

Write \(f_v(i,t_{-i})=\mathbb E_{t_i}F_v\). The orthogonal decomposition of \(F_v-D\) by its mean-zero coordinate supports shows
\[
 \mathbb E_{i,t_{-i}} |f_v-D|^2
       \le \frac{K-1}{m}(3D^2+o(1))+o(1).                              \tag{5}
\]
In fact terms missing at least K indices have total squared norm \(o(1)\) by summing (4) over the finitely many T at this m. Other terms survive the averaging over one random index with probability at most \((K-1)/m\). The original squared norm is at most \(3D^2+o(1)\) by (3) and the mean in (4). No convergence uniform over increasing m is being assumed.

## 3. Pricing the flip

Condition on \(i,t_{-i}\), use \(p_v\) for the proportion with \(F_v\ge\theta\), and b for the proportion qualifying in **both** signs. For \(s=(D-\theta)/(4D-\theta)\ge224/899\), (3) implies
\[
 p_v\ge s-\delta_v,\quad \delta_v\ge0,\quad
 \lim_{m\to\infty}\limsup_X\mathbb E\delta_v=0 ;
\]
indeed \(f_v\le \theta+(4D+o(1)-\theta)p_v\) and use (5). The exact conditional flip probability is \(2(p_+-b)(p_--b)\). Consequently
\[
 \Phi_{m,X}\ge2\mathbb E(s-b-\delta_+-\delta_-)_+^2
   \ge 2(s-\mathbb E b-\mathbb E(\delta_++\delta_-))_+^2 .
\]
Here \(\mathbb E b\) is precisely the left-hand probability in (2). Taking the indicated limits along the low-flip subsequences proves (2) since \(224/899-\sqrt{.05}>.02555\).

This loss cannot be improved from the slice means and cap alone in the following abstract sense. Use independent uniform coordinates on \(\mathbb Z/N\mathbb Z\). Color by their sum so every one-axis conditional distribution is the same. Give each sign a set of density \(s_\epsilon=(D-\theta+\epsilon)/(4D-\theta+\epsilon)\), with any overlap b between 0 and \(s_\epsilon\); set its value to \(4D\) on that set and \(\theta-\epsilon\) elsewhere, \(0<\epsilon<\theta\). Use integer rounding as \(N\to\infty\). The means tend to D, the overlap to b and the flip probability to \(2(s_\epsilon-b)^2\). Sending \(\epsilon\downarrow0\) recovers the bound throughout \(0\le b\le s\). This finite relaxation alone says nothing about actual primality.

**Attack directions.** With \(A_v=1_{H=v}\) and i random, \(\Phi/2=\mathbb E[(\mathbb E_i A_+)(\mathbb E_i A_-)]\), where \(\mathbb E_i\) averages coordinate i only. One can try to control the two thresholded sieving failures at the same small product, or prove that H is nearly fixed by most resamplings. The simple sufficient condition \(\mathbb E_i\mathbb E_e\operatorname{Var}_{t_i}(H\mid t_{-i})\le .20\) (outer i uniform) follows as a target from \(\mathbb E(H-H')^2=2\mathbb E\operatorname{Var}_{t_i}(H\mid t_{-i})\ge4\Phi\), not from (5). Resampling **all** coordinates or replacing a threshold of \(F_v\) by one of \(f_v\) changes the question.

## 4. A common binary stress test at the actual positions

In fact the known scalar inputs can coexist with \(\Phi\to1/2\) even with the local sieve and strong two-coordinate tests. Keep \(B_2\) and take fixed \(m>\max(110,B_2+2)\). Give each e an independent fair sign C. On every sampled \(N=eq-2v\) use a binary random label with success probability
\[
              1_{C(e)=v}\frac{2T(N)}{\log N},
\]
independent conditional on all C. These are legitimate probabilities for X large. Since \(N\equiv-v\bmod3\), one N fixes \(v,q,e\) and the individual small primes. No label conflicts occur. For fixed q and all other coordinates, the draws on a two-small-axis slice are independent without conditioning and have means \(T(N)/\log N\). Hence for each pair \(i\ne j\) and all complex separated weights \(u(t_i),v'(t_j)\) of modulus at most one,
\[
 |\mathbb E_{i,j}u(t_i)v'(t_j)\,[\xi_N\log N-T(N)]|\le L^{-50}
\]
holds simultaneously on every such slice with probability tending to 1. Indeed reduce to four real sign tests by convexity and splitting real and imaginary parts. With \(n_i,n_j\) the prime cell sizes, the Hoeffding bound for a sign test at threshold \(L^{-50}/4\) is \(2\exp(-c n_i n_j/L^{102})\). Its exponent dominates \((n_i+n_j)\log 2+O_m(L)\) since \(n_i\gg_m L^m/\log L\), even after the union over frozen data.

By the uniform model calculation in §2 and conditional concentration on the q cells of size \(\gg X/L\), the productive score at each e is \(2D+o(1)\) uniformly, the other is zero. For example, take tolerance \(1/L\) in the normalized score; the tail is at most \(2\exp(-cX/L^5)\), enough over the \(L^{O_m(1)}\) choices of e. All one-coordinate slices of C have proportions \(1/2+o(1)\) by the same concentration with tolerance \(1/L\) and a polynomial in L number of slices. Thus (3)–(5) hold for these labels and yet no e qualifies for both, and the flip rate tends to \(1/2\). This proves non-implication only for the specified tests; the labels are per-X, need not agree across X, and do not satisfy the definition of prime.
