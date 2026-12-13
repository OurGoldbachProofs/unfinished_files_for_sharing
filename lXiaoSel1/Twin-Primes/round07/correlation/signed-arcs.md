# R7. A signed major-arc calculation and power-denominator cancellation

**Paper calculation, for independent review.** This isolates a negative Fourier component of the true double-rough statistic. It does not establish the sign of the whole correlation or prove twins. No marked preprint, GRH, parity randomness, or prime-pair asymptotic is required for §§1–5. The classical inputs are stated in [R.C. Vaughan, SW p. 2, primitive-character mean value p. 5, multiplicative large sieve p. 14](https://personal.science.psu.edu/rcv4/Bombieri.pdf).

## 1. Independent audit of the red gates

Use [R6 red §§3–4](../../round06/red/cap-and-biparity.md). Keep integer $X$, $L=\log X$, $I=(X,2X]$, $I'=I+2$, $S=2\prod_{p>2}(1-1/(p-1)^2)$, $H=SX/L^2$, $b=B/H$ for the dyadic twin count B. Write $R_a(m)=1_{P^-(m)>X^a}$, $\lambda(m)=(-1)^{\Omega(m)}$ with multiplicity. For $1/4\le a,\beta<1/3$, $0\le d<1$ define
$$
 F(m)=1_I(m)R_a(m)(\lambda(m)+d),\quad
 G(n)=1_{I'}(n)R_\beta(n)(1-\lambda(n))/2,\quad
 W_{a,\beta,d}=H^{-1}\sum_m F(m)G(m+2).
$$
Use $W_a=W_{a,a,0}$. At exponent $1/4$ a fourth layer is possible, but every factor is in $(X^{1/4},3X^{1/4}]$, so its size is $O(X/L^4)$; it is even. G retains exactly primes and triple products. For the triple n nuisance the [R2 transfer](../../round02/repository/pascadi-upper.md) uses **+2** on n to sieve m, with the first Rosser cube test below exponent .20; every $R_a(m)$ passes. The least prime of n is below $(2X+2)^{1/3}$, a valid SW axis. The reverse sign applies on triple m. Thus, under the earlier sieve inputs, with $c_3(u)=\int_1^{1/u-2}\log z\,dz/(1+z)$,
$$
 W_{a,\beta,d}+2b\ \ge\
 (1+d)\mathcal L(a)-(20/3)c_3(a)-(1-d)(10/3)c_3(\beta)+o(1)
$$
when $a<4/15$, since prime n contribute exactly $(1+d)T_a/H-2b-2C_{3,a}/H$. Here $\mathcal L$ is [R6 lead (3)](../../round06/lead/rough-parity-gate.md), **not** used at .30 or .32.

For $u=\log_X q$ the exponent of the least input prime, use the R5 normalized $w_q,x_q$ and capped $J=\sum w_q x_q\min(x_q,2.4)+o(1)$. Write $X_a=\sum_{u>a}w_q x_q$. For the equal-cutoff test, prime n contribute $X_a-b-2C_{3,a}/H+o(1)$, hence $X_a\le W_a+b+10c_3(a)+o(1)$. On $u\le a$ take the tangent $2l x-l^2$ with cap loss $(2l-2.4)_+(x-10/3)_+$; on $u>a$ take $2h x-h^2$ with cap loss $(2h-2.4)_+(x-4)_+$. Each inequality holds by completing the square below 2.4, then checking the affine gap at $10/3$ or 4. The [aggregate positive parts](../../round04/lead/handoff.md) pay these two losses. With $C<2.154884$, $T=2.70230$, $C_H=\log((1-a)/a)+c_3(a)$ this gives
$$
 J+2(l-h)W_a+(4l-2h)b
 \ge 2l T-l^2 C+(l^2-h^2)C_H-20(l-h)c_3(a)+o(1).
$$
At $(a,l,h)=(.30,1.45,.95),(.32,1.55,.55)$ the lower constants exceed 4.123321680720 and 4.718425327481 respectively. For the single tests at $(a,\beta,d)=(.25,.30,0),(.26,.29,.03)$ they exceed .015529266800 and .005142642669. [Independent outward replay](audit_joint.py) uses the positive series $c_3(u)=\int_0^{(1-3u)/(1-u)}2\operatorname{atanh}(t)/(1-t)\,dt$ and geometric tails, not the red integration routine. No blocking error found in these gates. Their upper hypotheses are open.

## 2. Arc set and signed result

Let $e(v)=\exp(2\pi i v)$ and $\widehat F(\alpha)=\sum_m F(m)e(\alpha m)$, similarly for G. For $U\subseteq\mathbb R/\mathbb Z$ put
$$
 \mathcal C(U)=H^{-1}\int_U \widehat F(\alpha)\overline{\widehat G(\alpha)}e(2\alpha)\,d\alpha .
$$
Thus $\mathcal C(\mathbb R/\mathbb Z)=W_{a,\beta,d}$, with the **plus** sign in $e(2\alpha)$. Set $Z=L^{1000}$ and $Q=X^{1/8}$. Around every reduced $c/r\bmod1$ with $1\le r\le Q$ take radius
$$
 \frac{w_r}{X},\qquad w_r=\max(Z,r^{1/8}).
$$
These arcs are disjoint for large X: the center spacing is at least $Q^{-2}$, whereas twice the largest radius is $O(X^{-63/64})$. Call their union $\mathfrak M$. Then
$$
 \boxed{\quad \mathcal C(\mathfrak M)=
 \big((1+d)\log((1-a)/a)-(1-d)(1+c_3(a))\big)(1+c_3(\beta))+o(1).\quad} \tag{1}
$$
Split at $R_0=Z^8=L^{8000}$, a fixed power of L. All $r\le R_0$ have width $Z/X$ and all $r>R_0$ have width $r^{1/8}/X$. No analytic estimate is asserted uniform in changing the exponents 1000 or 8000. The asymptotic threshold can be extremely large.

## 3. Polylogarithmic denominators, continuous density and extension error

One may omit the fourth layer from F **on any frequency set** at cost $o(1)$ in normalized units. Its $\ell^2$ norm is $O(\sqrt X/L^2)$ whereas G has norm $O(\sqrt{X/L})$ by its finite prime-product support. Repetitions across prime factors of a product cost $O(X^{1-1/4})$ by summing square divisors, also negligible on every set by Parseval. Thus we may replace each j-factor layer by $1/j!$ times the ordered count, $1\le j\le3$, reinstating repetitions in that count at the same negligible cost.

For $r\le R_0$ and $|\xi|\le Z/X$, the transform of a layer with cutoff $X^a$ equals
$$
 \frac{\mu(r)}{\varphi(r)}\frac1{j!}
 \int_{\substack{p_i>X^a\\\prod p_i\in I}}
 e(\xi\prod p_i)\prod_{i=1}^j\frac{dp_i}{\log p_i}
 +O_A(X L^{-A}) \tag{2}
$$
for every fixed A (the integral variables are real). Indeed all primes are units modulo r. Expand $e(cm/r)$ on these units using multiplicative characters. On dyadic prime intervals replace one prime summation at a time, fixing the others; its remaining range is an interval, and additive variation costs $O(1+Z)$. SW on each prime interval gives arbitrary logarithmic saving for nonprincipal characters, and PNT plus partial summation gives the displayed integral for the principal character. Each dyadic product is $\asymp X$, and only polynomially many powers of L are lost in the dyads, characters and smoothing. The principal coefficient is the Ramanujan sum $\mu(r)/\varphi(r)$. Apply the same proof on $I'$ with cutoff $X^\beta$.

For $x\in I$, $t=\log_X x$, the three product densities in (2), excluding the Ramanujan factor, are
$$
 \frac{1}{tL},\qquad \frac{1}{tL}\log\frac{t-a}{a},\qquad
 \frac{1}{tL}c_3(a/t).
$$
Indeed put $x=\prod p_i$ and use the log exponents of the first $j-1$ primes as the other variables. Sorting those exponents together with the last one removes $j!$; for three factors integrate the two larger exponents for each fixed smallest one. The shifted interval gives identical functions of $t=\log_X n$ with $\beta$ in place of a. Each is uniformly $O(1/L)$ with total variation including endpoints $O(1/L)$, and has its $t=1$ value with error $O(1/L^2)$.

Let $I_F,I_G$ denote the transforms of these signed continuous densities. They are $O(X/(L(1+X|\xi|)))$. Inserting (2) on these arcs costs $o(H)$ before normalization since the number and widths lose only fixed log powers. The signed rational factor after summing c is $\mu^2(r)c_r(2)/\varphi(r)^2$ with $c_r(2)$ a Ramanujan sum. Its series converges absolutely ($|c_r(2)|\le2$ on squarefree r) to S. Extending each common continuous integral to $\mathbb R$ now costs $O(X/(L^2 Z))$ in total. Fourier inversion of $I_F(\xi)\overline{I_G(\xi)}e(2\xi)$ pairs the densities at $x,x+2$ on exactly I. Evaluating at $t=1$ costs $O(X/L^3)$ before the singular factor. This proves (1) for $r\le R_0$.

## 4. Actual cancellation on the dyads of larger denominators

For $R_0\le R<Q$, restrict to $R<r\le\min(2R,Q)$ and $|\xi|\le(2R)^{1/8}/X$. Let $A_f(\xi)$ be the sum over primitive characters of conductor f of $|\sum_m F(m)\chi(m)e(\xi m)|$, using the ordered-layer replacement, similarly $B_f$ for G. For $R$ in this range,
$$
 \sum_{f\le 2R}(A_f(\xi)+B_f(\xi))\ll X L^{12}(1+X|\xi|). \tag{3}
$$
Here are details so this does not hide uniformity in the frequency.

* For a single prime use Vaughan's Basic Mean Value Theorem cited above with $x=3X,\ Q'=2R$: the bound is $O((X+X^{5/6}Q'+X^{1/2}Q'^2)L^5)=O(XL^5)$ for the sum of primitive maxima of the Mangoldt sums. Prime powers cost $O((Q')^2\sqrt X L^2)$, and partial summation removes the logarithm and inserts $e(\xi m)$.
* For $j=2,3$ take dyadic boxes with one prime in the first axis and the remaining one or two in the other, with fixed cutoff on each. Write the lengths as $M,N$, both $\gg X^{1/4}$ and $MN\asymp X$. Both coefficient arrays are bounded by 2. The product interval may be separated at cost $O(L)$ as follows: embed the logarithms of products in a circle of period $20L$, taking the target endpoints at half-integers before logging. Convolve the logarithmic interval indicator on that circle with a nonnegative smooth bump of mass 1 supported within $1/(20X)$. The result equals the sharp indicator on integer products here. Its absolutely summable Fourier coefficients have total $O(L)$ by the bounds $O(\min(1,1/|j'|)(1+|j'|/(20XL))^{-2})$. Each term is a separated unit-modulus twist. For any partial upper endpoint the same argument works, uniformly. Cauchy and the multiplicative large sieve give $O(\sqrt{MN(M+Q'^2 L)(N+Q'^2 L)})=O(XL)$ per twist. Sum at most $O(L^3)$ boxes, and insert the additive phase by partial summation at cost $O(1+X|\xi|)$ **after** summing the absolute values at each common endpoint. This proves (3) without exchanging a supremum over characters with a sum.

For primitive $\chi^*$ of conductor f inducing $\chi\bmod r$, the ordinary Gauss coefficient at a unit has magnitude at most $\sqrt f$. Indeed inclusion-exclusion on the additional coprimality gives only the term with multiplier $r/f$ for frequency 1. For frequency 2 and any character $\psi\bmod r$, the same expansion at its conductor g leaves terms with $(r/g)/d$ dividing 2, each bounded by $((r/g)/d)\sqrt g$, hence a total $\le3\sqrt r$. These facts include conductor 1.

Since m,n on these supports are units mod r, characters induced from f have exactly the primitive sums defining A or B. Expand both transforms on the units and sum **over the reduced numerator c first**, keeping $e(2c/r)$. The latter sum is the frequency-2 Gauss sum of a product character. At each common $\xi$, even when restricted to any subcollection of r in the dyad (e.g. those with $|\xi|\le w_r/X$), the absolute value of the resulting sum over r,c is at most
$$
 \begin{aligned}
 &\ll L^2 R^{-3/2}\sum_{r\asymp R}
  \sum_{f,g\mid r}\sqrt{fg}\,A_f(\xi)B_g(\xi)\\
 &\ll L^2 R^{-1/2}\left(\sum_{f\le2R} A_f(\xi)\right)
                     \left(\sum_{g\le2R} B_g(\xi)\right).
 \end{aligned} \tag{4}
$$
Here $\varphi(r)^{-1}\ll L/r$; count multiples of $[f,g]$ up to $2R$ and use $\sqrt{fg}\le[f,g]$. The saving would be missing if one first took absolute values over c, or in general at zero shift.

Integrating (4) with (3) over $|\xi|\le(2R)^{1/8}/X$ gives $\ll X L^{26} R^{-1/8}$. The sum over dyads $R\ge L^{8000}$ is $o(H)$, completing (1).

## 5. The exact missing bounds

Let $E=\mathcal C(\mathfrak M^c)$, different for each parameter tuple below; this is real by symmetric arcs. The following upper hypotheses, each with fixed slack in §1, would suffice along unbounded scales:

| $(a,\beta,d)$ | value in (1), approximate | still-needed upper hypothesis |
|---|---:|---|
| (.25,.30,0) | $-.04971015343$ | $E\le .06523$ |
| (.26,.29,.03) | $-.00217630066$ | $E\le .00731$ |
| (.30,.30,0) | $-.17934321653$ | $E\le .70266$ and $J\le3.60$ |
| (.32,.32,0) | $-.25073294631$ | $E\le .60994$ and $J\le4.00$ |

Rounding is checked by **py -3 -B audit_joint.py**. The minor term requires an upper bound, not absolute cancellation, but its elementary Parseval bound is only $O(L)$ in H units. Neither disjointness nor the tiny total length of the removed arcs bounds the remaining integral at the required scale.

**SW convention.** For avoidance of doubt the only prime progression remainder used in §3 is the usual $O_A(P/(log P)^A)$ at scale P with log-power conductor, as follows also from the character version on Vaughan p. 2 with $Pexp(-csqrt{log P})$. Each dyad $Pge X^{1/4}/2$ allows modulus $(log P)^{8001}ge L^{8000}$ eventually. Endpoint differences use absolute error at scale P, not relative accuracy on short subintervals.
