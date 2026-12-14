# R97-L1b · A compulsory return in the actual B32 envelope

Use [R97-L1](forced.md) and exactly the three marked prices of [LD39](../../round96/long-divisors/labels.md) on [B32](../../community/batch32/descent.md). M is first, with no Li input. I and II require their respective additional preprint bounds. This is an upper certificate, not a lower bound for twin primes.

Fix either sign separately, \(X<n\le2X,\ n+h\) prime, \(h=2\) or \(-2\); divide by \(H=\mathfrak S_2X/\log^2X\). Here \(\mathfrak S_2=2\prod_{\ell>2\text{ prime}}(1-(\ell-1)^{-2})\). Take **squarefree** n with exactly two or three prime factors and \(1/V<x=\log_X P^-(n)\le1/7\), and weight
\[
 F(n)=\sum_{d\mid n}\mu(d)(1-2\log_n d)_+^2.
\]
Write U for this normalized sum and keep B32's nonnegative **pair-only** returns \(E_X,Q_X\). For each row of the table, the limsup of \(U+E_X+Q_X\) is at most the value in the **new** column of its branch. All entries are in \(10^{-10}\) units; the old values are comparisons against exactly LD39 (not paid again); fix is the insertion of the return alone with the same four available choices.

|V|M old|M fix|M new|I old|I fix|I new|II old|II fix|II new|
|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
|75|19800215856|19792566224|19789746297|19784145253|19776471861|19773425433|19658618766|19650925337|19646143139|
|60|19277937513|19271012112|19268213660|19262204654|19255261634|19252239136|19137090711|19130135155|19125380223|
|55|19043584364|19036986916|19034203385|19028125126|19021515034|19018510476|18903429010|18896813304|18892082032|
|50|18757493814|18751295109|18748533409|18742446922|18736243071|18733266341|18618515416|18612311565|18607619124|
|45|18412366665|18406644968|18403915879|18397924222|18392202525|18389267116|18275247774|18269526077|18264892886|
|40|17978441812|17973303513|17970619459|17964893217|17959754918|17956877312|17844131916|17838993616|17834445589|

## 1. Compatible lower receipts

On \(x\le.109\) we may allow any \(.54\le\lambda\le .568\) on each fixed cell as well as 0. In B32's notation, the positive excess function \(g_x\) is still nonincreasing: before its bend the coefficient \((1-x)/(2x)-\lambda\) is positive, and after the bend its positive branch increases in u. The derivative check for \(Q_X\) is unchanged since
\[
 (1-.47^2)(1-1.136\cdot .47)/2>.18,\qquad
 (3-.568)\cdot .12(1-.47^2)>.18.
\]
In B32's quadrature the only truncation of \(2u-4\lambda u(1-u)\) needed is in the final tail: \(u_0=1-1/(2\lambda)<.12\), whereas \(u\ge.12\) on the post-bend portion through the moving bill (including the .12 lower test in ab, and \((.6-x)/(4.2(1-x))>.12\)). All rounding directions up to subtraction of the new receipt are thus unchanged. In R97-L1 (2) the difference \(s_3-s_2\) still exceeds \(.48u\), using \(2-.568(4-8\cdot.17)>.48\) if \(s_2>0\).

Keep only \(c\,s_2\) in the braces of R97-L1 (2). In addition to the entries in its table, we may use the continuous lower price from its §3 with .562 for Buchstab's function. In detail, split each original mark range at multiples of .01. On a piece \((L,R)\) replace c by the greater of the original c and the downward \(10^{-6}\) rounding of
\[
 \frac2{t(R)}\log\!\left(\frac{t(R)}{a(R)}-1\right)
 -K\left(\frac{.562}{a(L)}-1-\log(1/a(L)-1)\right),\qquad K=3.24331;
\]
all endpoints are taken on that branch, by one-sided limits. This is valid by the same monotonicity as in R97-L1 §3. The strengthened (1) uses the same true rows, not an independent credit.

Let \(l=i/42000,\ h'=(i+1)/42000\). At nonzero \(\lambda\) with \(h'\le.109\), write \(x=\log_Xp,\ u=\log_{X/p}q\). Put
\[
 s=\max\left(\frac{h'}{1-h'},\frac{L-l}{1-l}\right),\qquad
 t_*=\min\left(.14,\frac{R-h'}{1-h'},u_0\right).
\]
If \(s<t_*\), this interval in u lies in \(p<q,\ L<\beta=x+(1-x)u<R\) throughout the x cell, ignoring null boundaries. The intervals for different pieces are disjoint. The fixed-λ true receipt in units \(4\,dx\) is at least
\[
 \sum_{\text{nonempty pieces}} c\int_s^{t_*}\left(4\lambda-\frac{2}{1-u}\right)du
 =\sum c\left(4\lambda(t_*-s)-2\log\frac{1-s}{1-t_*}\right).
 \tag{1}
\]
Indeed the limiting measure of \(4x(1-x)\sigma_{pq}\) in R97-L1 is \(4\,dx\,du/(u(1-u))\). This application to (2) restores positive slack that B32 discarded **while charging the positive part of the quotient**. No part of B32's cumulative cap was differentiated. In particular, a cell credit may be used only for the same λ. If \(\lambda=0\) or \(h'>.109\) the additional receipt is zero. The observation-dependent shortfall term in R97-L1 (2) was not used.

## 2. Numerical reproduction

Run `py -3 -B return97.py` here with NumPy. It uses [LD39's frozen table](../../round96/long-divisors/labels39.txt), not another C# replay. The costs of all valid choices use B32's directed formulas with exactly LD39's upper price per millistrip. Use the **upper** log from [R94d](../../round94/literature/least_low.py) in (1), valid since \(1\le(1-s)/(1-t_*)<2\). Clip any negative rounding artefact at zero by positivity. Round the sum down to \(10^{-12}\), subtract it before selecting the minimum, and apply B32's outer upward rounding. On the low eligible band the eight choices in thousandths are 0,540,545,550,555,560,564,568. The 5440 cells at V=75 choose these with counts

* M: 1736, 0, 0, 0, 0, 0, 680, 3024.
* I: 1736, 0, 0, 0, 0, 0, 638, 3066.
* II: 1400, 0, 0, 0, 0, 22, 112, 3906.

For cuts whose lower endpoint is not a grid line we cover the extra bottom sliver as in LD39 **for U**. For the correction \(E_X\), the signed integral over that extra fixed sliver is nonnegative up to \(o(1)\) by the unmarked K cap on pairs alone (then apply monotonicity of the positive part); \(Q_X\) is plainly monotone. Equivalently, one may use the deterministic pointwise cell charges of the corrected Abel bound directly on the requested truncated x interval and extend the nonnegative upper integrand. No savings should be stacked with another covering of \(x\le1/V\) on the full problem.
