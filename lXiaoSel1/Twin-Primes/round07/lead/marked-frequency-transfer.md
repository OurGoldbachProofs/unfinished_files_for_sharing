# R7 | What the marked transfer controls, even at high frequency

This is an application conditional on the cited preprint estimates, **not** an independent proof of the underlying operator bound and not an assumption of Artin's conjecture. The next [curved-spectrum reduction](curved-window.md) does not depend on this preprint.

## Statement and dependency audit

Use the cells, \(J_\gamma,U_\gamma,\alpha_\gamma=J_\gamma-U_\gamma\), and \(B_j,b\) in [the R6 proposal](../../round06/literature/third-integer-covariance.md). The scalar product is \(m=qh\in(X,2X]\); \(q\) prime with \(X^{.175}<q\le X^{1/2-\delta}\), coefficients \(|\xi_q|\le C\), including adaptive ones. Write \(m-1=bk\), with k the full part supported on all primes of the chosen K groups j and b what is left. R6 section 2's finite grid is important: \(\gamma\) is fixed on the cell, not chosen separately for each prime. The actual h dyads obey \(X^{.49}\le H_h\le X^{.90}\) for large X.

Inputs checked against the [pinned Artin section](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Primitive-roots-for-every-admissible-integer-base-October-4-2026/build/sections/08-type-ii.tex#L99-L122) are:

1. The stated coefficient criterion extracts the **minor-operator approximation and major-form bound** of the Poisson--Dirichlet paper. It permits both axes to be supported on W-rough numbers (\(W=\exp(L^{.24})\)), with a full small-character and frequency test on the h axis and no such hypothesis on q. It is not the prime-only theorem and does not say that an arbitrary function of q and b is permitted. The marks attach to \(qh-1\), not the actual tested \(qh+2\).
2. In the [proof for rough products](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Primitive-roots-for-every-admissible-integer-base-October-4-2026/build/sections/08-type-ii.tex#L321-L536), only j=1 and 2 are needed. The ordered two-prime contribution has coefficient 1/2 and the squares cost \(O(\sqrt{H_h})\); its continuous density times L is \(\log((v-\gamma)/\gamma)/v\) above \(v=2\gamma\), zero below. Low-frequency character counts still follow by SW dyad by dyad and matching the small-prime proxy, hence the discrepancy has arbitrary logarithmic saving after partial summation up to each fixed log power. At higher frequencies the quoted long prime polynomial bound holds in each prime slot, on every subinterval; fixing the other slot and summing costs only logarithmic factors. In the proxy multiply the high-frequency estimate by the bounded-variation profile \(v\,d_\gamma(v)\). Both high-frequency estimates go up to absolute frequency strictly below \(X^2\). No large character modulus is needed.
3. The signed slope matches the true rows in aggregate. In particular, the loss from nearly coincident q and r at the moving cutoff \(r\le X^\gamma\) is \(O(\sigma X/L)\) in logarithmically weighted hits by the two-linear-form upper bound, and cannot be priced by the bare size of the cell alone. In the proxy calculation the Bonferroni modulus \(qe\le X^{1/2-\delta/2}\) has a unique large prime q. The normalized Euler factor is \(S_W=2\prod_{2<p\le W}(1-(p-1)^{-2})\), against \(X/(q-1)\). The q coefficient is then unrestricted within its bound. These computations verify the adaptations, not all upstream estimates.

## A full-band consequence

For any fixed \(A,C'>0\), choose K large as in the criterion. With one fixed cell, uniformly in real \(|\tau|\le X^2/2\),
\[
 \sum_b\left|\sum_{\substack{q,h:\ b_j(qh-1)=b\\X<qh\le 2X}}
      \xi_q\alpha_\gamma(h)B_j(qh-1)(qh)^{i\tau}\right|
     \ll_{A,C'} X L^{-A}.                                      \tag{1}
\]
The same holds with \(k^{i\tau}\) or \((qh-1)^{i\tau}\) in place of \((qh)^{i\tau}\) for \(|\tau|\le X L^{C'}\). Each individual sum uses a single frequency across all b. The absolute value per b is genuine, not an assumption about signs.

Indeed use \(\alpha_\gamma(h)h^{i\tau}\) and \(\xi_q q^{i\tau}\). The criterion only requests the long estimate at \(|t|\le 2H_hH_q L^B\) for each fixed B. After the twist, \(|t+\tau|<X^2\) for all sufficiently large X, uniformly. Choose the low/high split by the size of \(t+\tau\), not t. This proves the needed scalar condition even near \(t=-\tau\). Put the conjugate sign of each inner sum in the permitted function of b. To retain the product cut, use dyads and relative q intervals of width \(L^{-A-5}\) within them. Constant h endpoints cost \(O_K(X L^{-A-5}+\sqrt X)\) in total since \(\sum_q1/q=O(1)\). The source accuracy is chosen large enough to sum the rectangles. To obtain \((qh-1)^{i\tau}\), additionally multiply by \((1-1/(qh))^{i\tau}\), which has total variation \(O(|\tau|/X)\) on the product interval; partial summation works uniformly for arbitrary subintervals of that product interval by the same rectangular argument. Finally \(k^{i\tau}\) costs the harmless phase \(b^{-i\tau}\). A fixed power of L in the losses is absorbed by first increasing A and then K. The original printed prime-only theorem's log-sized twist restriction would not by itself justify this extension.

By triangle inequality one can now allow a common set of up to \(L^C\) such frequencies (or intervals of total length \(L^C\) with a common integrable majorant of \(L^1\) norm \(L^C\)) and adaptive coefficients bounded by a fixed log power **for each b**. An arbitrary b-dependent threshold on k is possible as well: use Perron at \(qh\le b\lfloor T_b\rfloor+1+1/2\), truncate at \(X^{3/2}\), and place the threshold power in the b coefficient; the half-integer gap costs \(O(X^{-1/2})\) per point. See [the independent joint interval and congruence version](../literature/sharp-erased-fiber-tests.md).

## Why it is not the desired correlation

Equation (1) permits the *same* \(\tau\) on all fibers, with the displayed aggregate extensions. It does not permit independently choosing an arbitrary oscillation of k on each b. In particular, the true weight \(\theta(bk+3)\) has no established low-cost expansion of this form. Fixing q within a b fiber typically determines k by \(bk\equiv-1\bmod q,\ k<q\), so a function of b and q would be a much stronger hypothesis. The R6 conditional covariance therefore remains a real signed quantity; the transfer removes its fiber mean and the explicitly budgeted probes, not the whole signal.

In the R6 normalization the two sufficient discrepancy budgets may now be taken to be .547 for \(\xi=1\) and 1.225 for the secant selector: \(2.155+.547<2.70230\) and \(2.155+1.225=3.38\). Meeting either budget is open.
