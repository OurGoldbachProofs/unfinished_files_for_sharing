# R48a · Sparse arithmetic transfer with cofactor density and coherent path counting

**Scope.** This extends the [R47 arithmetic transfer](../../round47/correlation/thin-transfer.md) at the level of the proof, not by substituting new sets into the statement of [Hughes v1, arXiv:2612.15815](https://arxiv.org/html/2612.15815v1). In particular the altered prime sets, moment lengths and width exponents are not attributed to that source. We isolate the required **compressed norm** as a separate input. This note covers §§3,8 of that proof for the shifted von Mangoldt estimate; a companion note treats the modified §§4–7. No claim here concerns primality of two numbers at one fixed input.

## 1. Parameters and transfer

In this note \(x\) is the product scale, \(L=\log x\). Throughout, K is a fixed integer at least 100000. Keep the notation and hypotheses of [R47 §1](../../round47/correlation/thin-transfer.md), including \(\nu=\pm2\), \(1\)-bounded coefficients and multiplicativity of \(\xi\) on the K-fold products. Use instead
\[
 \kappa=.001,\quad \vartheta=.002,\quad c=C=2,\quad
 Z=\exp(L^{1-\kappa}),\quad w=L^{B_0},
 \quad A_0=K+E_*+10,\quad J=\lfloor L^j\rfloor,\quad R=\lceil L^r\rceil .
\]
Here \(Z\) is an internal sieve cutoff. Take either row of
\[
\begin{array}{c|rrrrrr}
 &j&r&b&E_*/K&D_*/K&\beta\\\hline
 {\rm I}&.49&.496&.0501&.219&.109&.05\\
 {\rm II}&.98&.986&.1001&.439&.218&.10
\end{array}
\]
Row II is the main one. Each selected prime set satisfies \(L^{-b}\le V_i\le1\). Put \(V=\prod_{i\in T}V_i\) for the K selected bands T. As in R47 assume the least cutoff \(\mathfrak f\) dominates every fixed power of L. The support of the outside coefficient \(\gamma(h)\) is assumed to contain at most \(O(H_* x/Y)\) integers \(h\ll x/Y\) in each nonempty dyadic block \(a\asymp Y\), with \(L^{-C_H}\le H_*\le1\) for some fixed \(C_H\). If no thinning applies take \(H_*=1\).

The input from the list model is the norm bound
\[
       \|\Pi_{KR}\mathbf A\Pi_{KR}\|\le L^{-E_*}                         \tag{1}
\]
at every real root (or the corresponding estimate for the sum of unrooted diagonal moments as in R47 §1). The numerical margins are
\(\frac12((j-b)K-r)-E_*\ge .00095 K-.493>0\) in both rows, and \(K\) is large enough for the fixed losses below. No \(K\)-independent lower bound on \(V_i\) is assumed. Then for \(B_0\) sufficiently large and fixed,
\[
 \left|\sum_{\substack{a\in\mathcal A,\ h\ge1\\ x<ah-\nu\le2x}}
    \xi(a)\gamma(h)(\Lambda-\Lambda_w)(ah-\nu)\right|
        \ll x\,V\sqrt{H_*}\, L^{-D_*+6}.                              \tag{2}
\]
Taking the phase in h proves the corresponding absolute-row estimate on the specified support. The outside support restriction may not be made on a variable left *inside* the quadratic sum.

**General transfer / III.** In §§1–3 one may instead take any fixed \(0<b<1\) and the parameters of [slope-net (1)](../lead/slope-net.md), with (1) here, \(D_*>6\), and \(E_*-2D_*>20\). The numerical margins displayed for rows I–II are then replaced by those strict inequalities; the proof below uses only \(j+\vartheta+\kappa\le r,\ r+\vartheta<1,\ b<1\) and this input. In §2 the exponents \(-.004,.988\) become \(j+\vartheta-r\le-\kappa,\ r+\vartheta<1\) respectively. In §3 the check \(E_*-2D_*\ge.001K\) need only read \(>20\). For instance \(j=.98,r=.986,b=.961,E_*=.009K,D_*=.004K\) is valid for \(K\ge100000\), since \(.019K-.986>.018K\) and \(.001K>20\). This third choice is for a different, **linked-cell** application with a broader h support and an appropriate new density calculation. In particular the fixed-cell §4 does not use III.

## 2. Replacing the crude path count

In [Hughes §8](https://arxiv.org/html/2612.15815v1#S8), conditions (U1),(U4),(U5) are handled exactly as in R47, using \(b\) instead of .005. Condition (U2) follows from
\[
 \log d_0\ll_K J L^\vartheta,\quad
 \log(d_0Y)/R\ll_K L^{-.004},\quad J\log L=o(R).
\]
The crude path count of (U3) works for I but **not** for II: \(j+r+\vartheta\) would exceed 1. Here is the replacement for (8.8)–(8.9), lines 883–904. In both sums one need only count paths of nonzero weight whose admissible region \(\mathcal V(\mathfrak p)\) is nonempty: the others contribute zero even before the real-to-arithmetic comparison. This includes paths with a nonempty boundary of admissibility but zero volume. For (8.7) use the same count for one edge with the corresponding bad-endpoint condition. Nothing in the count requires that the good tests hold at any approximating grid point.

For a path with nonempty region choose one witnessing slope \(r'\in[0,1)\). By Lemma 31(ii) and the position condition we have \(1/16\le\tau_{r'}(z)\le16\) at **every** vertex, where \(\tau_a(z)=z_1-\nu a z_2\). Also \(|z|\le C_{\rm pos}R d_0Y\). Take one common grid on \([0,1]\) with mesh at most \((1000(1+C_{\rm pos})|\nu|R d_0Y)^{-1}\), of cardinality \(O_\nu(R d_0Y)\). For the nearest grid point \(a_*\), every vertex simultaneously satisfies
\[
                       1/32\le\tau_{a_*}(z)\le32.
\]
Use the grid only to overcount the number of paths, not to replace their weights, their integrals, or their admissible regions.

For a fixed grid point the starting position is fixed. The starting lists have at most \(\exp(O_K((J+1)L^\vartheta))\) choices. At each step the K omissions have at most \((J+1)^K\) choices; the K new labels have at most \(\exp(O_K(L^\vartheta))\) choices. These fix \(D,a,b\) of [(4.1)](https://arxiv.org/html/2612.15815v1#S4). The new determinant is a multiple of D with multiplier \(O(Y)\), including 0; in the raw term it is even fixed. For each determinant, as the old vertex z is primitive, all candidates for the next vertex differ by integral multiples of z. Their new \(\tau_{a_*}\)'s differ by multiples of a number at least \(1/32\), hence there are \(O(1)\) possibilities. Transposition merely reverses the sign convention. **In particular there is no factor \(d_0\) per step.** Each nonzero edge has weight \(O_K(L^{bK})\), by (4.1),(4.4) and the support \(D\asymp d_0\). We get
\[
 \log^+\!\left(C_*^2\sum_{\mathfrak p:\mathcal V\ne\varnothing}
                         |w(\mathfrak p)|\right)
 \ll_K \log(Rd_0Y)+(J+R)(L^\vartheta+\log L)=o(L),                     \tag{3}
\]
including the initial \(\log C_*^2=O_K(J\log L)\). Here \(r+\vartheta\le.988\), and \(R\log L=o(L)\). The product of distinct list primes has logarithm \(O_K((J+1+2R)L^\vartheta)=o(L)\). Thus the needed form of (U3) holds even in II.

The boundary count at lines 898–901 is unchanged: fixed-path tests have \(\exp(o(L))\) multipliers of size \(\exp(o(L))\) since the common product has log-size \(O_K(JL^\vartheta)\), and there are \(O(R)\) positions. Slopes and positions in that argument use the **actual** r variable, not the grid. Equation (3) absorbs the \(x^{-1/3600+o(1)}\) error per path. The power \(x^{-1/4000}\) in (8.6) and (8.7) still suffices since \(R\log L=o(L)\). In (8.5) Markov, \(K\log(J+1)=o(\log\mathfrak f)\); only the normalized harmonic weights and the original 16-spacing are used. The count for a bad endpoint is upper-bounded by the same argument with only positions required, so (8.7) incurs no new loss.

## 3. From the diagonal moment to the absolute sum

The remaining changes to [R47 §§2–3](../../round47/correlation/thin-transfer.md) are specified here to make the logarithmic prices explicit.

* **Type I.** Choose its unnormalized target exponent \(A_{\rm I}=D_*+bK+C_H+20\). Use \(R_0=L^{3A_{\rm I}+3C_2+12}\) and \(w\ge R_0^2\) in the notation of R47 §2 (this \(R_0\) is not an eventual fixed small-prime cutoff in the application). The smooth-part Rankin error at \(E=x^{1/100}\) now contains \(\exp(-.01 L^{.001})\), still better than any log power. The rough Möbius estimate of [Hughes §3, Lemma 23](https://arxiv.org/html/2612.15815v1#S3) and the large-sieve range in Lemma 22 are unchanged for this fixed \(\kappa>0\). Hence the \(O(xL^{-A_{\rm I}})\) error is smaller than (2), with no change to K.
* **Trace and collisions.** The rooted operator input (1) bounds each unrooted same-list diagonal contribution by \(\|\mathbf u_G\|^2 L^{-2RE_*}\). Sum over G first and apply §2. The localized trace bound after (8.10) is valid since \(\log(d_0Y L^{O_K(J)})=o(R)\). As in R47 §3.2, (8.12) is converted using \(\prod_i J!V_i^{-(J+2)}\), leaving \(V^{-2}\) on the two active products. The probability of a collision with one of the J shared draws in one band is at most \(O_K((J+1)^2 L^b/\mathfrak f)\). All zero-determinant, noncoprime, bad-endpoint and collision terms remain negligible even after a loss \(L^{2bK}\). The main normalized discrepancy is therefore
\[
        \ll MN' Y L^{2C+1-E_*}\ll MN'Y L^{-2D_*-5},
\]
because \(E_*-2D_*\ge .001K\). There is no extra \(V^{-2}\) on this main bound.
* **Major arcs.** As in R47 §3.3 the cost for extracting the one band in (8.15) is \(V_1^{-1}\le L^b\), absorbed by the same increase \(2A_0+3\) of the target there. This uses \(b<1\), the fast lower growth of \(\mathfrak f\), and the arbitrary log precision of [Lemmas 30 and 34](https://arxiv.org/html/2612.15815v1#S9); no new fixed exponent is fed back into K. Thus \(Q_Y^\xi\ll MN'Y L^{-2D_*-5}\).
* **Recover the two support factors.** In the initial Cauchy inequality of §8, lines 810–813,
\[
         |T_Y|^2\ll(H_* x/Y)\,V^2 Q_Y^\xi .
\]
This is the gain from counting only h with \(\gamma(h)\ne0\) **before** extending the quadratic sum to all h, together with the exact normalization \(V^{-2}\) of that sum. The \(O(L)\) Y blocks, \(O(L^2)\) bilinear dyadics and \(O(L)\) Perron norm are paid by the spare six powers of L in (2). This completes the transfer. All small fixed exponent gaps refer to sufficiently large x with K fixed first.

## 4. Cell mass and the choice of K

Use the [R47 experiment](../../round47/lead/fixed-width.md), with \(n\le 5.3K+6\) fixed, \(n\ge K\), fixed auxiliary exponent \(\gamma>0\) small as needed, \(\alpha=.00005\), and relative width
\[
       \Delta=(\log X)^{-\beta}/(20(n+2)),\qquad
       Y_i=\exp(16^{i-1}(\log X)^\alpha),\qquad
       x=X^{1+\gamma}\prod_{i=1}^n Y_i .
\]
Here \(X\) is the long-prime scale and \(\log X\asymp L\). All cells are restricted to fixed reduced classes; their sizes may depend on that fixed modulus. For every K-set T the \(V_i\asymp L^{-\beta-\alpha}\) by prime counting in relative widths which are fixed inverse log powers on **each** scale. In particular \(V_i\ge L^{-b}\) eventually. The powers \(\beta/\alpha\) are 1000 or 2000, fixed before X grows. The geometric constants \(16^{n-1}\) are fixed, and \(\alpha<\kappa<\vartheta\).

Take \(H_*=\prod_{i\notin T}V_i\). The unfixed outside coefficient is supported on multiples of one prime from each unused cell. For each such product l the number of multiples up to \(C x/Y\) is \(\le C x/(Yl)\), so this is an admissible support factor regardless of selection of the long prime and the auxiliary prime in h. One may use \(C_H=bn\). Unique factorization recovers all labels from the tuple product, and all outside labels from h. No coincidence of coordinates is possible since the cells are disjoint. The actual number of tuples per fixed class vector is
\[
             \asymp x V H_* L^{-2-2\beta}.
\]
Consequently the ratio of (2) to that number is
\[
 \ll L^{6+2+2\beta-D_*+b(n-K)/2}
 \le \begin{cases}
 O(L^{8.3-.001285K}),&{\rm I},\\
 O(L^{8.6-.002785K}),&{\rm II}.
 \end{cases}                                                          \tag{4}
\]
This gives \(o(1)\) even for an arbitrary bounded test of the outside coordinates. The proper-power and shift endpoint losses are \(O(\sqrt x\,L^2)\) as in R47. Fixed residue classes may be handled one vector at a time. For \(w=L^{B_0}\) the other primes all exceed w, so the model average over the long prime is still uniform using BV with both endpoints and a Bonferroni truncation of order \(100\log L\); \(\Delta^{-1}=O_n(L^{.10})\). The resulting normalized conditional K-averages are the same \(1/(1+\gamma)+o_{L^2}(1)\) as there, using the uniform \(4+o(1)\) bound on the mean over the long prime.

**Optional slope accounting.** Suppose \(n=\rho K+O(1)\) with fixed \(\rho\ge1\). The operator test requires \(E_*<(j-b)K/2-r/2\), with fixed slack for the other operator terms. Equation (4) requires \(D_*>b(n-K)/2+O(1)\), and §3 requires \(E_*>2D_*+O(1)\). Hence for any \(b<j/(2\rho-1)\) one can choose strictly intermediate slopes for \(E_*,D_*\) and then a sufficiently large fixed K. Use any \(\beta>0,\ \alpha>0\) with \(\alpha<\kappa,\ \beta+\alpha<b\). For \(j=.98\) the limiting b is \(.98/6.82\) at \(\rho=3.91\), and \(.98/5=.196\) at \(\rho=3\). The upper endpoint itself is not included. These are **transfer** tests only: success with fewer labels needs its own variance argument. No narrowing is achieved by treating the small-prime logarithm as the full logarithm.
