# R91s.3 · Shifted spectral energy without extraction: 11/21 for small sumsets, explicit bare exponents

This paper estimate does **not** assume the large spectrum is a multiplicative subgroup, or even that it has small doubling. The extra device is to smooth two entries of a spectrum **jointly**, converting a shifted multiplicative energy into weighted collinear triples. In particular it upgrades [the coset prices](coset.md) from subgroups to sets of small doubling. The analytic input to this upgrade is [M. Lewko, *A Szemerédi–Trotter Theorem in Arbitrary Fields*, arXiv:2609.27023v3, Theorem 1 (4), p.2](https://arxiv.org/pdf/2609.27023v3#page=2), used as stated; the cited preprint has not been independently rebuilt here. We keep a separate paper result using the earlier Katz/Xi low-energy estimate. Neither estimates all the remaining dense terms in the twin-prime criterion.

## 1. Statement

Use \(p,m,G,\Gamma,g,A,B,g_*,T\) and counting norms as in [coset §1](coset.md). For nonempty \(S\subseteq\Gamma\) write \(n=|S|\), \(D=\max(2,g_*,|S-S|/n)\). Put
\[
 \mathcal B(S)=\sup_{|w|\le 1_S}
     \left\|\left(\tfrac{\sqrt p}m g(i-j)w(Ai+Bj)\right)_{ji}\right\|_{\rm op}.
\]
For \(p^{1/3}\le n\le p^{2/3}\), put \(h=p/n\), **not** required to be an integer. Use the function \(Q(h)\) of coset §2 (a formula in real h). The quantitative statements are
\[
 \begin{split}
 |T|^2&\ll D^{15}\left(1+\sqrt p\,(\|f\|_\infty^2 n Q(h))^{1/4}\right),
                \qquad f\in\{a,b,c\},\quad\operatorname{supp}f\subseteq S; \tag{1}\\
 \mathcal B(S)&\ll D^{8}\log(2p)^{1/32}\,
        p^{(21\max(\alpha,1/2)-11)/32},\qquad \alpha=\log_p n.          \tag{2}
 \end{split}
\]
In (1) all three vectors have norm at most one. This retains both full-square estimates of coset (1) when D grows sufficiently slowly: e.g. \(D\le p^{\epsilon/1000},\ 0<\epsilon\le1/36\) suffices. In particular for **every subset** of such an S with \(n\le p^{11/21-\epsilon}\), (2) gives \(O(p^{-\epsilon/2})\). When \(n<p^{1/3}\) this last conclusion follows by Schur directly. A progression of that length, in any step, qualifies when the slope gcds are small; no hidden requirement on divisors of \(p-1\) remains.

There is also an explicit arbitrary-list corollary, with **no sumset hypothesis**:
\[
 \boxed{\quad \kappa=1/100000,\quad
      g_*\le p^\kappa,\quad |S|\le p^{1/2+\kappa}
                \quad\Longrightarrow\quad\mathcal B(S)\ll p^{-\kappa}.\quad} \tag{3}
\]
The numerical exponent in (3) is intentionally conservative and has no small-prime interpretation. The proof does not use the unspecified exponents in affine or projective growth. It uses [R89b (2)](../../round89/lead/slant-transfer.md) for the low three-sum energy remainder, hence [R87c (2)](../../round87/lead/six-cycle.md) on the numerical disjoint hypergeometric estimate of Katz, as stated in Xi. All these are one-slant results with arbitrary weights **per label**, not per entry. Thus each price applies to the sum of absolute individual matching totals for fixed unit-ball Hilbert vectors by scalar phase selection and tensoring with the identity.

## 2. A weighted form of collinear triples

Let \(1\le h\le p\). Suppose six arbitrary measures on \(\mathbb F_p\) are nonnegative, each of mass \(\le1\) and atoms at most \(1/h\). Take six independent draws, allowing missing mass, and pair them into three ordered plane points with any fixed pairing. The weight of **collinear triples** is
\[
                    \ll h^{-2}R(h),\qquad
        R(h)=\log(2p)(1+h^2/p).                                     \tag{4}
\]
Indeed combine the three product measures by averaging to get a plane measure P, mass at most one and atoms \(\le h^{-2}\). Each original point measure is bounded by \(3P\). P has mass at most \(1/h\) on every line by projecting one coordinate as a function of the other. Draws with two points equal cost \(O(h^{-2})\). For distinct points the first two determine the line; those lying on a line of mass \(\le 4(h^{-2}+1/p)\) have total cost of this order. For lines of larger mass use dyadic ranges \([t,2t]\). If there are L lines of mass at least t, then
\[
 tL\le3h^{-2/3}L^{2/3}+1+L/h^2+L/p .
\]
For this apply Lewko's prime-field incidence theorem to the random point set with inclusion probabilities \(h^2P(x)\), average using concavity, and divide by \(h^2\). Hence \(L\ll 1/t+1/(h^2t^3)\). Multiplication by \((2t)^3\), \(t\le1/h\) and summation prove (4).

For functions on \(\Gamma\) write \(\widehat f(x)=m^{-1}\sum_k f(k)\chi^{-k}(x)\) on G. Suppose
\[
 \nu(x)=|\widehat f(x)|,\qquad \mu(x)=|\widehat q(x)|,\qquad
                  q\text{ real},\quad q=1\ \text{on }\operatorname{supp} f+\operatorname{supp} f .
\]
Then
\[
                  \nu(x)\nu(x')\le\sum_{u\in G}
                      \mu(u)\nu(ux)\nu(ux') .                        \tag{5}
\]
Indeed insert \(q(i+j)\) into the two Fourier sums. In this display the orientation of \(\mu\) can be chosen by replacing it with \(\mu(u^{-1})\): specifically the positive-sign inverse Fourier expansion gives arguments \(x/u,x'/u\), so with the displayed definition of \(\mu\) take \(q\) real (then \(|\widehat q(u^{-1})|=|\widehat q(u)|\)). This is all that is needed. The same inequality holds for a reversed spectrum by reflecting f and q.

Let \(\nu_1,\nu_2\) be two such spectra, with real witnessing tapers as just specified. Suppose each of the four measures \(\nu_1,\nu_2,\mu_1,\mu_2\) has mass at most V and atoms \(\le V/h\). Then
\[
 \sum_d\left(\sum_{(x-1)(y-1)=d}\nu_1(x)\nu_2(y)\right)^2
                \ll V^6 h^{-2} R(h).                                 \tag{6}
\]
Apply (5) to the x pair and the y pair. After scaling the pairs by u,v, the equation becomes collinearity of
\[
                    (u,v),\quad (ux,vy'),\quad (ux',vy).
\]
For fixed u,v the coordinate changes are bijections on G. Thus we have six separate weights with no condition except this collinearity; extend by zero, divide each by V and use (4). No independent pointwise lower bound on a dual set or simultaneous shifts of a BSG piece are required.

## 3. Tapers and the weighted four-trace

Use additive sumset notation \(rS-tS\) with 0 copies meaning \(\{0\}\). Then \(|rS-tS|\le nD^{r+t}\). For reference take a nonempty \(S_0\subset S\) minimizing \(J=|S_0-S|/|S_0|\le D\). For any C, insert translates \(c+S_0\) one by one. When the already covered part of the next translate is \(c+R\), at least \(|R-S|\ge J|R|\) of its outputs are already covered. Thus \(|C+S_0-S|\le J|C+S_0|\). Iteration gives \(|S_0-rS|\le D^r|S_0|\). Finally \(|rS-tS||S_0|\le |S_0-rS||S_0-tS|\) by selecting one representation of each difference and subtracting both representatives from a common point of \(S_0\).

Call a support admissible if it lies in
\[
      \{k:b k\in u+\lambda(rS-tS)\},\qquad
      r+t\le2,\quad \gcd(b,m)\le D^2,\quad\gcd(\lambda,m)\le D.          \tag{7}
\]
Here \(bk,\lambda x\) are scalar multiplications. It has a real majorant \(0\le F\le1\), equal to 1 on the support, given by
\[
        F(k)=\frac1n\sum_{s\in S}
          1_{\lambda((r+1)S-tS)}(bk-u+\lambda s).
\]
The unpulled function has mass \(\le nD^3\) and Fourier 1-norm \(\le D^2\), the latter by Cauchy–Parseval since the probability on \(\lambda S\) has squared 2-norm at most \(D/n\). Pullback multiplies the mass by at most \(D^2\), and can only combine Fourier coefficients. The support lies in (7) with \(r+1,t+1\) in place of r,t. Apply the same construction with offset \(2u\) and \(2r+2,2t+2\) to obtain a q for (5), valid also for \(f=F^2\). It has mass \(\le nD^{11}\) and Fourier 1-norm \(\le D^5\). In particular,
\[
 f=F\text{ or }F^2:\qquad \|\widehat f\|_1\le D^4,\quad
       \|\widehat f\|_\infty\le 2D^5/h,\quad V=2D^{11}\text{ works in (6)}. \tag{8}
\]

Use three such tapers \(u_0,v_0,W\) for potentially different admissible supports. For the unmasked derivative
\(M_d(j,i)=p^{-1/2}g(i-j)\overline{g(i-j+d)}\), \(d\ne0\), write tapers also for diagonal operators. We claim
\[
              \sum_{d\ne0}W(d)\|v_0 M_d u_0\|_{S_4}^4
                             \ll D^{36} n Q(h).                         \tag{9}
\]
Here \(S_4\) is the counting Schatten norm. Write \(U=\widehat{u_0^2},\ V_1=\widehat{v_0^2},\ C(l)=\widehat W(1/l)\). By [R90b (3)](../../round90/literature/four-trace.md), using character diagonalization and subtracting the zero d, the left member is
\[
 (m/p)^4\sum_{x,a,c,l\in G} U(1/x)V_1(a)U(c/a)V_1(x/c) C(l)(m N_l-N_*). \tag{10}
\]
The z-counts \(N_l,N_*\) are exactly as in [coset §2](coset.md) for these four inputs. We give the losses to make the power in (3) checkable. The coefficient absolute mass is \(O(D^{21}/h)\): use \(V_1(x/c)\) in sup norm and sum freely on \(x,a,c/a,l\). On \(l=1, xa=lc, x=1, x=c, a=1\) or \(a=c\), at least one free variable is fixed, so \(O(D^{22}/h^2)\) suffices. On the identity \(l=1,\{x,a\}=\{1,c\}\) only one is free, at cost \(O(D^{24}/h^4)\). Thus exactly as for the coset,
\[
 O\left(D^{24}(1/h+p/h^2+p^2/h^4)\right)
\]
pays for replacing the bracket by \(m\varepsilon_p(x^2+2tx+b')\), retaining only \(a,l\ne1\), with \(t,b'\) the parameters in coset §2.

Expand \(V_1(x/c)\) into separated characters at total cost \(O(D^5/h)\). Let \(\omega(t,b')\) be the pushforward of \(|V_1(a)U(c/a)C(l)|\) on the retained triples. Its mass is \(\le D^{12}\). For fixed \(t,b'\), \(d'=(1-l)(a-1)\) has at most two values. With \(d'\) fixed put \(r_{d'}=\sum |V_1(a)C(l)|\) over its representations. The corresponding partial weight at any point is at most \(2D^5 r_{d'}/h\) since c is then determined, and its total mass at most \(D^4r_{d'}\). By (6) applied to the two spectra (the sign in \(1-l\) is harmless),
\[
           \sum_{t,b'}\omega^2\ll (D^9/h)\sum_{d'}r_{d'}^2
                                \ll D^{75}h^{-3}R(h).
\]
For a fixed character from the expansion the x-sum is
\(F_j(t,b')=\sum_x U(1/x)\chi^j(x)\varepsilon_p(x^2+2tx+b')\).
The word argument of coset (7)–(8) with \(s=2,3\) gives
\[
              \sum|F_j|^{2s}\ll_s
              p^2\|U\|_2^{2s}+p\|U\|_1^{2s}
                      \ll D^{9s}(p^2/h^s+p).
\]
Combine this with \(\sum\omega|F_j|\le\|\omega\|_1^{1-1/s}\|\omega\|_2^{1/s}\|F_j\|_{2s}\), including the outside \(O(pD^5/h)\). The power of D is at most \(5+12(1-1/s)+75/(2s)+9/2\le35\). This yields (9) by the same two powers of h as in coset. For (2) and (3) alone only \(s=2\) is needed, so the elementary four-line calculation of R90b §4 is enough in lieu of Weil.

## 4. From tapers back to the matching sum

We use \(U_d,V_d,W_d\) for the 2-norms of the products \(a_i\overline{a_{i+d}}\), \(b_i\overline{b_{i+d}}\), \(c_i\overline{c_{i+d}}\) respectively as in coset §4; these are unrelated to the Fourier arrays in §3 above.

**f=a.** Take a maximal disjoint packing of translates \(v+AS\) in \(\Gamma\). Assign j to one v with \(Bj\in v+A(S-S)\). In the assigned block the c indices lie in \(v+A(2S-S)\). For any given c index the corresponding translates \(v+AS\) all lie inside a translate of \(A(2S-2S)\) (adding \(AS\) to \(A(S-2S)\)), and \(|AS|\ge n/D\). So multiplicity is at most \(D^5\). Cauchy over blocks after normalizing each b and c part thus costs a factor at most \(D^5\) on \(|T|^2\).

In one block, expand by a,b increments \(d,e\) with \(Ad+Be=0\), after Cauchy on the labels as in coset §4. The exceptional \(d=e\) cost \(\le D\). For \(d-e\ne0\) apply Hölder \(4,2,4\) exactly as there, using (9) with the three supports
\[
           i\in S,\quad Bj\in v+A(S-S),\quad
                       B(d-e)\in(A+B)(S-S)
\]
(all satisfy (7)). Indeed d belongs to \(S-S\) and \(B(d-e)=(A+B)d\); each d, e or \(d-e\) has multiplicity at most D. The price is
\[
   \ll \sqrt p\, D ( \|a\|_\infty^2 D^{36}nQ(h))^{1/4}.
\]
Together with the block cost this is (1). For f=b exchange axes; reverse Gauss indices by negating both coordinates and reflecting the support sets if needed.

**f=c.** Pack disjoint translates \(v+S\), assigning i to one v with \(Ai\in v+S-S\). Only j with \(Bj\in-v+2S-S\) are relevant. For fixed j the corresponding translates \(v+S\) lie inside a translate of \(3S-S\), so the squared block loss is at most \(D^4\). Within one block take Cauchy in j, extending the square to all j. The zero increment of i costs at most D. For the other increments d, use exactly the change
\[
 i=r+Bz,\qquad j=r+s-Az,\qquad k=(A+B)z,
                  \qquad 0\le r<\gcd(B,m)
\]
of coset §4. The total is an average over r. For each fixed r take the three supports
\[
 ABk\in(A+B)(v-Ar+S-S),\qquad Bs\in S-(A+B)r,\qquad Ad\in S-S .
\]
These satisfy (7) since \(\gcd(AB,m)\le D^2\). For fixed d the two coefficient norms after pushing forward are bounded by \(D U_d\) and \(D^{1/2}W_{Ad}\). Thus Hölder \(2,4,4\) and (9) give
\[
      \ll \sqrt p\,D^{3/2}(D\|c\|_\infty^2 D^{36} nQ(h))^{1/4}.
\]
After inclusion of the block cost the D exponent is \(4+3/2+1/4+9<15\), proving (1).

To get (2) put \(c=w/\sqrt n\) and use \(s=2\) in Q. For \(h\ge \sqrt p\) one has \(Q\ll p^{-1/8}\log(2p)^{1/4}\); for \(h\le\sqrt p\), \(Q\ll p^{(5\alpha-3)/4}\log(2p)^{1/4}\). The outside factor on \(|T|\) is \(\sqrt{pn}/m\); the exponent is exactly the one stated above if \(\alpha\ge1/2\) and at most \(-1/64\) otherwise. The full-square consequences follow as in coset §5: take \(s=3\), so \(nQ(h)\ll p^{1/2-3\epsilon/2}\log(2p)^{1/6}\) for \(n\le p^{5/9-\epsilon}\) and \(Q(h)\ll p^{-\epsilon/2}\log(2p)^{1/6}\) for \(n\le p^{2/3-\epsilon}\). In the first case first discard entries above \(p^{-1/4+\epsilon/4}\), at cost \(\le g_* p^{1/4-\epsilon/4}\) on \(|T|\). In the second case use the amplitude condition of coset (1).

## 5. A numerical exponent even without the doubling condition

This is a separate corollary. Write \(E_j(B)\) for the number of pairs of ordered j-tuples in B having equal sums. For a current list B of size r, [R89b (2)](../../round89/lead/slant-transfer.md) gives
\[
       \mathcal B(B)^6\ll g_*^5(r^3/p^2+E_3(B)/p^{5/2}).
\]
Assume \(r\le p^{1/2+\kappa},\ g_*\le p^\kappa\) with \(\kappa=1/100000\). Stop when \(E_3(B)\le p^{5/2-11\kappa}\); this costs \(O(p^{-\kappa})\) on the operator norm. Otherwise \(E_2(B)\ge E_3(B)/r^2>r^3/K_0\) with \(K_0=p^{16\kappa}\).

Here are explicit extraction losses. Join two copies of B when their difference has at least \(r/(2K_0)\) representations; there are at most \(2K_0r\) such differences and at least \(r^2/(2K_0)\) edges, by the energy inequality. For a uniform right vertex let U be its left neighbors. Call an ordered left pair bad when it has fewer than \(r/(100K_0^2)\) common neighbors. Then
\[
        \mathbb E(|U|^2-16\#\{\text{bad pairs in }U\})
                   \ge .09\,r^2/K_0^2 .
\]
Take such a U and retain in F those with \(\le |U|/4\) bad partners there. Then \(|F|\ge 3|U|/4\gg r/K_0\). For every \(x,y\in F\), at least half U are good partners for both. This yields \(\gg r^3/K_0^5\) walks of length four between x and y. The ordered four edge differences determine the walk given x and determine \(x-y\) without x, so, taking one pair for each value of the latter,
\[
               |F-F|\ll K_0^9 r,\qquad |F-F|/|F|\ll K_0^{10}.
\]
Delete F and repeat; the number of pieces is \(O(K_0\log p)\). Each has size at least \(p^{1/3}\) for large p since \(r^5\ge E_3(B)>p^{5/2-11\kappa}\). Apply (2) on the pieces, not on a pre-masked table. Their operator costs sum to
\[
 \ll \log(2p)^{33/32}p^{(16+8\cdot160+21/32)\kappa-1/64}
                    \ll p^{-\kappa}.
\]
This proves (3). No data-dependent partition is needed after taking the supremum over phases. The estimates may be substituted for [R90 §2](../../round90/lead/bare.md) under the same one-slant-per-prime conditions there; choosing the stated support type is a sufficient condition for a deletion, **not** a demonstration that all relevant characters meet one.
