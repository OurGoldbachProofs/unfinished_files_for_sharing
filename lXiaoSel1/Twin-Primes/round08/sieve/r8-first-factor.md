# R8: an independent signed lower bound on a composite-output band

**Paper result for review, conditional only on the cited analytic tools and the supporting sieve transfers.** This treats the unmarked, exact version of [R7 §4](../../round07/sieve/r7-marked-output.md). The .95 comparison is now proved with positive slack on a disjoint subpopulation of composite outputs. There is still **no** such theorem on the remainder. No nontrivial lower bound for twins follows at this stage.

## 1. Exact population

As in R7, \(X<qh\le2X,\ a=.175,\ n=qh+2,\ L=\log X,\ M_0=X/L,\ S=\mathfrak S_2\). Sum over prime \(X^a<q\le\sqrt{2X}\). Write \(v=\log_X q\), \(w=\log_X h\), \(\gamma=\min(v,.4)\), \(W=\exp(L^{.24})\) and
\[
 J_q(h)=1_{P^-(h)\ge q,\ \Omega(h)\in\{1,2\}},\qquad
 U_q(h)=\frac{1+[\log((w-\gamma)/\gamma)]_+}{w L V(W)}
                  1_{P^-(h)>W}.
\]
Thus J counts each two- or three-factor rough input exactly once. U is the R7 proxy, not a prime or a probability, and as before \(V(y)=\prod_{p\le y}(1-1/p)\).

Let \(C_F\) be the q,h sum of \(F_q(h)\) over composite n with \(P^-(n)>X^{.1}\), multiplied by \(L/(SM_0)\), for \(F=J,U\). Write \(C_F^e\) for the part with \(P^-(n)\le X^{1/8}\) and \(C_F^r=C_F-C_F^e\). I obtain
\[
 \liminf C_J^e>2.34029,\qquad \limsup C_U^e<2.44673,\qquad
 \liminf(C_J^e-.95C_U^e)>.01590.                                   \tag{1}
\]
In particular the signed .95 test is paid here **without subtracting any upper bound on the total number of shifted prime hits**. The integral uses the actual least prime of n, so the new band cannot be charged again at another label.

It is sufficient, but still open, to show on unbounded scales
\[
 C_J^r\ \ge\ .948 C_U^r-o(1).                                      \tag{2}
\]
Indeed \(C_U\le4.64(2.155)+o(1)\) by R7. The certified lower bound for \(C_J^e-.948C_U^e-.002\cdot4.64(2.155)\) exceeds .00079. Thus (2) implies the original global .95 test. The residual now has \(P^-(n)>X^{1/8}\), \(2\le\Omega(n)\le8\), including the thin upper endpoint shell. This is a narrowing of the required comparison, **not** evidence that the unfinished band will have the same ratio.

## 2. Prime-input boxes and label routing

Partition v using
\[
 .175,\ .300,\ .350,\ .400,\ .425,\ .450,\ .475,\ .500 .
\]
On \((u,v_1]\) write \(M(u,v_1)\) for the limiting J mass in units \(M_0\); the U mass has the same limit by the [R3 mass computation](../../round03/repository/factorial-moment.md) and R7. Explicitly,
\[
 M(u,v_1)=\log\frac{v_1(1-u)}{u(1-v_1)}+c_3(u)-c_3(v_1),
\]
where \(c_3(v)=\int_v^{1/3}\log((1-2s)/s)\,ds/(s(1-s))\) below \(1/3\), zero above. The region \(q>\sqrt X\) has negligible U mass **also after the output restriction** by the two-sieve endpoint estimate in R7: the prime harmonic measure is \(O(1/L)\). The true lower estimate can drop that region altogether.

Let \(\ell=P^-(n)\), \(t=\log_X\ell\in(.1,.125]\). Use fixed cells \(l<t\le r\) and refine only after the large-X and sieve-parameter limits. Put
\[
 D_U(t)=1-v_1-t,\qquad A=\min(1-v_1,.4+.6u),
\]
\[
 D_J(t)=
 \begin{cases}
 \max((1-t)/2,A-t), & v_1\le.4,\\
 A-t,&.4<v_1<.5,\\
 .5-t,&v_1=.5 .
 \end{cases}
\]
These are residual **exponents**, not levels including the label. The cell claim is
\[
 C_J^e\text{ on cell}\ \ge\ M(u,v_1)\,\frac{e^{-\gamma_E} f(D_J(r)/r)}{r}\log(r/l)-o(1),       \tag{3}
\]
where \(\gamma_E\) is Euler's constant. The prime \(\ell\) is a new label on n, unrelated to the input q.

For (3) count only \(\ell\mid n\) with \(P^-(n/\ell)>X^r\). This is a sufficient least-prime condition, with a unique possible \(\ell\). Use inner ordered, distinct prime boxes for J of relative side \(L^{-5}\) as in [R2 literature §2](../../round02/literature/pascadi-two-factor.md). Dropping products not in the inner boxes is permitted by positivity; the lost input mass is \(o(M_0)\) by the thin product edges and equal-cell bound. Thus q is an SW prime axis of scale \(N=X^{v+o(1)}\); h has a 1-bounded coefficient because its factors are in distinct ordered cells. All input primes are larger than any sieve prime, including \(\ell\).

On the quotient \(n/\ell\) use the signed lower product \(U_0 L_1+L_0-U_0\) from [R5 transfer §3](../../round05/repository/prime-support-transfer.md), odd primes only, small-prime exponent \(\eta\ll\delta\), small level \(X^{\delta/10}\), and ordinary negative Rosser large level \(X^{D_J(r)-50\delta}\). There is ample room since \(D_J(r)\ge.375>2r\). Each descending tuple of large unmarked primes satisfies every square-prefix test: the first prime by \(2r<D_J(r)-50\delta\), the even positions by the negative cubic tests, and later odd positions by the preceding even tests. Thus it splits greedily between any two bins of product capacity the large level.

All combined congruences have residue **\(-2\)** on \(qh\), modulus \(\ell d_0d\). The case \(\ell\mid d\) need not be mistaken for an ordinary coprime main term. Removing those terms from the remainder calculation costs at most \(X^{o(1)}\sum_{\ell>X^{.1},\ell\le X^{.125}}(2X/\ell^2+1)=o(XL^{-A_0})\) for any fixed \(A_0\), by counting inputs with \(\ell^2\mid n\) and bounding the divisor multiplicities. In the factored model the corresponding omitted absolute sum is \(O(X L^{O(1)}\sum_{\ell>X^{.1}}\ell^{-2})\); the true repeated denominator would be \(\ell(\ell-1)\). Thus the main term may be evaluated with \((\ell-1)^{-1}\) and the ordinary sieve densities \(1/(p-1)\), including the model prime \(\ell\), up to negligible error.

For the first six v intervals use [Pascadi, Prop. 4.4, (4.15)](https://arxiv.org/html/2505.00653v2#S4), with \(\epsilon=\delta/100\), as follows. The letter r always denotes the fixed upper endpoint of the \(\ell\) exponent cell.

* For \(D_J(r)=(1-r)/2\) give \(\ell\) to slot 2, split the large tuple between slots 1 and 3 of exponent capacities \(v-\delta,\ D_J(r)-50\delta-v+\delta\), both positive since \(v\le.4\). The two nontrivial tests in exponent form are at most \(1-98\delta\) and \(1+4r-98\delta\).
* For \(D_J(r)=A-r\) put \(\ell\) in slot 1 and split the tuple between slots 1 and 2 of remaining capacities \(v-\delta-r,\ A-v-49\delta\); slot 3 is 1. The first capacity is positive since \(v\ge.175>r\), the second since \(A>v_1\) on each of these six bands. The tests are at most \(v+A-49\delta\le1-49\delta\) and \(5A-3v-245\delta\le2-245\delta\).

In both cases the small weight attaches to slot 1. The \(o(1)\) scale changes are inside the margins. The occupied modulus-prime dyads can be frozen using a witness assignment and their exact integer order and prefix cuts separated as in [R2 repository §4](../../round02/repository/pascadi-upper.md). This includes any exclusions of label collisions: enumerate the location of the distinct \(\ell\) among the unmarked primes and impose the two corresponding comparisons. A product in any slot determines its small part, has at most \(O_\eta(1)\) choices of the marked prime, and determines the remaining ordered list. The separate coefficients are therefore bounded after a fixed normalization. The short correction terms with d empty require no bin allocation. We use (4.15) directly, not a negative-sign extension of Prop. 5.2.

For the last v interval use ordinary product BV, [R1 §2](../../round01/repository/two-shell.md), on the same boxes. The modulus is below \(X^{.5-49\delta}\). The possible labels in one modulus are bounded in number by \(1/.1\) since their exponents exceed .1. This pays the total signed discrepancy. In all bands the sieve limits \(X\to\infty,\ \eta\downarrow0,\ \delta\downarrow0\) and the harmonic mass \(\sum1/(\ell-1)\to\log(r/l)\) now yield (3). The upper cutoff \(X^r\) in the lower sieve is essential.

## 3. The proxy upper term

For U sieve only to \(X^l\) on \(n/\ell\), keeping a superset of the desired least-prime condition. For fixed q use the free h interval, length \(\asymp X/q\ge X^{1-v_1}\), with \(h\) required W-rough. For odd \(d\) on the sieve primes, the class \(qh=-2\bmod\ell d\) is reduced, with q and \(\ell\) outside the unmarked sieve range. Truncate the W-rough condition on h by consecutive Bonferroni orders \(O_{A_0}(\log L)\) with divisors \(X^{o(1)}\). CRT yields density \(1/\ell\) for the label and \(1/(p-1)\) for \(p\le W\) odd, \(1/p\) for \(p>W\), zero at 2. Indeed h is a unit at the small primes and otherwise unrestricted. Every main gap has arbitrary log saving by the factorial tail. The total rounding cost at unmarked sieve level \(X^{D_U(r)-\delta}\) is \(X^{1-\delta+o(1)}\) even before log savings, since there are at most \(X^{v_1}\) q and \(X^r\) labels. The bounded-variation factor of U is handled by partial summation. These local densities have the same limiting Euler factor S because \(W\to\infty\), and the dimension-one estimates are uniform by the convergent odd-prime correction. Hence the upper claim is
\[
 C_U^e\text{ on cell}\ \le\ M(u,v_1)\,\frac{e^{-\gamma_E}F_{\rm up}(D_U(r)/l)}{l}\log(r/l)+o(1).    \tag{4}
\]
Only the upper comparison allows this shorter cutoff. For clarity, neither (3) nor (4) estimates individual progression counts at a fixed pair \(q,\ell\) for the true prime-product input.

## 4. Exact arithmetic

Refine the t cells. The resulting lower and upper integrals in a v band are respectively
\[
 M(u,v_1)\int_{.1}^{.125} e^{-\gamma_E} f(D_J(t)/t)\frac{dt}{t^2},
 \qquad M(u,v_1)\int_{.1}^{.125} e^{-\gamma_E} F_{\rm up}(D_U(t)/t)\frac{dt}{t^2}.
\]
The ratios decrease in t, \(f\) is nondecreasing, and \(F_{\rm up}\) nonincreasing. These last two facts follow from the delay equations and \(f\le1\le F_{\rm up}\). Thus right endpoints work for both outward bounds with **exact** mass \(1/t_{\rm left}-1/t_{\rm right}\). For lower evaluations drop the ratio to 4 if larger, then use \(2\log(s-1)/s\). For upper evaluations drop it to 5 if larger and use
\[
 \frac2s\left(1+2\int_0^{(s-3)/(s-1)}
                         \frac{\operatorname{atanh}z}{1-z}\,dz\right),\qquad 3\le s\le5.
\]
This follows by integrating the upper delay equation. The same integral, without the external \(2/s\) and the 1, gives the c3 mass at endpoint \((1-3v)/(1-v)\) as in [the R6 audit](../../round06/sieve/r6-parity-axis.md). The jth coefficient of \(\operatorname{atanh}z/(1-z)\) is at most j, giving the stated geometric tail in first_factor.py. Run **py -3 -B first_factor.py** for the 512-cell rational replay. It returns lower 2.340294079782, upper 2.446729165763, margin over .95 above .015901372308. Equations (1) and the residual implication (2) follow. The computation certifies only the constants, not the underlying analytic transfers.
