# Two caps in one rough band: opposite payments on complementary pairs

**Status.** Paper reduction with a signed weight. The proposed raw shifted lower bound in §4 is OPEN. There is no asserted estimate giving it. This changes the question relative to [R35's product cap](../../round35/lead/caps.md) and [its single-prime tests](../../round35/correlation/single-tags.md).

## 1. A fixed, observable weight

Use integer \(X\to\infty\), \(h=+2\) or \(-2\) fixed, one fixed nonnegative smooth V of integral 1 compactly supported in \((1,2)\). Put
\[
 H=\mathfrak S X/\log^2 X,\quad \mathfrak S=2\prod_{p>2}(1-(p-1)^{-2}),\quad
 [A,B]=H^{-1}\sum_n V(n/X)A(n)B(n+h),\quad
 m(A)=\lim_X\frac{\log X}X\sum_n V(n/X)A(n).
\]
Write P for prime indicator, \(PP=[P,P]\), \(Y_a=1_{P^->X^a}\), \(C_a=Y_a-P\) on this dyad and \(c_a=m(C_a)\). All brackets count actual integers. Fix \(a=.185,\ b=1/12\). Among distinct primes dividing n select only those with \(a<x=\log_X p\le D\), and let N count them. For an unordered selected pair \(x<y\) use \(s=x+y,\ r=1-s\) and the charge
\[
 w(x,y)=1_{\{s<D\ \mathrm{or}\ 1/2<s<1-D\}}
       +2\cdot1_{\{1-D<s<1-T,\ y\notin(T,r)\}}.
\]
Define
\[
 B(n)=Y_a(n)\left(N-\sum_{x<y}w(x,y)\right),\qquad
 \mathcal T=[B,C_b]-m(B)c_b .
\]
The roughness cutoff is imposed once, on **all of n**. The following table gives strict lower bounds on \(\liminf (PP-\mathcal T)\), **not** on PP or on the discrepancy \(\mathcal T\):
 
| individual cap D | pair product exponent cap \(1-T\) | lower bound |
|---:|---:|---:|
| .450 | 2/3 | .0333 |
| .450 | .660 | .01799 |
| .446 | 2/3 | .0018 |

One can use the sharp indicator of \((1,2]\) for V. In fact its constant-width end strips of width \(\epsilon\) are bounded above by fixed smooth majorants with integral \(O(\epsilon)\), supported in a slightly larger compact interval of positive reals. The same exponent-box sieve estimates below apply by fixed rescaling, including the null-face convention; dominate the signed weights by their bounded positive component boxes. First take X to infinity then shrink the strips.

## 2. Layer identity; why two different payments are needed

Work off repeated factors and the null faces of the limiting log simplex \(\sum x_i=1\). Their errors in each ordinary mass and shifted bracket are \(o(1)\): a repeated factor \(>X^a\) costs \(O(X^{1-a})\) integers; limiting faces use thin fixed exponent boxes and the positive upper sieve on the opposite side, then box limits, as in [R34 §§1–2](../../round34/lead/short.md). This also absorbs the \(O(1/\log X)\) displacement of total mass from 1.

On \(Y_a\) define these true weights, zero off the indicated layer:

* M: two parts, both larger than D;
* G: three parts with largest \(z>1/2\) and \(D<1-z<1/2\);
* J: three parts with largest below T;
* K: on four parts count the unordered pairs passing the **second** test in w (each once);
* W: all five-part lists.

Then, in the preceding convention,
\[
                  B=C_a-M+G+2J-2K-6W.                         \tag{1}
\]

Indeed \(2D+a>1\), so a triple can hide only one part. A semi has one visible part unless it is M. With a hidden giant on a triple the two visible factors cost 1 until their sum exceeds D, and 0 in G. With one hidden part between D and .5 they cost 1 by the complementary interval. With all parts visible, all pair sums exceed \(1-D\). A charged pair now omits the smallest exponent strictly above T: its smaller selected part satisfies \(x<s/2<T\), and the larger y cannot be strictly between T and the omitted part. Hence precisely one pair costs 2 unless the triple belongs to J.

Four parts are all visible since \(1-3a=.445<D\). Of two complementary pair sums s and \(1-s\), exactly one pays the first test's 1. This covers the three complementary splittings exactly, before subtracting \(2K\). In particular it would be wrong to charge both the short interval \((D,.5)\) and its reflection to avoid G. On five parts every pair sum is below D; \(5-10=-5\). Six parts are impossible. No primeness test on a residual part was used in defining B.

## 3. Costs and replay

Write \(m_M=m(M),\ g=m(G),\ j=m(J),\ k=m(K),\ m_5=m(W)\). As in [R34 §5](../../round34/correlation/rough-prices.md), the harmonic simplex has weight \(dx_1\cdots dx_{d-1}/(d!\prod x_i)\) on d parts with total 1, using the full labelled simplex. Thus
\[
 m_M=\log((1-D)/D),\quad g=\int_D^{1/2}\frac{\log((s-a)/a)}{s(1-s)}\,ds,\quad
 \frac{27(3T-1)^2}{6}\le2j\le\frac{(3T-1)^2}{6 T^2(1-2T)} .
\]
For g there is one giant, with the remaining pair unordered. For j the deficits from T sum to \(3T-1\), with two-coordinate area \((3T-1)^2/2\); their original coordinates are at least \(1-2T>a\), and their product lies between \(T^2(1-2T)\) and \(1/27\) by log concavity.

In K call the sum of the *other* two parts r. Then \(2a<r<D\), so \(r>T\). With \(x<y\) the selected pair, the two possible y intervals are
\[
        ((1-r)/2,T),\qquad (r,1-r-a)\quad(r<(1-a)/2).
\]
Indeed \(1-r-T>a\), \(r>1/3\) and \(1-r-a\le1-3a<D\). Ordering the charged pair and integrating the complementary pair with factor \(1/2!\) gives
\[
 k=\int_{2a}^D\frac{\log((r-a)/a)}{r(1-r)}
 \left(\log\frac{T}{1-T-r}
       +1_{r<(1-a)/2}\log\frac{(1-r-a)(1-2r)}{ar}\right)dr.        \tag{2}
\]
The \(1/2!\) here accompanies integration of both orders of the complement, not of the charged pair. Every occurrence contributes.

Use \(\liminf[Y_a,P]\ge L=2.71790786\) from [R34 (1)–(2)](../../round34/correlation/rough-prices.md), with gain .10847357958622. For any nonnegative fixed box weight A used here, the ordinary half-level sieve at ratio 6 gives \((V'-o(1))m(A)-o(1)\le[A,Y_b]\le U m(A)+o(1)\), with
\[
 U-c_b<u=1.000914,\quad c_b-V'+3.269<v=2.26991
\]
by [R35 §§2–3](../../round35/lead/caps.md). Also \(\limsup[A,P]\le3.269m(A)\) by [R32 §2](../../round32/lead/centered.md). In particular K and W have an available prime axis at most .25. For M use the balanced two-prime HB3 case of [R27 §3](../../round27/correlation/axis-lower.md) with [test A and its fourth term](../../round20/correlation/fourth.md); do not treat a prime at exponent .45 as a medium axis. All boxes and test multiplicities are fixed before the sieve slacks shrink.

Now \(PP=[C_a,C_b]-[C_a,Y_b]+[Y_a,P]\). Pay the positive excess in (1) by the upper price U, but the losses by the **lower** price \(V'-3.269\) for \(C_b\). This gives
\[
 \liminf(PP-\mathcal T)\ge L-u(c_a+g+2j)-v(m_M+2k+6m_5).          \tag{3}
\]
These are disjoint by sign, with K paid at full multiplicity. No sign estimate on a dispersion remainder is used.

Run **py -3 -X utf8 -B cap_check.py --sources**. It checks the two upstream rational scripts by digest and replay, then integrates on denominator 120000 with scale \(10^{14}\). On each cell take right bounds for increasing logs, left for the decreasing log in (2), and the outer corners for \(1/(r(1-r))\); reverse for the lower sum. Each log uses 24 directed positive atanh terms with argument \(0\le z\le1/2\), upper tail \(8z^{49}/147\). All final comparisons are fractions. For the middle row the code bounds
\[
 1.87491<m(B)<1.87504,\qquad 10.75715<m(B)c_b<10.75824
\]
using the signed expression (1), not an absolute value for the main term.

## 4. What remains to prove

For the middle row only, the **open** target is
\[
                  \limsup_X [B,C_b]\ \ge\ 10.745.               \tag{4}
\]
For either fixed sign it would give \(\limsup PP>.003\) by (3). The ordinary independent prediction exceeds (4); this is a scale check, not evidence for the bound on integers. B vanishes on the prime input, so (4) does not simply count twins inside its summand. Yet the comparison is demanding. The two-sided ordinary sieve at b gives
\[
 \limsup|\mathcal T+[B,P]-m(B)|\le
 .000914\, (c_a+g+2j+m_M+2k+6m_5)<.0023.                       \tag{5}
\]
Thus a sharp upper bound on the true prime translate of this signed weight would be relevant. For scale, the direct price \(\limsup[Y_a,P]\le3.329533\) from R34 and \([B,P]\le[Y_a,P]+[G+2J,P]+o(1)\) give only \(\liminf\mathcal T>-1.77\) this way. For (4) it would suffice to reach \(\liminf[B,P]\le m(B)+.009\). The two slots must use the same X; estimates on separate good subsequences need not combine. AP prices without the whole-input rough condition do not give (4) or this sufficient bound.

A possible attack splits the paired charges across the complementary intervals before introducing any absolute values, keeps the common cofactor rough, and compares the two boundary errors on the same X. Another is to use (5) and group prime translates according to the **smaller omitted exponent above T**, not all pair witnesses independently. A result that reduces the signed error without reaching (4) remains a partial gain only. This test uses two products up to .66 rather than the .5714 of R35's first row: the shorter individual axis is obtained at the price of a longer product, and no improvement for the old test follows.
