# R9c. Positive discrete obstruction at every large modulus scale

Paper calculation, not an upper bound on the obstruction. Use the P test, K, S, H, b and smooth probability w of [R9](complete-numerator.md). For **every fixed** $7/12<\rho<1$ take
$$ Q=X^\rho,\quad D=X/Q,\quad W(x)=\sum_{j\ge1}w(xj)/(xj),\quad L=\log X.$$
Then
$$
 \frac1{QJ_Q H}\sum_{Q/L^{10}<r\le 2Q}W(r/Q)K_r(0)
 =H^{-1}\sum_m F(m)G(m+2)-\mu+o(1).
 \tag{1}
$$
All weights in (1) are nonnegative; there are **no** continuous or incomplete numerator terms in that obstruction. Its left side plus $2b$ is at least $.37474+o(1)$, as in R9. This changes the representation, not the quantity which needs bounding.

## Proof

Use R9 (1) with the new Q. The kernel is $h(r/Q,d/Q^2)$ for $d=m-n+2$. For $r>D$, $|d|/(rQ)<1$ so it equals $W(r/Q)$. For $r\le D L^{10}$ we may instead use its Fourier form: the contribution before dividing by $QJ_Q$ is
$$
 E_w(r/Q)K_r(0)+\frac{Q^2}{X}\int V(rt/D)K_r(t)\,dt .
$$
The atoms here are power-negligible since $DL^{10}/Q$ decays by a fixed power. The weighted integral summed here is $(\mu+o(1)) XH$ by precisely the low-modulus calculation in R9 §4, with the following details to account for the change of scale.

* The widths in the $\alpha$ variable are now $1/(rQ)$, with $r\le DL^{10}<Q$; the packing proof of R9 §3 works with Q in the spacing bound (density before the Jacobian X is $O(1)$). Tails $|t|>LD/r$ are negligible in energy with arbitrary log savings. Low polylogarithmic r still have $V(rt/D)=1+o(L^{-A})$ on any fixed polylogarithmic t range, for any fixed A.
* On a denominator dyad $R\le r<2R$ take the upper Mellin scale $Y=X^\eta\max(1,D/R)$ with $\eta$ small fixed, such that $4R^2(200Y)\ll X^{5/6-\eta}$. This holds since $2(1-\rho)<5/6$. Thus the [R8a §3](../../round08/correlation/zero-window.md) regular-energy proof with integration order sufficiently large in terms of $\eta$ applies on both smoothed prime-product inputs. Here we use the actual symmetric F, **not** an arbitrary adaptive selector. The integrals use $dt=X\,d\xi$ as in R9; the cutoff is common to all numerators and uniformly bounded. Regular squared norms cost $O(X^2 L^{-80})$ per dyad before normalization and pair against the full opposite input by the packing estimate.
* On F, a possible single correcting prime $p>X^{.265}$ dividing r is handled exactly by [R8c](../../round08/correlation/triple-correction.md) with the remaining ordered pair for triples or one remaining prime for semiprimes. The same estimates there apply: $(R/p)^2Y\ll(X/p)^{5/6-\eta}$, the shorter scale $X/p\gg X^{7/12}$, and each numerator of $r/p$ is repeated $p-1$ times. The repeated-p discrepancy uses packing for each p and $\sum_{p>X^{.265}}X/p^2=o(XL^{-A})$. In the sparse sum each such correction has numerator coefficient artificially enlarged by p but polynomial length $X/p$. Its $L^2(dt)$ norm before that enlargement is $O((X/p)L^C)$ by the common Mellin-window bound and Plancherel of R8c §3; the list costs only a fixed log power independent of p. Thus for each sparse pair of primitive conductors f,g the complete numerator Gauss estimate of R8a (7), without any cut edges, is still $O(X^2 L^C R^{-1/2})$ after summing over $[f,g]\mid r$ in the dyad. This suffices above a large fixed log power. The initial dyads use the standard exterior and SW argument as in R9 §4. No variation bound with a ratio $Y/(D/R)$ is needed.

For the middle dyads $DL^{10}<R\lesssim Q/L^{10}$ (truncate each dyad to the precise middle interval), the elementary spacing large sieve and Cauchy give, using $W(r/Q)\ll Q/R$,
$$
 \frac1{QJ_Q}\sum_{r\asymp R}W(r/Q)|K_r(0)|
 \ll (D/R+R/Q) X/L .
$$
Indeed each input has squared mass $O(X/L)$ and the unweighted sampling operator has squared norm $O(X+R^2)$ by spacing $1/(4R^2)$ and the derivative argument of R9 §3. Geometric dyad summation gives $o(H)$. Subtraction proves (1).

## Dispersion required of the obstruction

Suppose $b=o(1)$ along some unbounded scales. In the sum on the left of (1) there are at least $X^{2\rho-1-o(1)}$ **distinct denominators** with positive contribution. The portion from any single r is at most $O(X^2 L^{10})$ before normalization by the same spacing argument for its own grid ($X+r\ll X$), whereas the positive total must be $\gg Q^2 X/L^2$. Also for $\rho\ge3/5$ there must be at least $X^{\rho-o(1)}$ **distinct positive centers**: Vaughan's prime estimate used in [R9 (7)](complete-numerator.md) at the exact rational $c/r$ gives $\widehat G(c/r)\ll X^{(1+\rho)/2+o(1)}$ for $\rho\ge3/5$; for $7/12<\rho<3/5$ use the weaker exponent $4/5$. Cauchy against the F energy $O(Q^2 X/L)$ on these dyads gives the claimed count when $\rho\ge3/5$, and $X^{2\rho-3/5-o(1)}$ otherwise. In both cases one can require positive real alignment $\Re(e(2c/r)\widehat F\overline{\widehat G})\ge c_0|\widehat F\widehat G|/L$ by taking $c_0$ small: the weighted total absolute mass is $O(Q^2 X/L)$ by geometric dyads. The center count is for positive samples, not necessarily for the denominators whose complete sum is positive. No density theorem for varying Q beyond those cited in the low contribution is being used.
