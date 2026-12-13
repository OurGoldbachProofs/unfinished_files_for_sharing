# CP · rational bounds at unit intensity

A supplement to [critical rows §§1,4](critical-rows.md); take \(u=1\) and sample all odd q without conditioning. This uses the upper bound with one genuine prime, **not** the proposed distribution. Then
\[
 \liminf_X\Pr(Z>0)>.21997,\qquad
 .09139<\liminf_X{\cal T}_X\le\limsup_X{\cal T}_X<.78236.
\]
The inequalities are asymptotic, not cutoffs for a finite X.

Use \(z=31\) and let \(m=\mathbb E[\lambda\mid B_\ell:\ell\le z]\) with the ten random odd-prime bits through z. Start at 2 and multiply by \(\ell/(\ell-1)\) when the bit is set and \(1-1/(\ell-1)^2\) otherwise. Weight the bits independently with probabilities \(1/\ell\). Put \(y=1000\); round the following number strictly upward to the next multiple R of \(10^{-12}\):
\[
 \frac{1}{1-1/(2(y-1)^2)}\prod_{z<\ell\le y,\ \ell\text{ prime}}(1+(\ell-1)^{-3}).
\]
This bounds \(V_{2,>z}\) from above: dominate the omitted sum by the integral from \(y-1\) and the product by the geometric series. Therefore
\(\|\lambda-m\|_2\le\delta\), with \(\delta\) the similarly rounded upper bound for
\(\sqrt{(R-1)\mathbb E m^2}\). Here \(R=1.000104089117,\ \delta=.021885165387\).

Apply [IA](finite-interfaces.md) inside each of the finite classes at \(c=4R\). Average afterwards. The loss in switching the center of the absolute difference from \(\Psi(q)\) to m is at most \(\delta/4+o(1)\), by the divisor expansion and the mean-square computation in CP. The lower bound below also follows directly from (4) there by the unit Lipschitz bound for the periodic function \(x\mapsto\{x\}(1-\{x\})\). Using that latter, slightly weaker lower price gives the three rational tests
\[
 \mathbb E U_{4R}(m)>.21997,\qquad
 (\mathbb E\{m\}(1-\{m\})-\delta)/2>.09139,\qquad
 1-\mathbb E[mU_{4R}(m)]/2+\delta/4<.78236.
\]
In the middle expression expectation covers both factors. One could replace \(\delta\) by \(\delta/2\) there using the direct finite-class argument.

The routine `price` in `ia_check.py` does these three comparisons as fractions, using integer square roots only. Its separate finite-X illustrations use floating point for logs; neither the moments in those rows nor the observed TV distances prove an asymptotic formula.
