# R12 — A trilinear cutoff for both rough determinant variables

**Scope.** Paper calculation using a new preprint, not a Lean run. This strengthens §5 of [R11](../../round11/sieve/fixed-double-rough.md) on exactly the same fixed-power rough support. It does not estimate the remaining true two-sign sum. The new input is A. Pascadi, [*Sums of Kloosterman fractions and applications*, arXiv:2611.34917v1, 25 November 2026, pp. 41–42, Thm 4.7, (4.11)](https://arxiv.org/pdf/2611.34917v1#page=41); we rely on its stated estimate, not on an independent reproof of the underlying spectral analysis.

## 1. The shape to subtract

Keep R11's \(X,L,V,S,B_V\), \(I=(X,2X]\), \(n=m+2\), \(\delta=1/500000,\ z=X^\delta,\ D=X^{.499},\ R=X^{.0005}\). Define
\[
 \mathcal C=\{(d,e):\max(d^2e,de^2)\le X^{1.5985},\quad
                   \max(d^{243}e^{146},d^{146}e^{243})\le X^{206.8}\}.
\]
Use the R11 sum (1) but replace \(de>X^{1.02}\) by \((d,e)\notin\mathcal C\). Call this \(\mathcal H_\delta\), i.e.
\[
 \sum_{\substack{m=Bd\in I,\ m+2=Qe\\d,e>D,\ (d,e)\notin\mathcal C\\
                 B,Q>1,\ P^-(BQde)>z}}
     V(m/X)\log B\log Q\,\mu(d)\mu(e).
\]
Then
\[
 \limsup_{X\to\infty}\left|\frac{L^2 B_V-\mathcal H_\delta}{X}-S\right|<10^{-29}.
 \tag{1}
\]
The same conclusion holds using **just** the simpler cut \(de\le X^{1.04875}\) in place of \(\mathcal C\). Indeed this smaller cut implies both inequalities on \(d,e>D\): with \(a=\log_X\max(d,e)\), \(b=\log_X\min(d,e)\), we have \(2a+b\le 2(1.04875)-.499=1.5985\), \(243a+146b\le243(1.04875)-97(.499)=206.44325\). The estimates below apply separately to either cut, not by positivity of a signed sum. On the diagonal \(a=b\) the polygon pays up to \(a+b=413.6/389>1.06323\). Thus on the remaining rows
\[
 BQ<5 X^{.95125},\quad B,Q\le 3X^{.501},\quad B,Q>X^\delta .
\]
One may discard rows of fewer than \(X^{.048}\) parity-admissible parameters before roughness: their absolute cost is \(O_V(X^{.99925} L^3)\) by summing over all \(BQ<5X^{.95125}\) as in R11. The absolute mass and test bounds of R11 §7 remain valid (the cut along one row is still an interval by monotonicity).

## 2. Keeping the presieve in the coefficients

All steps up to R11 §4 are unchanged. In §5 impose either new cut. On \(\mathcal C\) we have \(d,e\le X^{.54975}\), so log weights on the original interval are nonnegative. With the R11 band upper polynomial \(U\) and error polynomial \(E\), their old signed and unsigned uses remain valid. As before, for odd squarefree \(r=r_1r_2\le R\) supported on primes \(\le z\), the label \(r\mid mn\) is allocated disjointly to \(r_1\mid m,\ r_2\mid n\). Set \(d'=r_1d,\ e'=r_2 e\); these are odd coprime integers. Conversely, the smooth and rough parts of each of \(d',e'\) recover the pair of its labels uniquely. Their coprimality forces \((r_1,r_2)=1\).

The nonzero frequencies may be summed **jointly over the allocations** without paying R. For each axis fix the vector of counts of its smooth prime factors in the R11 bands, requiring the smooth part squarefree. With \(K=50\), each coordinate for band j is \(\le 2(K+j)+1\); there are \(O(\log\log X)\) nonempty bands, so the total number of pairs of vectors is \(X^{o(1)}\). Given these vectors the coefficient of \(U\) or \(E\) is a scalar of modulus at most one: the combined counts determine every truncation, sign and unique excess band, since we only sum coprime pairs. All allowed vectors automatically have \(r_1 r_2\le R\) by the band bound, even as a product of two formal labels. No separate joint product restriction on r is needed. Thus after this partition only the four inequalities in \(\mathcal C\) and coprimality couple the two axes. In particular no factorability of an arbitrary joint sieve weight is assumed.

On the zero frequency one may still sum allocation by allocation; their total factor for r is \(2^{\omega(r)}/r\) as in R11. The Dickman integral of §5 now has the new domain in \((u,v)=(\log_z d,\log_z e)\), with \(u,v>s=.499/\delta\). It has the same bound \(\delta^{-2}\rho(s)^2\) since both factors \(1-\delta u,1-\delta v\) lie in \([0,1]\), and the boundary forms have zero mass there. Likewise the unsigned budget is unchanged. Thus only the nonzero frequencies require a new estimate.

## 3. A uniform dyadic estimate with h kept as a variable

For \(d'\mid m,\ e'\mid m+2,\ m\) odd, writing \(m=d'k\) gives \(k\equiv e'-2\overline{d'}\pmod {2e'}\), with inverse modulo \(e'\). The logarithms split into four combinations of separate coefficients \(1,\log(X/d),\log(X/e)\) and smooth profiles in \(m/X\) (bounded derivatives of all fixed orders also for \(\log(t+2/X)\)). For any resulting profile W, Poisson gives nonzero frequencies 
\[
 Y\sum_{h\ne0}(-1)^h e(-h\overline{d'}/e')\,\widehat W(hY),\qquad
 Y=X/(2d'e'),\quad e(t)=\exp(2\pi it).
\]

Dyadically localize \(d',e'\) with lengths \(M\ge N\) after sorting (upper endpoints \(2M,2N\)). Write \(x=\log_X M,\ y=\log_X N\). Keep only rectangles meeting the true support. Then
\[
 2x+y\le 1.5995,\qquad 243x+146y\le206.9215,\qquad
 y\ge .499-o(1).
 \tag{2}
\]
Indeed \(r_1r_2\le X^{.0005}\) costs at most \(2(.0005)\) or \(243(.0005)\) in these exponents. Thus \(x\le.551\) and \(x+y\le1.067\) for large X. Separate each inequality \(d^a e^b\le X^w\) by truncated Perron at the numerator \(\lfloor X^w\rfloor+1/2\), real part \(1/L\), height \(X^{500}\). For integer \(d^a e^b\) the pointwise error is \(O(X^{w-500})\) (distance in log at least a constant times \(X^{-w}\)); absolute integral cost \(O(L)\). Since \(w\le206.8\) and the Poisson weight has bounded absolute sum over nonzero h, even trivial counts suffice for these errors. The Perron monomials concern d and e, which are individual functions of \(d'\) and \(e'\), so no loss in their separation.

Let \(q=x+y-1,\ q_+=\max(q,0),\ \epsilon_0=10^{-6}\). With \(Y_0=X/(2MN)\), split the positive and negative h ranges into dyads \(|h|\sim A\) starting at \(A=1/2\). By repeated integration by parts in the Fourier transform, all mixed logarithmic derivatives in \(d',e',|h|\) of orders at most one per axis of \(Y\widehat W(hY)\) are
\[
 O_{J,V}(Y_0(1+A Y_0)^{-J})
\]
for any fixed J. This also bounds the cost of three-dimensional partial summation on a dyad. We may discard \(q<-\epsilon_0\) and \(A>X^{q_++\epsilon_0}\) with arbitrary power savings by increasing J. Absorb the alternating signs into the h coefficient. Each subbox is now bounded by (4.11) with multiplier \(+1\) or \(-1\) and three coefficient norms having product \(\ll L^2\sqrt{MNA}\) (subintervals by zero extension). The theorem's reversed case applies by its p. 42 reciprocity argument since \(A/(MN)\ll1\).

In detail, with amplifier \(\mathcal L\ge1\) and \(\theta=7/64\), the square of the trilinear sum is bounded up to \(X^{o(1)}\) by the squared norm product times
\[
 A^2+\frac{M^2}{\mathcal L}+\frac{M^{3/2}A}{\sqrt{\mathcal L}}
 +\frac{MN\sqrt A}{\mathcal L^{3/2}}+
 AN^{3/2}\mathcal L^2
 (1+AM^3/(N^3\mathcal L^8))^{1/8}
 (1+M^3/(N^2\mathcal L^7))^\theta .
 \tag{3}
\]
Since \(Y_0^2 MNA\ll X^{1+2\epsilon_0}\), it suffices to bound (3) by \(X^{1-3\epsilon_0}\) or better.

## 4. Exponent check

Use \(\tau=.00035,\ t=2x-1+\tau,\ \mathcal L=X^t\). This is allowed since \(t\ge q+\tau\ge\tau-\epsilon_0>0\). Put \(h_*=\log_X A\le q+2\epsilon_0\). The five exponents in (3), in order, obey
\[
\begin{aligned}
 2h_* &<.135,\\
 2x-t &= 1-\tau,\\
 1.5x+h_*-.5t &\le .5x+.5+q+2\epsilon_0 <.844,\\
 x+y+.5h_*-1.5t &\le 1-1.5\tau+\epsilon_0,\\
 h_*+1.5y+2t+\tfrac18(h_*+3x-3y-8t)_+
                 +\theta(3x-2y-7t)_+
 &\le 5x+2.5y-3+2\tau+2\epsilon_0+\theta(7-11x-2y)_+ .
\end{aligned}
\]
Indeed \(h_*+3x-3y-8t\le-7q+2\epsilon_0-8\tau<0\) since \(2x-1\ge q\). Before adding \(2\tau+2\epsilon_0\), the final bound is
\[
 \max\{2.5(2x+y)-3,\ (243x+146y-143)/64\}
 \le 1-\min\{.00125,\ .0785/64\}
\]
by (2). Hence the final exponent is less than .9995, and the largest of the five is at most .99965. Including the Fourier amplitude, dyads, band vectors, Perron costs and the three norm factors, we obtain \(O_V(X^{.9999})\) for the aggregate nonzero frequencies for sufficiently large X. This works also for the error E with unsigned Möbius labels. No step asserts a separate sign for one dyad.

Consequently R11's numerical budget applies unchanged, proving (1). The same argument admits all its smaller fixed cutoffs with \(K=\lfloor .0001/\delta\rfloor\), taking \(X\to\infty\) first. In particular this calculation changes which determinant rows remain, **not** the target sign: an eventual or subsequential lower bound \(\mathcal H_\delta/X\ge -S+10^{-28}\) would suffice, and remains unproved.
