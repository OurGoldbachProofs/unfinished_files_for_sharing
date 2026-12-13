# HG · Do most records have a large set with no bad pair?

**Question, open here.** For integers \(m\ge4\) and large X use \(L=\log X,\ J=\lceil\log L\rceil,\ \beta=\log(1+.01/m),\ Y_i=\exp(16^{i-1}L^{1/m})\). Take independent uniform primes
\[
 b\in(X^{1/3},1.05X^{1/3}],\qquad h\in(X,1.1X],\qquad
 t_i\in(Y_i,e^\beta Y_i]\quad(1\le i\le m).
\]
A replacement of \(t_i\) uses a **different** prime in its interval preserving the bin \(\lceil J\log(t_i/Y_i)/\beta\rceil\). Put an edge between distinct positions i,j if for each sign the proportion of pairs of replacements giving
\[
                     6bh\,t'_i t'_j\prod_{l\ne i,j}t_l\ \pm1
                       \quad\text{prime}
\]
exceeds \(1/(32L)\). Each denominator is the number of available paired replacements. The successful pairs of primes may differ between signs. All bins are populated for sufficiently large X at fixed m. Write \(\omega\) for the maximum number of vertices spanning a complete subgraph. Is
\[
              \liminf_{m\to\infty}\liminf_{X\to\infty}
                        \mathbb E[\omega/m]>1/2 ?                    \tag{HG}
\]
The initial integer is **not** required to be prime. The issue is selecting many mutually compatible positions on a single record, not testing a single prescribed pair. A stronger target is that the displayed limit be one.

## 1. What a positive answer buys

Adopt [mobile-centers](mobile-centers.md) with \(Q=1\) and J as here. The proof is unchanged: the three-root bound only requires \(H=J,\ \tau=1/(mJ)\), and \(\log L\) bin count is within the K-slot budget. Equations (5) and (6) there apply also on the **unrestricted** product measure, taking the conditioning event to be the whole space. Thus the expected number of missing edges is \(O(m)+o_m(1)\); the mean fraction of edges tends to one, and the left side of (HG) is strictly positive by the independent set bound. The constant supplied in that proof is not above one half.

If (HG) holds, fix \(k=2\lfloor\sqrt m\rfloor\) center positions and force displacements of more than a quarter of their log intervals by the transport of that paper. These starts have eligibility tending to one, by [MT (6)](finite-interfaces.md). With probability bounded away from zero, starting at a genuine minus prime and making these changes, we have a single set of **more than half** the remaining positions on which every pair separately supplies both signs. Indeed the redrawn law is within vanishing TV of the unrestricted product sample, so the normalized expectation still exceeds \(1/2+\delta\) for some fixed \(\delta>0\). Removing the k center positions costs \(o(m)\) vertices, and the normalized size is at most one. One cannot deduce this for an exponentially rare center event by the same argument.

The near-product relation in mobile-centers (2) now has upper bound \((k+2)\beta/J\); the difference minus two is a nonzero multiple of the displayed common factor. Even two good pairs sharing a position need not give compatible **prime values** there. This is a transport question, not a claim that gap two follows.

## 2. Quantitative attacks and tests

Use \(F_\pm,D,P_j\) from that paper. If an edge fails, at least one of the two values \(P_iP_jF_\pm\) is at most \(1/24+o_m(1)\), since the logarithm of either output is \((4/3+o_m(1))L\) and unchanged draws have negligible mass even after multiplying by L. Put \(c=(1-1/(24D))^2\). A sufficient single statistic is
\[
 \limsup_m\limsup_X\frac1m\sum_{i<j}\sum_\pm
                    \mathbb E|P_iP_j(F_\pm/D-1)|^2<c/2 .            \tag{1}
\]
Indeed each missing edge costs at least \(c-o_m(1)\) pointwise. If e counts missing edges, Jensen's inequality gives \(\mathbb E(\omega/m)\ge(1+2\mathbb E(e/m))^{-1}\).

* In (1) the square uses two independent copies of the new pair in a fixed rectangle. The terms where either redrawn coordinate agrees are negligible even with weight \(O(L^2)\). One could seek cancellation after summing over small-prime positions on the remaining genuine four-variable rectangles. The missing saving is relative to an \(O(m)\) bound, not the much larger number \(m(m-1)/2\) of pairs.
* Alternatively let \(\nu\) be the largest matching of missing edges on a given record. Then \(\nu\le m-\omega\le2\nu\), by the vertex cover of endpoints of a maximal matching. It would suffice to have \(\limsup_m\limsup_X\mathbb E(\nu/m)<1/4\); the stronger target of limit one is equivalent to \(\mathbb E(\nu/m)\to0\) in the corresponding upper limits. Try to bound the **record-dependent** matching, separating concentrated losses at a few vertices from genuinely disjoint failures. Pairwise averaged errors \(o_m(1)\) at fixed m would suffice if available for *all* pairs, but an \(O(1/m)\) bound for each pair need not suffice.

## 3. A random matching invisible to fixed-pair tests at a vanishing scale

Here is an obstruction on integer positions, **not an arithmetic counterexample**. Take even m, write \(n=m/2\), and for each b,h independently choose a uniform perfect matching of the m positions. On that block give the two positions of each matched pair the same vector \(v\in\mathbb F_2^r\), with distinct vectors for distinct pairs, \(M=2^r\ge n\) minimal. Then use the construction in [SP §§2–3](../batch17/shared-partner.md): to each prime in position i attach independently a uniform vector \(x_i\in\mathbb F_2^r\), on each b,h block separately. The record has a color if \(\sum x_i=0\) and then its color is the parity of \(\sum v_i\cdot x_i\).

Each color has probability \(1/(2M)\), since two coordinates in different blocks of the matching give a surjective map onto the sum and parity. Two records differing on positions meeting at least two matched pairs have independent colors (including the no-color outcome). If they differ only inside one matched pair, the sum constraint fixes the combined vector there; hence they cannot have opposite colors, and the probability of the same specified color is \(1/(2M^2)\). In particular, as the two primes in any **matched pair** vary, there is at most one available color, with all other values fixed.

Put \(W_\pm=\Lambda_w(N_\pm)\) as in [shared-center §2](../batch17/shared-center.md), \(p_\pm=W_\pm/\log N_\pm,\ \Delta=p_+p_-\). Independently at each record, use a fresh draw activating both signs with probability \(\Delta\), or activating only the specified sign on a disjoint interval of length \(2M(p_\pm-\Delta)\) provided the record has the corresponding color. These lengths fit for large X at fixed m, since \(p_\pm=O((\log L)/L)\). The outputs have distinct residues modulo 3 between signs and unique factorizations after removing the shift. This gives a consistent binary labeling on the tested integers; let \(\widetilde F_\pm\) be the labels multiplied by the output logarithms.

The marginals are the model weights in expectation. The unaltered diagonal has the exact model cross-product expectation. For distinct records in the same b,h block, the same-sign product has expectation at most twice the model product, with equality of the predictions across at least two matched pairs. For two changed positions i,j, after averaging the matching the exceptional probability is exactly \(1/(m-1)\), regardless of those positions. Thus in the product law of the independent primes, with \(\mathbb E_{\rm lab}\) over the labels and matchings, for either sign
\[
 \mathbb E_{\rm lab}\,\|P_iP_j(\widetilde F_\pm-W_\pm)\|_2^2
                           \le\frac{D^2}{m-1}+o_m(1).               \tag{2}
\]
Indeed after expanding the square, equal draws in either coordinate contribute \(o_m(1)\) as above. For the other terms the conditional covariance is zero when i and j are unmatched and at most the model product otherwise. The average of the latter product is bounded by \(\|P_iP_jW_\pm\|_2^2=D^2+o_m(1)\) by the cell estimate. The one-slot analogue has upper bound \(D^2+o_m(1)\).

As in SP §3, we can realize (2) simultaneously for every pair with the label expectation removed, and also the one-slot bound, the unaltered cross-product comparisons averaged over b,h, and all prescribed fixed-logarithmic-precision rectangle estimates for \(\widetilde F_\pm-W_\pm\) on **at least three** free slots versus the remaining configuration. In detail the b,h blocks are independent and bounded by \(O(L^2)\) in the comparisons, so Hoeffding tolerates the \(X^{o_m(1)}\) possible small vectors and their pairs. With at least three free entries, two independent draws disagree in at least two matched pairs unless some coordinate agrees, of probability \(O_m(J/\min n_i)\) even with specified bins. Thus the variance of any fixed signed free-side average is \(O_m(L^2J/\min n_i)\). Average its absolute value over the complementary variables and concentrate over b,h as in SP §3: a failure probability \(\exp(-X^{1/2})\) for error \(L^{-R-3}\) beats the \(\exp(X^{o_m(1)})\) free-side sign patterns, for any fixed R. Convexity and splitting real and imaginary parts allow complex tests bounded by one.

On every matched pair in every specified bin rectangle at least one sign can only come from the independent double activations. Each has probability \(O((\log L)^2/L^2)\). All such rectangles simultaneously have double fraction below \(1/(100L)\) with probability tending to one by Hoeffding, since their sizes exceed every power of L and there are \(O_m(X^2)\) of them. Removing unchanged rows and columns costs at most a factor two for X large. Consequently every matched pair is missing on every record, and \(\omega\le m/2\) everywhere. This separates (HG) from a uniform *vanishing* mean-square error on every fixed pair and from the already paid multi-position tests. It does not exclude a proof using the number-theoretic structure of the labels.
