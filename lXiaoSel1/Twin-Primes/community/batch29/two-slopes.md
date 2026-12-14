# Arbitrary pair collisions in the multislant completion problem

Internal extension of [R88b](../../round88/lead/multislant.md) and the [window price](depth.md). It uses the same local matrix and paper inputs as R88b. The binary graph still has **additional** edges. No bare-target conclusion, claim of priority or new task number.

## 1. A pair estimate with no determinant condition

As in R88b, write \(m=p-1,\ \Gamma=\mathbb Z/m,\ g(a)=\gcd(a,m)\). All sums and vector norms on finite groups are counting unless normalized explicitly. For a generator \(\chi\) of the character group of \(\mathbb F_p^\times\), put
\[
 G(x)=p^{-1/2}\sum_{v\ne0}\chi^x(v)e_p(v),\qquad
 D_{ji}=\sqrt p\,G(i-j)/m.
\]
Use entrywise masks \(D[W]=D\odot W\), and write \(D[T]\) for \(D[1_T]\). Let
\[
 T_1=\{Ai+Bj\in S\},\qquad T_2=\{Ci+Ej\in S'\}.
\]
Assume \(r=|S|,\ r'=|S'|\le p^{1/2+\kappa}\), with
\(g(A),g(B),g(A+B),g(C),g(E),g(C+E)\le p^\kappa\); the bound on size applies to both sets. Then
\[
              \|D[T_1\cap T_2]\|_{S_4}^4\ll p^{6\kappa}.               \tag{1}
\]
The same includes \(T_1=T_2\). In particular (1) does **not** require the change \((i,j)\mapsto(Ai+Bj,Ci+Ej)\) to be invertible, or even close to it.

In the four-cycle expansion of the trace, take the rectangle with lower vertex \((i,j)\) and differences d,e along the i,j axes. Define on \(\Gamma\)
\[
 F_{d,e}(s)=1_S(s)1_S(s+Ad)1_S(s+Be)1_S(s+Ad+Be),\quad
 H_{d,e}(s)=1_{S'}(s)1_{S'}(s+Cd)1_{S'}(s+Ee)1_{S'}(s+Cd+Ee).
\]
Write \(|F|=\sum_s F(s)\), similarly for H. With \(x=i-j\), the complete four-factor kernel is
\(b_{d,e}(x)=\overline{G(x)G(x+d-e)}G(x+d)G(x-e)\).
Up to the common trace factor \(p^2/m^4\), at given d,e our sum is
\[
       \sum_{x,j\in\Gamma} b_{d,e}(x)F(Ax+(A+B)j)H(Cx+(C+E)j).         \tag{2}
\]
The contribution with \(d=0\) or \(e=0\) costs at most
\(O(p^{6\kappa})\) after normalization: in the intersection each row and column contains at most \(p^{1/2+2\kappa}\) points and \(|G|\le1\), so each type contributes at most \(m p^{1+4\kappa}\) before normalization.

For \(d,e\ne0\) (both nonzero, **not** necessarily units), the twisted input of R88b §2 from R87c gives
\[
        \sup_{z\in\Gamma}\left|\sum_x b_{d,e}(x)e(zx/m)\right|
                            \ll\sqrt p.
\]
Use Fourier inversion with \(\widehat F(\xi)=m^{-1}\sum_s F(s)e(-\xi s/m)\). Summing over j first leaves (2) bounded by
\[
 C_0 m\sqrt p
    \sum_{(A+B)\xi+(C+E)\eta=0}|\widehat F(\xi)\widehat H(\eta)|
 \le C_0\sqrt p\,\sqrt{g(A+B)g(C+E)}\sqrt{|F||H|}.                      \tag{3}
\]
Indeed there are at most \(g(C+E)\) choices of \(\eta\) per \(\xi\), and at most \(g(A+B)\) the other way; apply Cauchy on this relation, then Parseval. There is no factor for how many times \(A\xi+C\eta\) repeats.

Finally \(\sum_{d,e}|F_{d,e}|\le g(A)g(B)E_2(S)\le g(A)g(B)r^3\), where \(E_2\) is the additive quadruple count. The same holds for H with \(C,E,S'\). Cauchy in d,e thus bounds the nondegenerate normalized price by
\[
 O\!\left(p^{-3/2}
 \sqrt{g(A+B)g(A)g(B)g(C+E)g(C)g(E)E_2(S)E_2(S')}\right)
                  \ll p^{6\kappa}.
\]
This proves (1). The two Cauchy inequalities, one on frequencies and one on differences, are both essential for this bound.

## 2. A criterion in terms of the error left by quadratic pricing

Keep R88b (1), with at most \(p^\kappa\) slants and the **same** smallness requirement on \(\kappa\). Let \(T=\bigcup_\nu T_\nu\). Replace R88b (2) by the following condition:
\[
  1_T=\sum_h M_h 1_{T_{\nu_h}\cap T_{\mu_h}}+R,\qquad
  \sum_h\|M_h\|_\pi\ll p^{2\kappa},\qquad
  \sum_{ij}|R_{ji}|^2\ll p^{1+7\kappa}.                                \tag{4}
\]
Indices may coincide. Here \(\|M\|_\pi\) is the infimum of
\(\sum_a\|u_a\|_\infty\|v_a\|_\infty\) over finite representations \(M_{ji}=\sum_a u_a(j)v_a(i)\). A constant has this cost at most its absolute value. A multiplier of the form \(w(Ci+Ej)\) costs at most \(\|\widehat w\|_1\). The costs are submultiplicative by expansion. Since left or right multiplication by a diagonal contraction does not increase Schatten norms, the triangle inequality and (1) bound the total in \(S_4\) by \(O(p^{7\kappa/2})\), including the error via
\(\|D[R]\|_{S_4}\le \|D[R]\|_F\le2p^{-1/2}\|R\|_F\).
No actual edge is counted with multiplicity in the resulting matrix.

Examples using \(\ell(i,j)=\#\{\nu:(i,j)\in T_\nu\}\):

* The old pair-collision hypothesis is sufficient: use \(\ell\) with the squared error bounded by \(\ell(\ell-1)\) on each cell. With **two** arbitrary slants use \(\ell-\binom{\ell}{2}\) exactly, however large the intersection. For three slants the same price is sufficient whenever their **triple** intersection has size \(O(p^{1+7\kappa})\). In particular no pair restriction is necessary.
* More generally take any fixed or varying positive integers \(t,u\). Use
\[
       Q(\ell)=\ell(t+u-\ell)/(tu).
\]
Its single and pair coefficients are \((t+u-1)/(tu)\) and \(-2/(tu)\). The coefficient budget is automatic, and the error in (4) has squared norm
\[
             \sum_{\ell>0}\frac{(\ell-t)^2(\ell-u)^2}{t^2u^2}.           \tag{5}
\]
Thus **any two positive depths**, not necessarily small, are free. The indicator \(\ell>0\) in (5) is necessary. This applies, for example, to any number of copies of the same prescribed mask. No assertion is made that two depths suffice for arbitrary families.
* For any two arbitrary slants and an extra slant with indicator \(w(Ci+Ej)\) of Wiener cost \(O(p^{2\kappa})\), take the extra slant plus \(1-w(Ci+Ej)\) times the exact two-slant union. This allows even a large triple intersection; an interval of labels has cost \(O(\log p)\) by the geometric sum formula and a harmonic sum. This is an application of (4) to the exact indicator, not a taper with different support.

To exhibit the change from R88b (2), set \(r=\lfloor\sqrt p\rfloor\), \(S=S'=\{0,\ldots,r-1\}\) and take \(i+j,\ (1+m/2)i+j\). For large p the gcd losses are at most 4, since \(2(1+m/2)-m=2\) and \(2(2+m/2)-m=4\). Each even i gives r common entries, odd i none. Hence the intersection has \(mr/2\) edges, above \(2p^{1+6\kappa}\). Condition (4) holds exactly. This example also has a separate parity split; it demonstrates non-necessity of the numerical pair threshold, not that every other method fails.

## 3. Same output degree and norm as R88b

Only the long-side proof of R88b (6) changes. In each dyadic leverage rectangle let \(C_0\) now denote the zero-padded nuclear dual of norm \(\le1\) restricted to that rectangle, \(N=ab,\ b_0=\max(a,b)>p^{1/2+24\kappa}\), \(F=\|C_0\|_F\). Put \(x_e=\Re(\overline{(C_0)_e}D_e)\), \(A_*=\sum_e|x_e|\), \(T_*=\sum_{e\in T}|x_e|\) on the rectangle. The old inequalities \(|\sum x_e|\le1,\ \max|x_e|\le8/\sqrt{pN}\) continue to hold. The restriction is on \(C_0\) before trace duality, not on any selection of individual entries in (1).

* If \(F^2\le p^{-18\kappa}\), take the target alone. Its price is \(O(F^{1/2}p^{7\kappa/2})=O(p^{-\kappa})\) via \(S_{4/3}\)–\(S_4\) duality.
* Otherwise and \(N\ge p^{1+37\kappa}\), the diagonal loss \(16/b_0=o(F^2)\) and the angle error \(O(1/\sqrt{pN})=O(p^{-1-18.5\kappa})=o(F^2/p)\) give \(A_*\gg p^{-18\kappa}\sqrt{N/p}\gg p^{\kappa/2}\). The target degree bound \(p^{1/2+3\kappa}\) implies \(T_*/A_*\ll p^{1/2+21\kappa}/b_0\).
* For smaller N, if \(T_*\le p^{-\kappa}\), take just the target. Otherwise
\[
 T_*^2\le 8p^{1/2+3\kappa}\sqrt{N/p}\, A_*/b_0
                     \le 8p^{1/2+21.5\kappa}\, A_*/b_0
\]
by Cauchy. Hence \(A_*\gg p^{\kappa/2}\) and \(T_*/A_*\ll p^{1/2+22.5\kappa}/b_0\).

In both large-\(A_*\) cases the negative mass outside T is \(\ge(A_*-1)/2-T_*\gg A_*\), so the old weight \(p^{1/2+23\kappa}/b_0\) there suffices. The remaining short-side geometry of R88b §3 depended only on the number, size and individual gcd conditions of the slants, not on (2). Thus its rounding and R88b §4 apply unchanged. The same single binary E contains T for all vectors and all nonzero additive frequencies, with degree \(\le p^{1/2+26\kappa}\) on either side and norm \(\le p^{-\kappa/2}\); on the eligible CRT rows this replaces constraint (2), not the rest of the hypotheses. The integrated estimate still concerns removal of E, **not** of T alone, and may not be added to the old payment.

**Open check.** For an arbitrary family of (1) in R88b, can one remove even condition (4)? The two-frequency relation in (3) ceases to have bounded degrees after inserting a third unrestricted factor. Merely bounding its Fourier absolute sum can lose \(p^{1/4+O(\kappa)}\) on a list of length \(\sqrt p\), and the degree-two polynomial cannot agree with \(1_{\ell>0}\) at \(0,1,2,3\). Neither fact disproves the desired completion.
