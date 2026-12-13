# R43 · Opposite prime shifts by changing one prime factor of a product

**Status.** Paper deduction using [Hughes v1, Thms. 12 and 36, second estimates](https://arxiv.org/html/2612.15815v1#S10), [Pascadi v2, Lemma 4.2](https://arxiv.org/html/2505.00653v2#S4.E5), Iwaniec's well-factorable sieve and standard prime distribution. The two arbitrary-subset estimates are proved separately in [half-rectangles](../correlation/half-rectangles.md) and [boosted](../repository/boosted.md), the latter using [R4's projected dispersion](../../round04/sieve/r4-sw-projection.md), **not** the SW conclusion of Pascadi Prop. 4.4 on non-SW data. The external estimates are taken as stated, not re-proved or formally verified.

## 1. Statement and distinction of scales

For every sufficiently large fixed integer n there exist arbitrarily large squarefree odd a with exactly n prime factors and with least prime factor tending to infinity, for which **both**
\[
       \{p\ {\rm prime}:ap+2\ {\rm prime}\},\qquad
       \{p\ {\rm prime}:ap-2\ {\rm prime}\}                         \tag{1}
\]
contain arbitrarily many members coprime to a, in the following simultaneous sense. For every sufficiently large X there is such an a with each count \(\gg_n L^{1000}\) using only \(p>L^{2000}\), where \(L=\log X\); \(P^-(a)>L^{2000}\) and \(a<X^{.66}\). The two input products have all but **one** prime factor in common. They are squarefree and have the same number of prime factors. The two varying primes necessarily differ by the obstruction modulo 3. We do **not** require them to be of comparable size. Both inputs are between \(X^{.35}\) and \(X^{1.01}\); one cannot simply replace this range by a fixed-ratio interval.

More precisely, use the small pools \(\mathcal P_i\) and two power pools \(\mathcal Q_{.35},\mathcal Q_{.65}\) of [half-rectangles §4](../correlation/half-rectangles.md). Thus \(Y_i=L^{C_*16^{i-1}}\), the intervals are \((Y_i,(1+.01/n)Y_i]\) and \((X^z,1.1X^z]\) with \(z=.35,.65\); only primes in classes \(+1,-1\bmod W\) will be used. Take \(\eta=.01,\ \zeta=.001,\ \tau=\eta^2/32,\ \lambda=\eta^2/128\). Fix R large with \(36/(R-1)\le\lambda\), \(W=\prod_{r\le R}r\) over primes, and define
\[
 S_W=\frac W{\varphi(W)}\prod_{r>R}(1-1/(r-1)^2).
\]
Fix \(C_*>\max(2001,2C_\flat)\) and n as there, with \(n\ge K+1\) and \(n>100K/(\zeta\tau^2)\); K and \(C_\flat\) come from Hughes at \(A=50,c=2,\vartheta=1/3,\kappa=1/20\).

Sample a uniform missing index i, and for \(j\ne i\) independently sample a uniform sign \(r_j\) then a uniform prime in its class in \(\mathcal P_j\). Write \(e=\prod_{j\ne i}p_j,\ \varepsilon=\prod_{j\ne i}r_j\), so \(e\equiv\varepsilon\bmod W\). At fixed i,e we have three pools with scales \(Y_i,X^{.35},X^{.65}\). For two **distinct** pools of scales U,V and classes \(r,s\in\{-1,1\}\), the tested sign is
\[
                          h=-2\varepsilon r s .
\]
All tested outputs \(exy+h\) are units modulo W. For a vertex x in class r of U, define its score into class s of V as
\[
            d_{V,s}(x)=\frac{\log(UV)}{S_W}
                     \Pr_{y\in V,\ y\equiv s}(exy+h\ {\rm prime}),    \tag{2}
\]
with uniform prime probabilities in the cell, and write \(d_h(x)\) for the **maximum** of the two scores of sign h, one for each possible partner pool.

We prove: for more than .03 of the choices of i,e, **at least one** of the six vertex cells contains a fixed positive fraction of vertices with
\[
                         \min(d_{+2}(x),d_{-2}(x))\ge\lambda .          \tag{3}
\]
The fraction can depend on the fixed parameters, not on X. Taking \(a=ex\) proves (1), since the partner pools exclude all factors of a, their cells have size \(\gg_n L^{2001}/\log L\) or larger, and every edge uses at least one power pool. The conclusion concerns changing one prime factor anywhere among the three pools. It does not specify the common factor x to be the largest prime.

## 2. Strict price on the two power pools

At fixed e and each legal rectangle of the power pools, let \(A(p),B(q)\) be arbitrary zero-one selectors within the two specified cells and let \(a_0,b_0\) be their proportions. We claim the uniform upper bound
\[
 \frac{L}{S_W}\mathbb E_{p,q} A(p)B(q)1_{\mathbb P}(epq+h)
       \le\frac{10}{3}\left(a_0 b_0+\frac1{R-2}\right)+o(1).          \tag{4}
\]
Here the two expectations include the entire individual cells, not just the selected sets. Use [boosted (1)–(2)](../repository/boosted.md) at \(x_{\rm disp}=eX\), \(N=X^{.35}\), \(M=eX^{.65}\), and residue \(-h\). We have \(e\le L^{C}\) for a fixed C (possibly very large), \(G(e)=1+o(1)\), and the output intervals are inside the required dyadic ranges. The error there is \(o(X/L^3)\), sufficient for these two fixed residue classes. Its T is a sufficiently large fixed power of \(\log(eX)\).

Normalize the character expression \(\mathcal M_T\) there by the product of the two full cell sizes. Write each squarefree conductor as \(d f\), where \(d\mid W/2\), \((f,W)=1\). On the fixed classes the d-character factors are constants. Summing them over all d gives exactly
\[
 \prod_{2<r\le R}\left(1+\frac1{r-2}\right)=\frac{S_W}S,\qquad
                  S=2\prod_{r>2}(1-(r-1)^{-2}) ,
\]
since the sum over nonprincipal characters at r is \(-1\) on the legal ratio \(epq/(-h)\not\equiv1\bmod r\). Thus \(f=1\) contributes \((S_W/S)a_0 b_0\). For \(1<f\le T/W\) this same factor comes out in full. The remaining absolute coefficient of any primitive f-character is at most \(1/(R-2)\). On either power cell,
\[
       \sum_{f\le T,(f,W)=1}\ \sum_{\chi\bmod f}^{*}
                  |\mathbb E A(p)\chi(p)|^2\le 1+o(1)
\]
and likewise for B. Indeed the normalized Gram matrix on the full prime cell has diagonal 1 and off-diagonal entries \(O_{D,W}(L^{-D})\) by prime Siegel–Walfisz for each fixed D, since the two primitive characters differ and their conductors are coprime to W. The number of characters is polynomial in L, so duality gives the assertion. Cauchy gives the required bound on the remaining complete d sums; for \(f>T/W\) the partial d sums cost at most \(O_W(1)\), while \(\prod_{r\mid f}(r-2)^{-1}\ll f^{-1/2}\) on the squarefree support coprime to W. The latter terms are \(o(1)\). This proves (4), including arbitrary selectors depending on e and on all true prime outputs.

There is also a full-cell **average** identity. Fix i and all the small classes outside i. Then for either choice of the two power classes and their legal h,
\[
               \mathbb E_{e,p,q}\frac L{S_W}1_{\mathbb P}(epq+h)
                                =1+o(1).                              \tag{5}
\]
Indeed take \(x_*=X\prod_{j\ne i}Y_j\); all products are in \((x_*,2x_*]\). Use any K of the \(n-1\) available small bands in Hughes 36 with start \(C_*\log L\), prime weights cutting out their prescribed cells, and shift \(-h\). The outer cofactor recovers both power primes by their separate sizes and the remaining small primes by disjoint bands. The cell tuple count is \(\gg_{W,n,C_*}x_* /(L^2(\log L)^{n-1})\), by PNT for each fixed class. Thus the discrepancy \(O(x_*/(\log x_*)^{50})\) is negligible after division. As in [half-rectangles §4](../correlation/half-rectangles.md), moving endpoints costs only a bounded number of tuples; proper powers are negligible by unique factorization. For the model with \(w\asymp(\log x_*)^{|B_0|+4}\) average the last power prime over its cell, keeping ep fixed. The primes of W are absent from the exclusions, the factors of e have negligible reciprocal sum, and the other local exclusions each remove one reduced class. Prime BV with fixed W and the two Bonferroni orders around \(100\log L\) gives \(S_W+o(1)\) uniformly. The true prime logarithm is \(L+O_n(\log L)\). This proves (5).

## 3. Robust coloring

There is a constant \(C_0\ge1\) independent of X, i and e such that on any of the six cells, each score (2) has second moment \(\le C_0\). For a power partner, fix x and upper-sieve the partner prime and \(exy+h\) by the two-form upper sieve, dropping the fixed W class for an upper bound. The exceptional prime divisors of \(2ex\) give a bounded factor, since all variable primes exceed \(L^{2000}\) and n is fixed. Normalization by the partner count and \(\log(UV)\) therefore gives a pointwise bound depending only on the fixed data.

For a small partner, x is on a power scale. Square (2) and fix two small partner primes \(y,y'\). The diagonal costs \(O_{W,n}(L^2/|\text{partner cell}|)=o(1)\). Off the diagonal the three-form upper sieve on x, \(eyx+h\), \(ey'x+h\) gives the argument of [R41 §3](../../round41/lead/two-deletions.md) with exceptional product \(2eyy'(y-y')\). The mean of \(D(y-y')^3\) is bounded there also for these cells: one can drop the residue constraint on \(y'\) for an upper bound at fixed W, using ordinary prime BV on the small interval for divisors up to \(Y_i^{1/4}\) and the trivial divisor tail thereafter. This proves the asserted uniform moment bound.

Put \(c_0=\lambda^2/C_0\). Suppose at given i,e each cell has at most a fraction \(c_0\) satisfying (3). Color each vertex by the sign of its larger \(d_h\), breaking ties arbitrarily. For any legal rectangle, restricting to vertices of the required color on both sides loses at most \(4\lambda\) in the normalized count. Indeed on either side the wrongly colored vertices failing (3) have score less than \(\lambda\) for this rectangle, and those satisfying (3) contribute at most \(\sqrt{C_0c_0}\) by Cauchy. Add the costs on both sides.

Except on probability at most \(\zeta\), the eight small-by-power rectangles have full normalized counts at least \(1-\tau\), by [half-rectangles (7)](../correlation/half-rectangles.md). On these samples, if the preceding supposition holds, let A,B be the corresponding color selectors. In every such rectangle we obtain with its own normalization
\[
        a_0b_0\ge(1-\tau-4\lambda)/4-36/(R-1)-o(1)
                          \ge1/4-\eta^2/32
\]
for sufficiently large X, by the arbitrary-subset half-level estimate (2) there. On either small-by-power pair of pools, the four legal signs alternate over the \(2\times2\) table. Multiplying the four inequalities gives a product of four fractions \(t(1-t)\), one for each cell, each at most \(1/4\). Hence each is at least \((1-\eta^2/8)^4/4\ge(1-\eta^2/2)/4\); each color fraction in both power pools is within \(\eta\) of \(1/2\).

Now take one fixed power-by-power rectangle, say both classes +1, with its legal sign depending on e. In the case just treated, (4) and the possible loss \(4\lambda\) bound its normalized full count by
\[
                (10/3)((.5+\eta)^2+1/(R-2))+4\lambda+o(1)<.87 .
\]
On every sample, even exceptional ones, (4) on the full cells gives an upper bound \(3.34\) eventually. If the proportion of samples with any cell exceeding \(c_0\) in (3) were at most .03, the mean would thus be at most
\[
                 .87+3.34(.03+\zeta)<.974 ,
\]
contradicting (5) after averaging over i and all outer classes. This proves (3) on the asserted proportion.

The step just used all three pool pairs. It does not prove that both signs occur at one fixed scale for the varying vertex, or that a particular multiplier is successful. In particular changing the single prime into the constant 1 is not a legitimate operation.
