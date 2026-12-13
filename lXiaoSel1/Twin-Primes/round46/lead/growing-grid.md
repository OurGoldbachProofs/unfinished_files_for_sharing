# R46 · Simultaneous prime cubes with a prescribed period

**Status.** This note takes the analytic estimates of [R45 one-pool](../../round45/lead/one-pool.md) as strengthened in [reciprocal](../repository/reciprocal.md) as inputs. The elementary doubling argument itself requires neither a multidimensional density theorem nor a bound on progression-free sets. All claims are about changed factors, not about twins. The length-three insert uses the [Kelley–Meka bound, Bloom–Sisask Theorem 1](https://arxiv.org/pdf/2302.07211v3#page=1) via [R45 translated-grid §2](../../round45/correlation/translated-grid.md). The latter link concerns a counting argument, not a transfer of different-scale partners.

## 1. Statement

Let \(0<c<1/12\) be fixed, \(n\) any sufficiently large fixed integer depending on c,
\[
 \alpha=(100n)^{-1},\qquad J=(\log Z)^\alpha,\qquad I=(Z,Z(1+1/J)),
 \qquad m=n+1.
\]
Choose **any** integer \(1\le P\le\exp(J/5)\), possibly varying with Z. Write
\[
       t=\left\lfloor\frac{\log_2 J}{2(m+2)}\right\rfloor.
\]
For every sufficiently large Z the following configuration exists. For each \(i=1,\ldots,m\), and for the two partner slots, there are sets
\[
 \begin{split}
  A_i &= a_i+\{0,d_i,2d_i\}+\Big\{\sum_{\ell=1}^{t}
                                      b_\ell u_{i,\ell}: b_\ell\in\{0,1\}\Big\},\\
  B_\pm &= b_\pm+\{0,d,2d\}+\Big\{\sum_{\ell=1}^{t}
                                      b_\ell v_\ell:b_\ell\in\{0,1\}\Big\},\\
  T &=\Big\{\sum_{\ell=1}^t b_\ell w_\ell:b_\ell\in\{0,1\}\Big\}.
 \end{split}                                                        \tag{1}
\]
Every step and generator is a **positive multiple of P**. Within each individual coordinate, all \(3\cdot 4^t\) formal choices in \(A_i+T\) or \(B_\pm+T\) give distinct primes exceeding \(\exp(J/2)\). For every fixed \(s\in T\), all choices of \(x_i\in A_i+s\) are independent. Put \(a=\prod_i x_i\). Then every choice of \(y_\pm\in B_\pm+s\), independently on each side, satisfies
\[
       a>Z^c,\qquad ay_\pm,\ ay_\pm\pm2\in I,\qquad ay_\pm\pm2\text{ prime}.       \tag{2}
\]
The m factors are in disjoint prime pools disjoint from the partners, so a is squarefree. Both partner grids are translates of one another. For each layer s the two partner grids can even be enlarged to translates of cardinality \(>\exp(J/3)\) working for **all** bases in that layer. The two output sets at fixed base are translates as well, since \(a(y_+-y_-)+4\) is constant for paired translates. This does not prescribe the difference.

There are \(>Z^c\) distinct a occurring as the all-zero choices of such configurations, with P prescribed. Every input and each corresponding signed output in a configuration has a fixed residue modulo P once the sign is specified. **Which residues** are obtained is not prescribed. Layers cannot be mixed. The partner classes differ modulo 3 and no assertion concerns the same input for both signs.

Without any progression bound, omit the three-term summands in (1) and replace \(3\cdot4^t\) by \(4^t\). Subject to the additional external fixed-length bound specified in [R44 §4](../../round44/lead/power-grid.md), one can replace three by any fixed length; no such bound for growing length is used here.

## 2. Freeze congruences and one partner difference

Choose an intermediate exponent \(c<c'<1/12\) for [reciprocal §4](../repository/reciprocal.md). The last paragraph of R45 one-pool §4 starts with an integer box of m base intervals and two partner intervals and a set H of density \(\ge(\log Z)^{-O_n(1)}\). Its fibers over the bases are rectangles: the two signed tests are separate. The partner intervals are copies of the same interval. All sides have log-length \(>.9J\) eventually (the shortest scale is \(\exp((1+o(1))J/(1+\delta)^\alpha)\)). One base interval, the auxiliary prime, has length and lower endpoint \(> Z^{c'}\); by decreasing \(c'\) slightly if necessary, strict slack is retained in its exponent.

Split every interval by residues modulo P. Choose a tuple of residues retaining at least the overall relative density by weighted averaging. Compress each progression of that residue via the affine parameter of step P. Every compressed side length \(N_i\), including the two partner lengths, then satisfies \(\log N_i>.69 J\); the auxiliary length exceeds \(Z^{c'}\) by power slack. The surviving tuples still have rectangular partner fibers.

Let \(\ell=\log\log Z\); call a density ample when it exceeds \(\exp(-\ell^C)\) for some fixed C. Use [translated-grid §2](../../round45/correlation/translated-grid.md) on this compressed box. Freeze the m internal three-term steps, the shared partner step, **and the difference of partner origins**. More explicitly if \(U\le V\) are the two partner lengths, that section counts at least
\[
                 \exp(-\ell^C)\,\prod_i N_i^2\, U^2 V
\]
full grids, the product over the m base lengths only. There are at most \(2VU\prod_i N_i\) choices to freeze. Thus in the box \(\mathcal B\) of the m base origins and the shorter partner origin there is an ample set E of starts of those full grids. The other partner origin is a fixed translate of the shorter one. This last assertion transfers back to physical coordinates even if their chosen residues differ. For the elementary version, simply split the surviving tuples by the at most \(2V\) partner differences; no step is frozen and the same density conclusion holds.

## 3. Growing many independent additive directions

Let \(D=m+1,\ B=|\mathcal B|\) and \(N_*=\min_i N_i\) over this reduced box. For a nonempty direction \(v\in\{0,1\}^{D}\), consider
\[
     E\gets E\cap(E-hv)
\]
with \(1\le h\le N_*\). If the current density is \(\theta\), then even on excluding any collection of \(O_{m}(4^{(m+2)t})\) positive values of h we can retain density at least \(2^{-D-2}\theta^2\) as long as
\[
            \theta^2 N_*\gg_m 1+4^{(m+2)t}.                            \tag{3}
\]
Indeed the \(N_*+1\) translates \(E+jv\) lie in a box of volume \(\le2^D B\). Cauchy gives at least \(2^{-D}(N_*+1)^2\theta^2 B\) for the sum of pairwise intersections. Zero and all forbidden differences of either sign cost \(O_m((1+4^{(m+2)t})(N_*+1)B)\). Under (3), with the implied constant sufficiently large, the remaining average gives the assertion.

Use t steps in each of the D coordinate directions, then t in the all-ones direction. Each time exclude the positive differences of any two prior offsets in any affected coordinate, **including** the original three-term offsets. There are at most \(O_m(4^{(m+2)t})\) exclusions per step, and this maintains injectivity by induction. For the partner coordinate the same differences apply to both partners. Throughout, the density is at least
\[
            \exp\{-2^{(m+2)t}(\ell^C+O_m(1))\}
                       \ge \exp(-J^{1/2}(\ell^C+O_m(1)))=\exp(-o(J)).
\]
This verifies (3) at every stage since \(\log N_*>.69J\) and \(4^{(m+2)t}\le J\). The resulting set E of origins has this same lower density. Undo the affine parametrizations, multiplying each step by P. Each binary choice of steps now leads to the start of a full inner grid. At any fixed base for any fixed layer the two partners can choose different binary indices: once their paired values work, the original rectangular fiber property permits any crossing of the two sets. This proves (1)–(2).

Finally project E to the m base origins, keeping those with at least half the mean number of partner origins. The retained bases occupy at least \(\exp(-o(J))/2\) of their box, and each has at least \(U\exp(-o(J))/2>\exp(J/3)\) paired origins. Keeping the union of the corresponding partner grids at each layer gives the stated enlargement. The physical base products of the zero choices are all different by the disjoint prime pools, and their number exceeds \(Z^c\) by the auxiliary interval alone. Nothing in the argument changes the requirement of a large, unfixed multiplier.
