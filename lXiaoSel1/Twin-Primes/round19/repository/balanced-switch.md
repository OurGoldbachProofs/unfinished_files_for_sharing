# R19 · Balanced tail and an adaptive cap for the old-prime/rough-sign switch

**Paper deduction, not a parity saving.** Use exactly the sets, weights and quantities of [the R18 switch](../../round18/repository/shared-factor-switch.md). The new upper bound on the balanced tail is **unweighted**; a separate argument below allows arbitrary label weights but at reduced depth. The role of [Hughes v1](https://arxiv.org/html/2612.15815v1#S10) via [congruent extensions](../../round18/lead/congruent-extensions.md) is only in the already-marked conclusions of R18. The new sieve arguments use [Pascadi v2, Props. 4.4 and 5.2](https://arxiv.org/html/2505.00653v2#S4), [R5 §§2–3](../../round05/repository/prime-support-transfer.md) and [balanced axis](../lead/balanced-axis.md).

## 1. Old population and marked mass

Write \(L=\log X,\ H=SX/L^2,\ a=.265,\ x=(T-D)/(2T)\). For \(X<h=rq\le2X\) with true primes \(X^a<r\le q\) and \(h+2\) prime, let \(u=\log r/L\). Retain \(u\le .468\). By [balanced axis §5](../lead/balanced-axis.md), the upper coefficients of \(C_2(>t)/H\) at the successive right endpoints in the W table are now bounded by
\[
\begin{array}{c|ccccc}
 t&.450&.455&.460&.465&.468\\
 W&.030&.023&.015&.0075&.003\\
 (10/3)\log((1-t)/t) \text{ (rounded up)}
 &.668903&.601628&.534476&.467432&.427251.
\end{array}
\]
The old inputs giving all the conclusions of R18 §1 therefore number more than
\[
 (.87048-.320021-.01-.427251+o(1))H>.113H
 \quad\text{if }B_{\rm twin}\le.01H,
\]
including deletion of the R18 exceptional set. Independently of that condition, with the original W,
\[
 M/T\ \ge\ .01059794-.030x+o(1) .                                        \tag{1}
\]
Indeed use R18 §4 with the tail coefficient 4 replaced by \(10/3\) at all five endpoints. The old pointwise charge \(U\le4C_3+o(H)\) already suffices for a conditional saving \(.00525\,\xi\) if \(U\ge\xi M-o(H)\); we next improve the charge.

## 2. An upper sieve with arbitrary row weights

Let \(I_j,\ 1\le j\le J=\lceil L^b\rceil\) be the R18 equal cells, b fixed. Write \(M_{2,r,j}=\#\{q\ \mathrm{prime}:rq\in I_j\}\) and \(N_{2,r,j}\) for the subcount with \(rq+2\) prime. Here \(q>r\) is automatic. For any \(0\le \alpha_{r,j}\le1\) we will use
\[
 \sum_{r,j}\alpha_{r,j} N_{2,r,j}\ \le\
 \frac S L\sum_{r,j}\alpha_{r,j} M_{2,r,j}
       \bigl(K(u)+\varepsilon\bigr)+O_{A,\varepsilon,b}(XL^{-A}),
 \quad K(u)=
 \begin{cases}4&u\le.40,\\ 2/(1-u)&.40<u\le.468 .\end{cases}              \tag{2}
\]
Here \(A>0,\ \varepsilon>0\) are arbitrary fixed, for sufficiently large X. (This is **not** a pointwise claim in r.) Small fixed parameters below are chosen depending on \(\varepsilon\) before X tends to infinity. Prove the estimate one j at a time at precision \(A+b+2\); \(\alpha_{r,j}\) then depends only on the r axis.

At \(a<u\le.4\) apply the product BV argument of [R17 §2](../../round17/lead/polylog-dilations.md), with r arbitrary prime-supported and q a true prime interval. The low-conductor character sum uses only q as the SW variable, while all high conductors use the two bounded coefficients. Take any level just below \(X^{1/2}\), with sieve cutoff \(X^{.2}\). Both primes exceed the cutoff. For arbitrary A, refine each rectangular discretization ratio to \(1+L^{-F}\) with F sufficiently large, and bound the endpoint error before factoring modulus coefficients as in [balanced axis §2](../lead/balanced-axis.md). The mass multiplier is \(2/(1/2-o_\varepsilon(1))\) and can be put below \(4+\varepsilon\).

For \(.4<u\le.468\) partition u into fixed intervals with upper endpoint t and mesh sufficiently small. Set
\[
 D=X^{1-t-50\delta},\qquad D_0=X^{\delta/10},\qquad 0<\delta<10^{-5}.
\]
Sieve \(rq+2\) through \(X^{.2}\) by the same small upper bracket and large positive Rosser support as [R5 §§2–3](../../round05/repository/prime-support-transfer.md) at levels \(D_0,D\). In particular \(D\le X^{.6-50\delta}\). The desired discrepancy with kernel
\(1_{rq\equiv-2\bmod d}-1_{(rq,d)=1}/\varphi(d)\)
and the **recombined** coefficients costs \(O_F(XL^{-F})\) for arbitrary fixed F, as follows.

* Keep r as an arbitrary prime-supported axis. Insert the threefold Heath-Brown identity, roughness cutoff \(z_0=X^{1/(\log L)^3}\) and logarithmic normalization of [balanced axis §2](../lead/balanced-axis.md) on **q only**. The same proper-power, rectangle and truncation bounds apply: r is already bounded, product boundary strips are at the endpoints of \(I_j\), and q is at least a constant times \(X^{.532}\). The r interval can be clipped directly.
* If a q variable has dyadic scale between \(X^{2\delta}\) and \(X^{1/3+\delta}\), use it as the rough SW coordinate of [R5 §2.1](../../round05/repository/prime-support-transfer.md). The r weight is absorbed into the complementary bounded-after-truncation axis, with no SW condition on it. All large support prefix tests imply the original R5 support tests by monotonicity. Use the current D in the actual separated prefix comparisons. Thus the assignment and arbitrary log saving of R5 apply without changing the original coefficients.
* Otherwise q has **exactly one** long free variable. Indeed all six small variables together would have size \(O(X^{12\delta})\), while two long variables already give size \(>X^{2/3}\) and \(q\ll X^{.6}\); the Möbius variables are truncated below the long range. The remaining at most five short variables have product \(O(X^{10\delta})\). On the long variable use the upper Bonferroni bracket and its nonnegative adjacent-bracket difference for roughness as in [balanced axis §4](../lead/balanced-axis.md). Each selected divisor is \(X^{o(1)}\). For fixed r, short variables, odd d and one bracket divisor, a common factor with d in the frozen product kills both terms. Otherwise the long variable, after divisibility substitution, lies in a single reduced class versus all units divided by \(\varphi(d)\). Their interval counts differ by at most 2, or \(O(L)\) with a logarithm by partial summation. The total discrepancy, even using absolute original modulus coefficients and including the positive error bracket, costs
\[
      O\big(X^{t+10\delta+o(1)} D D_0\big)
        =O(X^{1-39.9\delta+o(1)}).
\]
The principal mass of the nonnegative error bracket is bounded on a full long dyad of length comparable to V by
\(O(V(\sum_{p<z_0}1/p)^{k+1}/(k+1)!+X^{o(1)})\)
at even order \(k=2\lceil C\log L\rceil\). Discard unit constraints there, sum \(V\ll X/(r\, c)\) over r and the short product c, and use \(\sum_{d\le DD_0}1/\varphi(d)\ll L\). The cost of all strips, fixed divisor bounds and logarithms is a fixed log power. Taking C sufficiently large pays any fixed log saving, also on the progression side by the preceding discrepancy bound for the positive bracket. No Weil estimate is needed in this one-long-axis case.

After recombination the two true primes exceed every sieve prime. The principal factor is therefore independent of the row weight. At these levels \(2<(1-t-50\delta)/.2<3\); the upper linear sieve gives multiplier arbitrarily close to \(2/(1-t-50\delta)\) by taking the small-prime split sufficiently small as in R5 §3. Choosing the mesh, \(\delta\) and the split appropriately proves (2). In particular this argument has **not** applied the unweighted .6 theorem to an arbitrary semiprime selection.

## 3. Adaptive payment for each genuinely unmarked hit

Write \(M_{3,r,j}=\#{\cal U}_{r,j}\) for the R18 replacements \(m=rp_1p_2\) and \(N_{3,r,j}\) for those with \(m+2\) prime. In (2) use \(\alpha_{r,j}=W(u)N_{3,r,j}/M_{3,r,j}\), a permitted weight even though it sees the true unmarked hits in its cell. The uniform prime number theorem and R18 (2) give
\[
 M_{2,r,j}/M_{3,r,j}=(1+o(1))/\ell(u),\qquad
 \ell(u)=\log((1-u-a)/a)>0,\qquad \omega(u)=(1-u)\ell(u).
\]
By definition \(U=(L/S)\sum_{r,j}\alpha_{r,j}N_{2,r,j}\). Since \(\ell\) is uniformly positive, \(\sum_{r,j}N_{3,r,j}\le3C_3=O(H)\), and A is arbitrary, (2) followed by \(\varepsilon\downarrow0\) gives
\[
 U\le\sum_{r,j}\frac{K(u)W(u)}{\ell(u)}N_{3,r,j}+o(H)\le 2 C_3+o(H).      \tag{3}
\]
For the last inequality, a genuine triple with all eligible labels \(\le.4\) pays at most \(12(.030)/\ell(.4)<2\). If one eligible exponent u exceeds .4, the other two are at most \(.735-u+O(1/L)\), below .4, since each exceeds a. On each interval \((l,t]\) split at \(.4,.43,.45,.455,.46,.465,.468\), the amount is at most
\[
        2W(t)/\omega(t)+8(.030)/\log(l/a)+o(1)<1.996+o(1).
\]
The large-label multiplicity is at most one since \(2(.4)+a>1\). Missing labels only reduce payment.

Thus any fixed \(0<\xi\le1\) with \(U\ge\xi M-o(H)\) along unbounded X would give
\[
 D/T\le1-\frac{2(.01059794)\xi}{2+.030\xi}+o(1)
      \le1-.01044\,\xi+o(1).
\]
This remains **conditional**. The improved coefficient concerns the implication from retention, not an unconditional saving on \(D/T\). See [swap_balanced.py](swap_balanced.py) for directed rational endpoint checks.
