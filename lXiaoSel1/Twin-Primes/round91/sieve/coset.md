# R91s.2 · A single coset up to 11/21, and a sub-Weyl range for the mixed chirp

**Statement and scope.** The earlier [bare lemma](../../round90/lead/bare.md) covers **arbitrary** sets just beyond size \(\sqrt p\) with an unspecified exponent. This note instead gives an **explicit** larger range for sets lying in one coset in the cyclic character indices; no lower bound on the number of primes with a convenient divisor of \(p-1\) is needed or claimed. We also bound the full, unrestricted-by-label square with one input in a larger coset. The unrestricted-input square and the signed prime remainder are open.

## 1. Prices and inputs

Write \(p\) for an odd prime, \(m=p-1,\ G=\mathbb F_p^\times,\ \Gamma=\mathbb Z/m\), choose \(\chi\) generating the characters of G, and set
\[
 g(k)=p^{-1/2}\sum_{v\in G}e_p(v)\chi^k(v),\qquad
 T=\sum_{i,j\in\Gamma}g(i-j)a_i b_j c_{Ai+Bj}.
\]
Vectors have counting norms; no conjugation is implicit. Put \(g_*=\max_{r=A,B,A+B}\gcd(r,m)\).
Fix \(0<\epsilon\le 1/36\), assume \(g_*\le p^{\epsilon/1000}\), and let \(K\le\Gamma\) have order \(n,\ H=K^\perp\le G,\ h=|H|=m/n\).

* If \(\|a\|_2,\|b\|_2,\|c\|_2\le1\) and **any one** of them is supported in a coset of K, then
\[
 \begin{array}{rl}
 |T|^2\ll p^{1/2-\epsilon/5} & (n\le p^{5/9-\epsilon}),\\[1mm]
 |T|^2\ll p^{1/2-\epsilon/16} & (n\le p^{2/3-\epsilon},\
       \|{\rm supported\ vector}\|_\infty^2\le p^{\epsilon/8}/n).
 \end{array}                                                    \tag{1}
\]
When a or b is supported this bounds the full square in [six-axes (1)](six-axes.md), including general slants. When c is supported, it instead bounds the pairing with that dual test.
* Without normalizing the vector of labels in \(\ell^2\), there is the sharper matching application
\[
 \boxed{\quad \sup_{|w|\le1_{s_0+K}}\left\|
      \left(\frac{\sqrt p}m g(i-j)\,w(Ai+Bj)\right)_{ji}\right\|_{\rm op}
       \ll p^{-\epsilon/2}\qquad (n\le p^{11/21-\epsilon}).\quad}       \tag{2}
\]
Arbitrary holes and arbitrary phases per matching are allowed, not per edge. This holds simultaneously at all nonzero additive frequencies by separate diagonal phases, and for pairs of Hilbert vectors by tensoring the matrix with the identity. One can thus take absolute values of each matching scalar separately within this coset.
* For \(\xi\) a primitive root, arbitrary integers \(k,\ell\) and \(a_0\not\equiv0\bmod p\), we have
\[
 \left|\sum_{v\bmod m} e_m(2kv^2+\ell v)e_p(a_0\xi^v)\right|
      \ll p^{3/4-\epsilon/32}\quad
        \text{if }\gcd(2k,m)\ge p^{1/3+\epsilon}.                       \tag{3}
\]
This does **not** dispose of the unit-k test in six-axes. No novelty or formalization claim is made.

The only analytic inputs below are the standard one-variable multiplicative Weil bound (for §3, both \(\mathbb F_p,\mathbb F_{p^2}\); [Lidl–Niederreiter Thm 5.41 as quoted in Appendix A, Theorem A.1](https://qmro.qmul.ac.uk/xmlui/bitstream/handle/123456789/75407/Farber%20Ample%20simplicial%20complexes%202021%20Accepted.pdf#page=29)), and the shifted subgroup multiplicative energy bound of [Macourt–Shkredov–Shparlinski, Corollary 4.1](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/568C97775299D2887007E5AC99B44726/S0008414X00055681a.pdf/multiplicative-energy-of-shifted-subgroups-and-bounds-on-exponential-sums-with-trinomials-in-finite-fields.pdf). For \(h<p^{1/2}\), [Shkredov, Theorem 6](https://arxiv.org/pdf/1504.04522#page=5) already suffices. The quadratic discriminant coordinates below are from [R90b §4](../../round90/literature/four-trace.md); the improvement specific to actual cosets uses a **second** moment rather than a maximum fibre size, and a sixth as well as fourth moment on the other side.

## 2. A fourth moment for all translates of a shifted subgroup

For \(p^{1/3}\le h\le p^{2/3}\) put
\[
 R(h)=\log(2p)(1+h^2/p),\qquad
 Q(h)=\frac1h+\frac p{h^3}
    +\min_{j=2,3}\left\{ R(h)^{1/(2j)}
       \left(\frac{p^{1/j}}{h^{1/2+3/(2j)}}+
             \left(\frac p{h^3}\right)^{1/(2j)}\right)\right\}.
\]
For every \(\tau\in\Gamma\), writing \(U\) for a coset of H and extending every character by zero at zero,
\[
 \sum_{d\in K\setminus\{0\}}\sum_{U\in G/H}
    \left|\frac1h\sum_{v\in U}\chi^d(v-1)\chi^\tau(v)\right|^4
          \ll n Q(h).                                                 \tag{4}
\]
Here the same \(\tau\) is used throughout. We may subsequently take the maximum over U separately for each d.

Expanding the fourth power before the factor \(h^{-4}\), write the four inputs as \(xz,az,z,cz\) with \(x,a,c\in H,\ z\in G\) and remove z where any input equals 1. Let \(N_*\) be the number of admissible z, and \(N_l\) count those satisfying
\[
                (xz-1)(az-1)=l(z-1)(cz-1),\qquad l\in H.
\]
The expanded moment equals
\[
 n\sum_{x,a,c,l\in H}\chi^\tau(xa/c)(N_l-N_*/m).                       \tag{5}
\]
Indeed the complete d-sum gives \(n1_H\) at the ratio, and \(nh=m\) makes the missing zero term exact. No principal-character residue is retained. Off
\[
             l=1,\quad xa=lc,\quad x=1,\quad x=c,\quad a=1,\quad a=c,
\]
the difference is \(\varepsilon_p(\Delta)+O(1/p)\), where \(\varepsilon_p\) is the quadratic character and
\[
             \Delta=(x+a-l(1+c))^2-4(xa-lc)(1-l).
\]
There are \(O(h^3)\) exceptional tuples and the polynomial vanishes identically for only \(O(h)\) tuples (\(l=1,\{x,a\}=\{1,c\}\)). Consequently at a cost \(O(n(h^3+ph+h^4/p))\) we can keep just the character of the discriminant and only the exclusions \(l\ne1,\ a\ne1\).

Write \(\Delta=x^2+2tx+b,\ t=(2l-1)a-l(1+c),\
 b=(a-l(1+c))^2+4l(1-l)c\). The weight \(\omega(t,b)\) counting the retained triples \(a,c,l\) satisfies
\[
 \sum_{t,b}\omega(t,b)\le h^3,\qquad
 \sum_{t,b}\omega(t,b)^2\ll h^3 R(h).                                  \tag{6}
\]
In fact \(b-t^2=4d'(d'+1+t)\), \(d'=(1-l)(a-1)\ne0\). There are at most two such \(d'\) for each \((t,b)\). For fixed \(a,l\) the equation for t determines c uniquely; hence the part with a given \(d'\) is at most \(r(d')=\#\{a,l:(1-l)(a-1)=d'\}\). Summing its square costs at most \(h r(d')^2\), since its first moment is \(h r(d')\). Now \(\sum_{d'\ne0}r(d')^2\le E^\times(H-1)\ll h^2 R(h)\) by Corollary 4.1 above (the sign of the first factor is harmless); this proves (6).

## 3. The pair of roots

Put
\(F(t,b)=\sum_{x\in H}\chi^\tau(x)\varepsilon_p(x^2+2tx+b)\).
For \(j=2,3\),
\[
                \sum_{t,b\in\mathbb F_p}|F(t,b)|^{2j}
                        \ll p^2 h^j+p h^{2j}.                         \tag{7}
\]
Indeed after expansion a word \((x_1,\ldots,x_{2j})\) with each multiplicity even has cost at most \(p^2\); there are \(O(h^j)\) such words. For the others write \(P(Z)=\prod_i(x_i-Z)\), which is not a square up to scalar even over the algebraic closure. The inner sum equals
\[
 \frac12\left[
       \left(\sum_{z\in\mathbb F_p}\varepsilon_p(P(z))\right)^2
        +\sum_{z\in\mathbb F_{p^2}}\varepsilon_{p^2}(P(z))\right].      \tag{8}
\]
Indeed each monic quadratic \(X^2+2tX+b\) with distinct rational roots is counted twice in the ordered rational pair sum, each irreducible twice in the extension via conjugate roots (\(\varepsilon_{p^2}=\varepsilon_p\circ{\rm Norm}\)), and each repeated-root polynomial once in each. This also holds at zeros. The one-variable Weil bound is \(O(\sqrt p)\) and \(O(p)\), respectively, proving (7). For \(j=2\), the elementary four-line argument in R90b §4 works instead.

The absolute sum after grouping the remaining term of (5), divided by n, is bounded by
\[
 \sum\omega|F|
 \le\|\omega\|_1^{1-1/j}\|\omega\|_2^{1/j}\|F\|_{2j}
 \ll h^{3-3/(2j)} R(h)^{1/(2j)}
                  \big(p^{1/j}h^{1/2}+p^{1/(2j)}h\big).
\]
Restoring the exceptional price and dividing by \(h^4\) proves (4).

## 4. The operator interface, including the label axis and nonunit slopes

Let \(P_u\) be projection onto a coset \(u+K\) in character indices. For \(0\ne d\in K\) define
\[
 M_d(j,i)=p^{-1/2}g(i-j)\overline{g(i-j+d)},\qquad
 L_d(u,v)=\|P_vM_dP_u\|_{\rm op}.
\]
Then uniformly in each fixed pair of cosets
\[
                   \sum_{d\in K\setminus\{0\}} L_d(u,v)^4\ll nQ(h).   \tag{9}
\]
Indeed under the unitary map \((m^{-1/2}\chi^i(z))_{z,i}\), \(M_d\) is multiplication by \((m/p)g(-d)\chi^d(z-1)\), by taking the ratio in the two Gauss sums. The space of each \(P_u\) is spanned by the orthonormal family \(h^{-1/2}1_U(z)\chi^u(z)\), \(U\in G/H\). Thus the block has diagonal entries given by the averages in (4) with \(\tau=u-v\), times a scalar of modulus at most one. This proves (9) without choosing a maximizing U in advance.

Suppose f is **one** of the three inputs, supported on a coset of K, and all inputs have norm at most 1. For \(p^{1/3}\le h\le p^{2/3}\) we have
\[
 \boxed{\ |T|^2\ll g_*^6
       \left[1+\sqrt p\,\big(\|f\|_\infty^2\, nQ(h)\big)^{1/4}\right].\ } \tag{10}
\]
First reduce to a single coset per vector. If f=a, partition b into cosets; each maps into a single c-coset for the fixed a-coset, with at most \(g_*\) preimages on the quotient. Cauchy costs at most \(g_*^{1/2}\) on \(|T|\) upon normalizing the b and c parts separately. The case f=b is symmetric. If f=c, the compatible a,b coset pairs form a graph of maximum degree \(g_*\) on both sides, so the corresponding cost is at most \(g_*\). In each case the supported vector f is left untouched. In the following local proof let a,b,c have cosets \(u,v,w\), respectively.

For a vector y write \(Y_d=\|y_i\overline{y_{i+d}}\|_{\ell^2(i)}\), using \(U_d,V_d,W_d\) for the norms of a,b,c. Then \(\sum Y_d^2\le1,\ \sum Y_d^4\le\|y\|_\infty^2\). Suppose f=a. Bound by Cauchy in the labels, expand the full square on a,b, and use increments \(d,e\in K\), \(Ad+Be=0\). Those with \(d=e\) cost at most \(g_*\), by Cauchy on each of the two vectors for each allowed shift. The rest cost at most
\[
 \sqrt p\sum_{d,e} U_d V_e L_{d-e}(u,v)
 \ll \sqrt p\,g_*\big(\|a\|_\infty^2\, nQ(h)\big)^{1/4}.
\]
Here each d, e or \(d-e\) occurs at most \(g_*\) times, since \((A+B)d=B(d-e)\); use Hölder \(4,2,4\) and (9). Switching the first two exponents covers f=b.

For f=c take Cauchy in j instead, extending its square sum to **all** j. After expansion the a-increment \(d\in K\) gives the c-increment \(Ad\). The zero increment costs at most \(g_*\) as \(Ai+Bj\) has at most that many j-lifts. For \(d\ne0\), ignoring for a moment the factor \(\sqrt p\), the scalar is
\[
 \sum_{i,j} M_d(j,i)\,a_i\overline{a_{i+d}}\,
                     c_{Ai+Bj}\overline{c_{Ai+Bj+Ad}}.
\]
Set \(b_0=\gcd(B,m)\). For \(0\le r<b_0\) parametrize
\[
 i=r+Bz,\quad j=r+s-Az,\quad Ai+Bj=(A+B)r+Bs,\quad
                        i-j=(A+B)z-s .
\]
Sum over all z,s and average over r: each pair \(i,j\) has exactly \(b_0\) representations in the unaveraged sum. Only \(\le g_*\) cosets each of z and s are relevant, by the two input supports for a,c. Fix r and both cosets; **none depends on d**. Push z onto \((A+B)z\), summing its coefficients there. Its norm is \(\le g_* U_d\) by Cauchy on the fibres and the multiplicity of \(r+Bz\); the s-vector has norm \(\le g_*^{1/2}W_{Ad}\). These are supported in two fixed cosets \(u',v'\), so the term on these cosets costs at most \(g_*^{3/2} U_d W_{Ad}L_d(u',v')\). By Hölder \(2,4,4\) the d-sum without \(g_*^{3/2}\) costs
\[
               \ll (g_*\|c\|_\infty^2 nQ(h))^{1/4}.
\]
The coset pairs, the normalized r-average and the original quotient graph thus cost at most \(g_*^{2+3/2+1/4+2}\le g_*^6\) in the square. This proves (10). The same proof covers Hilbert vectors on the two unmarked axes by the fixed-matrix tensor observation whenever the marked axis is scalar.

## 5. Exponents and applications

For any fixed-coordinate slice of T, Cauchy gives modulus \(\le g_*\) (for a fixed label the defining graph has degree \(\le g_*\) on each side). So for \(n<p^{1/3}\) the trivial \(|T|\le g_*\sqrt n\) suffices in (1). The rest of (1) and (2) have \(h\le p^{2/3}\). With \(Q_*= \log(2p)\), directly from the definition:
\[
 \begin{array}{ll}
 Q(h)\ll Q_*^{1/6}(p^{1/3}/h)^{1/2},
    &p^{1/3}\le h\le\sqrt p,\\
 Q(h)\ll Q_*^{1/6}p^{-1/12}, &\sqrt p\le h\le p^{2/3}.
 \end{array}                                                       \tag{11}
\]
In the second line multiplied by \((h^2/p)^{1/6}\), both powers decrease from their values at \(\sqrt p\). For \(p^{1/3}\le n\le p^{2/3-\epsilon}\) this gives \(Q(h)\ll Q_*^{1/6}p^{-\epsilon/2}\), proving the second line of (1) from (10). For \(n\le p^{5/9-\epsilon}\) it gives \(n Q(h)\ll Q_*^{1/6}p^{1/2-3\epsilon/2}\). Truncate f above \(p^{-1/4+\epsilon/4}\) in modulus. The removed part has 1-norm at most \(p^{1/4-\epsilon/4}\) and is paid by the fixed-coordinate bound. For the rest (10) gives \(O(g_*^6 p^{1/2-\epsilon/4}Q_*^{1/24})\) on the square, yielding the first line of (1).

For (2) set \(c=w/\sqrt n\). If \(n<p^{1/3}\) use the fixed-coordinate trivial bound. For \(p^{1/3}\le n\le\sqrt p\) the \(j=2\) formula gives \(Q(h)\ll Q_*^{1/4}p^{-1/8}\) as both powers decrease for \(h\ge\sqrt p\), even including \((h^2/p)^{1/4}\); hence (10) suffices since \(1/64>\epsilon/2+3\epsilon/1000\). Otherwise write \(n=p^\alpha\). Use \(j=2\) in (4):
\[
                  Q(h)\ll Q_*^{1/4}p^{-(3-5\alpha)/4}
         \qquad (1/2<\alpha\le11/21-\epsilon).
\]
Indeed the two nonexceptional prices are \(p^{1/2}h^{-5/4}\) and \(p^{1/4}h^{-3/4}\), and the former is larger. The normalized operator therefore costs
\[
 \frac{\sqrt{np}}m\, |T|
       \ll g_*^3 Q_*^{1/32}p^{(21\alpha-11)/32}
       \ll p^{-\epsilon/2}.
\]

Finally use [six-axes (4)](six-axes.md) with product slant, \(\chi(\xi)=e_m(1)\), frequency \(a_0\), and the transformed vectors there multiplied by the extra phases \(e_m(\ell r)\) on the first and \(e_m(-\ell u)\) on the third. They add \(\ell(u+s)\) to the phase and give precisely the sum of (3) divided by \(\sqrt p\). The first inverse-transformed vector is supported in a coset of order \(n=m/\gcd(2k,m)\) and has constant magnitude \(1/\sqrt n\) on it: translate the Fourier sum by n to force its frequency modulo \(m/n\), and use the elementary quadratic Gauss bound in six-axes and Parseval. The second line of (1) applies, proving (3).

The allowable coset in (2) can vary measurably with the local table. The original [R90 §2 first-hit integration](../../round90/lead/bare.md) works with this one larger coset and these gcd hypotheses by the same \(p^{-c}\) allowance. There is no claim of an arbitrary support of that larger size, multiple arbitrary simultaneous masks, or a bound on the dense remainder.
