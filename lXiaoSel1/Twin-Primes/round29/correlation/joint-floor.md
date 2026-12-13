# R29 · True .265 pair floor including both kinds of upper-comparison error

In the notation of [R26](../../round26/lead/two-slots.md), for the original two orientations at distance two, take \(Y=1_{P^->X^{.265}}\) and \(H=\mathfrak S X/\log^2 X\). We obtain
\[
 \liminf [Y,Y]>3.384522 \tag{1}
\]
both for each fixed smooth nonnegative unit-mass test compactly supported in (1,2) and the sharp dyad. This replaces the .265 lower bound 3.37213 of [R24](../../round24/lead/rough-pairs.md). It is a count on genuine integers; it neither gives a prime-pair lower bound nor enforces balanced parities. The paper inputs are those of [CI](../../round20/sieve/CI-folded.md), [R25](../../round25/lead/signed-pairs.md), [R26](../../round26/repository/adaptive-surplus.md) and [R27](../../round27/correlation/axis-lower.md), in particular the distribution input Pascadi v2, Proposition 4.4. We do not independently re-prove that input here.

## 1. A half-price upper comparison with its own matching cutoff

Put \(a=.144,\ b=.265,\ T=1_{P^->X^a}\). Count distinct prime divisors of log exponent in \((a,b]\) by k. Define
\[
 K=T(1-k/2),\quad E=T(k/2-1)_+,\quad C=K+E-Y=\tfrac12T1_{k=1}.
\]
Use the same common W of [R25 §§1–2](../../round25/lead/signed-pairs.md), **shortened** at b, and let \(D=W-K\ge0,\ R=D+C=W+E-Y\). All tilted first-position comparisons below are against K, not changes to W. Put \(m,e,c,d,g=m_X(Y),m_X(E),m_X(C),m_X(D),m_X(W)\) respectively, with \(m_X(A)=(\log X/X)\sum V(n/X)A(n)\) and \(\langle A,B\rangle=([A,B]+[B,A])/2\). We write limiting estimates in the CI auxiliary limits, tacitly allowing a vanishing error; in particular \(m\to m_0\). One may first replace any certified G by \(G+\epsilon\).

Here are the directed inputs to joint_floor.py:
\[
\begin{array}{rl}
 m_0=& 1+\log(147/53)+\int_1^{1/b-2}\frac{\log w}{1+w}\,dw>2.11765019583,\\
 g\le G=&3.068969363995995-.023952046761086-.0050287907699025,\\
 .0567385912 <e\le e_*=&.0567430842196515,\\
 [E,E]\le q_*=&.015934384885,\\
 [Y,E], [E,Y]\ge \tau e,\qquad \tau=&.80342095039190+.05899573835789+.01700316244588.
\end{array} \tag{2}
\]
The first line uses the positive series of R28, truncating after 79 terms without adding an upper tail. For the two single-axis estimates on W and E use [detached.py](../../round26/lead/detached.py) with 144,265. The old bucket verification allocates the two nonzero gains of W to first positions below .225; thus trimming at .265 preserves both of them. For the adverse overlap run prefix-tail.py with these same parameters: [R25 §3](../../round25/lead/signed-pairs.md) still holds, since the axis/placement range is only narrowed, the smallest complementary argument is no smaller, \(7a>1,\ 3b<1,\ 3a+3b>1\). The two orientations are included in that one debit. All comparisons used with equalities are the same fixed W, not products of moving sieve levels.

For the last line use **only** the [R27 common lower test](../../round27/correlation/axis-lower.md), with the refined fourth price of R28. The R27 proof applies directly to E: at fixed cuts it is a nonnegative weighted union of ordered true prime boxes with at least three distinct marks; any designated mark in \((.144,.265]\) supplies the medium SW axis, and other factors stay in the divisor-bounded companion. Repeated factors cost \(O(X^{1-a})=o(H)\). There is no extraction of the best signed HB3 piece, nor a presumption that E is itself a subset of Y. The rejected-pair price of R28 is **not** used, since its reverse estimate was calibrated to an input of mass at least one.

## 2. Two different surplus terms

Use the adaptive comparison of [R26 §§2–4](../../round26/repository/adaptive-surplus.md) at the actual endpoint b. In R27's table the first-price block j covers \([j/200,(j+1)/200]\); retain precisely \(25\le j\le52\), ending at .265. Each tabulated saving is the positive part of the **replacement of the whole old block**, using an actual input subproduct with exponent \(\sigma\) to propose \(P(\sigma)\) or \(P(\sigma+v)\), \(P(t)=\min(1-t,.4+.6t)\), v the first output exponent. All old gains on this block have already been deducted. The old no-gain sentinel for unprofitable comparisons remains valid. The best subproduct may be chosen by the fixed input box and output block before passing to the distribution estimate.

For C every charged input is a genuine half-price copy. For two primes the least exponent is \(.144<x\le .265\). Use that exponent as the axis, with ordinary density \(dx/(2x(1-x))\). For three primes take \(.144<x\le .265<y<z=1-x-y\) and density \(dx\,dy/(2xyz)\); use the best of the three true axes on each block. We do not charge any four-prime C cell. With the meshes \(1/6000,1/1000\) respectively the two credits in units of \(1/(2\cdot10^{15})\) are 4325962624930 and 5300663425139 (16,002 retained three-prime cells). As in R26 their densities are estimated at the largest separate denominator endpoints, the third exponent having a two-cell range. Thus
\[
    \langle K,C\rangle\le Gc-\Delta_C,\qquad 2\Delta_C=.009626626050069. \tag{3}
\]

For the self-cost of D, keep only the subweight \(0\le D_3\le D\) of genuine first failures from [R27 §2](../../round27/repository/dual-failure.md), with q now ending at b. Recall that each descending selected triple \(q>p>r\) has \(r=\log_X P^-(n)\), \(p<a,\ r\ge.05,\ q\ge.1\) and its cubic test fails **all** permitted previous totals. This is a statement about exponents. Give it weight \(\beta(q)=1\) below a and \(1/2\) above. Distinct failed branches count with their actual multiplicities; the ordered remaining product is unrestricted above r. Since \(1-q-p-r\ge.447>3r\), its ordinary mass in \(dq\,dp\,dr\) is at least \(.558\beta(q)/(qpr^2)\) by R27 (4). Any nonempty subset of the three labels supplies a proper axis on that true product cell. Take the best of those seven block savings. On the \(1/2000\) mesh, 1,157,819 cells give
\[
   \langle K,D_3\rangle\le Gd_3-\Delta_D,\quad d_3=m_X(D_3),\quad
   \Delta_D=.0022903591372745.                                      \tag{4}
\]
This is the **full** price on the chosen triples only, with no generic other-depth credit. The script uses the same strict comparisons and endpoint arithmetic as R27. Each qualifying box stays a genuine failure as the old slack is reduced. Freeze the prices defining D before applying a separate comparison family to K against the genuine inputs; take these latter auxiliary limits first. With the common transfer against C and \(D_3\), (3) and (4) imply
\[
 [R,R]\ge 2\langle D,C\rangle+\langle D,D_3\rangle
 \ge 2\Delta_C+\Delta_D-(G-g)(2c+d_3).
\]
In particular (4) is used **once**, not doubled. Truncation at b applies to the output price table as well as the input labels; retaining even part of the old block above b without recalculation would be invalid.

## 3. Combine without counting the overlap twice

By the exact expansion in [R26 §4](../../round26/lead/two-slots.md),
\[
 [Y,Y]=2g(m-e)-g^2-[E,E]+[R,R]+[Y,E]+[E,Y]+\mathrm{err}.
\]
Since \(d=g-m+e-c\) and \(0\le d_3\le d\), the slack remaining on replacing g by G is
\[
 (G-g)(G+g-2m+2e-2c-d_3)
  =(G-g)(G-g+2d-d_3)\ge0.
\]
Now \(G>\tau\), so the E terms may be combined before using their **upper** mass. The resulting directed lower bound is
\[
 \liminf [Y,Y]\ge G(2m_0-G)-2(G-\tau)e_*-q_*+2\Delta_C+\Delta_D
       >3.384522.
\]
Run the linked script with Python 3, NumPy, and assertions enabled. All decisions are directed integers or rationals; the imported old grids and their sign checks remain input certificates. Only the final nonnegative [Y,Y] inequality is passed to the sharp dyad by smooth minorization.
