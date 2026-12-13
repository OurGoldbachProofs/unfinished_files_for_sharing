# R49a · Arbitrary selected rectangles up to, but not at, the balanced endpoint

**Scope.** Paper extension of [R44 powered](../../round44/repository/powered.md), with its elementary completion and the small-conductor projection of [R43 boosted](../../round43/repository/boosted.md). We adjust the two modulus slots in that argument. No smoothness or Siegel–Walfisz property of either selector is assumed. This is an **upper** price for one sign, not an asymptotic, and uses only the elementary completion in R44 rather than Pascadi's spectral input. All logarithmic exponents below are fixed.

## 1. Uniform claim

Let \(0<t\le1/10\) be fixed. Let \(NM=X,\ L=\log X,\ N=X^{1/2-t+o(1)},\ M=X^{1/2+t+o(1)}\). Let e be any odd positive integer \(\le X^{t/10}\), and \(a=\pm2\). In the ranges \(N<p\le2N,\ M<q\le2M\) of primes let \(A(p),B(q)\in[0,1]\) be arbitrary. Write
\[
 j_0=\tfrac12-1.1t,\quad v_0=1.2t,\quad
 d_1=\tfrac12-1.15t,\qquad d=d_1+v_0=\tfrac12+.05t.
\]
With \(S,G(e),\mathcal M_T\) as in R43 boosted (1), using these p and q ranges, we have for any fixed \(A_0>3,\ \epsilon>0\), for sufficiently large fixed B in \(T=L^B\),
\[
  \sum_{p,q} A(p)B(q)1_{\mathbb P}(epq-a)
  \le (2/d+\epsilon)\frac{S G(e)}L\mathcal M_T
           +O_{t,A_0,\epsilon}(X L^{-A_0}).                           \tag{1}
\]
The absence of a power of e in the additive error is essential. Here \(\log X=\log(NM)\), **not** \(\log(eNM)\). The small conductors in \(\mathcal M_T\) are not discarded. As usual one fixes all exponents, then takes X large enough that the \(o(1)\) in the two scale exponents has magnitude \(<.001t\) and tends to zero. In particular the price applies when \(\log N/ \log(NM)\) approaches its limit after a change of center by a subpower multiplier.

## 2. Modulus budget

In [R44 powered §§2–3](../../round44/repository/powered.md) replace the respective j and v exponents .346 and .165 by \(j_0,v_0\), retaining the original variables \(m=q,n=p\) and testing \(emn\equiv a\bmod jv\). We recall the checks to avoid extrapolating a smooth-selector theorem. We require moduli coprime to \(2e\). Both factors are strictly below N. In fact \(N^2 X^{v_0}\le X^{1-.8t+o(1)}\), \(N^2 X^{5v_0}\le X^{1+4t+o(1)}\). With \(v=d' r\) split at \(z_0=X^{1/(\log L)^3}\), the discarded \(d'>y_0=X^{1/\log L}\) has the same arbitrarily small harmonic tail, using distinctness of pq. Take \(s=jd'\), let \(S_0\) denote the product of the j and \(d'\) dyadic scales, and \(R\) the r scale. Then
\[
        S_0/N\le X^{-.1t+o(1)},\quad
        R/N\le X^{-.5+2.2t+o(1)},\quad
        S_0 R/M\le X^{-.9t+o(1)}.                                    \tag{2}
\]
These are the short-axis and single-progression savings in the projection proof. Conductors \(\le T\) on the full modulus all divide s, so their full correction is the same as in R44 with the unit factor \(\chi(e)\). The smooth square on the complete m interval removes the arbitrary long weights. Its zero mode includes all characters modulo s; the low ones are subtracted as in [R4 (3)–(6)](../../round04/sieve/r4-sw-projection.md), leaving a large-sieve cost in the square of \(L^{O_A(1)}(1/T+S_0/N)\) relative to \(MN^2/S_0\), for required precision A. The SW elimination of low modes in the prime-only version of R4 is **not** used.

For the raw-square discards use \(B_u=eu-a\) for \(u\asymp X\). We have \(B_u<X^{1.03}\); the divisor-moment bound R44 (3) and its proof are unchanged, since \(e\le X^{.01}\) and \((e,a)=1\). The close-pair correction after restoring the zero mode uses the first inequality in (2); a common prime of two rough r's is \(\ge z_0\), as before. A collision between s and \(r_2\) implies \(\ell^2\mid B_{mn_2}\) for some \(\ell\in[z_0,O(X^{1.2t})]\) and costs \(O(X/z_0)\) possible integers \(mn_2\), since \(2.4t<1\). These checks give the same arbitrary log savings for the discarded sets.

For the remaining nonzero frequencies use R44 (4)–(6), where the auxiliary symbol f is \((n_1-n_2)/s\) and \(H\ll L^6 S_0R^2/M\le X^{.3t+o(1)}\). When \(H<1\) there is no retained frequency. Removing the first phase costs \(O(L^6/(eX))\) per frequency, still negligible. The reconstruction of \(n_1\) from \(c=n_1r_2\) uses \(r_2<N\), and the recovery of j from \(n_1,n_2,f,d'\) uses \(f\ne0\). Thus at each nonempty frequency block the two terms bounding the squared ratio in R44 (6) are
\[
 e X^{o(1)}\left(\frac{S_0NR^3}{M^2}
         +\frac{S_0N^{1/2} R^{9/2}}{M^2}\right).
\]
In detail their respective exponents before e, up to \(o(1)\), are bounded by
\[
 \begin{aligned}
 j_0+(.5-t)+3v_0-2(.5+t)&=-.5t,\\
 j_0+(.5-t)/2+4.5v_0-2(.5+t)&=-.25+1.8t .
 \end{aligned}
\]
After e they are at most \(-.4t\) and \(-.25+1.9t\le-.06\), with \(o(1)\) added. The summation over \(d'\le y_0\) and all dyadic losses fit. This proves the projection bound R44 (2) with the new exponents and arbitrarily high fixed log precision. It is important that the nonzero phase is completed in the same free variable as in R44, not estimated by a claim of uniform distribution in a modulus-dependent residue.

Use the exact small-prime presieve through \(w=\exp(L^{.01})\). As in R43 boosted §§3–4 the Bonferroni auxiliary modulus \(w^{O(\log L)}=X^{o(1)}\) is admissible in the reserve \(j_0-d_1=.05t\). The large-sieve upper **sequence** here is the one-dimensional well-factorable linear sieve of that proof, at level \(X^d\) with split \(X^{d_1},X^{v_0}\) and sieve limit \(X^{d/2}\); no separate SW estimate on either row set is required. A large prime common with e has zero hits and its centering discrepancy costs \(O(X L^{O(1)}/w)\); the small-prime Euler correction is \(G(e)(1+O(L/w))\) as in R44 §4. The cost of projecting high conductors is made arbitrarily small by choosing B after the desired precision, then selecting the Bonferroni truncation constant. All outputs tested for primality exceed \(X^{d/2}\), giving (1).

## 3. Actual cells

Let W be the fixed product of the primes up to \(R_0\ge5\) and \(S_W\) as in [R43 one-change §1](../../round43/lead/one-change.md). Suppose \(e\equiv\pm1\bmod W,\ G(e)=1+o(1)\). Restrict p and q to fixed classes \(u,v=\pm1\bmod W\) and subintervals of their respective dyadic ranges of any relative lengths at least \(L^{-B_1}\), \(B_1\) fixed. Take \(a=2(e\bmod W)uv\) where \(e\bmod W\) denotes the representative in \(\{\pm1\}\). Then for sets A and B of arbitrary proportions \(\sigma,\tau\) within the two cells,
\[
  \frac{L}{S_W}\mathbb E_{p,q}
       1_A(p)1_B(q)1_{\mathbb P}(epq-a)
     \ \le\ \frac2d\left(\sigma\tau+\frac1{R_0-2}\right)+o(1).        \tag{3}
\]
To check this, the product of cell cardinalities is \(\gg X L^{-2-2B_1}\). Choose \(A_0>4+2B_1\). Apply the Bessel and Euler calculation in R43 one-change §2; at either prime scale the SW error on two endpoints can absorb any fixed power including \(L^{B_1}\). Removing the conductors sharing e affects none of the W factors and can only restrict the squared norm sums. Let the fixed sieve error tend to zero after taking the asymptotic upper bound. The estimates are uniform in the locations and the selectors. In particular \(e=\prod_{i\le K}p_i\) from any fixed number of disjoint subpower prime pools with minimum tending to infinity satisfies the size and Euler requirements.

Since \(2/d<4\), all four full legal rectangles of normalized mass \(1+o(1)\) at a given e force a positive proportion of mixed vertices in at least one cell, for \(R_0\) fixed sufficiently large depending on t. Indeed all four wrong-color losses can be made arbitrarily small, using the ordinary two-form upper sieve on the partner interval (length \(X^{1/2\pm t+o(1)}\)), so otherwise every product of the two required fractions would be \(>1/4\), impossible by multiplying the four alternating inequalities. This is **conditional on the four full counts**, which (1) itself cannot give. Both the common vertex and the varying prime are at least \(X^{1/2-t+o(1)}\). The endpoint \(t=0\) is not covered: it would lose both the first inequality in (2) and the strict price in (3).
