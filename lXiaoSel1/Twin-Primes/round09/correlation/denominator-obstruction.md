# R9b. A single denominator cannot carry the signed high-frequency obstruction

**Paper result subject to independent verification of the analytic inputs.** Use [the exact complete-numerator decomposition](complete-numerator.md), in particular its P test $F=1_I R_{.265}(\lambda-.14)$, prime G, $Q=\sqrt X$ and signed coefficients $A_r$. The statistic has the same normalization and the same missing estimate. This argument does not use the zero-density exponent for zeta in a family of Dirichlet characters.

## 1. Result and input

Suppose the following **fixed-modulus** density estimate is available uniformly in $q\ge1$, $Y\ge2$ for each fixed $1/2<\sigma<1$ and $\epsilon>0$:
$$
 \sum_{\chi\bmod q}N(\sigma,Y,\chi)
 \ll_{\epsilon,\sigma}(qY)^{C(1-\sigma)+\epsilon},\qquad 2<C<4. \tag{1}
$$
We use $C=7/3$ from [Chen–Gupta–Li, arXiv:2507.08296v2, abstract and Theorem 1.2, pp. 1,3](https://arxiv.org/pdf/2507.08296v2#page=3), a research preprint; we have not re-proved its density theorem. Their bound is for one modulus, so it is applied separately to divisors of a single r, never as a claim about all conductors up to r. One may instead use the classical $C=12/5$ with an arbitrarily small exponent loss (Huxley's fixed-modulus estimate discussed at that same theorem).

Put $\kappa=2/C-1/2$. There is a smoothed version $A_r^*$ such that for every fixed $\epsilon>0$,
$$
 \sum_{r\le 2Q}|A_r-A_r^*|=o(X^2/L^2),\qquad
 |A_r^*|\ll_\epsilon X^{2+\epsilon} r^{-\kappa},
 \quad X^{1/3-\delta}<r\le2Q .\tag{2}
$$
For $C=7/3$ this gives $\kappa=5/14$. Thus the total normalized high-modulus contribution from **any** set of at most $X^{(1/3-\delta)5/14-\eta}$ different r is $o(1)$ for every fixed $\eta>0$. In particular no such set explains (5) of the companion under $b=o(1)$. There must be at least $X^{5/42-\eta}$ **different denominators with positive signed contribution** for any fixed $\eta>0$ by choosing $\delta$ small enough. With the older $12/5$ input take $1/9$ in place of $5/42$. This is separate from the larger count of centers in (6) there.

## 2. Primitive expansion, including nonunits on the product input

Smooth the prime dyads and intervals as in [R8a §2](../../round08/correlation/zero-window.md), with the same symmetric ordered product conventions. The energy inequality (3) of the companion, followed by Cauchy, pays the first estimate of (2) for the main smoothing change even after taking absolute values in r. At each r use the primitive extension on both sides:
$$
 \sum_{\chi_r\bmod r}\frac{\tau_r(\overline{\chi_r})}{\varphi(r)}
       \chi_r(c)\,P_{\chi^*}(t),\qquad
 P_{\chi^*}(t)=\sum_m F_*(m)\chi^*(m)e(tm/X),
$$
and analogously on G. Here f is the conductor of the primitive $\chi^*$ inducing $\chi_r$. The prime terms consist of units. For the nonprime F terms a nonunit m is possible only when $r=pv$ with one prime $p>X^{.265}$ since $p^2>X^{.53}>2Q$. Use [R8c (2)](../../round08/correlation/triple-correction.md): on $m=ph$ the extension is $-e(ch/v)/(p-1)$ instead of $e(ch/v)$. The correction is $p/(p-1)$ times the true transform restricted to those m, taken on h modulo v. This identity applies to two as well as three prime factors. On removing p, take the ordered remaining prime axes divided by their factorial; the discrepancy is confined to $p^2\mid m$. In the energy proof (3) of the companion, apply the bound separately to each array on these multiples of $p^2$, then sum their squared costs. Each r needs at most one p, and $\sum_{p>X^{.265}} X/p^2\ll X^{1-.265}$. Hence the aggregate absolute error in (2) remains negligible. Define $A_r^*$ with these corrections.

Re-express the correction on the same numerator characters modulo r with $f\mid v$. Its coefficient picks up $-p\chi_v(p)$ by CRT as in R8c §3. Thus in **every** piece the numerator coefficient has magnitude at most $X^{o(1)} r^{-1/2}$ if we multiply the polynomial by $P=1$ on ordinary pieces and $P=p$ on corrections. Indeed $|\tau_r(\overline{\chi_r})|\le\sqrt f$ and $f\le r$. With $M=X/P$ the corrected polynomial has scale M, and $P M=X$. For ordinary pieces the scale is X. There is no sum over several correcting primes at a fixed r.

## 3. Localizing common frequencies

For one piece and prime box let $B_\chi(t)$ denote its polynomial **including** the multiplier P, but not the numerator coefficient. The norms below use the measure
$$
 d\zeta_r(t)=
 \begin{cases}
 |E_w(r/Q)|\delta_0+|V(rt/Q)|dt,&r<Q,\\
 |w(r/Q)|Q\delta_0/r,&r\ge Q.
 \end{cases}
$$
Fix an auxiliary $\varepsilon>0$ as small as desired and put $Y=(Q/r)X^\varepsilon$. Truncate $|t|\le Y$ with arbitrary power savings in X by Schwartz decay. In the Mellin representation [R8a §3](../../round08/correlation/zero-window.md), take the frequency variable s, truncate $|s|\le100Y$, and use the common explicit-formula bound there with $J$ sufficiently large in terms of $\varepsilon$. These truncations are legitimate since $Y\ge X^\varepsilon/2$, interval smoothing costs fixed log powers, and all polynomials and multiplicities are polynomially bounded. Denote the Mellin polynomial by $D_\chi(s)$, with length M and without the P factor. For a restriction to **any** measurable subset of these s-frequencies the operator bound is
$$
 \|B_\chi\|_{L^2(d\zeta_r)}\ll P\,\|D_\chi\|_{L^2(ds)} .\tag{3}
$$
Indeed $V$ is bounded and the continuous part uses Plancherel in log scale and then ordinary scale, with output variable t rather than $t/X$. The possible atom at t=0 uses Cauchy against the Mellin transform of the common smooth product cutoff, whose squared norm is bounded by Plancherel. No Jacobian proportional to Y is inserted in (3).

Group the frequencies separately for each character as follows. Give frequency s exponent $\sigma_{\max}$ equal to the maximum of $1/2$, the real parts of zeros within $|s+\gamma|\le X^\varepsilon$ and $|\gamma|\le 200Y$, and 1 when the conductor-one pole lies within $X^\varepsilon$ of s. Truncation farther from s is absorbed at the square-root scale by the rapid-decay proof of [R8a (4)](../../round08/correlation/zero-window.md) with $J\gg1/\varepsilon$. Since the prime factors share the same character and s, that same proof gives $|D_\chi(s)|\le M^{\sigma_{\max}}L^{O_\varepsilon(1)}$. Use a fixed grid from $1/2$ to 1 of mesh at most $\varepsilon$, treating the pole separately if necessary and the last cell by its left endpoint. On a cell with left endpoint $\sigma$ put
$$
 z=(1-\log_X P)(1-\sigma),\qquad k=C/2.
$$
Then $P|D_\chi(s)|\le X^{1-z+O(\varepsilon)}$. Cover each character's corresponding s-set by $n_\chi$ unit intervals, using only those intervals intersecting the set. Counting these intervals with multiplicity in the characters gives
$$
 \sum_{\chi}n_\chi\ll_\varepsilon X^{k z+O(\varepsilon)}. \tag{4}
$$
For $\sigma>1/2$ apply (1) to each conductor $f\mid r/P$, since
$fY\le X^{1/2+\varepsilon}/P$. The possible $X^\varepsilon$ enlargement about each zero costs one more $X^{O(\varepsilon)}$ factor; there are $X^{o(1)}$ divisors. The exponent before this loss is at most
$C(1/2-\log_X P)(1-\sigma)\le k z$.
When $P$ reaches up to $2Q$ the expression may be negative by $O(1/L)$ only, absorbed in the error. The pole costs $O(X^\varepsilon)$ intervals. At $\sigma=1/2$ count all characters and frequencies trivially, at most $O((r/P)(1+Y))\ll X^{1/2+\varepsilon}/P$, again covered by (4). For each fixed $\varepsilon$ only finitely many fixed $\sigma$ are used. In particular the $o(1)$ of the source is not assumed uniform as $\sigma$ tends to 1.

By (3), the restricted polynomial per character has norm $\ll X^{1-z+O(\varepsilon)}\sqrt{n_\chi}$. Hence after dividing all these norms by X the $\ell^1$ sum over characters is at most $X^{(k-1)z+O(\varepsilon)}$, and the $\ell^2$ norm is at most $X^{-(1-k/2)z+O(\varepsilon)}$. The first uses $\sqrt{n_\chi}\le n_\chi$ on nonempty cells.

## 4. Combining two distinct ways to sum the numerator

Take a pair of cells of the two inputs, with sum of defects $z+z'=u$. The normalized contribution to $A_r^*/X^2$ admits both bounds
$$
 \ll_\varepsilon X^{O(\varepsilon)}
 \min\!\left(X^{-(1-k/2)u},\quad r^{-1/2} X^{(k-1)u}\right). \tag{5}
$$
The first uses Cauchy on $(c,t)$ and multiplicative character orthogonality in c: the coefficient cap $X^{o(1)}/\sqrt r$ is compensated by $\sqrt{\varphi(r)}$. The second keeps $e(2c/r)$ in the complete numerator sum. Each product character then costs at most $3\sqrt r$ by the frequency-2 Gauss calculation [R7 §4](../../round07/correlation/signed-arcs.md). This leaves $X^{o(1)}/\sqrt r$ after the two coefficients. Pair each polynomial pair by Cauchy in $d\zeta_r$ and then take their $\ell^1$ bounds. The signs of the atom and of the continuous kernel are not used in (5).

The right side is largest where $X^u=r^{1/k}$. Substitution gives the saving $r^{-1/k+1/2}=r^{-\kappa}$. Summing fixed cells and log-power boxes, and initially taking $\varepsilon$ sufficiently small compared with the requested exponent loss, proves (2). The argument says more than a uniform bound at one favorable shift averaged over numerators by hand: all weights in (2) of the companion are those of the **exact identity**, which is why the frequency-2 Gauss estimate is legitimate.

## 5. Limitation

Summing (2) over all high moduli still loses a power. In particular with $C=7/3$ the sum of $r^{-5/14}$ to $2Q$ grows as $Q^{9/14}$. The estimate excludes a concentration explanation using too few denominators; it does not bound the remaining dense signed superposition by .374. It does not imply that the many centers found in the companion have pairwise distinct denominators, or that both saturation statements hold on the same selected subcollection.
