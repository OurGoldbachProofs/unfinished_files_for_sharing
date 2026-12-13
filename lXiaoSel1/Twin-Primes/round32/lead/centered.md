# R32 · A centered complementary kernel on the real shifted-prime row

**Paper reduction. No EH assumption in the reduction. The remaining signed bound is open.** We keep the exact integer samples of [R31](../../round31/repository/signed-second.md), including its leading F (four primes, three marked) and PF (both directions added). We do not assume small twin mass. Three changes are useful: account for the singleton bias algebraically, bound the ordinary small-part error with its *translated* Gram profile and its zero mean, and price the last five parts only after symmetrizing.

## 1. Statement and tests

Write \(e=\epsilon\in(0,1/4400]\), \(a=.144,\ b=.272,\ R=3/2,\ \alpha=23/19\), and use
\[
 q(t)=
 \begin{cases}
   \alpha t-t^2&0\le t\le1,\\
   (4/19)(t^3-3R^2t+2R^3)&1\le t\le R,\\
   0&t\ge R .
 \end{cases}
 \qquad K_e(z)=z^2-\alpha e z+e^2q(z/e)\quad(z\ge0).
\]
Thus \(q\) is continuously differentiable and \(K_e=0\) through e. Put \(A_j=1/(j+1)-\alpha e,\ c_3=154,\ c_{j-1}=A_j c_j\) for \(j=3,2,1,0\). Denote by \(W_e\) the R31 triple test with the replacement
\[
 W_e(x,y,z)=\frac{1_{a<x,y,z\le b,\ v=1-x-y-z>b}}{6xyzv(v-\alpha e)}
\]
(zero off this support). Use exactly the integer measurement (2) of R31, including the presieve, the cap of 40 only above .001, and the range \(X^{.49}<d<X^{1-e}\), but replace K by \(K_e\) and the price by
\[
 \Psi_e(D)=\sum_{j=0}^3 c_j\!\!\sum_{A\subseteq_o D,\#A=j}x_A
       -\sum_{A\subseteq_o D,\#A=3}x_A W_e(A).
\]
Here the labels are ordered without replacement, \(x_A\) their product. Call this test \(\mathcal D^*_{h,\sigma}\). On total \(\le1\), \(\Psi_e\) is nonnegative: \(W_e\le174\) below, \(c_2>20\), and the ordered triple-product sum is at most the pair-product sum. Only the Möbius sign remains outside the discrepancy.

For either direction and the same f as R31,
\[
 \liminf_{\sigma\downarrow0}\liminf_{X\to\infty}
     (J_h+c_{-1}PP-\mathcal D^*_{h,\sigma})\ge 2f-Be-.00001.              \tag{1}
\]
One can use **B=489** with R31's classical BV density bound alone. With the additional [R20 fourth upper sieve (test A)](../../round20/correlation/fourth.md) one can use **B=414**. In all cases \(c_{-1}<154/24\).

For example, at \(e=.0002\), i.e. top modulus exponent .9998, using the latter bound, a same-order lower limit of at least \(-.038\) for the **two-direction average** of this signed measurement implies \(\liminf(PF+(154/12)PP)>.1839\). If instead keeping the old top exponent .99995, the new test only needs an average at least \(-.10\) for the last conclusion with .184 in place of .1839. Neither signed lower bound is known. The tests are **not identical** to R31 or to each other. With B=489, \(e=1/5400\) and threshold \(-.03\), one obtains \(>.1844\). These are sufficient thresholds, not estimates of the true discrepancy or a solution to the separate ZZ condition.

## 2. Density comparison and centering

Adopt the partition measures of R31 after a subsequential limit at fixed \(\sigma\). Write \(\nu\le C\mu_{\sigma,1}\) for the true shifted-prime row, with \(C=4\) by [R31 §2](../../round31/repository/signed-second.md). Alternatively one may take \(C=3.269\). Indeed on any fixed ordered box of prime exponents above \(\sigma\), use the actual combined transfer in [CI §3](../../round20/sieve/CI-folded.md) with the positive Rosser majorant through .2 of [test A](../../round20/correlation/folded-semiprime.md) and its fourth improvement. The placements in the latter use a medium SW axis, or one/two free long axes, not the exact number of original primes: after choosing the distribution slack smaller than \(\sigma/3\), an individual axis up to \(1/3+\delta\) is a medium prime; otherwise there are at most two long primes and CI's one or two HB3 expansions apply. Give the output a separate true small cutoff \(X^\eta\), with \(\eta\) below \(\sigma\), and use the same order of limits as in CI. Large labels on the output overlapping a fixed input prime have relative main-term cost \(O_\sigma(X^{-\sigma})\) in the progression density; the finite reciprocal sum of labels at fixed \(\eta\) and the small-cutoff errors are handled as in CI. No input depends on the output and all exponents are frozen before sending these auxiliary slacks to zero. The price is at most \(10/3-.06501144<3.269\) times the ordinary box mass. Boxes enlarged from outside give the measure assertion as in R31. This optional replacement is not needed for B=489.

For a residual list U of total \(\rho\), let \(C_e(U)\) be the alternating subset sum of \(K_e(\rho-\sum T)\) as in R31 (6); let \(E_e(U)\) be the alternating subset sum of \(e^2q(\sum T/e)\). Then exactly
\[
 C_e(U)=(\rho^2-\alpha e\rho)1_{\#U=1}
             +2u_1u_2\,1_{\#U=2}+(-1)^{\#U}E_e(U).                      \tag{2}
\]
The empty list contributes zero. Uniformly over \(\rho\ge6e\), the last term integrates to \(o(1)\) against \(\mu_{\sigma,\rho}\) as \(\sigma\downarrow0\) at fixed e. In fact the ordinary integral of the left side is
\(\int K_e(\rho-s)n(\rho-s)\,dM(s)\), restricting \(0\le s\le\rho-e\), with the unselected density n and signed selection measure M of [R30 §2](../../round30/repository/parity-split.md). There is no empty-remainder term since \(K_e(0)=0\). Replace n by \(d_*/\sigma\) with negligible error by Buchstab convergence and total variation \(O(1/\sigma)\) of M. Integrate by parts with \(M([0,s])=\mathcal D(s/\sigma)\), Dickman, to get
\[
 d_*\int_0^{(\rho-e)/\sigma}\mathcal D(v)K_e'(\rho-\sigma v)\,dv
       =2\rho-\alpha e+o(1).
\]
Here \(d_*\int\mathcal D=1\) and \(K_e'\) is uniformly continuous. The first two terms on the right of (2) integrate to \(2\rho-\alpha e-2\sigma\). Consequently in the signed difference \(\delta_A\) at fixed selected marks A one may subtract an additional \((C/2-1)\mu_{\sigma,\rho}\) **only on the last term**, paying \(o(1)\). This puts the remaining absolute domination constant at \(C/2\) rather than \(C-1\). It does not center the true unknown row by assumption.

## 3. The small residual price

Write \(f_0=q'\) on the positive half-line. One has \(\int_0^R|q''|^2=100/19\). The limiting ordinary squared norm of the appending difference \(\Delta_u E_e\) on a residual total at least \(2Re+e\) is
\[
 e^3 J(u/e),\qquad
 J(t)=\int_0^R (f_0(x)-f_0(x+t))^2\,dx .
\]
This is precisely [R31 §3](../../round31/repository/signed-second.md)'s translated Gram argument: the unshifted profile is \(-e q'(x/e)\), obtained by expanding in \(S_s\) with coefficient \(q''(s/e)\); the error in the squared norm is \(o(1)u^2\) uniformly, since that coefficient extended by zero has bounded variation. In particular \(J(t)\le (100/19)t^2\).

For \(\rho\ge6e\) mark the minimum \(u\le Re\) (otherwise \(E_e=0\)). The ordinary mass of the remaining u-rough list is at most \(.57/u\), since \((\rho-u)/u\ge3\). Indeed on \([2,3]\) Buchstab is \((1+\log(t-1))/t\le .57\) by \(\log(1/.57)<.57\) and the log tangent, and the bound propagates by integration. The remaining total exceeds \(2Re+e\). Cauchy–Schwarz now gives
\[
 \int |E_e|\,d\mu_{\sigma,\rho}
  \le e\sqrt{.57}\int_0^R \sqrt{J(t)}\,t^{-3/2}dt +o(1)
  <3.14e+o(1).                                                       \tag{3}
\]
[profile.py](profile.py) computes an upper bound with rationals only. Set \(t=R x^2\); divide the unit x interval into 2000 cells. On a t interval \([u,v]\) with \(u>0\), the ratio \(\sqrt{J(t)}/t\) is at most both \(10/\sqrt{19}\) and \(\sqrt{J(u)}/u+(1-u/v)10/\sqrt{19}\), by translation and its derivative bound. On the first cell use only the former. Integrate the squared polynomial on the exact pieces cut by \(0,1,R,1-u,R-u\); square roots are rounded upward.

On residual totals through \(6e\) use instead the ordinary **free-list** integral
\[
          \int_{\sum U\le6e}|E_e(U)|\,d\mathcal N_\sigma(U)
                                     \le44e^2+o(1).                   \tag{4}
\]
As in R31, mark the minimum u and use remaining mass at most \(6e/u\) including the empty list. Embed the remaining list in total \(10e\) by appending a part \(10e-\sum U'\ge4e>Re\), invisible to the profile. The reverse deletion need not be unique: in the fixed-total integral sum over every admissible deleted index of length t with weight t (the reciprocal from eliminating that index cancels). The test is unchanged on deleting any such index and the total of these weights is at most \(10e\). Its squared integral is thus at most \(10e\,u^2((100/19)e+o(1))\); integration costs \(2\sqrt{6\cdot10\cdot R\cdot100/19}\,e^2<44e^2\). Here we do not claim centering.

## 4. Five-part symmetry and elimination

For each triple \(W_e\le174\) by the same vertex argument as R31 (the log of the denominator is concave). The average of \(W_e\) over the ten triples of **any five-part list** of total one is at most 154. If any part is outside \((a,b]\), at most four triples can contribute. Otherwise every leftover pair sums to \(>b\) since \(2a>b\), and the symmetrized reciprocal is convex on the closed constrained box, since each denominator is log-concave. Every vertex is a permutation of \((a,a,1-2a-2b,b,b)\). At \(e=1/4400\) its average is \(<153.656\); smaller e only decreases the price. This permits a lower coefficient than the single-triple maximum without discarding a true unfavorable term.

Keep the signed relative densities \(h_j\) and their Lebesgue integrals \(M_j\) of R31 §4. Use the same \(U_j\) there with \(C_e\). From (2)–(4),
\[
 U_j=A_jM_j+M_{j+1}+\xi_j,\qquad
 |\xi_j|\le \frac e{j!}\left(\frac C2\,3.14+(C-1)44je\right)+o(1).
\]
For \(j=0\) there is no small-total case; for \(j>0\) its volume density is at most \(1/(j-1)!\). For \(U_3(W_e)\) the singleton is \(J_h-f\), since \(W_e(v-\alpha e)\) is the original F density in its three marked coordinates. The residual total v is \(>b\), so the error price is at most \(.392e(C/2)3.14+o(1)\) by \(\int W_e\le f/(b-\alpha e)\). The pair contribution is bounded above by
\[
 \int W_e h_4\,dA\,dt
 \le154(M_4+1/24)-f+o(1).
\]
Indeed \(1+h_4\) is nonnegative and symmetric in all five parts; the uniform integral subtracted is \(\int(v-2\sigma)W_e\,dA\ge f-o(1)\).

Telescope \(\sum_{j=0}^3(-1)^j c_j U_j=c_{-1}M_0-154M_4+\sum(-1)^j c_j\xi_j\), where \(M_0=PP-1\). Move the five-part term using this equality. The signed integral left is \(U_3(W_e)+\sum(-1)^j c_j U_j\), priced by \(\Psi_e\) with the negative triple sign for the same reason as R31. The total debit, excluding the cap on large factors, is at most
\[
 e\left[\frac{154\cdot10}{24}
       \left(\alpha+\frac C2\,3.14+(C-1)132 e\right)
          +.392\,\frac C2\,3.14\right]+o(1).
\]
Here \(154/24-c_{-1}\le(154/24)10\alpha e\) and \(\sum c_j/j!\le154\cdot10/24\). The bracket is below the respective B in (1). This pays the exact bias once.

Finally [R31 §5](../../round31/repository/signed-second.md) applies unchanged to the ordered-selection conversion, large-label tail and low moduli: the high-total ordinary absolute price of \(C_e\) is \(<3\) by (2)–(3), and its free-list price through \(6e\) is \(<(36+6\alpha+44)e^2<.001\). All mark coefficients used in its absolute proof are bounded by the original ones, and the threshold 38 and cap 40 are unchanged. Only this tail uses the extra .00001. Ordinary BV below .49 and the same iterated limit give (1).
