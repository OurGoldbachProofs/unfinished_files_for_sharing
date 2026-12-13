# R48 · A single slope net for long paths

**Status.** Further proof-level modification of [Hughes v1, §§4–8](https://arxiv.org/html/2612.15815v1#S4). This note supplies two specific inputs to the arithmetic transfer: the compressed norm (including the diagonal moments) and the absolute path estimate required in passing from (8.8) to (8.9). It does not assert a new result on prime pairs by itself.

## 1. Parameters

Use [R47 sparse-operator](../../round47/lead/sparse-operator.md), including its growth condition \(\mathfrak f/L^A\to\infty\) for every fixed A. All logarithmic exponents below are fixed independently of \(x,\ L=\log x\). Take
\[
 \vartheta=.002,\quad\kappa=.001,\quad
 J=\lfloor L^j\rfloor,\quad R=\lceil L^r\rceil,\quad
 V_i\ge L^{-b},\quad A_0=K+E_*+10 .
\]
Here K is fixed with \(K\ge10^5\), and \(E_*>0\). We require
\[
  0<b<j,\qquad j+\vartheta+\kappa\le r,\qquad r+\vartheta<1,\qquad
                    2E_*<(j-b)K-r .                                   \tag{1}
\]
The primary choice is
\[
 (j,r,b,E_*/K)=(.98,.986,.1001,.439).
\]
Indeed \((j-b)K-r=.8799K-.986>.878K\). The smaller choice \((.49,.496,.0501,.219)\) also works. It is **not** required that \(j+r+\vartheta<1\). All other model assumptions of R47 are kept. The shifts for the arithmetic comparison are \(\nu=\pm2\).

The compressed operator has norm \(\le L^{-E_*}\). In particular, at each real root the diagonal quantities from [§8, (8.8)](https://arxiv.org/html/2612.15815v1#S8) satisfy
\[
  \sum_G \left\langle\mathbf u_G,(\mathbf A\mathbf A^*)^R\mathbf u_G\right\rangle
                  \le L^{-2RE_*}.
\]
Here G is the **same list on both ends** and every summand is nonnegative. Also, in (8.8) and (8.9) one may sum the per-path comparison errors just as in Lemma 32, with \(x^{-1/4000}\) relative error. The same is true in (8.7).

## 2. Preserve the empty-side price in Schur's test

The empty sector of R47 §2 gives \(O_K(L^{bK+\vartheta-A_0})\) plus arbitrary log savings, as before. Set \(B=KR\) and \(P_0=\prod_i\max(1,V_i^{-1})\). For a nontrivial sector \((\mathcal S,I)\) the forward **raw** Schur sum in (7.2) is
\[
  \mathrm F\ll_K
  \begin{cases}1&I=\varnothing,\\
         P_0\big(B(J+1)^{-K}+B^K\mathfrak f^{-1/4}\big)&I\ne\varnothing.
  \end{cases}
\]
This is R47 §3 with the explicit observation that the product of \(V_i^{-1}\) over an empty I is 1. The backward sum has \(\mathcal S\) in place of I. The comparison terms are estimated separately as before; one nonempty side already supplies arbitrary log savings in their geometric mean since all losses are fixed powers of L. For the raw terms put \(T=P_0 B(J+1)^{-K}\). After taking square roots of the products, one nonempty side costs \(O_K(\sqrt T)\) and two cost \(O_K(T)\), in each case up to arbitrary log savings. Thus the nontrivial sectors together cost
\[
                O_K(L^{(r-(j-b)K)/2})+O_{K,A}(L^{-A}).
\]
Condition (1) gives the norm assertion. Apply (5.4) separately to each initial vector and use the sum of the **squared** initial norms at most 1; no assertion about the sum of mixed entries is needed.

## 3. Count only paths that can occur

In Lemma 32 of the source the unrestricted count of candidate positions at each time would now be too expensive. Write \(v\in[0,1)\) for the source's slope parameter r (not the exponent r above). From (8.8) and (8.9) one may first discard every path \(\mathfrak p\) whose parameter set \(\mathcal V(\mathfrak p)\) is **empty**: both its integral and its actual count are exactly zero. In particular, do not discard paths merely because that set has measure zero. For (8.7) use the corresponding failure event. Only the position constraints, not the goodness tests, are used in the following count.

On any remaining path of length at most \(2R\), by Lemma 31(ii) and the support in the real-root definition, the **same** v works simultaneously at all positions:
\[
   |z_i|\le H=C_{\rm pos}R d_0Y,\qquad
   1/16\le (z_i)_1-\nu v (z_i)_2\le16.
\]
Here \(\log d_0=O_K(JL^\vartheta)\) and \(\log Y=O_K(L^\vartheta)\). Cover \([0,1]\) by a grid of mesh at most \((1000(1+|\nu|)(1+H))^{-1}\) with \(O_\nu(1+H)\) points. Each retained path has a grid point \(v_0\) at which all its positions z satisfy
\[
             1/32\le\tau_0(z)=z_1-\nu v_0 z_2\le32 .                   \tag{2}
\]
We sum over this grid **once per path**, not at every step; no discretization of the integral or of the tests is asserted.

For fixed \(v_0\), the initial position is \(e_1\), and the number of choices of initial prime lists is \(\exp(O_K((J+1)L^\vartheta))\). At each transition, omitting one member from each list and inserting one new member per list costs at most
\[
              (J+1)^K\exp(KL^\vartheta).
\]
After this choice the shared product D is fixed. For a given previous z and any fixed determinant \(m=\det(z,z')\), the next position \(z'\) has **at most 1025 choices**. Indeed z is primitive and all solutions are \(z'=m w_z+h z\) with \(h\in\mathbb Z\) and \(\det(z,w_z)=1\). By (2) the admissible interval for h has length at most \((32-1/32)32=1023\). A transposed step has only the sign of m changed. Now (4.1) requires \(m/D\) integral of size \(O(Y)\); consequently even the comparison kernel costs only \(O(1+Y)\) candidate positions at this step. There is no factor \(d_0\) in this count.

The absolute weight of an edge is at most \(O_K(L^{bK}(1+L^{3A_0}))\) by (4.1) and (4.4). The initial factor \(C_*^2=\prod_i(J+1)! V_i^{-(J+1)}\) has logarithm at most \(O_K(J\log L)\). Multiplying the bounds, the full absolute weight of **potentially contributing** paths satisfies
\[
 C_*^2\sum_{\mathfrak p:\,\mathcal V(\mathfrak p)\ne\emptyset}
                  |w(\mathfrak p)|
 \ \le\ \exp\!\left(O_{K,\nu,A_0,b}\big((1+J+R)(L^\vartheta+\log L)\big)\right)
 \ =\ x^{o(1)} .                                                       \tag{3}
\]
This even ignores closure and coherence after imposing the common-slope constraint. The argument works for either one-step term at a failed endpoint as well. Counting every integer position in the bounding box **before** imposing determinants would instead introduce the inadmissible logarithmic cost \(O_K(RJL^\vartheta)\).

## 4. Interface with the trace

For each path separately the encountered prime product has log-size \(O_K((J+1+2R)L^\vartheta)=o(L)\). The boundary multipliers and number of tests at each position are at most \(\exp(O_K((J+1)L^\vartheta+K\log L))\), and there are \(O(R)\) positions. This suffices for the original boundary argument following (8.9): summing over the residue classes and chopping into cubes gives an error \(d_0YMN'x^{-1/3600+o(1)}\) per path **before** its weight. With (3) this yields the claimed \(x^{-1/4000}\) error on the same scale, including boundary-only paths. No grid point \(v_0\) is used in this evaluation.

Finally \(R\log L=o(L)\), \(\log(d_0Y)/R=O_K(L^{-\kappa})\), \(J\log L=o(R)\), and \(K\log(J+1)=o(\log\mathfrak f)\). These are the other growth requirements in the passage through (8.5)–(8.12). In particular the comparison error is negligible even against \(L^{-2RE_*}\). The truncations, high-frequency input and support savings for the rest of the proof are separate from this path count.
