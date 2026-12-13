# The 38-shift alternative: why the frozen root cannot buy even one triangle penalty

**Scope.** Independent method-specific obstruction, conditional on the indicated
Song–Yue v1 input tables. No numerical validation of those inputs is claimed.
Not a lower bound on the number of prime pairs, and not an exclusion of
asymmetric roots, sharper prices, or a different sieve inequality.

## 1. Geometry and accounting

For nonnegative weights, in the absence of a pair of primes at distance at
most $D$ within a translate, all $s$ hits in it form long pairs. Thus
$s-\#\{\text{hit pairs of distance}>D\}=s-\binom{s}{2}\le1$.
A first-moment lower bound minus a valid sum of long-pair upper bounds, strictly
above the ordinary mass, would give the desired pair.

The pinned [Song–Yue v1](https://arxiv.org/src/2612.03693v1) 40_proof.tex:33–35
has long pairs $(0,176)$ for $D=174$; add $(0,174)$ for $D=172$ or $170$;
add $(0,170),(6,176)$ for $D=168$. Over all six normalized 38-tuples
of minimal diameter 176, the corresponding counts are $1,2,2$ and
either $3$ (twice) or $4$ (four times). The last count can be reduced,
but the penalty cannot be avoided. See endpoint_check.py
and diameters.py.

In units of $I(F)$, subtracting the displayed upper ordinary mass from
the displayed lower prime credit at 40_proof.tex:70–74 leaves
$5.4454761134\,10^{-8}$ in the tightest row; even the largest row
leaves less than $6\,10^{-6}$. These are certified-budget comparisons
*assuming the input bounds*, not upper bounds on an unknown true surplus.

## 2. A universal price inequality

The construction of [Allahyar–Yianni v2, §§7.1–7.3](https://hexagonmath.org/pdf/2612.00427v2#page=23)
uses a harmonic lift on the two erased coordinates, with triangle
area $(.4999-\xi)^2/(2\rho^2)$. Their application has **39** shifts;
here we test the cost of using the same functional in 38 coordinates,
without assuming an automatic transfer of their arithmetic estimates.
With $I(F)=1$ by scaling, put
\[
 \mathcal P_{ij}(U)=2\rho^2\int
   \frac{|E_iE_jU|^2}{(.4999-\xi)^2}\,d\nu^{k-2}
 \ \ge\ 8\rho^2\|E_iE_jU\|_2^2,\qquad 0\le\xi<.4999.             \tag{1}
\]
Cell-edge rounding upward cannot reduce this bound as long as it
stays in range. Coordinates have identical finite measure $\nu$ of mass
$m$, and $E_i$ integrates out one coordinate. On the **full product**
space (extend cutoffs by zero), $P_i=E_i/m$, with constant extension
back in coordinate $i$, is an orthogonal projection. The $P_i$ commute.
Let $\lambda=\rho m$, $T=\lambda\sum P_i$, $d=\|U\|^2$ and
$e=\rho\sum_i\|E_iU\|^2=\langle U,TU\rangle$. For $d>0$,
\[
 e^2/d\le\|TU\|^2=\lambda e+\sum_{i\ne j}\rho^2\|E_iE_jU\|^2.    \tag{2}
\]
This is an identity and Cauchy's inequality in the continuous trial space,
not a probabilistic independence assumption about primes. For symmetric
$U$ all ordered pairs in the sum are equal. Without symmetry, (2) only
controls an average and need not control the long pairs.

## 3. Applying the bound to the frozen root

All line references below use the pinned TeX, not generated PDFs.
Set $k=38$, $\rho=2624989/10^7$,
$c=(246256/393216)(1379373467/1312494500)$. By 60_proof.tex:101–127,
93_proof_c.tex:29–36,1138–1144,1234–1236 and 40_proof.tex:54–62, the
common cap law is $\nu_c=e^{\gamma_E}c\,\mathrm{Law}(\Pi_c)$; the
smaller caps are restrictions with no renormalization. The product,
radial spline, power sums, union-of-fragments cutoffs and hereditary
predicate of $U=PF+.93G_h$ do not distinguish coordinates. Thus
$\lambda\le2\rho c<.35$ (use $\gamma_E<H_5-\log5<\log2$).

The following inputs suffice:
* $d\le.918$, $\|(1-P)F\|^2\le.000016238421666689$
  (40_proof.tex:54–74).
* $\|G_h\|^2\le\|G\|^2\le.002858629491915820$ by the undeleted square
  $d_o$ (94_proof_d.tex:3450,3551–3560).
* $\sum_i\|E_iF\|^2\ge3.761461815464$ since the original $J_0$
  uses only the restricted erased square (60_proof.tex:9–16;
  70_proof.tex:1126–1133; 94_proof_d.tex:313–319,3448).

Consequently $\|U-F\|\le.0041+.93(.054)<.055$. The map
$V\mapsto(\sqrt\rho E_iV)_i$ has norm at most $\sqrt{38\lambda}<3.65$,
and sends $F$ to a vector of norm $>.99$. Hence
$e\ge(.99-3.65\cdot.055)^2>.62$. Combining with (1)–(2) and monotonicity,
\[
 \mathcal P_{ij}(U)>
 \frac8{38\cdot37}\left(\frac{.62^2}{.918}-.35\cdot.62\right)
 >.00114785993.
\]
This one-pair functional is over **21,079 times** the tightest unmodified
absolute budget and exceeds every other panel surplus. The comparison uses
the same $I(F)$ unit throughout, not a raw 39-coordinate numerical price.

To retain the tightest budget for one pair, a new root $\widetilde U$
would need $\rho\|E_iE_j\widetilde U\|<.00008251$, versus
$\rho\|E_iE_jU\|>.01197$. Since $\|\rho E_iE_j\|\le\lambda<.35$,
this requires $\|\widetilde U-U\|>.033$ in the common space.
A changed weight **also changes the budget** and therefore requires a
fresh first-moment and denominator proof. A next experiment should vary
the endpoints asymmetrically or alter the type of pair upper bound, not
simply tighten the last few decimal places of the 38-row score.

Replay: python -B endpoint_check.py in this folder. The script checks
the geometry and the rational implications only. Local source/180v2.pdf
SHA256 EAA78E187B64BCD632F37E1C0FA56ADF1362799AA498110BD289E553EBAE0E68.
