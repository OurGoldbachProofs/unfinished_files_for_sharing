# R30b · Genuine one-mark inputs opposite actual positive failures

Use the notation and analytic inputs of [R30a](frozen-refund.md). This additional paper estimate concerns the original shifted integers in either orientation. The same frozen L, with the same true small presieve, is required. It is not a positive prime-pair estimate.

## 1. Separate the two reductions before applying any inequality

Write \(B=Y-L\), \(C=K+E-Y=\tfrac12 T_{.144}1_{\{k=1\}}\) with k the distinct marks in \((.144,.265]\). Then
\[
                [Y,Y]=[L,Y]+[B,K]+[B,E]-[B,C].                       \tag{1}
\]
The [R30a](frozen-refund.md) block replacement bounded \([B,K]\), without using anything about \([B,C]\). We now prove in the same order of limits, for the smooth weight,
\[
            \liminf [B,C],\quad\liminf[C,B]\ \ge\ .00893479085365 .    \tag{2}
\]
The adaptive credit in R30a used output majorants of K, accounting for some of their difference from K. Each equals K on \(T_{.144}\); C lives entirely on that set. In particular no copy of C was already paid for, even though the same genuine B labels may occur in both estimates. The symbol B here denotes the **error of the lower minorant**, not the proportion of odd endpoints.

The true C input has a unique prime label u in \((.144,.265]\). Apart from repeated primes, every remaining prime exceeds \(X^{.265}\). By the PNT density for these genuine product cells, its mass per \(du/u\) is
\[
              \frac{\omega((1-u)/.265)}{2\cdot .265}\ \ge\ \frac{558}{530}.
\]
Indeed for arguments in \([147/53,3]\) use \(\omega(t)=(1+\log(t-1))/t\), whose minimum on that interval occurs at an endpoint; the weaker .558 holds there (already valid on \([2.5,3]\) by [R27 (4)](../../round27/repository/dual-failure.md)). For arguments above three use the same R27 bound. The true prime u is the SW axis regardless of the number of unmarked factors; the accompanying coefficient is a bounded combination of genuine products of a fixed number of primes. No subproduct of B is being asked to provide an independent SW axis here.

## 2. Identify only certified missing children

Select descending distinct prime labels of the B endpoint, with the final one its **true** least prime. Write q,p for the first two exponents and \(s(t)=\min((1-t)/2,1-5t/2)\), \(\theta(t)=t+s(t)\), \(B_0(q)=\max(4/7,\theta(q))\).

* At length two require \(1/7<q<.265,\ 0<p<q,\ 3p>s(q)\). These are true first failures by [R30a §1](frozen-refund.md); the upper sieve after q either omits p by the odd cube or never reaches that label because it is outside the cutoff. The R28 reverse supplement is absent.
* At length four take \(.05\le r<w<p<q<.265,\ q+3p<B_0(q)\). The first pair is retained; the negative term at w is present since the following lower sum expands first by **every** w below p. Require \(q+p+w+3r\) strictly above **all** the following totals:
\[
 B_0(q),\quad \theta(q+p),\quad\theta(q+w),\quad
 \theta(p+w)\ \text{if }2q+p+w<\theta(p+w),
 \quad\theta(q+r),\ \theta(q+p+r),\ \theta(q+w+r),\ \theta(p+w+r).       \tag{3}
\]
The first four terms dominate every old level at that node by [R16 third §2](../../round16/repository/third-mark.md). The final four are every allowed insertion at position four of [R16 fourth §1](../../round16/repository/fourth-mark.md), even ignoring their additional guards. Hence the positive terminal term is absent in the fixed L. In particular this claim is not inferred by comparing a real count to an averaged gain. The upper test at a third prime starts at the full cutoff below w, or, if shortened below w, still omits the specified r by the same guard.

Strict interior inequalities are imposed on the finite retained boxes and persist after taking sufficiently small L margins. Intersections with \(q=1/7\) may be split there before the limit, since \(B_0\) is continuous. Different labelled failures represent separate nonnegative copies of B. There is no requirement that q,p,w be consecutive factors, and no extra multiplicity discount. We drop all other copies before sifting. The true least-prime condition on the selected labels enforces the frozen small presieve automatically.

## 3. Price each missing child on the opposite genuine input

Let \(M\) be the sum of the selected B exponents, l the last exponent, and use the three actual slots \(x,y,z\) for their initial assignment. For each box choose just **one** of the following layouts, put total level d, and demand \(d>M+2l\).

* Keep z fixed. Use \(d=\min(1-u-z,.4+.6(u+z))\) with \(x<u,\ u+y+z<d\). The residual capacities \(u-x,\ d-u-y-z\) in slots one and two sum to \(d-M\). At length two put either prime in z and the other in x or y. At length four put q in y and any nonempty subset of p,w,r in z; all other selected labels go in x.
* At length two only, put either prime in x, the other in y, \(z=0\), and require \(x<u,\ y<.25\). Set \(d=.625+x-u\). The remaining capacities are \(.25-y,.375-u\) in slots two and three.

These are the two frozen-bin layouts of [batch 06 §3](../../community/batch06/real-payments.md). For the first layout the distribution inequalities reduce to \(d+u+z\le1,\ 5d-3(u+z)\le2\), and in the second they use \(2u+.25+2(.375-u)=1,\ 2u+5(.25)+2(.375-u)=2\). In both, work below the displayed levels and with fixed slack before taking the limits. Reserve a small presieve modulus in slot one, reducing that capacity when it is free; the second layout already has strict clearance \(x<u\). The new small presieve for these genuine counts is independent of the frozen L. The descending lower Rosser tail through l at level \(D=d-M>2l\) has all square prefixes by the first bound and the even cubes. Thus the list packs greedily into the two available slots. Use the [R28 §3 transfer](../../round28/repository/zz-floor.md) with the actual mark u, true prime boxes, Fourier cuts and dyadic slack; genuine repeated factors are negligible by the power cutoff. All assignments are made on fixed label boxes, not from discrepancies. At length two the largest possible total is below .625 or equal to it in the limit; this same cap holds at length four.

The ordinary lower price per unit of C mass and product harmonic measure on the selected labels is at least
\[
       \frac2D\log((D-l)/l)\ \ge\ \frac{4(D-2l)}{D^2}.
\]
The log bound persists for \(D/l>4\) by the lower-sieve differential equation as in [batch 06 §1](../../community/batch06/real-payments.md). The true moment is therefore obtained by an arithmetic **lower** test on each of these copies against C, not by assuming independence of actual failures.

## 4. Directed enclosures

Run [cross_refund.py](cross_refund.py) with Python 3, NumPy and assertions. For cells \([i/N_0,(i+1)/N_0]\) in the selected variables, take \(N_0=6000\) for length two, 1000 for length four. Input u uses one cell in the former case and successive groups of up to three cells in the latter, denoted \([u,U]/N_0\) in grid indices. Check the old threshold at upper endpoints for rejection, lower endpoints for acceptance. In (3) the conditional term is included whenever it can be eligible anywhere on the box. For the newly chosen d use the best lower value among allowed assignments in units of \(1/(10N_0)\). For j labels with indices \(i_1,\ldots,i_j\), set
\[
 D_+=d-10\sum i_s,\qquad g=D_+-10(2i_j+j+2)>0
\]
in those units. The directed amount is \(40N_0 g/D_+^2\) rounded down at scale \(10^9\), then divided by \(\prod(i_s+1)\) rounding down at scale \(10^{14}\). Multiply the sum on each input group by \(558(U-u)/(530U)\), rounding down again. Intermediate products are checked for integer bounds. The retained prices are
\[
 \begin{array}{c|rrr}
 j&\text{candidate output boxes}&\text{paying joint boxes}&\text{units of }10^{-14}\\\hline
 2&31068&13543792&874726356259\\
 4&206477&2304252&18752729106.
 \end{array}
\]
Together these prove (2). Subtracting once in (1) from the rounded [R30a](frozen-refund.md) upper price 5.746222 gives
\[
 \limsup N<5.737288,\qquad
 \limsup (Q+(b+[F,F]+Z+\langle F,G\rangle)/2)<2.824696,\qquad
 \limsup(\bar D-.26346\bar T)/H<2.080501 .
\]
Use the smooth comparison on the final nonnegative counts, then derive the signed inequality for the sharp dyad. None of these constants shows that the signed expression is nonpositive.
