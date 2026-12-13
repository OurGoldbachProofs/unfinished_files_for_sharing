# R63 · Simultaneous double erasure, localized also on rare high products

**Status.** Local paper argument using [R62](../../round62/repository/two-erased.md), i.e. [Hughes v1 (2.2), Thm 36](https://arxiv.org/html/2612.15815v1#S10) as printed. No growing-order version of his K is assumed. The two auxiliary prime identities remain withheld; there is no assertion for the unaltered exterior.

## 1. One limit, relative localization

Keep R62 notation; \(L=\log X,\ell=\log L\). Fix \(0<\alpha<1,\rho_0>1\), take
\[
 U=\exp(L^\alpha),\qquad Z=U^\rho,\qquad 1<\rho\le\rho_0 ,
\]
and let C denote the entire part of \(n=p-h\) on \((U,Z]\). Fix any desired precision \(L^{-D}\), \(D\ge1\). Increase A in R62 to \(100(10+D+\tau+\beta)\); choose \(B_0,F\) after K as there. Now choose a fixed
\[
 0<\sigma<\min(\alpha/2,1/8,1/(2K)),\qquad
 M=\max\{i:\ 2F16^{i-1}\ell\le L^\sigma\}
       \sim \frac{\sigma\ell}{\log16}.
\]
Use the same protocols as in R62, with this growing M. In particular the observer sees the dyads of both missing primes and every other prime of n **including C** at this stage. Then
\[
 d_*+\max_i\frac1{M-1}\sum_{j\ne i}d_{ij}\ll M^{-1/2}.               \tag{1}
\]

More strongly let \(\mathcal D\) be any subset of integers supported on \((U,Z]\) with at most \(C_0\ell\) prime factors counted with multiplicity, \(C_0\) fixed. In (1) replace d by the absolute norm of the difference of **subprobability laws** restricted to \(C\in\mathcal D\). For the second protocol first condition on the two activations, then restrict, without normalizing again. In that version the bound is
\[
             \ll M^{-1/2}\mathcal B + L^{-D},\qquad
                       \mathcal B=\sum_{d\in\mathcal D}1/d.           \tag{2}
\]
There is no support restriction on C for (1); all arguments then simply omit C or take a single divisibility condition \(1\mid n\) with \(\mathcal B=1\). Constants may depend on the fixed parameters, not on the set \(\mathcal D\). A proof of (2) must not lose an error independent of \(\mathcal B\) at the activation cutoff.

## 2. Auxiliary list estimates

For both logarithmically weighted primes and the integer model as in R62 §2, for any event E of the auxiliary divisor list one has
\[
 \sum_{d\in\mathcal D}\Pr(d\mid n,\ E)
      \le (1+O(L^{-D}))\mathcal B\,\Pr_{\rm ind}(E)
                        +O(L^{-D}).                                 \tag{3}
\]
Here one may use the unnormalized R62 weights, and \(\Pr_{\rm ind}\) denotes independent divisibility at auxiliary l of probability \(1/l\), without repeats. With the sole condition \(1\mid n\) the corresponding estimate is two-sided. Throughout, the argument also works with any larger fixed requested error power, by choosing F sufficiently large at the outset.

Indeed the auxiliary total harmonic mass is \(O(M)=O(\ell)\). Interpolate list tests as in R62 §2, now at order \(r=\lceil C\ell\rceil\) for a sufficiently large fixed C: the factorial error is at most \(2^r(\sum_i\mu_i+o(1))^r/r!\) plus the negligible arithmetic error. For a chosen auxiliary squarefree product v at order at most r, the progressions have modulus \(mdv=X^{o(1)}\), and d and v are uniquely determined by this modulus. Maximal Bombieri–Vinogradov therefore suffices after the at most \(2^r=L^{O(1)}\) interpolation coefficients, including the same bound for the terminal factorial moment. The required class has the unit value h modulo dv. The main density is \(1/\varphi(dv)\); \(G(d)=1+O(\ell/U)\). In the integer model the density is \(1/(dv)\) by adjacent \(O(\ell)\)-order inclusion-exclusion through w, since \(w<P_1\). All endpoint errors here total \(X^{-1+o(1)}\) after normalization and the product error can be made \(O(L^{-D})\) after the log-power costs. Auxiliary repeats and the change \(1/(l-1)\) to \(1/l\) cost \(O(L^{1+\beta+\tau}/P_1)\), by the multiple count even with \(d\mid n\) since \((d,l)=1\) and \(\mathcal B=O_{\rho_0}(1)\).

Each independent activation has probability \(\mu_i e^{-\mu_i}+O(1/P_i)\), bounded below by .30 for large X. In particular failure contributes \(O(e^{-cM}\mathcal B+L^{-D})\) by the union bound over d and (3), and activation of any pair has probability bounded below in each law. For (2) the conversion from log weights to uniform primes costs \(O(\mathcal B/L+L^{-D})\) by (3); for conditioning we also use the two-sided activation estimate with divisor 1.

## 3. A width-one reference space

Fix i as pivot. Keep its dyad whole. Subdivide each **other** active dyad into M equal intervals in log size. We may reveal even these subintervals to bound the absolute norm with fixed ordered indices. In the R62 blocks use these intervals for the arithmetic means of the log coordinates under their harmonic probabilities. Restrict t by
\[
          |\log(X/t)-\sum_{j\in S} b_{D_j}|\le 4,
\]
where the \(D_j\) now denote whole or subdivided dyads accordingly. This drops **no** support: the total log widths are at most \(2\log2\). For (2) require also \(C(t)\in\mathcal D\). The R62 harmonic measure \(\mu\) of these blocks, with \(i\in S\), satisfies
\[
                     \int 1\,d\mu\ll\frac{\mathcal B}{gG(m')}.       \tag{4}
\]
For a complete check, upper-bound the additional restriction by summing \(d\mid t\) over \(\mathcal D\). For each d and each fixed block the harmonic t count is at most
\[
 \frac{8}{gdG(m')}\left\{
     \prod_{j\in S} e^{-\mu_j}
     \prod_{j\notin S}(1-\mu_j e^{-\mu_j})+O(L^{-3})\right\}.
\]
Use \(t=gdu,\ (u,m')=1\) and the same \(C\ell\)-order list interpolation, now by harmonic CRT in a log interval of length 8 centered at \(X^{1-o(1)}\), with relative endpoint errors \(X^{-1+o(1)}\) even after summing the interpolation polynomials. All products of active factors are \(\le\exp(O(L^\sigma))\), by the geometric series of their log ranges. The estimate is uniform in the bin endpoints. Multiply by the harmonic masses of the selected intervals and sum; their totals at each active slot are \(\mu_j\). The main factors sum to one and the errors cost at most \(L^{-3}\prod_j(1+\mu_j)=o(1)\). This proves (4).

## 4. Uniform projection budget

Use exactly the f and harmonic conditional projections of R62 §3. The one-slot estimate becomes
\[
                         \|E_i f\|_2^2\ll_h gG(m')\mathcal B.       \tag{5}
\]
Merge first by \(q=n/p_i\); none of the nonpivot refinements costs a factor, since their labels are determined by q and the pivot **has not been subdivided**. For (2), majorize the additional event by summing \(d\mid q\). In R62 (5)–(6) the progression for q now has step md, coprime factors m and d. The length in the progression variable remains \(X^{1-o(1)}\), and the Selberg price gains \(G(d)^2/d\ll1/d\). There is no change in the necessary \(p'\equiv p\bmod m'\) or the Brun–Titchmarsh price, since the new condition on q is zero modulo d. The diagonal also gains \(1/d\) by the elementary multiple count. Summation proves (5).

For each K-subset I containing i,
\[
                         \|E_I f\|_2^2 \ll L^{-4D-10}.              \tag{6}
\]
In taking the \(L^1\) supremum freeze **only the intervals at I**. Their total number of choices is at most \(O((ML^\sigma)^K)=L^{\sigma K+o(1)}\). Given the residual integer \(q=n/\prod_{j\in I}p_j\), check that q avoids all bands in I; the remaining active set, all its prime values and the residual t are then uniquely determined. The test, the width condition of §3, the selection of all other bins and the optional restriction \(C(q)\in\mathcal D\) therefore combine into a single bounded coefficient of q. Use the same character average, multiplicative bin restrictions and Perron as R62 §3. Hughes costs \(O(XL^{1-A})\) per choice before normalization and passage to \(L^2\); \(\sigma K<1/2\) and \(\|f\|_\infty\ll L^{1+\tau+\beta}\) suffice for (6). This is why simultaneous growth of all the other slots causes no problem.

Apply R62 (7) with this pivot, noting that \(M^K=L^{o(1)}\). By (4)–(6) the average over \(j\ne i\) of the marginal absolute norms on pair activation is
\[
 \ll \left(\frac{\mathcal B}{gG(m')}
                 \frac{gG(m')\mathcal B+L^{-4D-9}}{M-1}\right)^{1/2}
 \ll \mathcal B/\sqrt M+L^{-D}.
\]
The same ordered-pair summation and conditioning as in R62 §4, with (3) for failure and normalizations, proves both statements. In particular, the one-parameter estimate does not use a hidden diagonal sequence of heights. The dyad subtables in the proof for different pivots may be different because each dominates the same unrefined observation norm for its ordered pair.
