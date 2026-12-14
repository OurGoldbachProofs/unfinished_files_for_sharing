# R87d · Affine flattening of the structured product-matching bands

**Paper candidate; no priority claim.** [R87c](six-cycle.md) allows a choice of phase per matching when a three-sum energy is small. Intervals longer than \(p^{1/2}\) typically fail that test. We obtain a different estimate for **signed** sums: every progression of \(p^{1-\delta}\) consecutive product labels in arbitrary cyclic step, with one linear twist, is negligible. More generally the test is on the Wiener norm of the mask; there is also a row/column version. What is small is the full signed sub-block, not its rescaling, not the sum of matching magnitudes, and not the total retained correlation. The threshold .71512 is not charged or improved.

## 1. An affine operator lemma

Let \(p\) be prime. On \(\ell^2(\mathbb F_p^\times)\) (counting measure) use the affine representation
\[
 (\Pi(a,b)F)(v)=e_p(bv)F(av),\quad
 (a,b)(c,d)=(ac,b+ad),\quad a,c\ne0 .
\]
**Lemma A.** Fix \(0<\eta<1\). Suppose \(\lambda\) is a probability on this affine group such that
\[
 \max_\alpha\lambda\{a=\alpha\}\le p^{-\eta},
 \qquad \max_{x,y\in\mathbb F_p}\lambda\{ax+b=y\}\le p^{-\eta}.
 \tag{1}
\]
Then for a \(\gamma=\gamma(\eta)>0\) and **every complex measure** \(|\mu|\le\lambda\) pointwise,
\[
                        \|\Pi(\mu)\|_{\rm op}\ll_\eta p^{-\gamma},
 \qquad \Pi(\mu)=\sum_g\mu(g)\Pi(g).
 \tag{2}
\]
No non-concentration at a growing number of separate scales is assumed here.

**Inputs and proof.** We use the [weighted BSG lemma, Tao, *254B Notes 4*, Lemma 1](https://terrytao.wordpress.com/2012/01/13/254b-notes-4-the-bourgain-gamburd-expansion-machine/) and [Rudnev–Shkredov v3, *On growth rate in SL₂(Fp), the affine group and sum-product type implications*, Theorem 5, pp.5–6](https://arxiv.org/pdf/1812.01671v3#page=5). We spell out the deduction for this representation; the affine group itself has one-dimensional representations, so using a global quasirandom-group assertion without qualification would be invalid.

Inversion preserves (1). Convolution with any probability on either side also preserves it, by conditioning on the other element and using invertibility. Write \(\lambda^*(g)=\lambda(g^{-1})\) and \(\nu_i=(\lambda^**\lambda)^{*2^i}\), where the star between measures denotes convolution. Each is symmetric and satisfies (1). Set \(K=p^\epsilon\) for sufficiently small fixed \(\epsilon=\epsilon(\eta)>0\). We claim that whenever \(\|\nu_i\|_2^2>p^{-1-\eta/2}\), we have \(\|\nu_{i+1}\|_2\le K^{-1}\|\nu_i\|_2\) for large p. Otherwise weighted BSG produces a symmetric approximate subgroup H and a translate \(gH\) with
\[
 |H|\ll K^{O(1)}p^{1+\eta/2},\qquad |H^3|/|H|\ll K^{O(1)},\qquad
 \nu_i(gH)\gg K^{-O(1)}.
\]
The tripling bound follows immediately from covering \(H^2\) by \(K^{O(1)}\) translates. The stabilizer alternative in Rudnev–Shkredov is impossible: \(gH\) would take one x to one y, contrary to (1). The other alternatives (use their parameter \(1/2\)) give
\[
 \#\{a:(a,b)\in H\}\ll K^{O(1)}(1+|H|/p)\ll K^{O(1)}p^{\eta/2}.
\]
But (1) on the translate requires at least \(p^\eta K^{-O(1)}\) slopes. The exponents in the O's are absolute so this is impossible, proving the claim. Starting at norm at most 1 and using Young after the threshold is reached gives \(\|\nu_i\|_2^2\le p^{-1-\eta/2}\) at an index depending only on \(\eta\).

For any measure \(\sigma\), the entry from \(av\) to v is \(\sum_b \sigma(a,b)e_p(bv)\); hence \(\|\Pi(\sigma)\|_{\rm HS}^2\le p\|\sigma\|_2^2\) by extending the v-sum to zero. Now put \(\mu^*(g)=\overline{\mu(g^{-1})}\). The absolute values of \((\mu^**\mu)^{*2^i}\) are dominated pointwise by \(\nu_i\). It follows that
\[
 \|\Pi(\mu)\|_{\rm op}^{2^{i+1}}
   =\|\Pi((\mu^**\mu)^{*2^i})\|_{\rm op}\le p^{-\eta/4},
\]
as required. ∎

Both conditions are functional. A probability uniform on \((1,b)\) with an additive twist in \(\mu\) can have norm 1. A probability uniform on \((a,0)\) fixes constants. Neither one-condition version is asserted.

## 2. Product matching filters and rectangles

Use \(m=p-1,\ \Gamma=\mathbb Z/m\) and a generating character \(\chi\). Let
\[
 D_{ji}=m^{-1}\sum_{v\ne0} e_p(cv)\chi^{i-j}(v)\quad(c\ne0),\qquad
 \widehat w(z)=m^{-1}\sum_{s\in\Gamma} w(s)\chi^{-s}(z).
\]
The inverse expansion uses \(\chi^s(z)\), and \(\|w\|_W=\sum_{z\ne0}|\widehat w(z)|\). For each fixed \(0<\delta<1\) there are \(\varepsilon,\sigma>0\) depending only on \(\delta\) with the following properties.

* **Product filter.** If \(\|w\|_W\le p^\varepsilon,\ \|\widehat w\|_\infty\le p^{-\delta}\), then \(\|(w(i+j)D_{ji})\|_{\rm op}\ll_\delta p^{-\sigma}\).
* **Two independent axis filters.** If each of \(w_1,w_2\) meets the same hypotheses, then \(\|(w_1(i) w_2(j)D_{ji})\|_{\rm op}\ll_\delta p^{-\sigma}\). No scalar bound is assumed for an axis on its own.

Indeed, as a matrix in the orthonormal character basis,
\[
 (w(i+j)D_{ji})=\sum_{z\ne0}\widehat w(z)\Pi(z^2,cz).
 \tag{3}
\]
Changing variable \(u=zv\) in the matrix entry proves (3); the multiplier is \(z\), not \(z^2\). In the two-axis case the expansion is
\[
             \sum_{z,t\ne0}\widehat w_1(z)\widehat w_2(t)\Pi(zt,ct)
\]
since the character factor is \(\chi^i(z)\chi^j(t)\). If a Wiener norm is below \(p^{-\delta/4}\), use the triangle inequality with the other at most \(p^\varepsilon\). Otherwise normalize each absolute Fourier measure to be a probability of maximal atom \(\le p^{-3\delta/4}\). The product-filter curve has at most two solutions to the slope equation, and at most two to \(xz^2+cz=y\) since c is nonzero. The two-axis law has a small slope atom by conditioning on t; for \(t(zx+c)=y\) condition on t when \(x\ne0\), and use the t atom bound when \(x=0\). Thus Lemma A applies with \(\eta=\delta/2\) for large p. Restoring the norms costs \(\le p^{2\varepsilon}\). Take \(2\varepsilon<\min(\delta/4,\gamma(\delta/2)/2)\) and decrease \(\sigma\) if necessary. ∎

**Examples and limits.**

1. Take \(w\) supported on \(s_0+jd\) for \(0\le j<r\le p^{1-\delta}\), with all terms distinct, \(w(s_0+jd)=e(j\theta)\), arbitrary real \(\theta\). The transform is bounded by \(r/m\); use the proposition with \(\delta/2\). For \(M=\operatorname{ord}_\Gamma d\), the Wiener norm is the average of \(\left|\sum_{j<r}e(j(\theta-k/M))\right|\) over \(k\bmod M\). It is \(O(\log(2M))\) by the geometric sum bound and \(r\le M\), including nonunit d. In particular both a full progression of product matchings and a rectangle of two such index progressions qualify. A progression has \(E_3\ge r^5/3\) by Cauchy and at most \(3r\) three-sums; R87c alone does not save for \(r\gg\sqrt p\) in this example. A rectangle with both sides \(p^{1-\delta}\), \(\delta<1/2\), exceeds the absolute graph test of R86 too.
2. If \(|T+T|\le K|T|\), the taper
\[
 w_T(s)=|T|^{-1}\sum_{t\in T}1_{T+T}(s+t)
\]
equals 1 on T and takes values in \([0,1]\). Cauchy and Parseval give \(\|w_T\|_W\le\sqrt K,\ \|\widehat w_T\|_\infty\le |T+T|/m\). Thus small doubling can be used with a **collar** on \((T+T-T)\setminus T\) if \(\sqrt K\le p^\varepsilon,\ |T+T|/m\le p^{-\delta}\). This proves smallness of the tapered signed sum only. Smallness on T alone is not a consequence.
3. Neither a lossless partition into \(p^\delta\) such bands nor arbitrary independent signs within a band follow. The full mask \(w=1\) has a unit Fourier atom and D is unitary. One independent axis alone can project onto a single nonempty row with norm 1. More generally, a product mask has norm at least \((m^{-1}\sum |w|^2)^{1/2}-O(p^{-1/2}\|w\|_\infty)\) by its Hilbert–Schmidt norm divided by \(\sqrt m\): each product matching contains at most two principal Gauss entries. Thus denser signed sets of positive proportion cannot all be controlled by this operator mechanism.

## 3. Joining the low-energy and structured tests

**A sign-localization consequence.** There is an absolute \(\kappa>0\) such that the following holds for sufficiently large odd primes. Take unit vectors a,b, define
\(x_s=\Re\sum_{i+j=s} D_{ji}a_i\overline{b_j}\),
and \(S\subset\Gamma\) with \(|S|\le p^{1/2+\kappa}\). If \(\sum_{s\in S}(x_s)_+\ge p^{-\kappa}\), then there is a nonempty \(T\subset S\) of positive entries, with
\[
 |T|\ge p^{1/2-O(\kappa)},\quad |T+T|\le p^{O(\kappa)}|T|,\quad
 \sum_{s\in T+T-T}(x_s)_-\ge p^{-O(\kappa)}. \tag{4}
\]
All O constants here are absolute, independent of \(\kappa\), and the statement holds for all sufficiently small fixed \(\kappa\). The window in (4) has size at most \(p^{1/2+O(\kappa)}\). A rotation of all \(x_s\) before taking real parts is allowed.

Indeed discard entries below \(p^{-1/2-3\kappa}\), leaving positive indices U of size \(r\ge p^{1/2-2\kappa}\), since a single matching is at most \(\sqrt p/m\) by Cauchy. By R87c (1) with weight \(1_U\), \(E_3(U)\gg p^{5/2-6\kappa}\) because the other term \(r^3/p^2\le p^{-1/2+3\kappa}\) is negligible. Hence \(E_2(U)\ge E_3(U)/r^2\gg r^3 p^{-11\kappa}\). Use weighted BSG above on the symmetric probability \(\nu=(1_U+1_{-U})/(2r)\): \(\|\nu\|_2\le1/\sqrt r,\ \|\nu\|_2^2\ge1/(2r)\), and \(\|\nu*\nu\|_2^2\ge E_2(U)/(16r^4)\). At \(K=p^{7\kappa}\) obtain a translate of a \(p^{O(\kappa)}\)-approximate group H of size \(\le p^{O(\kappa)}r\) carrying \(\nu\)-mass \(p^{-O(\kappa)}\). Take T to be the intersection with U, negating the translate if necessary. Thus \(|T|\ge r p^{-O(\kappa)}\), and the two- and three-fold sumsets in (4) are contained in translates of 2H and 3H. Now use \(w_T\) from §2 with \(\delta=1/3\); choose \(\kappa\) sufficiently small so the Wiener norm is admissible and \(p^{-\sigma}\) is negligible compared with \(|T|p^{-1/2-3\kappa}\). Since \(0\le w_T\le1\), positive mass on T forces (4). ∎

This statement is a local **obstruction to isolating an unpaid sign**. It is not an absolute-value estimate on arbitrary high-energy labels; nor does it imply the mass of the opposite sign is larger than the entire mass on S.

## 4. Same-sample application and exact diagnostic

Take the actual rows, weights \(LP,Lf'\), shifts \(h=\pm2\), and the previous conductor, slant and graph cuts of [R87c §3](six-cycle.md). At every eligible \(p\parallel q,\ p>\exp((\log\log X)^2)\), choose one of the §2 filters with entry multipliers bounded by 1. The choices may be measurable functions of the true row and \(\beta\). Replacing by the complementary mask at every such prime costs \(O_A(XL^{-A})\) after summing the absolute values of the **complete** numerator scalar and integrating, absent the adaptive graph. For this assertion take ordinary indicators or \(0\le w\le1\) for all filters; for a single distinguished prime a complex signed filter by itself is allowed. With the earlier adaptive graph the total cost is \(o(X)\). Dividing the weights by \(L^2\) gives \(o(H)\) where \(H=\mathfrak S_2X/L^2\). The previously unpaid complement is not changed.

Indeed the earlier local order tests multiply the p-power saving by only \(p^{o(1)}\) by expansion in separated phases. One can additionally exclude the **same** R87c low-energy label set first: its intersection with a product filter has arbitrary matching weights of modulus at most one, so is covered by R87c (1). For an axis rectangle, its two factors are contractions on the row and column, so its intersection is also covered, provided the factors separately have norm at most one in the sup norm. Losing these intersections is not counted twice. Subtraction and CRT now follow the first-hit argument of R87c §3: the operator for the further complementary mask has norm \(\le 1+O(p^{-c_1})\), and for the removed part \(O(p^{-c_1})\), for fixed \(c_1>0\). The forced diagonal case at \(p\mid [s,t]\) instead costs \(8/(p-1)\) including the old divisor allowance. Summed over the eligible primes the row bound is \(\ll \ell^{O(1)}L\exp(-c_2\ell^2)\), \(\ell=\log L\); the total two-vector energy cost is \(O(XL)\). The optional graph intersection uses R86's graph bound on a subset with coefficient modulus at most 1, **once** for the combined real mask \(1-\prod_p(1-w_p)\). The factor \(e(-h\beta)\) and orientation projections work exactly as before. For an individual distinguished prime use the same reasoning with no first-hit split. Statement (4) itself is a local test before application of any nonseparated cuts; this application uses only the operator conclusions of §2.

**Finite check.** Run *py -3 -B round87/lead/window87.py* from the report root. On exactly R87a's \(X=2^{21},p=257,\beta=0\) test after all three slants and the 64-edge graph, use \(T=\{2+4j:-10\le j<10\}\bmod256\). Its 20 labels have order 128. It has \(E_3=1762004>257^{5/2}\), so R87c (4) cannot certify it. The exact power-basis check of R87c §4 gives for both signs (omitting both L factors):

|mask|support|retained edges|denominator|constant coefficient in the numerator|real diagnostic|
|---|---:|---:|---:|---:|---:|
|indicator T|20|1240|131072|−2522095200|−181383.46|
|taper \(w_T\)|58|3596|2621440|−98361712800|−102202.05|

These are nonzero test components. The small-prime row is not used to estimate an asymptotic gain. Here the aperture of §1 is the ordinary affine group, not a bound for the actual long-divisor tails, and the scalar \(R_{f'}\) needed to reach the twin-prime conclusion remains uncontrolled.
