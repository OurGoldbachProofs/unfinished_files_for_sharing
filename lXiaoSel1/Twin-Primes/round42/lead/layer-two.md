# R42b · A common large prime on each exact layer of the multiplier

This combines [ordinary two-coordinate deletion](ordinary-two.md) with [the elementary mass bounds in §2 here](../repository/layers-and-progressions.md). The same Hughes v1 input is used. In particular, clustering at powers of the smallest permissible prime does not require deleting any layer from the assertion.

## 1. Quantifiers

Fix \(0<\lambda<\rho<1,\ C>0\), and take any fixed finite nonempty set \(\mathcal H\) of nonzero even integers. Put \(B_*=2\prod_{h\in\mathcal H}|h|\); let \(p_0\) be the least prime not dividing \(B_*\). Use the parameters of ordinary-two, except that the Hughes saving is now \(A>110+10(C+2)(1+\log p_0)\) chosen **before** K, and the number of cells in band i is \(\lceil100(k+\ell+2)w_i\rceil\). As before \(\alpha,\beta\) are chosen after K. Choose \(1\le k\le C\ell\). Use the reciprocal law on integers d coprime to \(B_*\) with \(\Omega(d)=k\), either
\[
 X^\lambda\le D_1<d\le D_2\le X^\rho,\quad J=\log(D_2/D_1)\ge nL^\beta,
 \qquad\text{or}\qquad
 1\le d\le D_2,\quad X^\lambda\le D_2\le X^\rho.
\]
Keep the other sampling rules of ordinary-two §1 including the uniform prime q; replace \(G(d)\) in the definition of \(F_h\) by
\(G_h(d)=\prod_{p\mid dh,\ p>2}(p-1)/(p-2)\).
Then
\[
 \boxed{\displaystyle
       \mathbb E\sum_{h\in\mathcal H}|F_h-1|^2
             \ll_{\lambda,\rho,C,\mathcal H,\alpha,\beta} k^{-1/2}.}     \tag{1}
\]
In particular along **any** \(k\to\infty\) within this range, with probability \(1-O(k^{-1/4})\), simultaneously for each h the count of prime outputs at the same d, q and two cells I,R is
\[
           (1+O(k^{-1/8}))\,S G_h(d)|I||R|/L .
\]
Each corresponding input \(dquv\) has exactly \(k+3\) prime factors counted with multiplicity. Different shifts may use different u,v. With a fixed desired tolerance and probability, any sufficiently large **fixed** k also suffices by (1), but this says nothing at k=0. All statements are as X tends to infinity and involve no claim of an effective starting point.

## 2. Proof

Let \(V_j\) denote the reciprocal mass at \(\Omega(d)=j\) in this range. Put a tilde for the enlargements by \(\exp((k+2)L^\beta)\) in either direction (only upwards for the initial segment). The elementary estimates of [layers-and-progressions §2](../repository/layers-and-progressions.md) applied with \(C+2\), or the same construction with the slightly increased width, give
\[
 V_k\gg L^{-1-C\log p_0},\qquad
 \widetilde V_{k+j}\ll V_k R_k^j\quad(0\le j\le2),\qquad
 R_k=1+\ell/k .
\]
Indeed the interval length is enlarged by at most a fixed multiple, and the coefficient sequence there has successive quotients \(\ll1+\ell/k\) at the required indices. We use this solely for coarse mass estimates.

Apply §2 of ordinary-two with terminal vectors satisfying
\(\Omega(e)+|\mathbf m|=k+2\), the coprimality condition on e, and e bounded above by \(D_2\) and below by \(D_1\exp(-kL^\beta)\) in the interval case or 1 in the initial case. No high-count discard is needed. The repeated-window mass is \(O((1+L)\exp(-L^\alpha))\), negligible relative to \(V_k\). All products of the ratios of the at most \(k+2\) sampled primes to their cell endpoints are \(\le\exp(.01)\); the enlarged q measure still dominates. The one-cell estimate is unchanged: extra prime divisors of the fixed h can be inserted into the exceptional primes, and \(G_h\) is precisely the adjusted model factor since \((d,h)=1\).

Write \(\Sigma\) for the sum over such e and vectors with weight \(w(\mathbf m)/e\). By the permutation cancellation, and cancelling one or two ordered slots in the same band,
\[
 \Sigma1\le\widetilde V_{k+2},\qquad
 \Sigma\sum_i m_i^2\le\sum_i\left(b_i\widetilde V_{k+1}
                                      +b_i^2\widetilde V_k\right).
\]
The first term in parentheses is for \(m_i\), the second for \(m_i(m_i-1)\). Both residual products remain in the enlarged range. Cauchy gives
\[
                \Sigma \max_i m_i\ll V_k\sqrt n\,R_k^{3/2}.            \tag{2}
\]

The analogue of ordinary-two (5), with \(G_h(e)\), is \(O(V_k L^{-1/4})\). The outer coefficient recovery is unchanged: the exact-layer condition involves only e and the vector. There are at most \(2^{n+k+2}\) vectors and \((k+2)^K\) choices of positions, and \(O_{K,C}((\ell L^\beta)^K)\) choices of the K selected cells. Hence the discrepancy times the \(O(L)\) pointwise bound costs
\[
 \ll 2^{n+k+2}(k+2)^K(\ell L^\beta)^K L^2
                          (L^{-A}+X^{-1/2+o(1)}) \ll V_k L^{-1}.
\]
The model error and relative prime-log replacement cost \(O((k+2)^K\widetilde V_{k+2}L^{-2})\) in integrated squares apart from this discrepancy; these costs fit too.

Finally the components missing fewer than K bands cost at most
\(O((k+2)\Sigma\max_i m_i)\) by the one-cell moment and slot counting. Including the remaining components, dividing by \(V_k\binom n2\) and using (2), the total price per h is
\[
 \ll \frac{(k+2)^2}{n^2}L^{-1/4}
          +\frac{k+2}{n^{3/2}}(1+\ell/k)^{3/2}\ll k^{-1/2}
\]
because \(n\asymp\ell\) and \(1\le k\le C\ell\). The discarded repeated mass and the change from \(G_h(d)\) to \(G_h(e)\) are smaller, as in ordinary-two. The stated finite sum and count assertions follow by Markov and the variation of the reciprocal weights within cells.
