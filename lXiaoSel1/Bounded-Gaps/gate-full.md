# Repricing the entire companion deletion on signed profiles

**A finite tightening, not a proof of the signed prime input.** Keep
the same two actual weights and the same prime estimates as in
[max-kernel.md](max-kernel.md). This note replaces the two first-moment
debits in its first section, not the costs for 5 or more prime factors.

## 1. One tilted cell calculation for all six losses

For each of the 37 detections let the retained cells have sum $l<m$,
upper radius $\rho_l=(l+36)h\le T=.24999$ and uncut coefficient $V_i$
as in [section7.md](section7.md) §1 and [pair37.md](pair37.md).
The quantity to upper bound in units of $I$ is
$\sum_i\int V_i^2 1_{\rm fail}$ under the independent retained harmonic
law. On a passing companion insertion of the erased coordinate
preserves the five lower gates, so the original prime credit is
exactly the uncut one on those labels, to limiting precision.
The sixth gate is still only on the companion. Nothing in this
comparison increases the ordinary square or changes the retained
cuts at orders three and above.

Let $S_y$ denote the total retained prime mass through exponent $y$,
with multiplicity between distinct coordinates of the extended product.
Let $Y$ be the mass strictly above $.036$. For the first five failures
use $1_{S_y<\theta}\le e^{k(\theta-S_y)}$; for the last use instead
\[
  1_{Y>.187}\le e^{k(T-.187)} e^{k(\rho_l-T)} e^{-kS_{.036}} .
\]
This is pointwise, since $S_{.036}+Y\le\rho_l$. It avoids charging
a large-mark event by dropping the total-degree constraint.

For each tilt use the upper one-cell masses $h u_j$ of max-kernel
§6 and form $L_{ab}(z)=\sum_j u_j G_{a,j}G_{b,j} z^j$.
Mass enlargement is on the positive cell integral of the square
**before** expanding the two signed components. The resulting
upper bound on the tilted energy at $l$ is
\[
       M_{y,k}(l)=\frac{37h}{\mathcal A}
       \sum_{a,b=0,1} C_{a,l} C_{b,l}\,[z^l]L_{ab}(z)^{36}.
\]
Here $\mathcal A$ is the uncut radial energy from pair37 §1;
the two components have the actual 32768-cell section9 values.
For the first five rows charge $e^{k\theta}\sum_{0\le l<m} M_{y,k}(l)$.
For the last row charge $e^{k(T-.187)}\sum_{0\le l<m}
e^{k(\rho_l-T)} M_{y,k}(l)$. In every case this is the **whole**
companion, not just an outer shell.

## 2. Exact replay

Run **py -3 -B -u gate_full.py** (614806BF); it uses the exact
max_profile.py (C59E864C) convolution and renewal routines with
the same $10^{31}$, $10^{38}$ and $10^{52}$ directed scales and
power error bound in max-kernel §7. In particular, after normalization
the upper power rounded up at every step is decreased by $150n$
units, floored at zero, whenever a lower power is needed for sign.
$kh\le1/10$ for all rows; the small final threshold uses 11200,
not the older 12000. Upward units are $10^{-15}$:

| $y$ | $\theta$ (or cap) | $k$ | cost |
|---:|---:|---:|---:|
|.013 | .038 |430|8869255503|
|.005 | .025 |920|213010195|
|.002 | .016 |1200|79156089|
|.0006 | .0055 |3600|655152|
|.00015 | .0015 |11200|4440812547|
|.036 | .187 |240|2956112854|

The sum **before** separate rounding is at most $.000016559002338$.
This replaces $.000060381922794+.000089832476947$. Higher-coincidence
errors and fixed-wheel limits are as in the original proof. The one
independent denominator credit from [erase-band.md](erase-band.md)
may also be used since it changes no physical prime detection. Thus
\[
 \tfrac12\big(.0019374-.000016559002338
     -2(.000623769681+.000078198295)+.000063923208960\big)
 >.00029041 .
\]
The new sufficient condition on the same genuine three-prime term is
$\liminf_{w\to\infty}\limsup_{X\to\infty}\sum_e\mathcal D_{3,e}
>-.00029041$; this inequality is still unproved.
