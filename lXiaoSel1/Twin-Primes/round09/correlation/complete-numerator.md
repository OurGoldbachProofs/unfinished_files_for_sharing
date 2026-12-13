# R9. Complete numerators, a signed high-modulus obstruction, and aligned frequencies

**Paper calculation.** This is a genuinely different organization of the complementary term, not an additional numerical saving over R8. No conclusion of twin primality is drawn without the stated missing bound. The delta identity and all estimates on the kernel are proved here.

## 1. The signed test

Use $X$ a large integer, $Q=\sqrt X$, $I=(X,2X]$, $I'=I+2$, $L=\log X$, $S=2\prod_{p>2}(1-1/(p-1)^2)$, $H=SX/L^2$, and b the dyadic twin count divided by H. Put
$$
 F(m)=1_I(m)1_{P^-(m)>X^{.265}}(\lambda(m)-.14),\qquad
 G(n)=1_{I'}(n)1_\mathbb P(n),\quad
 \widehat F(\alpha)=\sum_m F(m)e(\alpha m),\qquad e(v)=e^{2\pi i v}.
$$
The [R6 true rough lower bound](../../round06/lead/rough-parity-gate.md) and [triple upper bound](../../round06/sieve/r6-parity-axis.md) imply
$$
 H^{-1}\sum_m F(m)G(m+2)+2b\ \ge\
 .86(.745295440534)-2(.320021)+o(1)>.00091+o(1).
$$
The [R7 P density](../../round07/lead/curved-window.md) is
$$
 \mu=.86\log(147/53)-1.14(1+c_3(.265))<-.37383 .
$$
This uses the actual finite rough-product formula, not a presumed factorization on the true hits.

## 2. An exact transform at every fixed test w

Choose **any** real nonnegative smooth w compactly supported in $(1,2)$ with integral 1. Let
$$
 J_Q=\sum_{j\ge1} w(j/Q)=Q+O_A(Q^{-A}),\qquad C=\int_0^\infty w(s)\,ds/s.
$$
All constants below may depend on this fixed w. For $d=m-n+2$, $|d|<X$, one has
$$
 J_Q1_{d=0}=\sum_{k\mid d,\ k\ge1}
       [w(k/Q)-w(|d|/(kQ))]. \tag{1}
$$
At zero all k divide d, and the second term vanishes; otherwise pair complementary divisors. The congruence expansion
$1_{k\mid d}=k^{-1}\sum_{r\mid k}\sum_{c\bmod r}^*e(cd/r)$
is finite on the support of (1). Put $x=r/Q,\ y=d/X$, and define
$$
 h(x,y)=\sum_{j\ge1}\frac{w(xj)-w(|y|/(xj))}{xj},\quad
 H_w(z)= C-\sum_{j\ge1}\frac{w(|z|/j)}{j},\quad
 E_w(x)=\sum_{j\ge1}\frac{w(xj)}{xj}-\frac Cx .
$$
Then $h=x^{-1}H_w(y/x)+E_w(x)$, and $h=0$ for $x\ge2$ and $|y|\le1$. For $1\le x\le2$ the second term in the definition of h vanishes, and $h=w(x)/x$. As $x\downarrow0$, Poisson summation on $w(s)/s$ gives $E_w(x)=O_A(x^A)$ for every A.

The even $H_w$ is constant near zero and Schwartz: for $z>0$ the subtracted sum is $z^{-1}\sum_{j\ge1}v(j/z)$ with $v(t)=w(1/t)/t$ on positive t, zero otherwise. Poisson summation gives C plus rapidly decaying terms with all derivatives. For $Z>0$,
$$
 \int_0^Z H_w(z)\,dz=\int w(s)\{Z/s\}\,ds\longrightarrow\tfrac12 .
$$
Indeed integrate the sum first and count $\lfloor Z/s\rfloor$, then substitute $t=1/s$ and average the fractional part over its periods. Thus $V(t)=\int_\mathbb R H_w(z)e(-tz)\,dz$ is real, even and Schwartz, with $V(0)=1$.

Write
$$
 K_r(t)=\sum_{c\bmod r}^* e(2\alpha)\widehat F(\alpha)
                        \overline{\widehat G(\alpha)},\quad
 \alpha=c/r+t/X
$$
(the displayed expression for $\alpha$ is inside the sum). Fourier inversion in y now gives the exact full-numerator identity
$$
 \sum_m F(m)G(m+2)=\frac{1}{QJ_Q}\sum_{r\le2Q} A_r,
 \quad
 A_r=\begin{cases}
 E_w(r/Q) K_r(0)+\int_\mathbb R V(rt/Q)K_r(t)\,dt,&r<Q,\\
 w(r/Q)K_r(0)/(r/Q),&Q\le r\le2Q .
 \end{cases} \tag{2}
$$
Each $A_r$ is real by symmetry. The sign of V need not be positive. At the top dyad the only samples are exact rationals. There are no incomplete numerator sums at any modulus.

## 3. Energy bound for the resolution of identity

View the right side before $1/(QJ_Q)$ as a sum of signed atoms and signed continuous weights on triples $(r,c,t)$. Write $\nu$ for the positive measure using the **absolute** atom weights and $|V(rt/Q)|dt$ where present, and $\epsilon$ for the original signs. With $j(r)=1+\log(2Q/r)$,
$$
 \int|\widehat A(c/r+t/X)|^2\,d\nu\ll X\sum_n |A(n)|^2,\qquad
 \int\frac{d\nu}{rQ\,j(r)^2}\ll1                                      \tag{3}
$$
for any array A on I or $I'$. For atoms, the maximal absolute coefficient is bounded, and all distinct reduced centers have spacing at least $1/(4X)$. Integrating $|P(\alpha_0)|^2\le |P(\alpha)|^2+2\int_J|P'||P|$ on disjoint intervals J of length $1/(5X)$ containing their respective centers and applying Parseval to the polynomial and its derivative proves the first bound. For the continuous terms substitute $\alpha=c/r+t/X$ on the circle, summing integer translates. At a fixed lifted $\alpha$, the number of reduced fractions $a/r$, $r\le2Q$, with $|\alpha-a/r|\le D/(Qr)$ for $D\ge1$ is $O(1+D^2)$. Indeed two distinct ones require $r+s\ge Q/D$ by spacing. At most one has denominator $<Q/(2D)$, and the others lie within $2D^2/X$ of $\alpha$, with mutual spacing at least $1/(4X)$. Dyadic summation against Schwartz decay proves bounded total density before the Jacobian X. The second estimate uses mass $O(Q/r)$ per center and $\sum_{r\le2Q}1/(r j(r)^2)\ll1$. Moreover restriction to $|t|>L Q/r$ allows an arbitrary log saving in the continuous version of the first estimate. Thus this tail costs $o(X^2/L^2)$ in (2) before normalization. The same energy estimate allows the usual $L^{-100}$ relative smooth cutoffs in [R8a §2](../../round08/correlation/zero-window.md), globally and on arbitrary subcollections.

## 4. Removing all smaller moduli, not counting their main term twice

Fix $0<\delta<1/24$, $R_*=X^{1/3-\delta}$. Then
$$
 \frac{1}{QJ_Q H}\sum_{r\le R_*} A_r=\mu+o(1). \tag{4}
$$
Here is the adaptation of [R8a](../../round08/correlation/zero-window.md) and [R8b](../../round08/correlation/adaptive-zero-window.md) to (2); it does not follow by simply integrating their statements on a union. The atoms here are negligible by rapid decay of $E_w$. By (3) we may multiply the V weights by a smooth cutoff equal to 1 through $|t|\le LQ/r$ and 0 beyond $2LQ/r$. On a denominator dyad $R\le r<2R$, write $Y=2LQ/R$. The primitive conductor-height parameter of the G axis is now
$$
 (2R)^2(200Y)\ll L RQ\ll X^{5/6-\delta/2},\qquad Y\gg X^{1/6}.
$$
Thus the common-zero estimates (4)–(6) of R8a hold with this Y. The additive offset there is $\xi=t/X$, so $dt=X\,d\xi$. Terms of regular squared norm $O(X L^{-80})$ there cost $O(X^2 L^{-80})$ here in weighted energy on each dyad. Pair them with the opposite transform using (3). No arc assignment and no cut-edge estimate are needed.

* On denominators up to a sufficiently large fixed log power, use the polylogarithmic exterior estimate of R8a §4. On the inner arcs $|t|\le L^B$ (fixed sufficiently large B), $V(rt/Q)=1+O(L^{A+B}/Q)$ for $r\le L^A$, so this factor can be suppressed by (3). The SW calculation [R7 §3](../../round07/correlation/signed-arcs.md), here with prime G and $d=-.14$, yields exactly the term in (4), since $X/(QJ_Q)\to1$. This is the only main term.
* At larger r the prime F part uses (7) of R8a. Its numerator Gauss saving is unchanged under a common weight in t, bounded uniformly and independent of c. The regular parts on both prime sides are paid as above.
* For the remaining F terms, G alone has the sparse representation R8b (2)–(3). In R8b §3 replace the frequency cutoff by $\eta(rt/Q)$ with $\eta(z)=V(z)$ times the smooth truncation at $|z|\asymp L$. Its inverse transform has uniformly bounded mass and first absolute moment by Schwartz decay. The Mellin frequencies have modulus at most $100Y$; their ratio to $Q/r$ is $O(L)$, so the variation bound (6) there still costs only a log power. R8b §§4–6 apply to each sparse character, including nonunits of m and the pole. The parameter $R\le R_*$ makes $R/\sqrt X$ negligible in (9) there. As usual the polylogarithmic denominator split is chosen after these fixed costs.

The dyads number $O(L)$ and all quoted log margins can be increased first. These estimates prove (4). They explain the transition at $R\sqrt X=X^{5/6}$ without a fictitious assertion that the entire major-arc region carries one common cutoff.

## 5. Necessary obstruction

Let
$$
 \mathcal D_w=\frac1{QJ_Q H}\sum_{R_*<r\le2Q} A_r .
$$
Combining §§1–4,
$$
 \boxed{\mathcal D_w+2b\ \ge\ .37474+o(1).} \tag{5}
$$
Hence an upper bound $\mathcal D_w\le .374$ along unbounded scales, for **one** such test w, would suffice for infinitely many twins. Conversely $b=o(1)$ forces (5) for every fixed w; the required signed sum cannot be disposed of by choosing a convenient smooth test. This is a different organization of the same residual and not a stronger unconditional upper bound.

One quantitative saturation statement follows. Suppose $b=o(1)$. For some constant $c_0>0$ sufficiently small depending on w, a positive amount $\gg X^2/L^2$ of the unnormalized sum must be carried on the following simultaneous events, with $R_*<r\le2Q$, $|t|\le LQ/r$:
$$
 \begin{split}
 \min(|\widehat F(\alpha)|,|\widehat G(\alpha)|)
 &\ge c_0 X/\big(\sqrt{rQ}\,L^{3/2}j(r)\big),\\
 |\widehat F(\alpha)\widehat G(\alpha)|
 &\ge c_0 X^2/\big(rQ\,L^2 j(r)^2\big),\\
 \epsilon\,\Re\!\left(e(2\alpha)\widehat F(\alpha)
                  \overline{\widehat G(\alpha)}\right)
 &\ge (c_0/L)\,|\widehat F(\alpha)\widehat G(\alpha)|.
 \end{split} \tag{6}
$$
Indeed both squared norms in (3) are $O(X^2/L)$ by the prime and prime-product masses. For either small amplitude the squared restricted norm is $O(c_0^2 X^2/L^3)$ by the second part of (3), so Cauchy pays $O(c_0 X^2/L^2)$. The small-product set is paid directly by the same mass estimate. The badly aligned part contributes from above at most $O(c_0 X^2/L^2)$ by Cauchy. The long tail was removed in §3. The sign here includes the sign of the weight itself; absolute Fourier size alone does not meet (6).

There must be at least $X^{1/6-2\delta-o(1)}$ **distinct reduced centers** for which (6) occurs. In fact on the indicated region
$$
 |\widehat G(c/r+t/X)|\ll X^{5/6+\delta/2} L^{C'} .\tag{7}
$$
For $r\le Q/L$, the offset is at most $1/r^2$. For $r>Q/L$ first bound at $c/r$ on any partial interval and then insert the offset by partial summation at cost $O(L^2)$. To see the bound in the first case directly, use the [R8 literature Vaughan split](../../round08/literature/adaptive-hybrid-arcs.md) with $U=X^{1/3}$. On bilinear scales $M,N\gg X^{1/3}, MN\asymp X$, separate the product cut at log cost as there. Split the first variable into blocks of length at most $r/2$ so the frequencies $\alpha m$ have spacing at least $1/(2r)$ modulo 1 in each block. Cauchy and the additive large sieve give
$$
 \ll L^{C'}\sqrt{MN(1+M/r)(N+r)}
 \ll L^{C'} X \big(r^{-1/2}+M^{-1/2}+N^{-1/2}+(r/X)^{1/2}\big).
$$
For the short terms $k\le U$ sum the geometric bound with the same spacing. The first block through $r/2$ is also separated from zero, costing $O(rL)$ apart from log weights. Later blocks cost $O(r L+X/r)$ each since $k>r/2$; there are $O(1+U/r)$ such blocks. This meets (7) since $\delta<1/24$. Prime powers and the prime logarithm are handled as in R8; the proof is uniform in the common partial interval.

By (6), (7) and Cauchy with the F energy, the positive measure of the indicated events is at least $X^{1/3-\delta-o(1)}$. Each reduced center has mass $O(Q/r)\ll X^{1/6+\delta}$, proving the stated count. Equivalently deleting any $O(X^{1/6-\eta})$ centers cannot explain the obstruction for sufficiently small fixed $\delta<\eta/2$. This does not rule out a diffuse aligned contribution.
