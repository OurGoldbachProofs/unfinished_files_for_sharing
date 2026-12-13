# R25 · Ordering the genuine multiple-mark overlap

Paper deduction, not a twin-prime conclusion. This is a **replacement**, not an additional saving on a paid correction, for (3) of [rough pairs](../../round24/lead/rough-pairs.md). We do not take a product of independent heuristic distributions of the two endpoints.

## 1. Statement and direction

Write $L=\log X$, $H=2\prod_{p>2}(1-(p-1)^{-2})X/L^2$, and $[A,B]=H^{-1}\sum_m V(m/X)A(m)B(m+2)$ with the nonnegative smooth normalized weight of that note. Let $T_a=1_{P^->X^a}$, $k$ be the number of **distinct** prime marks in $(X^a,X^b]$, and $E=T_a(k-2)_+/2$. With $e=\lim (L/X)\sum_m V(m/X)E(m)$, the following are upper estimates on the actual overlap:

| $(a,b)$ | ordinary mass upper $e_*$ | $\limsup [E,E]<$ |
|---|---:|---:|
| $(.154,.260)$ | .035174825 | .010807 |
| $(.144,.266)$ | .057778 | .025251 |

For the first mass use [e-mass](../../round21/correlation/e-mass.md). For the second use the identical positive convolution recurrence with the new endpoints, [mass_144.py](mass_144.py); still at most six prime factors, and for $k\ge3$ at most two exceeding $X^b$ since $3a+3b>1$. In either range $3b<1$, so $E>0$ implies at least four prime factors. Repetitions cost $O(X^{1-a})$ for these rough counts.

Assign each paying pair to the endpoint with larger **maximum** mark exponent $u$, calling it the input. The two maxima cannot agree since the shared prime would have to divide 2. For the opposite output $n$, use
$$
 E(n)\le \frac{T_a(n)}6\binom{k(n)}2.
$$
For $k\ge3$ this follows from $(k-3)(k-4)\ge0$. Each such output pair of marks $x<y$ (all mark variables are logarithms to base X) satisfies $y<u$. On extending the nonnegative sum we retain this last restriction **on these selected marks only**, not a bound on all other factors. The input still carries E with full weight. There are two orientations, with either $+2$ or $-2$ as the output shift; shifting the argument of V by $2/X$ costs $o(1)$ throughout. This accounts for the factor $2/6=1/3$ below.

## 2. Two-label distribution with an input axis above both labels

Let
$$
 t(y)=\max(.6-y,\min((1-y)/2,1-5y/2)),\qquad D=t(y)-x .
$$
For **each orientation**, use true input product boxes carrying E and with the mark of exponent u as the Siegel–Walfisz axis. In fact the proof applies to any one specified input prime axis $u$ above $y$ in $[a,b]$, not necessarily the largest, with a bounded nonnegative weight on fixed ordered genuine prime-product cells as in [R17 §1](../../round17/repository/product-refund.md). Sieve the cofactor of the two output labels from above at limiting level D and cutoff slightly below $\min(a,D/2)$. Then
$$
 .069\le D\le .312,\qquad 2\le D/\min(a,D/2)\le 13/6 <3.
$$
Hence the limiting linear upper price for the cofactor is $2/D$, with the two prime densities $dx/x,dy/y$. The two labels are strictly above the remaining primes in the modulus.

* If $y<.2$, then $D=.6-y-x$. Prefix the positive residual Rosser list by y and x in descending order. The first odd cube test is $3y<.6$ and all other odd tests follow from the residual positive list. Apply [Pascadi v2, Props. 4.4 and 5.2](https://arxiv.org/html/2505.00653v2#S5) exactly as for the low portion of [mixed-upper §1](../../round22/repository/mixed-upper.md). This is **not** a free two-marker estimate at level .6.
* If $y\ge.2$, put y by itself in modulus slot 2 of Prop. 4.4. Put x **directly** in slot 1 since $x<y<u$; a separate $2x<t(y)$ test is not needed. The residual slots 1 and 3 have capacities $u-x,t(y)-u$, both positive and summing to D. Split the remaining upper list greedily by its square-prefix tests; the ordinary positive odd cube tests imply these. The tests on total capacities are $2t(y)+y\le1,\ 2t(y)+5y\le2$. In particular $t(y)\ge.335>b$. This direct placement is the reason for imposing the input/output order, in addition to the saving on the input mass.

Use fixed interior cells and positive slack as in [R2 §§2–5](../../round02/repository/pascadi-upper.md). In the second case reduce the first slot by $\delta$, append a small modulus of exponent $\le\delta/10$ there, and decrease the overall residual level by $50\delta$ and the cell variations. In the first case use the same small-presieve reserve as R2. Freeze a valid witnessing assignment on each occupied dyadic tuple, and separate comparisons by the finite Fourier procedure of R2. The combined modulus identifies both labels by their two largest primes. The usual coprimality correction on genuine rough input boxes and their boundary treatment are as in R17. In particular, the directions of comparison are imposed by boxes; there is no SW estimate for an arbitrary weight depending jointly on both integers.

For clarity, the strip $0<u-x<\varepsilon$ can be discarded at upper cost $O(\varepsilon)$: then $u-\varepsilon<y<u$, and one mark y suffices with multiplicity at most six for x. A strip of width $\varepsilon$ at $y=.2$ can be paid the same way. For this one-mark bound put y alone in slot 2 with other slots of total capacity $t'=\min((1-y)/2,1-5y/2)\ge.335>b$ and upper-sieve the quotient through just below $\min(a,t'/2)$. The ratio is below 3 since $.428/.144<3$. Thus the one-mark price is bounded and the allowed y interval has length $O(\varepsilon)$ on each input box. Fixed positive slack can be used first; let X tend to infinity, remove small-presieve error as in R2, then the slack, finally refine away the strips. Equal-label boundaries can be overcovered by exterior cells with the labels kept distinct and ordered; they have zero limiting two-label volume. The main local factors for the distinct marked primes on the odd residue classes are $1/(p-1)$, asymptotically giving the displayed logarithmic densities. The rest is normalized by H as in R17.

## 3. Paying the upper end of the mark range

Let $e_{\le y}$ be the ordinary mass of E with all marks at most y in exponent. The preceding argument gives
$$
 \limsup [E,E]\le
 \frac13\int_a^b(e-e_{\le y})
 \frac{2}{yt(y)}
 \log\frac{y(t(y)-a)}{a(t(y)-y)}\,dy .                                    \tag{1}
$$
Indeed integrate $2/(x(t(y)-x))$ over $a<x<y$. For a simple lower on $e_{\le y}$ retain only four-prime inputs having three marks with exponents in $(a,w]$ and a fourth prime above $X^b$, with $w=\min(y,(1-b)/3)$. The fourth exponent is at least $1-3w\ge b$ up to null boundaries. Each input has price $1/2$. The PNT simplex formula and Jensen for the convex reciprocal give, with $d=\log(w/a)$,
$$
 e_{\le y}\ \ge\
 \frac1{12}\int_{[a,w]^3}\frac{du\,dv\,dr}{uvr(1-u-v-r)}
 \ \ge\ \frac{d^4}{12(d-3(w-a))}.
$$
Here $12=2\cdot3!$, the probability law $du/(ud)$ has mean $(w-a)/d$, and the value at $w=a$ is taken to be zero. This only bounds a **one-dimensional sample mean** before applying the distribution transfer; no assertion about unconditioned twin hits is used.

[ordered_overlap.py](ordered_overlap.py) uses denominator 500000. In each cell use its left endpoint in the isolated $1/y$ and the mass removed above (round w down), its right endpoint in $1/t$ and both logarithms, since $t$ decreases and $1+(y-a)/(t-y)$ increases. Each logarithm uses directed positive atanh series; the omitted positive tail after degree 51 is at most $2\cdot(4/3)z^{53}/53$ since $0\le z\le1/2$. The decision arithmetic is rational.

## 4. Consequence with the old signed upper

For $(.154,.260)$ use the **same** W and limiting $G=3.09276$ of [R24 §§1–2](../../round24/lead/rough-pairs.md). Put $Y=T_h$ and $R=W+E-Y\ge0$ for $h\ge b$. Its equation (4) and the next display give
$$
 [Y,Y]=2g_X(m_X(Y)-e_X)-g_X^2+[R,R]+[Y,E]+[E,Y]-[E,E]+\mathrm{err}.
$$
Since $g_X\ge m_X(Y)-e_X$, use the upper endpoint G in the decreasing quadratic, and (1) for the single adverse overlap. The full directed bound in the script gives
$$
 \liminf[T_h,T_h] >
 \begin{cases}
 .03159&h=.357,\\
 .00466&h=.358,\\
 .000355&h=.35816 .
 \end{cases}
$$
Here $m_h=1+\log((1-h)/h)$ and at these cutoffs both integers are primes or products of two primes. The bound for the sharp dyad follows by smooth minorization. For a **different** signed upper with $(.144,.266)$ the second line of the table may instead be used in the same algebra once its corresponding mean and transfer have been proved; that change is not assumed in this consequence. Neither lower estimate forces the two endpoints to have equal parity of their prime-factor counts.
