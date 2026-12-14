# R90 · Bare matching localization is removable, one slant per prime

**Paper proposition.** This note joins the [R89a exposure](../../round89/lead/derivative.md), its [R89b slant version](../../round89/lead/slant-transfer.md), and the [localized discriminant bound, R90s (1)](../sieve/discriminant.md) using [the projective intersection lemma](../literature/mobius.md). Only the last **moment** of R90s, not its product conclusion, is needed. The result eliminates the exceptional rectangle for a single prescribed slant at every eligible prime, without assuming a moment estimate on the two prime vectors. It is not a bound for the entire minor-arc scalar, formal verification, or a priority claim.

## 1. Prime-table lemma

Let \(p\) be an odd prime, \(m=p-1,\ \Gamma=\mathbb Z/m\), and let \(\chi\) generate the multiplicative characters of \(\mathbb F_p^\times\). Write
\[
 D(c)_{ji}=\frac1m\sum_{v\ne0}e_p(cv)\chi^{i-j}(v),\quad
 g(x)=p^{-1/2}\sum_{v\ne0}e_p(v)\chi^x(v).
\]
There are absolute \(\kappa,\gamma>0\) such that, for all sufficiently large p and all integers A,B satisfying
\[
  G=\max\{\gcd(A,m),\gcd(B,m),\gcd(A+B,m)\}\le p^\kappa ,
\]
uniformly in \(c\ne0,\ S\subset\Gamma,\ |S|\le p^{1/2+\kappa}\),
\[
 \boxed{\quad\sup_{|w|\le 1_S}
       \left\|\left(D(c)_{ji}w(Ai+Bj)\right)_{ji}\right\|_{\rm op}
                          \le p^{-\gamma}.\quad}                       \tag{1}
\]
Thus for any Hilbert-space valued vectors \(a=(a_i),b=(b_j)\) of counting 2-norm at most 1, if \(z_s=\sum_{Ai+Bj=s}D(c)_{ji}\langle a_i,b_j\rangle\), the sum of the largest \(\lfloor p^{1/2+\kappa}\rfloor\) magnitudes \(|z_s|\) is at most \(p^{-\gamma}\). The large labels may be selected **after** seeing these two vectors. This use of Hilbert space is by tensoring the full matrix with the identity; the weights w are still scalar.

**Proof.** Conjugate away c by diagonal unitaries. Let \(\epsilon,\delta>0\) be as in R90s (1), decreasing \(\delta\) to less than \(1/4\) if necessary. Apply R89b §1 (R89a Proposition A) with a sufficiently small fixed \(\kappa\). It gives
* operator cost at most \(2p^{-\kappa}\) outside \(V\times U\), uniformly in w;
* at most \(p^{C\kappa}\) constituent sets on either axis, each of size at least \(p^{1/2-C\kappa}\) and difference-set size at most \(p^{1/2+C\kappa}\) for some fixed \(C\ge1\).

Fix \(C\kappa<\epsilon\). For one pair of pieces \(I\subset U,\ J\subset V\), take scalar unit vectors supported there. Discard the i with \(|a_i|^2>p^{-1/2+\delta/2}\). The cost for the original S is at most
\[
 \left(p^{1/2-\delta/2}\,G|S|\,p/m^2\right)^{1/2}
                        \ll p^{-\delta/4+\kappa}
\]
by the Hilbert–Schmidt norm on these columns. Keep writing a for the unrenormalized truncation. Set
\[
 x_s=\sum_{Ai+Bj=s}g(i-j)a_i\bar b_j,\qquad
 U_d^2=\sum_i|a_i a_{i+d}|^2,\quad V_e^2=\sum_j|b_j b_{j+e}|^2 .
\]
Then \(\sum U_d^2,\sum V_e^2\le1,\ \sum U_d^3\le\max U_d\le p^{-1/4+\delta/4}\).

**The order matters.** Only now, on the nonnegative square, discard the label restriction:
\[
 \sum_s |x_s|^2\le G+\sqrt p
  \sum_{\substack{Ad+Be=0\\d\ne e}}
    U_d V_e\,\|1_J M_{d-e}1_I\|_{S_6},\quad
 (M_h)_{ji}=p^{-1/2}g(i-j)\overline{g(i-j+h)}.                   \tag{2}
\]
Indeed expand the square by the increments d,e. When \(h=d-e=0\), there are at most G shifts costing at most 1 each. Otherwise the two vectors of products have the indicated 2-norms; use operator norm bounded by Schatten 6. In particular **the matrix in (2) contains no slant or S**. Each index d, e, or h occurs with multiplicity at most G since \((A+B)d=Bh\). By Hölder with exponents \(3,2,6\) and R90s (1),
\[
     \sum_s |x_s|^2
      \le G+G\sqrt p\, p^{-1/12+\delta/12}p^{1/12-\delta/6}
      \ll Gp^{1/2-\delta/12}.
\]
Consequently \((\sqrt p/m)\sum_{s\in S}|x_s|\ll p^{\kappa-\delta/24}\) by Cauchy. Restore the removed columns and sum over at most \(p^{2C\kappa}\) pairs. Choosing \((2C+2)\kappa<\delta/24\) proves (1), e.g. with \(\gamma=\kappa/2\), for large p. All constants needed here are existence constants, not a useful explicit exponent at small p. ∎

## 2. Full integration and a test on the actual remaining mass

We use precisely the two vectors and rows of [R89b §2](../../round89/lead/slant-transfer.md): \(X<n\le2X,\ L=\log X,\ \ell=\log L,\ H=\mathfrak S_2X/L^2\), \(P=1_{\mathbb P}\) and
\[
 f'=-P+\tfrac12 F_{(.161,.170]}+\tfrac12 F_{(.206,.46]}+F_{(.46,\infty)}
\]
with F denoting two **distinct** primes, smaller log-to-base-X factor in the indicated interval. Use the unitary numerator character coefficients from \(LP,Lf'\), including the earlier corrections and [R83](../../round83/lead/conductors.md) projections. The log-weighted scalar is summed over complete rows and integrated in the common displacement \(\beta\), with phase \(e(-h\beta)\) and the unit additive frequency \(c=-h(q/p)^{-1}\pmod p\) at \(p\parallel q,\ h=\pm2\). The letter h here is the integer shift, not the derivative index.

After the fixed list of old R83–R86 cuts (not the optional later completions), for **every** \(p\parallel q,\ p>\exp(\ell^2)\) choose one slant satisfying (1) and one label set of the indicated size, or none. All these choices may depend measurably on the two vectors, q and \(\beta\). Delete a pair of global characters if at least one chosen local label is present. **No other pairs are deleted.** The integrated cost is \(o(X)\) in log-weighted units, i.e. \(o(H)\) in counts. One can even sum the absolute values of each first-hit label scalar, after summing all other indices in that scalar. No tests on \(\mathcal I_p\), no cumulative restriction on \(\sum\log p\), and no assumption that a row has at least one eligible p are required.

For the proof, a local order restriction intersected with the chosen mask costs \(p^{o(1)}\) on (1), by the old expansion into separated unit phases of coefficient sum \(O(\tau(p-1)^{O(1)})\). Before taking absolute values, align each first-hit label scalar by the **same** phase in all terms of the joint divisor expansions. At each earlier unforced prime, keeping the exact complement now costs at most \(1+O(p^{-c_0})\) for a fixed \(c_0>0\), by (1) and the old good-factor norm. The forced local divisor terms still cost \(\le8/(p-1)\) summed, since they impose a principal or diagonal condition. Thus [R88b §4](../../round88/lead/multislant.md) gives again
\[
 \prod_{p\parallel q,\ p>2}(1+8/(p-1))
  \prod_{p\ {\rm selected}}(1+O(p^{-c_0}))
  \sum_{p\ {\rm selected}}O(p^{-\gamma/2}+8/(p-1))
   \ll \ell^{O(1)} L e^{-c_1\ell^2}
\]
for some \(c_1>0\). Charge the optional R86 sparse graph just once by its absolute allowance on the union; with no graph cut the cost is \(O_A(XL^{-A})\) for every fixed A. For both signs the two squared energies integrate separately to \(O(XL)\) so this suffices. No odd-quotient term is dropped for a directed test.

**Consequence for bare-label concentration.** For example choose one eligible prime per row and a slant adaptively, and sort the resulting first-hit label magnitudes in the old scalar. The largest \(r=\lfloor p^{1/2+\kappa}\rfloor\) have total integrated mass \(o(X)\), including arbitrary choices of active rows. Their loss therefore cannot supply a fixed nonzero fraction of the \(X\) scale. On the remaining labels each magnitude is at most the former top-r mass divided by r, pointwise. This is not an upper bound for the sum of the other \(m-r\) labels: that factor is much larger than r. Applying the estimate repeatedly to arbitrary pre-erased subgraphs is invalid.

## 3. Tests that delimit the claim

* Without the condition on \(A+B\), take \(i-j\), any \(r=\lceil\sqrt p\rceil\) nonzero labels, and \(w(s)=\bar g(s)\) there. Every supported entry becomes \(\sqrt p/m\); the constant vector gives norm \(r\sqrt p/m\ge1\). With A or B zero one can instead select a single entire row or column of the unitary. Thus one cannot extend the statement to all slants.
* Independent phases **on each edge** can remove the Gauss phase for any slope, so that option is also false. Taking all labels with weight one costs norm exactly 1. A sum of good slant bounds does not control intersections or a union of different slants at the same p. [R88b](../../round88/lead/multislant.md) still has its own use for that question, but there it is an enlarged mask.
* The [R89 finite certificate](../../round89/lead/decision.zh.md) is a same-input unit test of what the signed and absolute label scalars mean. It does not verify a power saving asymptotically. No numeric improvement for the full correlation is claimed: \(\liminf R_{f'}\le .71512\) is still **unproved**.
