# R6. Replace an entire Rosser suffix, then refund only the failures still present

Paper derivation for independent audit. This **replaces**, and is not added to, [the R5 triple bound](../../round05/correlation/triple-refund.md). We retain the same measure: \(m\in(X,2X]\), \(n=m+2\) prime, \(a=.175\), \(R_a=\{P^-(m)>X^a\}\), \(E_i=R_a\cap\{\Omega(m)=i\}\), \(H=\mathfrak S_2 X/(\log X)^2\). The claimed bound is
\[
 \limsup\frac{N(E_2\cup E_3)}H\le\limsup\frac{N(R_a)}H
 <3.434833.\tag{1}
\]
This remains far too large for \(2.6748H\). There is no unproved RCI or twin-prime input. The arithmetic certificate is [check_pair_fold.py](check_pair_fold.py).

## 1. Pointwise tree identity

Use the original level \(Y=X^{.6-50\delta}\) and small cutoff \(v=X^\eta\) with the small-parameter conventions and signed transfer of [R5 repository §§2–4](../../round05/repository/prime-support-transfer.md). Let \(U(Y;v,z)\) be the ordinary Rosser upper divisor sum on \(v\le p<z=\lfloor X^a\rfloor+1\), at the integer m. For each odd j its ordered prime factors pass \(p_1\cdots p_{j-1}p_j^3<Y\). Every singleton here passes. Writing \({\cal F}\) for the distinct primes of m in that interval, one has exactly
\[
 U(Y;v,z)=1-|{\cal F}|+
 \sum_{\substack{p_1,p_2\in{\cal F}\\p_1>p_2}}
 U\big(Y/(p_1p_2);v,p_2\big).\tag{2}
\]
Indeed every suffix after two primes begins again with the odd cubic test. The exact survival indicator has the same expansion with every suffix replaced by the indicator of no selected prime below \(p_2\). This follows by inclusion-exclusion, or because for nonempty \({\cal F}\) exactly \(|{\cal F}|-1\) of the pairs end at \(\min{\cal F}\). Thus replacing any individual suffix in (2) by another pointwise upper Rosser sum preserves nonnegativity and the majorant property. This is an upper bound on the *whole tree*, not an assumption that raising the level decreases each individual divisor sum.

## 2. Replacement level and admissibility

Let \(t_j=\log_X p_j,\ B=t_1+t_2,\ R(B)=\min((1-B)/2,(2-5B)/2)\). Select fixed disjoint ordered exponent cells \(t_1\in(i/K,(i+1)/K],\ t_2\in(j/K,(j+1)/K]\), \(i>j,\ K=4000\), as in the script. Put \(B_0=(i+j)/K,\ B_1=(i+j+2)/K\). Only cells with
\[
 .2<B_0<B_1<4/15,\quad D_0=.6-B_0<D_1=R(B_1),\quad
 D_1>1/3,\quad D_1/(j/K)\le5
\]
are used. Replace the suffix level on that cell by \(X^{D_1-\epsilon}\) with small fixed \(\epsilon>0\). The original suffix level is \(X^{.6-50\delta-B}\). We may choose \(\epsilon\) smaller than every positive improvement on the finite grid. Call the resulting large upper sum \(U^*\). Multiply by the original nonnegative small upper sieve \(U_0\) at level \(X^{\delta/10}\) on primes below v.

The untouched and subtracted terms in (2) are handled by the original transfer with two extra independent exponent cuts on the largest two primes. For clarity about the **added** terms, on the medium dyad \(N=X^\nu\) of the threefold Heath-Brown argument put \(p_1p_2\) in \(Q_2\), and divide the new suffix between groups \(Q_1,Q_3\) of exponent capacities
\[
 c_1=\nu-\delta,\qquad c_3=D_1-\epsilon-c_1.
\]
These are positive for \(2\delta\le\nu\le1/3+\delta\) and sufficiently small \(\epsilon,\delta\) by the strict grid slack. Each suffix tuple obeys the well-factorable support condition \((\prod_{h<k}r_h)r_k^2\le X^{D_1-\epsilon}\) for its descending primes \(r_1,\ldots\): at odd k use the cubic test and at even k the preceding odd test with \(r_k\le r_{k-1}\). Greedy placement works, since if neither bin could take the next prime then their remaining capacities in product would be smaller than its square. Freeze a placement for each occupied ordered dyadic cell, normalize the bounded coefficients and separate the exact prefix and ordering conditions by the finite Fourier argument in R5 repository §2.1, including the comparison \(r_1<p_2\). The number of factors is bounded for fixed \(\eta\). The original tuple signs and order are restored after recombination. Insert the small sieve into \(Q_1\); \(Q_1/N\ll X^{-.9\delta}\) and the remaining exponents in [Pascadi Prop. 4.4](https://arxiv.org/html/2505.00653v2#S4) are at most
\[
 2(D_1-\epsilon)+B_1+2\delta,\quad
 2(D_1-\epsilon)+5B_1+2\delta .
\]
These are strictly below 1 and 2, respectively, taking \(\delta\ll\epsilon\). Every total modulus is at most \(X^{5/8}\) since \(B_1+R(B_1)\le5/8\), with the preliminary small level absorbed by \(\epsilon\). The one- and two-long-axis checks therefore carry over exactly as in [R5 triple §3.1](../../round05/correlation/triple-refund.md). The residue is **+2** on n. This proves the signed prime discrepancy needed to evaluate the new majorant using \(g(p)=1/(p-1)\) on odd primes. No claim of pointwise factorability of a sum merely from its support is made.

## 3. Mean of the replacement and the common small cutoff

Write \(V(z)=\prod_{2<p<z}(1-g(p))\). In the independent Bernoulli model for the **divisor main term only**, extend the large sum down to the common cutoff
\[
 v_*=\exp\big(.1\log X/(\log\log X)^2\big).
\]
Conditional on selecting no prime on \([v_*,v)\) this large sum reduces exactly to \(U^*\) with cutoff v. Because the extended *whole* sum is nonnegative by (2), we get
\[
 \mathbf E U^*(v)\le \frac{V(v_*)}{V(v)}\mathbf E U^*(v_*).
\]
This step would be invalid on a difference of old and new suffixes by itself.

Here are details justifying the same cutoff for the two differently sized levels. For \(y=X^\theta,\ .3\le\theta\le.61\) and bounded \(s=\log y/\log z'\ge2\), the normalized mean of \(U(y;v_*,z')\) is \(F(s)+o(1)\) after multiplication by \(V(v_*)/V(z')\). This is the upper case of [Motohashi (3.1.10), (3.3.4)–(3.3.9), estimate for \(K_\nu\) just before Theorem 9, printed pp. 60, 75–78](https://www.math.utoledo.edu/~codenth/Spring_13/3200/NT-books/Lectures_on_Sieve_Methods_and_Prime_Number_Theory-Motohashi.pdf#page=87) with a constant-factor adjustment **in \(\log z_1\)**. Specifically, \(\log v_*/(\log y/(\log\log y)^2)\) is bounded below by .1 and above by .5 for large X. Thus (3.1.5), which is an upper inequality, holds; (3.3.4) holds with bounded local discrepancy parameter. In the \(P_1\) estimate after (3.3.6), retaining the printed B only increases the lower bound \(\log(y/d)/\log z_1>\log\log y\), and \(V(z_1)/V(z')\ll(\log\log y)^2\) still gives (3.3.7). In \(P_2\), (3.3.8) works for any lower cutoff, the harmonic factor in (3.3.9) is still \(O(\log\log\log y)\), and the geometric-error parameter \(O(1/\log^2 z_1)\) per iteration remains \(O((\log\log y)^4/\log^2 y)\). The tail estimate and the conclusion for \(K_1\) are unchanged. These are the uses of (3.3.5) in the last step. This is not an invocation of that proof with a fixed small prime as cutoff. All suffixes used satisfy the indicated compact ranges.

Evaluate (2) at \(v_*\). The two marked primes are independent of the selections **strictly below \(p_2\)**, so the improvement of the main term on that cell is the harmonic average with weights \(g(p_1)g(p_2)\) of
\[
 \frac{V(p_2)}{V(v_*)}\left[
 F\big((.6-50\delta-B)/t_2\big)
 -F\big((D_1-\epsilon)/t_2\big)+o(1)\right].
\]
Multiply by \(V(v_*)/V(v)\) from conditioning and by the small upper main \(V(v)(F((\delta/10)/\eta)+o(1))\). Take X large, then \(\eta\downarrow0\), then \(\delta\downarrow0\), and finally \(\epsilon\downarrow0\) inside the fixed cells. The resulting subtraction from the original cap in H units, by Mertens and partial summation, is
\[
 \iint_{\rm cell}\frac{e^{-\gamma}}{t_2}
 \left[F\big((.6-B)/t_2\big)-F\big(D_1/t_2\big)\right]
 \frac{dt_1dt_2}{t_1t_2}.\tag{3}
\]
This pays one whole suffix at once, including levels \(j=5,7,\ldots\). There is no separate credit for the discarded portion of those suffixes.

## 4. Rigorous lower sum for (3)

For \(2\le s\le5\), by the delay equations [Lichtman (2.5)](https://arxiv.org/pdf/2109.02851#page=8), define
\[
 I(s)=\int_0^{(s-3)_+}\frac{\log(1+y)}{2+y}\,dy,\qquad
 e^{-\gamma}F(s)=2(1+I(s))/s.
\]
For \(s\le3\) put \(h(s)=1\); above 3 put \(h(s)=1+I(s)-s\log(s-2)/(s-1)\). Then
\[
 -\partial_D\left(e^{-\gamma}F(D/t_2)/t_2\right)=\frac{2}{D^2}h(D/t_2).
\]
On \([3,5]\), \(h'(s)=-s\,(\log(s-2)/(s-1))'\le0\), since \(\log(s-2)\le\log3<4/3\le(s-1)/(s-2)\); positivity at 5 is also verified by the script. Thus we may lower-bound the integrand in (3) by integrating \(2h(DK/j)/D^2\) from \(D_0\) to \(D_1\), where \(t_2\ge j/K\).

The script partitions this D integral at the grid \(DK/j=k/100\). It decreases h to its lower bound at each right-hand s endpoint and integrates \(2/D^2\) exactly. To verify h at the grid, take \(x=(s-3)/(s-1)\le1/2\): \(I(s)=2\int_0^x \operatorname{atanh}(t)/(1-t)\,dt\), so retaining terms of degree \(\le22\) gives a lower bound. For \(\log(s-2)=2\operatorname{atanh}x\) use the positive series through degree 21 with a geometric tail. For the two harmonic masses use \(2/(2i+1),2/(2j+1)\) respectively, by \(\log y\ge2(y-1)/(y+1)\). The integer lower sum is **.013782465100536282** on 39,442 cells.

## 5. Subtract only still-present first failures

The remaining large-prime slack in (2) is a sum of nonnegative suffix slacks against their exact survival indicators. We can apply the [R5 triple proof](../../round05/correlation/triple-refund.md) on an ordered triple with least factor \(p_3\) **only when \(p_3^3\) fails the current suffix threshold**. The grid \(i>j>k\) now requires both
\[
 i+j+3k>.6K,\qquad 6k>\min(K-i-j,2K-5(i+j)).
\]
The first condition covers the old threshold; the second gives \(3k/K>R((i+j)/K)\ge R(B_1)\), covering every replaced suffix. These inequalities are strict even in the limits. The lower-sieve placement and all local collision checks are unchanged from the R5 proof. Under the unique least-factor condition the extracted prefix earns 1, and the small sieve has value 1. Thus the modified tree still pays at least this much, regardless of any other selected factors. The script retains 624,928 triples with a total rounded lower contribution of **.003257772779775349**. It does **not** reuse the old .0036423769502559.

Adding these two compatible credits gives .017040237880311631. Subtracting from the same .6 majorant \(<3.451873\) proves (1), conditional only on the external stated analytic estimates and correctness of these paper derivations. The complementary issue of **true** prime-pair correlations is untouched.
