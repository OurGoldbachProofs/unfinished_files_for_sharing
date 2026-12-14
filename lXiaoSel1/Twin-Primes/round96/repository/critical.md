# R96r-A · A common order: the two erasure scales, with pooled budgets

This is a paper argument on actual prime inputs, not a Lean build. The proof of the erasure estimate itself uses only ordinary prime BV, Mertens and PNT. The two signs are **separate**, and no positivity of the twin count is asserted. The quantitative survival corollary uses the earlier sieve ledger. The proof does not assume that singular series are independent over arbitrary subsets.

## 1. Result

Fix \(0<\beta<1/2\), \(h=2\) or \(-2\), \(L=\log X,\ b=\log L,\ \mathfrak S=2\prod_{p>2}(1-(p-1)^{-2}),\ H=\mathfrak S X/L^2\). Throughout m,q run over primes,
\[
 X^\beta<m\le\sqrt{2X},\qquad q\in{\cal Q}_m=\{q>m:X<mq\le2X\}.
\]
In each dyadic m-band choose **one order** of all q, arbitrary even after seeing all data. In row m choose \(E_m\) a union of \(J_m\) intervals in the induced order on \({\cal Q}_m\). Choices vary with m. Write
\[
 R=\sum_m J_m,\qquad S=\sum_m |E_m|,\qquad
 D=\sum_m\sum_{q\in E_m}1_{\mathbb P}(mq+h).
\]
The row budgets need not be uniform. If \(R=o(H)\) and \(S=O(X/(Lb))\), then
\[
 \boxed{\quad D\le \frac{37.29}{\beta}\,\frac bL S+o(H).\quad}        \tag{1}
\]
In particular one may not erase a positive fraction of H with both \(R=o(H)\) and \(S=o(X/(Lb))\). The converse mechanisms in §4 show why **both scales** matter. They cover the full set of hits, not a proof that it has positive mass. This complements [R95r-C](../../round95/repository/permutation.md), which has a much smaller constant but fewer intervals.

For example the rowwise bounds
\[
 J_m=o\left(\frac{X}{m\log^2(X/m)}\right),\qquad
 |E_m|\le\frac{c}{b}\frac X{m\log(X/m)}
                                                               \tag{2}
\]
with uniform little-oh imply the two pooled hypotheses. By partial summation with PNT, (1) gives
\[
 \limsup D/H\le\frac{37.29c}{\beta\mathfrak S}\log\frac{1-\beta}{\beta}.
\]
At \(\beta=.305,\ c=1/90000\) this costs less than .000849. By [R95r-B](../../round95/repository/late.md), on either sign separately the count in \(X<n\le2X\) of n with \(n+h\) prime, \(P^-(n)>X^{.305}\), \(\Omega(n)\le2\), **after** discarding all the strictly increasing semiprimes \(mq\) selected above, has liminf divided by H **above .0000875**. This is a survival result for the union with twin primes, not for either part alone. A square costs \(o(H)\) anyway.

## 2. A two-copy estimate on true prime rows

Work in a fixed-relative-length m interval of scale \(M\gg X^\beta\), \(M\ll\sqrt X\), and a q interval of scale \(Q\asymp X/M\). Endpoints and implied constants are fixed up to scale, and m is uniform on its primes. Put
\[
 z=L b^{10},\qquad w=X^{\beta/33}.
\]
Only primes \(z<p\le w\) will be sieved. Divide them into bands
\(w^{2^{-i-1}}<p\le w^{2^{-i}}\), truncated at z, \(i=0,1,\ldots\).
In band i let \(N_i=N_i(m,q)\) count the divisors of \(mq+h\) there, and set
\[
 k_i=2(i+1),\quad U_i=\sum_{a=0}^{k_i}(-1)^a{N_i\choose a},\qquad U=\prod_i U_i .
\]
This is nonnegative: it is 1 at zero hits and \({N_i-1\choose k_i}\) at positive hits for each factor. In particular \(U\ge1_{\mathbb P}(mq+h)\). All moduli for one copy are at most \(w^8\) since \(\sum_i k_i2^{-i}=8\).

Use the independent, prime-by-prime model of **uniform unit m residues** for any fixed q or pair q,q'. At p a given q forbids one unit class with probability \(g_p=1/(p-1)\); for two q's the forbidden classes coincide exactly when \(p\mid q-q'\). Write \(\mu_i=\mathbb E_* U_i,\ \mu=\prod_i\mu_i\). We will use, uniformly for all true q and q',
\[
 \begin{split}
 \mu&\asymp_\beta b/L,\qquad \mu\le (37.29/\beta+o(1))\,b/L,\\
 \mathbb E_m U(m,q)&=\mu+O(L^{-10}),\\
 \mathbb E_m U(m,q)U(m,q')&=
 \begin{cases}
 \mu^2(1+O(b^{-11}))+O(L^{-10})&q\ne q',\\
 O(\mu)&q=q'.
 \end{cases}                                                   \tag{3}
 \end{split}
\]
The second line and the passage to the independent model on the third follow from prime Bombieri–Vinogradov. Indeed after expanding the two copies, every compatible choice of squarefree d and e fixes one reduced residue mod \(r=[d,e]\le w^{16}=X^{16\beta/33}\le M^{1/2}/L^A\) for any fixed A and all large X. Each r has at most \(3^{\omega(r)}\) pairs. BV over r uses the **maximum** reduced residue error, not any randomness of q. For clarity, write \(E(r)\) for that maximum in the m interval relative to its actual prime count divided by \(\phi(r)\). The usual BV bound \(\sum E(r)\ll_B M L^{-B}\) holds for every B here, including the change from the logarithmic integral by PNT. The elementary \(E(r)\ll M/r\) (or \(O(M/\phi(r))\)) gives \(\sum 9^{\omega(r)}E(r)\ll M L^{O(1)}\); use Cauchy, then divide by the prime count. Incompatible choices vanish in both models. This proves the uniform replacement, also on the diagonal.

For large X, uniformly over nonempty bands, \(\lambda_i=\sum_{p\text{ in band }i}g_p\le.70\) by Mertens; \(V_i=\prod(1-g_p)\ge.49\). By the next Bonferroni term,
\[
 V_i\le\mu_i\le V_i+\lambda_i^{k_i+1}/(k_i+1)!,
 \qquad
 \prod_i\mu_i/V_i\le
 \exp\left(\frac{.70^3}{.49\cdot6}\frac1{1-.70^2/20}\right)<1.13 .
\]
Since \(\prod_i V_i\sim\log z/\log w\), this gives the first line of (3). To handle **exact repeats** q=q', use that \(U_i=0\) for \(1\le N_i\le k_i\), and \(U_i^2\le4^{N_i}\) otherwise. Thus
\[
 \mathbb E_* U_i^2\le V_i+\sum_{a>k_i}(4\lambda_i)^a/a! .
\]
The sum of the displayed tails over i is finite independently of X. Consequently \(\mathbb E_* U^2\ll\mu\), not merely a large power of L.

For distinct q and q', compare the two copies of the **same** polynomial in each band to two independent copies. For each prime p the four monomials \(1,I_p,I_p',I_p I_p'\), where I denotes a divisibility indicator, have expectations \(1,g_p,g_p,h_p\), with \(h_p=g_p1_{p\mid q-q'}\) instead of \(g_p^2\) in the independent model. Telescoping in p after expansion and dropping all sign and degree restrictions on the other primes bounds the absolute band discrepancy by
\[
 \exp(3\lambda_i)\sum_{p\text{ in band }i}(g_p^2+g_p1_{p\mid q-q'}).
\]
Divide by \(\mu_i^2\ge.49^2\) and multiply over bands. The total relative discrepancy is \(O(b^{-11})\) because
\[
 \sum_{p>z}g_p^2\ll 1/z,\qquad
 \sum_{p>z,\ p\mid q-q'}g_p\ll \frac{L}{z\log z}\ll b^{-11}.
\]
Here the collision bound is **deterministic**, using the nonzero integer difference of size \(O(X)\). Comparing a truncated upper to the exact survivor *separately* in each copy would have left a fixed relative discrepancy and would not suffice.

**Why the very small primes cannot just be discarded.** Let V be the even Bonferroni polynomial of degree \(k=2\lceil b\rceil\) for primes \(3\le p\le z\), applied to \(mq+h\). All extra moduli are at most \(z^{2k}=X^{o(1)}\) for two copies, so (3)'s BV argument is unchanged when multiplying by one or both V's, or using the analogous polynomials at degrees up to \(2k+2\). In the independent model
\[
 \mathbb E_* V^2\ll b^{-1},\quad
 \mathbb E_m (V-1)_+\ll L^{-10}.
\]
Indeed \(\sum_{3\le p\le z}g_p=O(\log b)\), and \(\prod_{3\le p\le z}(1-g_p)\asymp1/b\). The tail at \(a>k\) of \(\sum_a(4\sum g_p)^a/a!\) is smaller than any fixed negative power of L. For the second bound use \((V-1)_+\le {N\choose k+1}\) for N small hits and apply BV to this positive polynomial. These are mean estimates; V is not bounded pointwise by one.

For every set B of K distinct q's let
\[
 G_B(m)=\frac1K\sum_{q\in B} V(m,q)(U(m,q)-\mu).
\]
Apply BV to each pair first. The V and U primes are disjoint, so in the independent model the product of the V's has mean \(\ll1/b\) by Cauchy, independently of the two U's. By (3) we get
\[
 \mathbb E_m|G_B|^2\ll\mu^2 b^{-12}+\frac{\mu}{bK}+L^{-10}.           \tag{4}
\]
This is uniform in B, not conditional on the selection in m. Without the second use of the small primes the diagonal term would have been \(\mu/K\), losing the crucial factor b.

## 3. Pooling and endpoints

First record the ordinary two-linear-form upper, uniformly for a prime m as above and \(Q\asymp X/m\), on any interval of length \(\ell\asymp Q\) in a fixed dyadic range:
\[
 \#\{q:\ q,mq+h\text{ prime}\}
 \le (8\mathfrak S+o(1))\ell/\log^2 Q.                               \tag{5}
\]
Here and in limits with shorter fixed-relative strips, the limiting constant is independent of the relative length. For verification take \(Z=Q^{1/2-\epsilon}\) and sieve integers q by the forbidden roots of \(q(mq+h)\). Their densities are \(g_p=2/p\) for odd \(p\ne m\), \(1/p\) for 2 and m. Use the nonnegative Selberg square
\[
 \left(H_Z^{-1}\sum_{d\le Z}^{\flat}\prod_{p\mid d}
             (g_p-I_p)/(1-g_p)\right)^2,\qquad
 H_Z=\sum_{d\le Z}^{\flat}\prod_{p\mid d}g_p/(1-g_p)
\]
with squarefree summation and \(I_p\) the forbidden-root indicator. Its independent mean is \(H_Z^{-1}\) by orthogonality and its value on each hit is 1. The coefficients after expanding divisibility conditions are bounded by \(15^{\omega(r)}\) for \(r\le Z^2\) as in [R95r-C §2](../../round95/repository/permutation.md) with \(1/(1-g_p)\le3\). The total integer rounding cost is \(O(\sum_{r\le Z^2}30^{\omega(r)})=Q^{1-2\epsilon+o(1)}\). For the denominator drop m at cost at most the multiplicative factor \(1+2/(m-2)\) from the version treating m like all other odd primes. In that version \(H_Z\sim(\log Z)^2/(2\mathfrak S)\): factoring out the coefficients \(\tau(n)/n\) leaves an absolutely summable Euler product of value
\(\prod(1-1/p)^2/(1-g_p)=1/\mathfrak S\) since the linear term is \(O(p^{-2})\) at odd primes, and \(\sum_{n\le Z}\tau(n)/n\sim(\log Z)^2/2\). Now let \(\epsilon\downarrow0\).

Subdivide each m-band into boxes of relative length \(\eta>0\) small and fixed (take \(1+\eta=2^{1/a}\), a a positive integer). Partially used extreme boxes can be padded by zero. In a box \((M,(1+\eta)M]\) with \((1+\eta)M\le Q=X/M\) keep the common core
\(Q<q\le2Q/(1+\eta)\). Both omitted strips together cost \(O_\beta(\eta H)+o_\eta(H)\) over all boxes by (5) and prime reciprocal summation. For the \(O_\eta(1)\) final boxes by \(\sqrt X\), pay (5) on the whole rows at \(o_\eta(H)\). This removal is necessary: an induced ordering on rows need not make the rows themselves intervals in a larger order.

Inside each core cut the common order into bins of cardinality between K and \(2K\), where
\[
 K=\lceil A L/b\rceil,\qquad A\to\infty,\quad A\le L,\quad A R=o(H).
\]
Such A exists by the pooled hypothesis. Select a whole bin whenever it meets \(E_m\) in the core. The number of additional pairs over all boxes is at most \(4KR=o(X/(Lb))\); restriction to the core does not increase the number of intervals. Let P be the total number of pairs in the unselected full products of axes (that is, before any selection in these cores), and T the number in all selected bins with their actual m's. Then
\(P\ll_\beta X/L,\ T\le S+4KR=O(X/(Lb))\)
by PNT. In a bin B with selection \(A_B(m)\in\{0,1\}\), majorize a true hit by \(UV=\mu V+V(U-\mu)\). The first term summed over selected pairs costs at most \(\mu(T+O_\eta(P L^{-10}))\), by summing the positive excess of V over **all** pairs. For the other term use (4) over the whole m box, then Cauchy over boxes and bins:
\[
 \left|\sum_{\rm boxes}\sum_B |B|\sum_m A_B(m)G_B(m)\right|
 \ll_{\beta,\eta}\sqrt{PT}\left(\mu b^{-6}+\sqrt{\mu/(bK)}+L^{-5}\right)
 =o_\eta(H).
\]
Indeed the diagonal term divided by H is \(O(A^{-1/2})\). There is no union over orderings. First take X large then send \(\eta\downarrow0\); (1) follows.

## 4. Two different obstructions and a replay

* In **any** order, selecting exactly the hits using singleton intervals needs only \(O_\beta(H)\) intervals and pairs over all rows, by (5). This is already \(o(X/(Lb))\) pairs.
* Conversely let \(W=\prod_{3\le p\le L/10}p\). Sort q by residue mod W and select all residue blocks permitted by \((mq+h,W)=1\). This captures every hit. Here \(R\le W\pi(\sqrt{2X})=o(H)\). Inclusion-exclusion on divisors of \(W=X^{.1+o(1)}\) in the full \(X/m<q\le2X/m\) range gives a selected fraction at most \((\mathfrak S e^{-\gamma}+o(1))/b\) of \(X/(m\log(X/m))\), uniformly in m by prime BV. All prime factors of W are below m and q. Thus \(S=O_\beta(X/(Lb))\).

These are scale obstructions to a **uniform erasure argument**, not assertions of sharp constants nor the existence of the full predicted number of hits. The line of argument differs from the Z9 application of R95r-C: here the two-copy evaluation is a low-modulus BV calculation on the *actual smaller prime*, and does not put an arbitrarily selected coefficient into BV.

[critical96.py](critical96.py) checks the rational constants, the two-copy prime-by-prime expansion (including a nontrivial repeated-residue factor), diagonal and off-diagonal examples on an exact CRT table, and the bin overcover on a true small dyad. Run **py -3 -B critical96.py**. The survival arithmetic uses \(\mathfrak S>1.32\), \(\log(139/61)<.824\) and \(N_{.305}/H>.00093659\) as certified in R95r-C §5. These finite checks do not assign an effective onset to (1).
