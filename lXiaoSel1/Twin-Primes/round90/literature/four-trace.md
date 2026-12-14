# R90b · Four-trace estimate with three independent windows

**Target.** This is a local estimate for the *bare* exceptional rectangles of [R89a](../../round89/lead/derivative.md) and [R89b](../../round89/lead/slant-transfer.md). It does not estimate an arbitrary dense collection of matchings or the twin-prime correlation itself. The input [R90a (2)](mobius.md) on a single Möbius intersection, derived from Helfgott growth and weighted BSG, is used exactly once per type of spectral fibre.

## 1. One averaged inequality

Let \(p\) be an odd prime, \(m=p-1,\ \Gamma=\mathbb Z/m\), \(G=\mathbb F_p^\times\), \(\chi\) a generator of its character group; extend all characters by zero at zero. Write
\[
 g(k)=p^{-1/2}\sum_{x\ne0}e_p(x)\chi^k(x),\qquad
 (M_h)_{ji}=p^{-1/2}g(i-j)\overline{g(i-j+h)},\quad h\ne0.
\]
Thus \(M_h=M_h(1)\) in R89a, not the operator with a further weight on the matching labels. A nonzero additive frequency instead of 1 changes \(M_h\) only by a phase. For functions on \(\Gamma\), use \(\widehat f(z)=m^{-1}\sum_i f(i)\chi^{-i}(z)\), \(\mathcal W(f)=\sum_z|\widehat f(z)|\), unnormalized counting norms on vectors, and diagonal multipliers written as functions.

**Proposition.** There exist absolute \(\eta_0,\sigma_0>0\) such that for \(0\le\eta\le\eta_0\), \(0\le u,v,W\le1\), satisfying separately
\[
             \|f\|_1\le p^{1/2+\eta},\quad \mathcal W(f)\le p^\eta
                 \qquad(f=u,v,W),
\]
one has
\[
       \boxed{\quad\sum_{h\ne0}W(h)\|v M_h u\|_{S_4}^4
                                      \ll p^{1/2-\sigma_0}.\quad}             \tag{1}
\]
No relationship between the three windows is needed. In particular they need not arise from a common subgroup or approximate group. The implied constants are absolute; a power with sufficiently small positive exponent is obtained, not an explicit numerical exponent.

## 2. A transverse large-spectrum lemma

Write \(A=\widehat{u^2}, B=\widehat{v^2}, C(l)=\widehat W(l^{-1})\). Each coefficient array has \(\ell^1\le p^{2\eta}\), \(\ell^\infty\ll p^{-1/2+\eta}\), by convolution for the Wiener norm and the size conditions. We claim, for some fixed \(\delta>0\), \(\eta\le\delta\) small enough, uniformly in \(d\ne0\),
\[
     \sum_{\substack{l\in G,\ l\ne1\\ 1+d/(1-l)\ne0}}
       |C(l)B(1+d/(1-l))|\ll p^{-1/2-\delta+2\eta}.                        \tag{2}
\]

Indeed for \(f=W\) or \(v^2\), each subset E of the spectrum \(|\widehat f|\ge p^{-1/2-\delta}\), or its inverse, of size \(N\ge p^{1/2-O(\delta)}\) has
\[
 N\ll p^{1/2+2\delta+\eta},\qquad E_\times(E)\gg N^4 p^{-1/2-4\delta-3\eta}.
\]
Here \(E_\times(E)=\#\{r_1r_2=r_3r_4:r_i\in E\}\). The upper bound uses Parseval. For the lower one align phases \(\epsilon_r\) in the large Fourier coefficients and use
\[
 (mN p^{-1/2-\delta})^4
  \le \|f\|_{4/3}^4\sum_i\left|\sum_{r\in E}\epsilon_r\chi^i(r)\right|^4
  \le p^{3/2+3\eta}m E_\times(E).
\]
By [Tao, 254B Notes 4, Lemma 1](https://terrytao.wordpress.com/2012/01/13/254b-notes-4-the-bourgain-gamburd-expansion-machine/), such an E contains a subset \(E'\) of size \(\ge p^{1/2-O(\delta)}\) and \(|E'E'|\le p^{1/2+O(\delta)}\). To spell this out take \(\nu=(1_E+1_{E^{-1}})/(2N)\): \(\|\nu\|_2^2\le 1/N,\ \|\nu*\nu\|_2^2\ge E_\times(E)/(16N^4)\). Choose the lemma's \(K=p^{C\delta}\) with C sufficiently large relative to the fixed losses in N. The approximate group has size at most \(K^{O(1)}2N\) since \(\|\nu\|_2^2\ge1/(2N)\); its translate meets E or its inverse in \(\gg K^{-O(1)}N\) points. Multiplicative commutativity allows translating or inverting it, and the covering assertion controls the product.

Now both coefficients in (2) cannot exceed or equal the above threshold on at least \(p^{1/2-\delta}\) values of l. Otherwise extract \(E'\) in the l-variable, then apply the extraction a second time to its **image** under \(M(l)=1+d/(1-l)\). The latter image is still a subset of the large spectrum for B and has the same size by injectivity. Obtain a set \(Z\subset M E'\) with \(|Z|\ge p^{1/2-O(\delta)}, |ZZ|\le p^{1/2+O(\delta)}\). Since \(M(\infty)=1\) it is nonmonomial, including \(d=-1\). This contradicts [R90a (2)](mobius.md) with \(\eta_{\rm there}=1/3\), by choosing \(\delta>0\) small enough relative to its fixed gain and the absolute losses of these two extractions. For (2), pay the intersection by the two suprema and the other parts by one threshold and one \(\ell^1\) bound. This is the only use of BSG here. In particular an arbitrary set of size \(\sqrt p\), in place of a large spectrum, would not justify this step.

## 3. Exact trace and the exceptional words

Under the unitary map \(U_{z,i}=m^{-1/2}\chi^i(z)\), the matrix \(M_h\) becomes \((m/p)g(-h)\operatorname{diag}(\chi^h(z-1))\). This follows by taking the ratio of the two Gauss variables as in R89a §2. For \(h\ne0,\ |g(-h)|=1\). Under the same map the diagonal \(u^2\) becomes the matrix with entry \(A(y/x)\) at row x and column y; similarly for \(v^2\). In the four-trace take the consecutive field vertices
\[
                zx,\ z,\ za,\ zc \qquad (x,a,c,z\in G),
\]
alternating the signs \(+,-,+,-\) of the h-th power. Their matrix coefficient is \(A(1/x)B(a)A(c/a)B(x/c)\). Exclude z if any of these four vertices is 1. Write \(N_0\) for the number of admissible z (so \(m-4\le N_0\le m\)), and \(N_l\) for those satisfying
\[
                (zx-1)(za-1)=l(z-1)(zc-1),\qquad l\in G .
\]
Since \(\sum_l C(l)=W(0)\), the left side of (1) is **exactly**
\[
 (m/p)^4\sum_{x,a,c,l\in G} A(1/x)B(a)A(c/a)B(x/c) C(l)
                                   \{m N_l-N_0\}.                          \tag{3}
\]
Here \(N_0\) is a count, not the polynomial at \(l=0\). Subtracting the h-zero contribution before taking absolute values is essential.

Let \(\epsilon_p\) denote the Legendre symbol, zero at zero. Outside
\[
 l=1,\quad xa=lc,\quad x=1,\quad x=c,\quad a=1,\quad a=c                  \tag{4}
\]
the equation is quadratic with nonzero constant and leading term, and no zero of one side is a zero of the other. Thus \(m N_l-N_0=m\epsilon_p(\Delta)+O(1)\) with
\[
       \Delta=(x+a-l(1+c))^2-4(xa-lc)(1-l).
\]
The sum of all absolute coefficient products is \(O(p^{-1/2+O(\eta)})\), by bounding \(B(x/c)\) with its maximum then summing freely over \(x,a,c/a,l\). On the union (4) it is \(O(p^{-1+O(\eta)})\), since each displayed relation determines one of those independent variables from the others. This suffices for the \(O(p)\) root cost unless the polynomial vanishes identically. The latter case has \(l=1,\ \{x,a\}=\{1,c\}\) as multisets; three independent variables are then fixed by the fourth, so total absolute coefficient is \(O(p^{-2+O(\eta)})\), enough for the \(O(p^2)\) cost. We may consequently use \(m\epsilon_p(\Delta)\) in (3), retaining the restrictions \(l\ne1,\ a\ne1\) only, with total error \(O(p^{O(\eta)})\).

## 4. Only one edge has to be expanded

Write
\[
        t=(2l-1)a-l(1+c),\qquad b=(a-l(1+c))^2+4l(1-l)c .
\]
Then \(\Delta=x^2+2tx+b\). More importantly
\[
             b-t^2=4d(d+1+t),\qquad d=(1-l)(a-1).                         \tag{5}
\]
For fixed \(t,b\) there are at most two d, both restricted to be nonzero. Given d and l, \(a=1+d/(1-l)\); then t fixes c. Thus the nonnegative pushforward weight
\[
  \omega(t,b)=\sum_{\substack{a,c,l\text{ giving }t,b\\a\ne1,\ l\ne1}}
                 |B(a)A(c/a)C(l)|
\]
has \(\sum_{t,b}\omega(t,b)\ll p^{6\eta}\) and, by (2) and the supremum for A,
\[
                  \|\omega\|_\infty\ll p^{-1-\delta+3\eta}.              \tag{6}
\]
There is no need to estimate a quotient of two complicated spectral weights: expand just \(B(x/c)=m^{-1}\sum_i v(i)^2\chi^{-i}(x)\chi^i(c)\). The sum of absolute outer coefficients is \(O(p^{-1/2+\eta})\). After this expansion use
\[
   F_i(t,b)=\sum_{x\in G}A(1/x)\chi^{-i}(x)\epsilon_p(x^2+2tx+b),
   \qquad
             \sum_{t,b\in\mathbb F_p}|F_i(t,b)|^4\ll p^{1+O(\eta)}.      \tag{7}
\]

Here is the full cancellation for (7). Terms where four x's have even multiplicities cost at most \(3p^2(\sum|A|^2)^2\). Every other inner sum is \(O(p)\). For two points of odd multiplicity and an additional squared factor, omitting the latter outside its one line changes at most p terms, and the other two affine forms are independent so give zero in total. For four distinct x's, homogenize \(x^2+2tx+b\) in three variables. Any three of these four linear forms are independent by the Vandermonde determinant. Their product's character descends to the projective plane; adding the line at infinity costs \(O(p)\). Change coordinates to the first three forms; the fourth is \(q_1U+q_2V+q_3W\) with all \(q_i\ne0\). The line \(W=0\) contributes zero. The remaining sum is
\[
   \sum_{U,V}\epsilon_p(U V(q_1U+q_2V+q_3)).
\]
For fixed U the V-sum without \(\epsilon_p(U)\) equals \(\epsilon_p(q_2)(-1+p\,1_{q_1U+q_3=0})\). This is the elementary quadratic sum, obtained for a nonzero linear offset by counting solutions of \(w^2=V(V+c)\) via difference of squares. Hence the double sum has magnitude p. With \(\sum|A|^2\le \|A\|_\infty\|A\|_1\), (7) follows.

Combining (6),(7) by Hölder,
\[
  \sum_{t,b}\omega(t,b)|F_i(t,b)|
   \le \|\omega\|_1^{3/4}\big(\|\omega\|_\infty\sum|F_i|^4\big)^{1/4}
   \ll p^{-\delta/4+O(\eta)} .
\]
The remaining prefactor is at most \(m\sum_i v(i)^2/m\ll p^{1/2+\eta}\), proving (1) on choosing \(\eta_0\) sufficiently small after \(\delta\).

## 5. Interface to a slant

For completeness, let \(I,J\subset\Gamma\) each have size between \(p^{1/2-\kappa'}\) and \(p^{1/2+\kappa'}\), with difference sets of size \(\le p^{1/2+\kappa'}\). Take the elementary tapers \(u_E=|E|^{-1}1_E*1_{E-E}\) on either axis. They equal one on E, lie in \([0,1]\), have mass \(|E-E|\) and Wiener norm \(\le\sqrt{|E-E|/|E|}\). Let the matching be \(A_0 i+B_0 j\), with \(G_0=\max_{a=A_0,B_0,A_0+B_0}\gcd(a,m)\le p^{\kappa'}\). For increments \(d_0\in I-I,e\in J-J\) with \(A_0d_0+B_0e=0\), \(h=d_0-e\), we have \(B_0 h\in D=(A_0+B_0)(I-I)\). Take \(W(h)=u_D(B_0 h)\). Then \(|D|\ge |I|/G_0,\ |D-D|\le |2I-2I|\), and the latter is \(\le p^{1/2+O(\kappa')}\) by the elementary argument below. The pullback by \(B_0\) multiplies mass by at most \(G_0\) and cannot increase Wiener norm (Fourier coefficients are aggregated). Thus (1) applies when \(\kappa'\) is sufficiently small, with W equal to 1 on every participating h.

For the elementary doubling fact take \(I_0\subset I\) nonempty minimizing \(K=|I_0-I|/|I_0|\le |I-I|/|I|\). For any finite C, \(|C+I_0-I|\le K|C+I_0|\): insert translates \(c+I_0\) one by one, and if the previously covered part is \(c+R\) then the previously covered outputs include \(c+R-I\) of size at least \(K|R|\). With \(C=-I\), \(|I_0-2I|\le K^2|I_0|\). Ruzsa's triangle gives \(|2I-2I|\le |I_0-2I|^2/|I_0|\) as required.

For unit Hilbert-valued vectors supported on \(I,J\), let \(x_s=\sum_{A_0 i+B_0 j=s}g(i-j)\langle a_i,b_j\rangle\). If each squared amplitude is at most \(p^{-1/2+O(\kappa')}\), put \(A_d^2=\sum_i\|a_i\|^2\|a_{i+d}\|^2\), and similarly \(B_e^2\). Apply [R89a (8)](../../round89/lead/derivative.md) with the matching square summed over **all** s (so its W is 1), and use the slant multiplicities of [R89b §1](../../round89/lead/slant-transfer.md). Each increment, and each h, occurs at most \(G_0\) times in the allowed pairs. Hölder with exponents \(4,2,4\) yields
\[
 \begin{split}
 \sum_s |x_s|^2
 &\le G_0 + \sqrt p\sum_{d,e:\,A_0d+B_0e=0,\ h=d-e\ne0}
               A_d B_e\|1_J M_h 1_I\|_{\rm op}\\
 &\le G_0+\sqrt p\,G_0
     (\sum A_d^4)^{1/4}(\sum B_e^2)^{1/2}
     \left(\sum_{h\ne0}W(h)\|u_J M_h u_I\|_{S_4}^4\right)^{1/4}
 \ll p^{1/2-\sigma_0/4+O(\kappa')}.
 \end{split}
\]
Here \(\sum A_d^4\le \max_i\|a_i\|^2\), and only one such amplitude bound is needed. Cauchy on \(\le p^{1/2+\kappa'}\) prescribed labels, with \(\sqrt p/m\) normalization, gives \(p^{-\sigma_0/8+O(\kappa')}\) for the sum of absolute matching scalars. In applications any components too heavy for this estimate must first be split off by the degree bound, exactly as in R89a. No arbitrary per-edge phases are allowed.
