# R86 LD-P · A moving double wall for the integer logarithmic identity

**Status.** Paper deduction, for \(h=2\) or \(-2\) separately. We sharpen the geometric cut in [the repository seat's double-wall](../repository/double-wall.md), not the target value on its remainder. This is **not** a proof of a positive pair count or a claim of priority. The response to the proposed test \(d,e\asymp X^{.525}\) is in §3. The unproved wall bound is in §4. This double expansion and [LD1](ledger.md) are alternative representations, never independent main terms.

**Source separation.** The parent pointed to [Pascadi, *Sums of Kloosterman fractions and applications*, v1, (2.10), Corollary 4.10](https://arxiv.org/html/2611.34917v1#S4) (HTML lines 356, 1527, 1750–54), which supplies a trilinear bound **with a frequency average** and allows \(\theta=7/64\). We take this preprint as an external input; we have not independently re-proved its spectral argument. Integer logarithmic completion and the double-wall ledger come from [double-wall §§1–3](../repository/double-wall.md), not from a prime equidistribution assumption on the free quotient. Our calculation gives a single monomial test for the usable region, keeps the zero mode explicit, then pastes centered one-axis estimates by subtraction rather than by adding prices.

## 1. Statement and normalization

Put \(I=(X,2X],\,L=\log X,\ \mathfrak S=2\prod_{p>2}(1-(p-1)^{-2}),\ H=\mathfrak S X/L^2,\ B_X=H^{-1}\sum_{n\in I}P(n)P(n+2)\) with \(P\) the prime indicator. Put
\[
 D_0=\sqrt X\,e^{-L^{1/10}},\quad D_*=\sqrt X\,e^{L^{1/4}},
 \quad 0<\epsilon\le .01\ \text{fixed}.
\]
Always take odd n and odd positive divisors d of n, e of \(n+h\), so \((d,e)=1\). For a divisor domain \(\mathcal D\) define the **unscaled** signed value
\[
 \mathcal L(\mathcal D)=
 \sum_{\substack{n\in I\\2\nmid n}}
 \sum_{\substack{d\mid n,\ e\mid n+h\\(d,e)\in\mathcal D}}
     \mu(d)\mu(e)\log(n/d)\log((n+h)/e).
\]
In the region \(d,e>D_0\), put
\[
 \mathcal C_\epsilon:\quad d^{325}e^{64}\le X^{207-\epsilon},
                  \qquad e^{325}d^{64}\le X^{207-\epsilon}.              \tag{1}
\]
Then
\[
 \boxed{\mathcal L(\mathcal C_\epsilon\cap\{d\in\mathcal A\})
          \ll_{J,\epsilon} X L^{-J}\quad(J>0)}
                                                                            \tag{2}
\]
for an arbitrary set \(\mathcal A\) of d, including an X-dependent set. Likewise for a set on **one** other axis by interchange. The nonzero modes of the smoothed proof work for arbitrary separate bounded multipliers on **both** axes. The zero mode does not in general disappear for two arbitrary multipliers.

Consequences: one may take a square \(d,e\le X^\rho\) for any fixed \(\rho<207/389=.532133676\ldots\), or a hyperbola \(de\le X^{1+\delta}\) for any fixed \(\delta<1/26\), above \(D_0\), choosing \(\epsilon\) sufficiently small in each case. For the latter, if \(p=\log_X\max(d,e),\ s=\log_X\min(d,e)\), then \(325p+64s=325(p+s)-261s\le194.5+325\delta+o(1)\). For a different subregion we use the same proof when the allowed e form an interval at each d and the boundary is separable by a fixed number of comparisons, e.g. a monomial test. The conclusion for a subregion does not follow just from cancellation on a larger region.

## 2. Integer completion, including the zero mode

Replace the n indicator by \(V_X(n/X)\) supported in \([1,2]\), equal to one except within \(L^{-C}\) of its endpoints, bounded by one with \(\|V_X^{(j)}\|_\infty\ll_j L^{Cj}\). By two applications of Cauchy and \(\sum_{n\le3X}\tau(n)^4\ll X L^{15}\), the outside error is \(O(X L^{2-C/2+15/2})\). Take \(C>2J+30\). This is uniform in either selection of divisors. No unsmoothed power saving is claimed.

For fixed coprime odd d,e write \(n=dm\). The quotient m really runs without a Möbius coefficient or primality restriction. Its one progression is
\(m\equiv e-h\overline d\bmod 2e\), with the inverse taken modulo e. With \(Y=X/(2de)\), Poisson gives for \(k\in\mathbb Z\) the phase and amplitude
\[
 (-1)^k\,{\rm e}\bigl(-\tfrac h2 k\overline d/e\bigr),\qquad
 Y\int V_X(u)\log(Xu/d)\log((Xu+h)/e)\,{\rm e}(-kYu)\,du .               \tag{3}
\]
Here \({\rm e}(u)=e^{2\pi i u}\). The sign convention for k is immaterial if both signs are kept. The factor \(1/(2de)\) in the main term is essential.

For fixed d, the e interval in (1) is \((D_0,y_d]\) with
\[
 y_d=\min\bigl((X^{207-\epsilon}/d^{325})^{1/64},
               (X^{207-\epsilon}/d^{64})^{1/325}\bigr).
\]
Only \(y_d>D_0\) matters; for a nonempty interval \(y_d\le X^{.54}\) for large X. Uniformly for \(z\asymp X,\ X^{.48}\le y\le X^{.6}\), odd \(d\le X\),
\[
 \sum_{\substack{e\le y\\(e,2d)=1}}\frac{\mu(e)}e\log(z/e)
        =\frac{2d}{\phi(d)}+O_A(L^{-A}).                               \tag{4}
\]
Indeed the Dirichlet series without the log is \(\zeta(1+w)^{-1}\prod_{l\mid 2d,\ l\ \mathrm{prime}}(1-l^{-1-w})^{-1}\). Convolve by the latter factor on smooth divisors u: up to \(\sqrt y\) use the ordinary Möbius PNT, the smooth harmonic mass and log moments costing only powers of L. Beyond \(\sqrt y\), Rankin gives a tail with one log at most
\(O(y^{-1/8}\prod_{l\mid2d}(1-l^{-1/2})^{-1})=y^{-1/8} X^{o(1)}\) (l prime). Thus the zero at 0 and derivative \(2d/\phi(d)\) give (4). At \(k=0\) in (3), subtract (4) at the two endpoints with \(z=Xu+h\). The constants cancel; \(\sum_{d\le X}1/d\ll L\) pays the outer d-sum. This is how the zero mode is removed, **not** by estimating it as an oscillatory sum. An independent additional cut on e inside (4) could invalidate the argument.

## 3. The moving cut from Corollary 4.10

Take dyadic \(d\asymp M,\ e\asymp N,\ |k|\asymp A\), signs separately, \(Z=\max(M,N)\), \(Y_0=X/(2MN)\). Rounding the two tests to their exact integer products and using the finite rank expansion of [LD4 §1](factor-block.md) costs \(L^{O(1)}\) in absolute separated coefficients. Equivalently compare d with a list of the corresponding thresholds for e. Use only dyads actually meeting the domain. On (1) we have \(MN\ll X^{414/389}\); the frequency tail \(A>X^{.10}\) is negligible to arbitrary power by integration by parts. Each logarithmic mixed derivative (at most once in each of d,e,k) of the amplitude in (3) is
\[
 \ll_{C,B} L^{O_{C,B}(1)}Y_0(1+A Y_0)^{-B}
\]
for any fixed B, by the same argument absorbing the powers of \(kY\). Three-variable partial summation therefore costs this factor up to constants, using estimates valid for all truncated subboxes. Only **polylogarithmic** losses are involved, with C fixed first.

Pad the two sequences with zeros to a common length \(O(Z)\) and the frequency sequence to \(O(A)\). The norms in Corollary 4.10 have product \(O(\sqrt{MN A})\), not \(Z\sqrt A\). The negative core phase in (3) is handled by conjugating all three sequences; \(h/2=\pm1\) is precisely what is needed, and \((-1)^k\) is a separated frequency coefficient. With \(\theta=7/64\), the four terms of the corollary are represented by
\[
 (a,b)\in
 \left\{(1/12,1/3),\ (25/286,79/286),\
                    (3/28,79/700),\ (1,-1/2)\right\}.
\]
Thus the nonzero block has bound
\[
 X^{o(1)}\,Y_0(1+AY_0)^{-B}\sqrt{MN}\,Z\,A
                \sum_{(a,b)} Z^{-a} A^{-b}.                            \tag{5}
\]
The third norm and the extra \(\sqrt A\) in the theorem are **both** included. Since \(1-b>0\), optimize using \(z^{1-b}(1+z)^{-B}\ll1\) with \(z=AY_0\). Writing \(p=\log_X Z,\ s=\log_X\min(M,N)\), each term divided by X is
\[
   \ll X^{E(a,b)+o(1)},\qquad
 E(a,b)=(1-b)(p+s-1)+(p-s)/2-ap .                                      \tag{6}
\]
This also holds for \(MN<X\). Changing dyadic endpoints only costs \(O(1/L)\) in exponents. The four exponents respectively are
\[
 \frac{13p+2s-8}{12},\qquad
 \frac{325p+64s-207}{286},\qquad
 \frac{896p+271s-621}{700},\qquad
 p+s-\tfrac32 .
\]
The first is negative with fixed margin since \(25(13p+2s-8)=(325p+64s-207)-14(s-1/2)\) and \(s\ge1/2-o(1)\). The third numerator equals \(3(325p+64s-207)-79(p-s)\). The second and fourth are immediate. This proves the required power saving on all nonzero frequencies of the smoothed estimate, for instance \(O_\epsilon(X^{1-\epsilon/1000})\) after absorbing the dyad and comparison losses. Adding the zero mode and the endpoint error proves (2).

**The proposed concrete test.** On the genuine box
\(X^{.525}<d,e\le2X^{.525}\), log width \(O(1/L)\) in both axes, all terms lie outside the old \(de\le X^{1.026}\) and \(\max(d,e)\le X^{.515}\), and beyond its old Maynard exclusions. Here \(A\) effectively reaches \(X^{.05+o(1)}\). The largest of the four exponents in (6) is \(-111/11440=-.009702797\ldots\), so the smooth nonzero block is \(O(X^{.9903})\). Applying a per-frequency \(Z^{-1/12}\) bound instead would give exponent **above** 1 by \(.00625\) in this accounting. The zero mode cancels by (4) at \(X^{.525},2X^{.525}\). The hard dyad is \(O_J(X L^{-J})\); no inference is made about all wall terms outside (1).

## 4. Removing rows and columns without paying the model twice

Let \(\mathcal E\subset(D_0,X^{.532}]\) be any family of odd d for which, at both fixed residues \(h,-h\) and common dyadic endpoints, the centered sum of prime errors with coefficients \(\mu(d)\), and separately with \(\mu(d)\log d/L\), is \(o(X/L^2)\). For clarity we only require the corresponding **integrated** statement
\[
 \sum_{n\in I,\ 2\nmid n}
  \Lambda(n+h)\sum_{\substack{d\mid n\\d\in\mathcal E}}\mu(d)\log(n/d)
   =\int_X^{2X}\sum_{d\in\mathcal E}\frac{\mu(d)}{\phi(d)}\log(y/d)\,dy
     +o(X),                                                            \tag{7}
\]
and its counterpart with the sides exchanged and \(y\) replaced by \(y+h\). The integrated condition is the one used below. Stronger uniform bounds for the separate weights imply it by partial summation; for BFI it suffices to use [LD1 (4)](ledger.md) directly. Here are nested options:
* The original rows \(D_0<d\le D_*\), and \(D_*<d\le X^{.515}\) having a divisor in \([X^{.031},X^{.078}]\), by [double-wall §3](../repository/double-wall.md).
* Also \(D_*<d\le X^{.523}\) having a divisor in \([X^{.047},X^{.060}]\), by [Maynard I v2, Theorem 1.1](https://arxiv.org/pdf/2006.06572v2#page=3). With room for dyadic endpoints its three left exponents are at most \(.999,\ 3.961,\ 9.997\), respectively. This input pays the sum of **absolute** errors, so its rows may be assigned after any overlaps.
* Also \(D_*<d\le X^{.532}\) with \(T_3(d)\le X^{.624}\), where for descending prime factors \(p_1,\ldots,p_j\) one sets \(T_3(d)=\max_i p_i^3\prod_{s<i}p_s\). This option invokes the local [smooth-tail §1](../../community/batch28/smooth-tail.md) using [LD4](factor-block.md) and Pascadi **2505.00653v2**, different from the input in §3. Briefly take primes \(>X^\eta\) as separate slots, group smaller ones in descending blocks first reaching \(X^\eta\) plus one possible shorter final block. For sufficiently small fixed \(\eta\) the grouped costs are at most \(.624+4\eta<.625\). Sorting, the first crossing and \(T_3\) inside each block are finite rational product tests. Apply LD4 to this entire signed family, then use the two absolute Maynard estimates on the part remaining outside it.

For d in any such family the part with \(e\le D_0\) alone has exactly the right hand side of (7) to \(o(X)\). Indeed insert (3): for the zero mode apply (4) **once**, so \(1/(2d)\) times its main term is \(1/\phi(d)\). For nonzero frequencies the same (5) works down to \(e=1\). All four exponents are increasing separately in p and s, so it suffices to use \(p=.532+o(1),s=.5+o(1)\), where they are strictly negative. The same smoothing argument removes the hard dyad at cost \(o(X)\), including from the model integral. Subtracting (7) shows that the entire double-long row contribution for \(d\in\mathcal E\) is \(o(X)\). Interchanging sides gives the columns, with the constant shift in the interval endpoints retained (or changed at \(X^{o(1)}\) cost).

Now \(\mathcal E^2\subset\mathcal C_\epsilon\), since \(389(.532)=206.948\). First remove all of (1). By (2), the row and column estimates remain valid on its complement, where they do not intersect. No estimate on a restricted double-zero-frequency sum was used. Applying [double-wall §1](../repository/double-wall.md) gives
\[
 B_X=1+\frac{\mathcal L(\mathcal W_{\rm new})}{\mathfrak S X}+o(1),
\quad
 \mathcal W_{\rm new}=\{d,e>D_0,\ d,e\notin\mathcal E,\ (d,e)\notin\mathcal C_\epsilon\}.
                                                                         \tag{8}
\]
The sign follows from \(\Lambda\Lambda=A\Lambda+\Lambda A-AA+RR\); \(L^2 H=\mathfrak S X\). Each of those first three terms has the same model once before signs. If all original rows are included, this is a literal subdomain of the old wall, yet not a bound on the value of its residual. In particular one still needs
\(\limsup \mathcal L(\mathcal W_{\rm new})/(\mathfrak S X)>-1\)
to infer a positive limsup for \(B_X\). **That strict inequality is open.** (8) is neither an increment to the signed Chen threshold nor independent of the double-wall ledger.

Local exact checks: run `py -3 -B moving_wall_check.py` here. This tests exponents and finite decompositions, not either distribution theorem or asymptotic. No Lean, no external scripts.
