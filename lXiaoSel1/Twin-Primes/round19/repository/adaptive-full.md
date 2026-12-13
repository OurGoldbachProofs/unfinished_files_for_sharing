# R19b · Uniform arbitrary rows up to the .6 ceiling

**Paper addendum after feedback.** This strengthens (2)–(3) of [balanced switch](balanced-switch.md). It does not improve the unweighted tail again. The coefficient is now
\[
              K(u)=2/\min(.6,1-u).
\]
The proof gives the same assertion for a prime label \(X^{.2}<r\le X^{.5}\), with q any prime in \(I_j/r\); no ordering constraint between the two is required in this more general assertion. In fact r may be an arbitrary integer in that range with \(P^-(r)>X^{.2}\). Throughout, \(\alpha_{r,j}\) is arbitrary in [0,1]. Only prime labels in the original switch are used for the numerical corollary.

To see this, on each bin of u ending at t replace the large level by
\(D=X^{\sigma-50\delta},\ \sigma=\min(.6,1-t)\),
use \(D_0=X^{\delta/10}\) as before, and insert the q decomposition of [balanced switch §2](balanced-switch.md) on **all** bins. Here \(X^{.5}\le q\le2X^{.8}\). Controlling boundary cells and proper powers is unchanged; r can now be a single 1-bounded sequence on the allowed integers, with the same divisor-moment bounds. A count on a thin product strip before factoring is bounded by the corresponding sum of fixed divisor powers, not by assuming a unique r. The original coprimality correction still vanishes identically after recombination.

A medium axis again gives [R5 §2.1](../../round05/repository/prime-support-transfer.md). If only one long free axis occurs, use [balanced switch §2](balanced-switch.md) with the exponent \(t+10\delta+\sigma-50\delta+\delta/10\le1-39.9\delta\). No medium and no long would make q too short. If there are two long axes, the smaller has dyadic scale \(N=X^\nu\) with
\[
              1/3+\delta<\nu\le .4+O(1/L).
\]
A third is impossible. Select that smaller long axis instead as the rough SW coordinate: its coefficient is a clipped rough unit or logarithm, hence SW by [R5 §2.3](../../round05/repository/prime-support-transfer.md); it is **not** the r sequence. For the large Rosser tuple use the two capacities in exponent units
\[
       \nu-2\delta,\qquad \sigma-\nu-48\delta.
\]
They are positive and sum to the large level exponent. Positive Rosser odd cubic tests imply all square-prefix tests, using the previous odd test for an even index. The descending greedy assignment fits since the remaining capacities always sum to at least twice the next exponent. Freeze on each occupied dyadic cell and append the small label to slot one. All order and prefix comparisons separate exactly as in R5 §2.1. For [Pascadi v2, (4.15)](https://arxiv.org/html/2505.00653v2#S4), slot three is empty, the first exponent has margin \(1.9\delta\), and the last two left exponents are bounded by
\[
      \sigma+\nu-48\delta\le 1-48\delta+O(1/L),\qquad
      5\sigma-3\nu-240\delta\le 2-243\delta.
\]
All fixed dyadic factors are absorbed. This proves the required distribution with the original arbitrary r weights. The linear sieve cutoff \(X^{.2}\) gives \(2<(\sigma-50\delta)/.2<3\); finish as in the previous proof.

In [balanced switch §3](balanced-switch.md), replace \(12W(.4)\) by \(10W(.4)\) in the all-small fee bound, and \(8W(.4)\) by \((20/3)W(.4)\) in the other fee. The largest upper fee at the tabulated cutoffs is below \(1.913\); [swap_full.py](swap_full.py) takes 1.92. Thus
\[
 U\le1.92 C_3+o(H),\qquad
 \big[U\ge \xi M-o(H),\ 0<\xi\le1\big]\ \Longrightarrow\
 D/T\le1-.01086\,\xi+o(1).
\]
No positive retention has been assumed in the first inequality or proved in the second.
