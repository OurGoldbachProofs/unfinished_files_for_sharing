# R48 · Link the long prime cell to the short cells

**Status.** Paper deduction via [the one-net moment](slope-net.md), [the sparse transfer, §§1–3](../correlation/sparse-gains.md), [R46 reciprocal](../../round46/repository/reciprocal.md) and [the variance lemma](../../round46/repository/low-omega.md). These include proof-level changes to [Hughes v1](https://arxiv.org/html/2612.15815v1), not a direct citation of an estimate at these parameters. The argument below avoids the extra spectral input by using the larger ratio \(n/K\). No novelty or formal-verification claim is made.

## 1. Two statements

**Numerical version.** For each fixed integer \(n\ge1\,300\,000\), take
\[
  J_0=(\log Z)^{.0005},\qquad I=(Z,Z(1+(\log Z)^{-.96})).
\]
For every sufficiently large real Z there are more than \(Z^{.0049}\) distinct odd squarefree integers \(a>Z^{.0049}\) having exactly \(n+1\) prime factors, all greater than \(\exp(J_0/2)\). For each such a, **each** \(h=\pm2\) has more than \(\exp(J_0/3)\) primes y satisfying
\[
   y>\exp(J_0/2),\qquad (a,y)=1,\qquad
             ay,\ ay+h\in I,\qquad ay+h\text{ prime}.                 \tag{1}
\]

**Trade-off version.** For every fixed \(0<c<1/12,\ 0<\beta<1\), there is an \(\alpha>0\) such that the same conclusion holds for every sufficiently large fixed n, replacing .0049 by c, .96 by \(\beta\) and .0005 by \(\alpha\). In particular \(\alpha\) does not subsequently decrease with n. Neither endpoint \(c=1/12,\ \beta=1\) is included. In either version one also has [the growing grids](../../round46/lead/growing-grid.md) using these \(J_0,I,n,c\) (with the separate progression input only if the three-term inset is requested).

In (1) all partners for one a come from the **same short interval of primes**, with opposite classes modulo 3 for the two signs. The two inputs therefore differ by at least a. There is no assertion of primality at distance two between the resulting outputs or of the case \(a=1\).

## 2. Independent labels after conditioning

Use the experiment of [R47](../../round47/lead/fixed-width.md) with an important change. Take \(L=\log X\), with X defined by
\[
 x_H=Z(1+(\log Z)^{-\beta}/3)
       =X^{1+\gamma}\prod_{i=1}^n Y_i,\qquad
                  Y_i=\exp(16^{i-1}L^\alpha).
\]
Use \(\gamma=.005\) in the numerical version and \(0<\gamma<1/11\) generally. The auxiliary prime r is in \((X^\gamma,(1+\Delta)X^\gamma]\), with
\[
     \Delta=L^{-\beta}/(20(n+2)),\qquad
     M_0=\lfloor\log 2/\log(1+\Delta)\rfloor.
\]
Choose the indices \(a_i\in\{0,\ldots,M_0-1\}\) independently uniformly. In this paragraph they are **cell indices**, not the multiplier a. In coordinate i use the prime cell of lower endpoint \(P_i=Y_i(1+\Delta)^{a_i}\) and relative width \(\Delta\), open at left and closed at right. The long prime q has a cell of the same width but lower endpoint
\[
             Q(\mathbf a)=X(1+\Delta)^{-\sum_i a_i}\in[2^{-n}X,X].
\]
Thus the product of all lower endpoints is always \(x_H\). The upper-end dilation is at most \(\exp(L^{-\beta}/20)\), leaving room for both shifts inside I.

Keep the R47 residue choices for \(W=\prod_{\ell\le R_0}\ell\): r in class 1, every small prime \(t_i\) and q in a choice of classes \(\pm1\bmod W\), with classes independently uniform. For each whole class vector, h equals \(-2\) times its product. **Condition first on the entire index vector**. Then, given the classes, all primes are independent uniforms on their cells. In particular a resampling projection of a small prime inside its cell does not change the q-cell. Unconditional independence of the prime values across all slots is not assumed.

For fixed n and all sufficiently large X these pools are disjoint, and the small cells within one pool are disjoint too. Uniform prime counting at fixed W holds at all endpoints, since the inverse widths are fixed powers of the logs of the respective prime scales. In a given small cell the mass \(V_i=\sum1/p\asymp_{n,W}L^{-\beta-\alpha}\); for its entire union of cells the corresponding mass is \(\asymp_{n,W}L^{-\alpha}\). The count of tuples for a complete index and class vector is
\[
                      \asymp_{n,W,\gamma} x_H L^{-n(\beta+\alpha)-2-2\beta}.
                                                                        \tag{2}
\]
These uniform constants may depend on n; in particular the lower endpoint of the long cell may be a small fixed multiple of X.

## 3. One transfer per selected index vector, not per complete vector

Let T be any K of the small slots and fix their cell indices and all classes. Write \(A=\prod_{i\in T}t_i\) and \(b'=r q\prod_{i\notin T}t_i\). Use [sparse-gains (2)](../correlation/sparse-gains.md) with product scale \(x_H\), shift \(-h\), and the actual K narrow sets; the coefficient on A is 1. Put \(V=\prod_{i\in T} V_i\). The crucial distinctions are these.

1. The **free cofactor** \(b'\) recovers the other \(n-K\) primes and their cell indices by unique factorization and disjointness, and recovers r and q. Given the fixed T indices this determines the permitted q-cell. Thus the indicator of the moving q condition and an arbitrary sign depending on the entire outside data are a **single** admissible coefficient of \(b'\). Although q-cells for two different outside vectors can coincide or overlap, the same \(b'\) cannot represent two such vectors. No such recovery is required of A.
2. For its support use the product \(H_*\asymp_{n,W} L^{-\alpha(n-K)}\) of the **whole-union** masses of the other small slots. Indeed the number of multiples of the product of those outside primes up to a bound B is at most B times that product's reciprocal. This proves the support requirement even if one ignores both r and q restrictions.
3. The count of tuples after allowing all other indices is, by (2) times \(M_0^{n-K}\),
\[
                          \asymp x_H V H_* L^{-2-2\beta}.
\]
The normalized mean of the absolute error in the sum over A is therefore
\[
                   \ll L^{8+2\beta-D_*+\alpha(n-K)/2}.                 \tag{3}
\]
Constants here and below depend on fixed data. More explicitly, sum the absolute A-row errors over the distinct \(b'\)'s by taking their respective phases before invoking (2) of sparse-gains. For the experiment this sum must be divided by the number of outside index vectors and by the tuple count **at that vector**, which can vary; the uniform lower bound in (2) suffices. The same bound holds after averaging the selected indices, since the calculation was uniform for each. Thus the number of selected or unselected index vectors does not multiply (3).

Endpoints changed by the shift and proper prime powers contribute \(O(\sqrt{x_H}\log^2 x_H)\) before division, negligible since n is fixed and each product has a unique labeling. At every fixed vector the model on q has mean \(S_W+o(1)\) uniformly in the remaining labels by R47 §2: BV at the two endpoints is uniform over the whole range \([2^{-n}X,2X]\), the short-width loss is a fixed log power, and every other prime exceeds the polylogarithmic model sieve cutoff. All genuine log weights are \((1+\gamma)L+O_n(L^\alpha)\).

Consequently, when (3) tends to zero, the function
\[
     F=\frac L{S_W}\Pr_q(rq\prod_i t_i+h\text{ prime})
\]
has K-slot conditional means \(D+o_{L^2}(1)\), \(D=1/(1+\gamma)\). Here one averages F over K actual prime values with the **full cell vector fixed**, measuring squared error over that vector, r and the remaining values. Indeed absolute error follows first from (3) and averaging q by the triangle inequality, and \(0\le F\le4+o(1)\) uniformly by the q-only sieve. We do **not** claim small errors for all individual complete index vectors or replace F by an average that changes the cell index.

## 4. Numerical parameters and transfer to actual multipliers

In this version take \(K=\lfloor n/13\rfloor\ge10^5\), and, in slope-net and sparse-gains,
\[
 \vartheta=.002,\quad\kappa=.001,\quad
 j=.98,\quad r_{\rm exp}=.986,\quad b=.961,\quad
 E_*=.009K,\qquad D_*=.004K.
\]
Here \(r_{\rm exp}\) denotes the moment-length exponent, not the auxiliary prime. Indeed \(\beta+\alpha=.9605<b\), \(2E_*<(.98-.961)K-.986\), and \(E_*-2D_*=.001K>20\). Since \(n\le13K+12\), (3) is \(O(L^{9.923-.001K})=o(1)\).

Use the orthogonal projection of [R47 §3](../../round47/lead/fixed-width.md) conditional on the cell vector and r. The sum of energies missing at least K coordinates is negligible **after integrating these parameters**, by §3 above and the fixed number of K-sets. The other components survive at most \(K-1\) choices of the deleted coordinate. Thus the same averaged second moment is \(<1.22008\). The rectangle cost \(k=2/.5547\) is unchanged: the two prime scales are \(P_i,Q(\mathbf a)\), their log-product is \(L+O_n(L^\alpha)\), the multiplier off the open slots is \(X^{.005+o(1)}\), and \(\Delta\) exceeds the reciprocal log of that product. The small-cell BV loss in the degree bound of R47 §3 is a fixed log power (now 1920), and the large-cell interval has log-length \(\sim L\). Hence the opposite bound up to arbitrarily small tolerances is still \(>1.22323\).

The contradiction yields a positive probability of a positive density of simultaneously good vertices in one cell. Select **one complete cell vector** and one type of successful cell by averaging, before projecting to multipliers. Within this box the long prime scale is fixed. Every argument of R47 §4 applies, including the size slack \(.005/1.005>.0049\), the two partner fibers and the optional growing grids. Thus one does not need to union or match partner sets belonging to overlapping long cells.

## 5. Allow any fixed width exponent below 1

Fix c and \(\beta\) as in §1. First choose \(0<\gamma<1/11\) with \(c<\gamma/(1+\gamma)\), then [reciprocal §4](../../round46/repository/reciprocal.md) allows some level
\[
              (1+\gamma)/2<d<(5-\gamma)/9.
\]
There is a fixed positive gap \(dD/2-1/4\). As in [one-pool §§2–3](../../round45/lead/one-pool.md), choose the fixed local cutoff large and all coloring and mean tolerances small compared with this gap. Choose a fixed integer \(\rho\) sufficiently large for the Chebyshev estimate \(12(K-1)/(n\tau^2)\) to be small when \(K=\lfloor n/\rho\rfloor\). It is immaterial how large \(\rho\) is. This argument needs no quadratic certificate.

For the transfer choose \(j\in(\beta,1)\), then small \(0<\kappa<\vartheta\) with \(2\vartheta+\kappa<1-j\) and \(\kappa<(1-2\vartheta)/3\), and \(j+\vartheta+\kappa<r_{\rm exp}<1-\vartheta\). Choose
\[
       0<\alpha<\kappa,\qquad \beta+(2\rho-1)\alpha<j,\qquad
       \beta+\alpha<b<j-2(\rho-1)\alpha.
\]
Choose \(E_*/K\) strictly between \((\rho-1)\alpha\) and \((j-b)/2\), and \(D_*/K\) strictly between \((\rho-1)\alpha/2\) and \(E_*/(2K)\). For sufficiently large fixed n these choices meet the norm and transfer margins and make (3) negligible. The proofs of slope-net and sparse-gains §§1–3 use precisely these inequalities: \(r_{\rm exp}+\vartheta<1\) in the path count, \(j+\vartheta+\kappa<r_{\rm exp}\) for the localized trace, \(b<1\) in the band extraction, strict norm and transfer slopes for all fixed log losses, and \(\log\mathfrak f\gg L^\alpha\) below \(L^\kappa\) for the remaining errors. The factor \(L^\kappa\) in the rough Möbius and Rankin savings still grows faster than \(\log L\). This verifies the same arguments at these smaller fixed \(\kappa,\vartheta\), not an estimate uniform as the parameters approach zero.

The four full rectangle means are now simultaneously close to D with probability bounded away from zero, by the conditional projection and the chosen \(\rho\). The four required color products would each exceed \(1/4\) in the absence of mixed vertices, contradicting their product bound. Extract a complete cell vector and the multipliers as in §4, with power slack \(\gamma/(1+\gamma)-c>0\). This proves the trade-off version.
