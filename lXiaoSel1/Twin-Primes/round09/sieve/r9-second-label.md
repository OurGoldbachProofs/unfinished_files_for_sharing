# R9: re-route a second output label and remove the eight-factor output sector

**Paper result for review.** Use the exact unmarked populations \(J_q,U_q,C_J,C_U\) of [R8](../../round08/sieve/r8-first-factor.md). The target (1) below is unconditional on any twin-prime correlation, but still rests on the cited analytic distribution estimates. Only a subset of the necessary comparison has been paid. There is no new formal, priority or twin-prime claim.

Replace the old early cutoff \(1/8\) by \(d=.13\). In this note \(C_F^e\) denotes the part of \(C_F\) with \(X^{.1}<P^-(n)\le X^d\), \(n=qh+2\), and \(C_F^r=C_F-C_F^e\). We have
\[
 \liminf C_J^e>2.71268,\quad \limsup C_U^e<2.83206,\quad
 \liminf(C_J^e-.95 C_U^e)>.02223.                                \tag{1}
\]
In particular \(C_J^e/C_U^e>.95785\) when the denominator is nonzero, for sufficiently large X. The independent comparison on this band does **not** use a lower bound derived from the previous global ceiling on prime hits. The new sufficient test is
\[
 C_J^r\ge .947 C_U^r-o(1)                                        \tag{2}
\]
on an unbounded sequence. Indeed the arithmetic below certifies \(C_J^e-.947C_U^e>.003\cdot4.64(2.155)\), and \(C_U\le4.64(2.155)+o(1)\) by R7. Thus (2) implies the full .95 comparison. The least prime cutoff in (2) is now \(X^{.13}\), so \(2\le\Omega(n)\le7\): the thin eight-factor shell no longer remains. This also explains why the early-band ratio does **not** by itself prove anything about the ratio of the remaining populations.

## 1. Why the extra label helps

Retain the seven input bands of R8 and the label \(\ell=P^-(n)\), \(t=\log_X\ell\). Without any new routing, the same proof applies to \(t\le.13\): the residual exponent is at least .37, exceeding \(2(.13)\), every output label stays below every input prime in a J box, and for the first routing \((1-t)/2\ge.435>.4\). For the last input band ordinary product BV is unchanged. In the arithmetic, s can now drop slightly below 3 for the upper function, where \(e^{-\gamma_E}F_{\rm up}(s)=2/s\). The old lower certificate evaluated at this wider endpoint gives only 2.68161 against a U upper bound of 2.83206, insufficient for .95.

In the **first** input band, \(.175<v=\log_X q\le.30\), use the following additional lower bound. For a fixed small cell \(l<t\le r\le.13\), first require only
\[
 \ell\mid n,\qquad P^-(n/\ell)>X^{.08}.
\]
Then subtract those with \(p=P^-(n/\ell)\le X^r\). An output that remains has \(\ell\) as its unique least prime, since the remaining quotient has no prime \(\le X^r\). This identity is for the population of **marked pairs** before subtraction; there is no assertion that the starting population is disjoint across labels. The resulting populations after subtraction are disjoint and can be added over cells.

The first lower term follows by the \(\ell\)-in-slot-2 routing of R8 with residual exponent \(\kappa=(1-r)/2\) and sieve threshold \(z=X^{.08}\). The argument \(\kappa/.08>5\), so
\[
 e^{-\gamma_E}f(\kappa/.08)\ge e^{-\gamma_E}f(5)
 \ge e^{-\gamma_E}-2\rho(4)/5>.559
\]
by the R7 rational bounds. Thus the normalized lower coefficient is \(>.559/.08\), multiplying the input-band mass times \(\log(r/l)\).

## 2. Pay exactly the newly exposed failures

Write \(w=\log_X p\) and partition \((.08,r]\) into fixed cells \(l'<w\le r'\). For these failures count the superset
\[
 \ell p\mid n,\qquad P^-(n/(\ell p))>X^{l'}.
\]
No order between p and \(\ell\) is imposed. The case \(p=\ell\) contributes \(O(X^{1-.1}L^{O(1)})\) before normalization by the elementary count of multiples of \(\ell^2\), and can be paid separately. Otherwise the **entire two-prime modulus** \(\ell p\) can be put in the middle slot of [Pascadi, Prop. 4.4](https://arxiv.org/html/2505.00653v2#S4). Let \(B=r+r'\) and
\[
 K(B)=\min((1-B)/2,1-5B/2)\ \ge\ .35.
\]
At \(B=.26\) the second expression, not the first, is active. The large upper Rosser level on the remaining quotient is \(X^{K(B)-50\delta}\). For the sieve-range check: \(p>X^{l'}\) by definition; \(\ell\) may be below \(X^{l'}\) if the two exponent cells overlap or are reversed. In that case omit the single prime \(\ell\) from the upper sieve. This remains a majorant; alternatively, just bound all terms with \(\ell^2\mid n\) by the preceding repeated-factor estimate with a divisor-power loss. The local product changes by \(1+O(X^{-.1})\). The interpretation is that the **active** sieve list is disjoint from both labels in every cell.

Here are the placement details. The two-fold label has coefficient at most two, by the two possible assignments of its distinct primes. Its congruence on the input product \(qh\) is \(-2\). With \(N=X^{v+o(1)}\) the SW prime scale, the first and third slot capacities for the upper tuple have exponents \(v-\delta\) and \(K(B)-50\delta-v+\delta\), both positive with \(\delta\) small because \(v\le.30\). The tuple obeys every square-prefix test by the odd cubic constraints, and hence splits between these two bins greedily. As before, attach the presieve to the first slot. The last two aperture exponents in (4.15) are bounded by
\[
 2K(B)+B-98\delta\le1-98\delta,\qquad
 2K(B)+5B-98\delta\le2-98\delta.
\]
One may fix the placement separately on each occupied modulus-prime dyad tuple before applying the exact Fourier separation of R8. Any comparisons excluding collisions with \(\ell\) use a bounded number of integer tests on its prime-factor label; summing over its two possible locations within the product in slot 2 is harmless. The input is in ordered outer boxes for this upper bound. There are at most two assigned labels in the middle coefficient, not a free arbitrary function jointly depending on the rest of the modulus. All remaining bounded multiplicity, SW and presieve checks are the same as in R8.

The model on the sieve primes uses density \(1/(p'-1)\) for odd \(p'\) and zero at 2. The normalized upper coefficient per cell is therefore
\[
 \log(r/l)\log(r'/l')\,
       \frac{e^{-\gamma_E}F_{\rm up}(K(r+r')/l')}{l'}
\]
times the input mass, plus \(o(1)\). Here \(K(r+r')/l'\ge.35/.13>2\). At fixed partitions take X large before removing the usual presieve and distribution margins. First refine the w-cells. The valid coefficient for the main t-cell after subtraction is now at least
\[
 \mathcal B(r)=\frac{.559}{.08}
       -\int_{.08}^r e^{-\gamma_E}F_{\rm up}\big(K(r+w)/w\big)\frac{dw}{w^2}.
\]
This is nonincreasing in r. We may use the larger of this lower bound and the old R8 lower bound **on each actual t-cell**, since they bound the same population from below. No savings from one baseline are added to a different bound.

## 3. Replay and scope

Run **py -3 -B second_label.py**. It imports only rational functions from R5 and R8. The outer integration uses 300 cells on \([.1,.13]\); the inner w integration uses 320 cells for each right endpoint. The inner upper integrand without \(dw/w^2\) is nondecreasing in w. Take the right endpoint, round its argument **down** to a multiple of \(1/2000\), and evaluate the upper function with exact positive-series tails as before. For the outer lower estimate, a cell \([l,r]\) has weight \(1/l-1/r\) against \(dt/t^2\); use \(l\mathcal B(r)\) for the nested coefficient since \(\mathcal B(r)>0\). The old lower and U upper arithmetic are unchanged except at \(s<3\) as noted above. The lower bound for the signed excess in (1) is .022235301337 and for the spare margin in (2) is .000733873359. These bounds certify deterministic quantities, not the validity of the open input.

The result is restricted to the true summed, unmarked populations, not to arbitrary b-dependent fibers or separate absolute signed sums. The harder large-least-factor region remains. This is a genuinely different suffix estimate, not a proof that the full rough comparison follows from ordinary distribution.
