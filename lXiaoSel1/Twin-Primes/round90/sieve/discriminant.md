# R90s · A discriminant sixth moment on two localized axes

**Paper candidate.** All norms use counting measure. We prove a new input to [R89a](../../round89/lead/derivative.md), with the projective incidence lemma (M) specified below. No computation of a prime-pair main term, priority claim or formal verification is intended.

## 1. Interface and quantitative convention

Let \(p\) be a large odd prime, \(m=p-1,\ G=\mathbb F_p^\times,\ \Gamma=\mathbb Z/m\), \(\chi\) generate the multiplicative characters, \(g(i)=p^{-1/2}\sum_{x\in G}\chi^i(x)e_p(x)\). For \(h\in\Gamma\setminus\{0\}\) set
\[
 M_h{}_{ji}=p^{-1/2}g(i-j)\overline{g(i-j+h)}.
\]
**Localized moment.** There exist absolute \(\epsilon,\delta>0\) such that if
\(p^{1/2-\epsilon}\le |I|\le |I-I|\le p^{1/2+\epsilon}\)
and likewise for \(J\) in \(\Gamma\), then
\[
 \boxed{\displaystyle\sum_{h\ne0}\|1_J M_h1_I\|_{S_6}^6\le p^{1/2-\delta}.}        \tag{1}
\]
Here \(S_6\) is the Schatten norm and the indicators in this formula are diagonal projections. The **constant** test in the derivative is deliberate. The two projections, not a third positive mask within this trace, secure the necessary small coefficients.

We use the following projective estimate, uniform in \(M\in{\rm PGL}_2(\mathbb F_p)\) not preserving the unordered pair \(\{0,\infty\}\):
\[
 |Y|,|YY|,|Z|,|ZZ|\le p^{1/2+o(1)}
 \quad\Longrightarrow\quad
 |\{y\in Y:M(y)\in Z\}|\le p^{1/2-\sigma},\qquad Y,Z\subset G.       \tag{M}
\]
Here \(\sigma>0\) is absolute; any sufficiently large prime along such a sequence suffices. The one-zero-entry case reduces by inversion(s) to an affine map with nonzero translation. The general case uses growth in \({\rm SL}_2\); see [R90a §1 (2), §§2–4](../literature/mobius.md) with \(\eta=1/3\). If either set is smaller than \(p^{1/2-\epsilon'}\) use cardinality; otherwise take \(\epsilon'\) sufficiently small there. We also use [Tao, 254B Notes 4, Lemma 1](https://terrytao.wordpress.com/2012/01/13/254b-notes-4-the-bourgain-gamburd-expansion-machine/), specifically its symmetric probability formulation with polynomial losses.

Argue by contradiction: failure of (1) gives arbitrarily large primes along a sequence with \(\epsilon,\delta\to0\) and left side \(\ge p^{1/2-o(1)}\). All soft powers below are along that sequence. The polynomial losses in the two concentration decompositions are uniform, including over repeated removals. We need not approximate any absolute exponent from a numerical experiment.

## 2. A closed trace and the missing character

Set \(u(i)=|I|^{-1}\sum_{r\in I}1_{I-I}(i-r)\), and define \(v\) using \(J\). These tapers lie in \([0,1]\), equal one on the designated axes. For \(\widehat u(z)=m^{-1}\sum_i u(i)\chi^{-i}(z)\), Cauchy–Parseval gives
\(\|\widehat u\|_1\le\sqrt{|I-I|/|I|}\), \(\|\widehat u\|_\infty\le |I-I|/m\).
The same bounds up to \(p^{o(1)}\) apply to transforms of \(u^2,v^2\) by convolution. Write
\[
             J_* = p^{o(1)},\qquad \alpha=p^{-1/2+o(1)}
\]
for simultaneous upper bounds on their 1- and infinity-norms. Compression is contractive, so it suffices to bound the sum of the sixth powers for \(vM_hu\).

In the orthonormal basis \(m^{-1/2}\chi^i\) of \(\ell^2(G)\), the matrix \(M_h\) represents multiplication by
\((m/p)g(-h)\chi^h(t-1)\) as follows by dividing the Gauss variables; the character at zero is set to zero. The common scalar has modulus \(m/p\) for \(h\ne0\). The diagonal axis \(u^2\) becomes the matrix with entry at row \(r\), column \(s\) equal to \(\widehat{u^2}(s/r)\). Thus by cyclicity of trace, after dividing by \((m/p)^6\), our sixth moment is
\[
 \sum_{\mathbf y\in G^6}\prod_{i=1}^6 w_i(y_{i+1}/y_i)
 \sum_{h\ne0}\prod_{i=1}^6\chi^{(-1)^i h}(y_i-1),                    \tag{2}
\]
where \(y_7=y_1\), \(w_i=\widehat{v^2}\) at odd i and \(\widehat{u^2}\) at even i. The signs of h may be simultaneously reversed.

Write \(\mathbf y=(x,a,y,w,z,b)\), with \(w\) now a field variable, and define
\[
 A(t)=(t-a)(t-b)(t-w),\qquad B(t)=(t-x)(t-y)(t-z).
\]
The outer weight in (2) is invariant under \(\mathbf y\mapsto t^{-1}\mathbf y\) for every \(t\in G\). Average this change and sum over h first. The inner factor in (2) is thereby replaced **inside the outer sum** by
\[
 \#\{t\in G:A(t)=B(t)\ne0\} - 1 + |\{y_1,\ldots,y_6\}|/m.          \tag{3}
\]
Discarding the subtraction of the trivial character would invalidate the argument.

Put \(\eta\) for the quadratic character (zero at zero), \(\Delta\) for the discriminant in t of \(A-B\), of degree at most two. If the six entries are distinct, the quadratic coefficient and constant are nonzero, then (3) equals \(\eta(\Delta)+O(1/p)\). Omitted and restored terms cost only \(p^{o(1)}\), as follows.

* The total absolute cycle weight is at most \(mJ_*^5\alpha\) by cutting one edge. A repeated entry, or any equality \(y_i=-y_j\), costs at most \(mJ_*^4\alpha^2\): identify the two vertices up to sign, pay a spanning tree of the resulting connected graph in \(J_*\), and the other edges in \(\alpha\).
* For the vanishing of the quadratic coefficient or the constant, fix five consecutive vertices and solve a sum or product relation for the last one. The same bound follows. As long as \(A\not\equiv B\), (3) is bounded absolutely.
* If \(A\equiv B\), (3) can cost \(O(p)\), but a pairing identifies the even and odd vertices, leaving at most three vertices. A tree again gives \(O(pmJ_*^2\alpha^4)=p^{o(1)}\), with either the three even vertices free or further coincidences ignored.

Consequently a counterexample forces a sum with absolute value \(\ge p^{1/2-o(1)}\), outer weights as in (2), inner factor \(\eta(\Delta)\), restricted only by **distinct** \(a,b,y,w,z\) and \(a\ne-b\). In particular x is fully free.

## 3. Isolating two structure-bearing variables

For each fixed admissible a,b put
\[
 f(x)=w_6(x/b)w_1(a/x),\qquad
 W(y,w,z)=w_2(y/a)w_3(w/y)w_4(z/w)w_5(b/z).
\]
Write \(F=\sum|f|\), \(R=\sum|W|\), allowing **all** triples in R. Uniformly \(F\le \alpha J_*\), \(R\le\alpha J_*^3\), and summing over the endpoints gives \(\sum_{a,b}F\le mJ_*^2,\ \sum_{a,b}R\le mJ_*^4\). Denote the signed inner sum for these fixed endpoints by \(T_{ab}\). We have \(|T_{ab}|\le FR\). Since \(\sum |T_{ab}|\ge p^{1/2-o(1)}\), there is some pair with
\[
                     |T_{ab}|\ge p^{-1-o(1)}.                       \tag{4}
\]
Indeed Cauchy gives \(\sum |T_{ab}|^{1/2}\le p^{1+o(1)}\); divide to bound the maximum square root from below.

For this pair we restrict the two exterior edges of W to multiplicatively structured pieces. Here are details to avoid imposing an unsupported structural claim on a Fourier transform. Let \(l_i=|w_i|\). A restriction \(l\) of \(l_2\) has absolute path mass
\((l*l_3*l_4*l_5)(b/a)\) for counting convolution on G. While this mass is at least \(\tau=|T_{ab}|/(10F)\ge p^{-1/2-o(1)}\), Cauchy and Young imply
\[
 \|l*l_3\|_2\ge p^{-1/4-o(1)},\qquad
 \|l*l\|_2\ge p^{-1/4-o(1)}.
\]
For the first, \(\|l_4*l_5\|_2\le J_* \sqrt{J_*\alpha}\); for the second apply Cauchy in Fourier space, \(\|l*l_3\|_2^2\le\|l*l\|_2\|l_3*l_3\|_2\), and use the same upper bound for the last factor. Young gives \(\|l\|_1\ge p^{-o(1)}\). Thus the symmetric probability \(\nu=(l+\widetilde l)/(2\|l\|_1)\) has \(\|\nu*\nu\|_2\ge p^{-1/4-o(1)}\) by positivity, \(\|\nu\|_2\le p^{-1/4+o(1)}\) by the supremum. Weighted BSG with \(K=2\|\nu\|_2/\|\nu*\nu\|_2\) extracts a translate (invert if necessary) of an approximate subgroup of size \(\le p^{1/2+o(1)}\), doubling \(\le p^{o(1)}\), carrying l-mass \(\ge p^{-o(1)}\).

Start with \(l=l_2\), remove the extracted support and repeat on the remainder. There are at most \(p^{o(1)}\) steps since the displayed lower bound on mass depends only polynomially on the original norm and threshold bounds. Repeat independently for \(l_5\) with the other original factors: the convolution group is abelian. Combined omitted terms cost at most \(2\tau F\) in (4), even with the distinctness constraints. Select one surviving pair of pieces by triangle inequality. We retain a lower bound \(p^{-1-o(1)}\), but now \(y\in Y,z\in Z\) with
\[
                   |Y|,|Z|,|YY|,|ZZ|\le p^{1/2+o(1)}.               \tag{5}
\]
Indeed y is an a-dilate of one piece, z a b-dilate of an inverted piece. No structure is needed on w or x.

## 4. Fibres of the discriminant

For the fixed a,b and each permitted \(y,w,z\), let
\[
 R_0(t)=t-\frac{(t-a)(t-b)(t-w)}{(t-y)(t-z)}.
\]
It is bounded at infinity and has simple poles precisely at y and z; it fixes \(a,b,w\). In the coordinate \(s=(t-y)/(t-z)\),
\[
                   R_0(t)=P s+C+Q/s,\qquad P Q\ne0 .
\]
Since \(A-B=(t-y)(t-z)(x-R_0(t))\), taking the discriminant of this quadratic (or transforming the binary quadratic in \(t-y,t-z\)) gives
\[
         \Delta=(y-z)^2((x-C)^2-4P Q)=(y-z)^2(x^2+u'x+v').        \tag{6}
\]
In particular \((u',v')\) specifies \(C,PQ\). For every fixed such pair there are **at most \(4p^{1/2-\sigma}\)** admissible triples in the restricted support of §3:

* The two numbers \(T_a=P(a-y)/(a-z)\), \(T_b=P(b-y)/(b-z)\) are nonzero and satisfy \(T_i^2+(C-i)T_i+PQ=0\) for \(i=a,b\). Choose these two roots in at most four ways. For fixed choices,
\[
       c=T_a/T_b=\frac{(a-y)(b-z)}{(a-z)(b-y)}\ne0,1.
\]
Writing \(L(r)=(a-r)/(b-r)\), this forces \(z=L^{-1}(c^{-1}L(y))\).
* This nonidentity projective map fixes a,b. It cannot be a dilation, since a is finite nonzero, and it cannot be \(d/r\), since \(a^2\ne b^2\). Apply (M), (5). Each surviving y specifies z, then P by \(T_a\), Q by their product, and finally w by the identity for \(R_0\) with a,b fixed. This last uniqueness concerns the entire rational function, not a choice of one of its fixed points.

Thus the sum \(\lambda(u',v')\) of the absolute values of W on each retained fibre satisfies
\[
       \|\lambda\|_\infty \le 4\alpha^4 p^{1/2-\sigma}
                         \le p^{-3/2-\sigma+o(1)},\qquad
       \|\lambda\|_1\le R\le p^{-1/2+o(1)}.                         \tag{7}
\]

## 5. Completion in two parameters

Put \(H(u',v')=\sum_{x\in G} f(x)\eta(x^2+u'x+v')\). The complete fourth moment satisfies
\[
 \sum_{u',v'\in\mathbb F_p}|H(u',v')|^4
 \ll p^2\|f\|_2^4+p\|f\|_1^4\le p^{-1+o(1)}.                       \tag{8}
\]
Indeed after expansion use \(p^2\) for tuples of even multiplicities, at most three pairings. For exactly two odd multiplicities the two distinct linear forms in \(u',v'\) are independent, so their quadratic-character product sums to zero, with deletion of at most one additional zero line costing \(\le p\). For four distinct x, homogenize the four affine lines. Every three are independent by Vandermonde. Because the product has degree four its character is projectively invariant. Transform the lines into the coordinate lines and the line \(X+Y+Z=0\), up to nonzero constants, and pay at most \(p+1\) for the old infinity line. On \(Z=1\) the sum is \(\sum_{X,Y}\eta(XY(X+Y+1))\), and on \(Z=0\) it vanishes. Summing first over X and using \(\sum_X\eta(X(X+d))=-1\) for \(d\ne0\), \(p-1\) for \(d=0\), gives \(O(p)\). The former identity follows by replacing \(1+d/X\) by a free variable other than 1. The last inequality of (8) uses \(\|f\|_\infty\le\alpha^2\) and \(F\le\alpha J_*\).

By (6)–(8) the absolute value of the surviving sum in §3 is at most
\[
       \sum \lambda\,|H|\le\|\lambda\|_\infty^{1/4}
              \|\lambda\|_1^{3/4}\|H\|_4\le p^{-1-\sigma/4+o(1)} .
\]
This contradicts its \(p^{-1-o(1)}\) lower bound, proving (1). The completion in (8) is over a whole affine plane **after** applying the fibre bound to the absolute weights. Nothing assumes cancellation on an arbitrary incomplete set of parameters.

## 6. Consequence for the original product matching, with no rectangle exception

There are absolute \(\kappa_0,\gamma>0\) such that for all sufficiently large p,
\[
 \sup_{|S|\le p^{1/2+\kappa_0}}\quad
 \sup_{|\omega|\le 1_S}
 \left\|\left(\frac{\sqrt p}{m}\,g(i-j)\omega(i+j)\right)_{ji}\right\|_{\rm op}
       \le p^{-\gamma}.                                             \tag{9}
\]
The input beyond §1 is [R89a Proposition A](../../round89/lead/derivative.md). Indeed, if false there is a sequence \(p\to\infty,\ \kappa\downarrow0\) with norm \(\ge p^{-\kappa/2}\), \(|S|\le p^{1/2+\kappa}\), p as large depending on \(\kappa\) as required there. The portions outside \(V\times U\) cost at most \(2p^{-\kappa}\), negligible on this sequence. Choose a pair of constituent pieces I,J losing at most \(p^{O(\kappa)}\). There are vectors a,b supported on them, of norm one, such that, with \(x_s=\sum_{i+j=s}g(i-j)a_i\bar b_j\),
\[
              \Lambda=(\sqrt p/m)\sum_{s\in S}|x_s|\ge p^{-o(1)}.
\]
Remove the coordinates of a for which \(|a_i|^2>p^{-1/2+\delta/2}\). There are at most \(p^{1/2-\delta/2}\) such coordinates, so for any matching phases the removed columns have squared Hilbert–Schmidt norm \(O(p^{-\delta/2+o(1)})\). Retain the same lower bound without renormalizing a. Cauchy on S then gives \(\sum_{s\in\Gamma}|x_s|^2\ge p^{1/2-o(1)}\).

For the reverse bound use [R89a (8)](../../round89/lead/derivative.md) with **\(W=1\)**, i.e. discard S only on this nonnegative square. Let \(A_d^2=\sum_i |a_i|^2|a_{i+d}|^2\); use \(B_d^2\) analogously on b with increment \(-d\). Then \(\sum A_d^3\le\max A_d\le p^{-1/4+\delta/4}\). Hölder with exponents 3,2,6 and (1) give
\[
 \sum_s|x_s|^2\le 2+\sqrt p\left(\sum A_d^3\right)^{1/3}
       \left(\sum B_d^2\right)^{1/2}
       \left(2\sum_{h\ne0}\|1_JM_h1_I\|_{S_6}^6\right)^{1/6}
 \ll 1+p^{1/2-\delta/12}.
\]
The factor 2 is the multiplicity in \(h=2d\); the two zero shifts were charged separately. This contradiction proves (9). A common nonzero additive frequency just conjugates by diagonal unitaries. The phases are per matching, not per edge. The estimate applies to the **bare** mask, without forcing a whole rectangle into the deletion. It says nothing by itself about the sign or archimedean size of what remains.
