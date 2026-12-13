# R24 · Two rough integers at the fixed distance 2, including a balanced two-factor range

These are **lower estimates on actual integer pairs**, not on pairs of primes. We use the paper transfers and directed certificates linked below, including the application of [Pascadi, v2, Proposition 4.4](https://arxiv.org/html/2505.00653v2#S4). This is not a Lean verification, a historical priority claim, or an assertion about the distribution of primes alone.

## 1. Statement

Let \(L=\log X,\ \mathfrak S=2\prod_{p>2}(1-(p-1)^{-2}),\ H=\mathfrak S X/L^2\). Put \(Y_h(j)=1_{P^-(j)>X^h}\). For either a fixed nonnegative smooth weight \(V\) of integral one compactly supported in \((1,2)\), or the sharp dyad, use
\[
 [A,B]=H^{-1}\sum_m V(m/X)A(m)B(m+2),\qquad m_X(A)=(L/X)\sum_m V(m/X)A(m).
\]
For the sharp dyad V denotes its indicator. First take smooth weights throughout. The lower estimates for the nonnegative counts pass to the dyad by minorizing its indicator by smooth weights of mass tending to one. An upper estimate used below is for the *smooth* statistic only, which already suffices for the implication there.

For each indicated fixed h we obtain
\[
\begin{array}{c|rrrrrr}
 h&.265&1/3&.350&.355&.357&.3572\\
 \hline
 \liminf [Y_h,Y_h]>&3.37213&.65508&.19668&.06118&.00722&.00183 .
\end{array}                                                            \tag{1}
\]
In particular, at \(h=.357\) there are more than \(.00722H\) pairs for all sufficiently large X. **Each integer** is either prime or the product of two primes, both greater than \(X^{.357}\) in the latter case. This includes the possibility of a square; all squares may be discarded at a cost \(O(\sqrt X)=o(H)\). It does not require that either endpoint be prime.

## 2. An inequality with only one multiple-mark cost

Use the signed upper comparison W of [CI §§2–4](../../round20/sieve/CI-folded.md) including [R20 fourth, test B](../../round20/correlation/fourth.md). Write
\[
 a=.154,\quad T=Y_a,\quad k(j)=\#\{p\mid j:X^a<p\le X^{.260}\},\quad
 K=T(1-k/2),\quad E=T(k/2-1)_+,\quad J=K+E .
\]
In particular W is **not** required to be nonnegative. We use the pointwise facts \(W\ge K,\ J\ge Y_h\) for \(h\ge.260\). The single-coordinate mass \(g_X=m_X(W)\), in the successive auxiliary limits of CI, has upper bound \(G=3.09276\); \(e_X=m_X(E)\to e< e_*=.035174825\) by [R21 §1](../../round21/correlation/e-mass.md). From CI (3) and its true prime-product extension,
\[
  [W,A]=[A,W]=g_X m_X(A)+\mathrm{err},\quad A=W,E,Y_h.                    \tag{2}
\]
The equalities with errors apply separately; neither means the oriented sums are literally equal. The errors disappear in the successive limits (X first with a fixed auxiliary choice, then the small-presieve precision, level slack, and partition limits as in CI). For \(Y_h\) the input is a bounded union of genuine prime-product boxes with O(1) coordinates, not a signed arithmetic condition on the other endpoint. The two long prime axes in balanced semiprimes are handled by [R19 §§2–4](../../round19/lead/balanced-axis.md) inside CI §3. For W itself one uses its bounded ordered-prime description at the **fixed** true presieve cutoff, not a claim of distribution for general products of two high-level moduli. The fourth replacement keeps the same transfer and the same error E. Also
\[
             \limsup [E,E]\le e                                                    \tag{3}
\]
by CI (6), which uses the least prime of the E input as axis and a single detached marker on the other integer.

Let \(Y=Y_h,\ m=m_X(Y)\), and \(R=W+E-Y\). These are actual inputs and \(R\ge0\). Expanding in the two orientations gives
\[
 [Y,Y]=2g_Xm-g_X^2+[R,R]+[E,E]-[R,E]-[E,R]+\mathrm{err}.
                                                                            \tag{4}
\]
By (2),
\[
 [R,E]+[E,R]=2g_Xe_X+2[E,E]-[Y,E]-[E,Y]+\mathrm{err}.
\]
Thus throwing away the three nonnegative terms \([R,R],[Y,E],[E,Y]\) leaves **one**, not two, adverse copies of \([E,E]\). Since \(g_X\ge m-e_X\) pointwise after taking single masses, the quadratic \(2g_X(m-e_X)-g_X^2\) decreases up to the upper endpoint G on the relevant range. Taking the limits in (2)–(4) yields
\[
       \liminf [Y,Y]\ge G(2m_h-G)-(2G+1)e_*,
       \qquad m_h=\lim m_X(Y_h).                                             \tag{5}
\]
One may first replace G by \(G+\epsilon\) to take limsups. No lower bound on a signed correlation has been assumed.

For \(1/3\le h<1/2\), the PNT and the two-prime integral give \(m_h=1+\log((1-h)/h)\). At \(h=1/3\) a possible three-prime box contributes only \(O(X/L^3)\) integers, because all three primes would lie in \((X^{1/3},3X^{1/3}]\). These computations in (5) give all columns except the first.

## 3. Strengthening the original cutoff .265 by a different lower test

At \(h=.265\) let l count the distinct prime divisors in \((X^a,X^h]\), and put \(K'=T(1-l)\). On T the identity
\[
                   Y-K'=T(l-1)_+\ge E
\]
holds, and off T both sides vanish. Hence \(0\le R\le W-K'\). In each orientation
\[
       \liminf [E,K'],\ \liminf[K',E]\ \ge\ (L_0-U)e,\qquad
       L_0=\frac{10}3\log\frac{.6-a}{a},\qquad
       U=4\log\frac{1-a}{3a}+2\log\frac{3h}{2-5h}.                        \tag{6}
\]
Here are the inputs, which concern E as a true weight, not an auxiliary sieve:

* On E there are at least three distinct marks through .260, so at least four prime factors in total. The least exponent lies in \([.154,.25+o(1)]\). For the unmarked T on the opposite end apply the middle-axis case of [NS §5](../../community/batch04/negative-slots.md), with level tending to .6. Its scaling changes the slot capacities, **not** the true input axis. Thus the limiting price is \(2\log(.6/a-1)/.6\) since \(2<.6/a<4\). The lower comparison uses the unscaled actual E axis in the SW estimate.
* For each output prime mark of exponent \(v\in(a,.265]\), upper-sieve the quotient through \(X^a\) at limiting level \(x(v)=\min((1-v)/2,1-5v/2)\) as in [E-correction §3](../../community/batch04/E-correction.md). The extension through .265 is valid: \(.3375\le x(v)\le.423,\ 2a<x(v)<3a\), the input axis is smaller than x, and \(2x+v\le1,\ 2x+5v\le2\). Put the mark in slot two, reserve the standard fixed slack and split the remaining positive Rosser list by its square-prefix tests in slots one and three. A repeated copy of the mark in the quotient is allowed. After the limits this gives \(e\int_a^h 2\,dv/(v x(v))=eU\), switching at \(v=1/4\). Each distinct mark has unit price here, although the **input** E is the half-price one.

This proves (6) by subtraction. Use it on both adverse terms of (4) with \(R\le W-K'\), then discard the positive squares there. The same quadratic argument gives
\[
 \liminf [Y,Y]\ge G(2m_h-G)-2(G-L_0+U)e_*>3.37213,                          \tag{7}
\]
where \(m_h=1+c_2+c_3,\ c_2=\log(147/53),\
c_3=\int_1^{1/h-2}\log t\,dt/(1+t)\). Notice that (7) replaces (5); the savings are not added.

## 4. Parity thresholds, not proved

As in [the two-question bridge](../../community/batch04/rough-neighbours.md), take the same V and define A as the weighted fraction of these edges with equal parity of \(\Omega\), B as the weighted fraction of the two endpoints per edge having odd \(\Omega\). The fraction with two odd endpoints is exactly \((A+2B-1)/2\). At \(h=.265\), a triple at either end has cost at most \((10/3-.06501144)c_3<.318693\) in each orientation by the test A argument of that bridge. Thus
\[
          \limsup A\ge .460,\quad \liminf B\ge .460
      \quad\Longrightarrow\quad \limsup [P,P]>.00331 .
\]
Indeed along a subsequence the double-odd fraction is at least .19 minus \(o(1)\). At \(h=.357\) there are no triples at all: any fixed common threshold **strictly above \(1/3\)** instead suffices for that different population. The parity requirements are open; the same rough-edge data and V must be used for both. No such assertion is inferred from estimates on shifted primes or from independence.

rough_pairs.py checks the directed final arithmetic with exact rationals. The external bounds G and \(e_*\) come from the distinct cited certificates, not from counts in a simulated sample.
