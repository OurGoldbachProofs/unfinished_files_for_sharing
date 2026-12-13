# R51 · A common pair of prime-row laws near the square-root log scale

**Status.** Extension of [R50](../../round50/lead/ordinary.md) on paper. Its proof changes to [Hughes v1](https://arxiv.org/html/2612.15815v1) and [R49's arbitrary product coefficients](../../round49/repository/tensor-rows.md) are indispensable. The printed version of Hughes's theorem is not cited for this claim. In particular the new cutoff on the upper end is outside its fixed power range.

## 1. Statement

Fix \(C>0,\ b,\beta,\tau,A\ge0\). Write \(L_0=\log Z,\ \ell_0=\log L_0\). Assume
\[
  \frac{\log D}{\ell_0}\longrightarrow\infty,\qquad
  \log D\le C\sqrt{L_0\ell_0}.                                      \tag{1}
\]
Let I be any interval in \((D,2D]\) with \(|I|\ge D L_0^{-b}\). In **any** class modulo \(m\le L_0^\tau\) compatible with oddness, all but \(o(|I|/m)\) of its odd d in I have the following property. For **both** \(h=\pm2\), all \(Q\le L_0^\tau\), all \(r\bmod Q\) with \((r,Q)=(dr+h,Q)=1\), and every interval \((U,V]\subset(Z,2Z]\) of length at least \(Z L_0^{-\beta}\),
\[
 \#\{q\ \mathrm{prime}: q\equiv r\pmod Q,\ U<dq\le V,\ dq+h\ \mathrm{prime}\}
  =\big(1+O(L_0^{-A})\big)\frac{\mathfrak S(dQ)}{\varphi(Q)}
        \int_{U/d}^{V/d}\frac{dt}{\log t\,\log(dt+h)},                \tag{2}
\]
where \(\mathfrak S(n)=2\prod_{p>2}(1-(p-1)^{-2})
                    \prod_{p>2,\ p\mid n}(p-1)/(p-2)\).
The property on d does not depend on m or the class. Uniformity is for any prescribed lower bound on \((\log D)/\ell_0\) tending to infinity, however slowly. There is no claimed rate for the exceptional fraction. In particular \(D=\exp((\log Z)^\rho)\) for any fixed \(0<\rho\le1/2\) is allowed. No single prescribed d, fixed or moving, is covered.

## 2. Profile and choice of lengths

We prove [R50 ordinary, (2)](../../round50/lead/ordinary.md) for the new slots, still with error \(O_H(x L^{-900H})\), \(L=\log x,\ \ell=\log L,\ Z\le x\le8Z\). Use its fixed \(M_0,B_0\) enlarged if necessary. Fix
\[
 H\ge 10^{14}(1+C)^2+10(1+b+\beta+\tau+A),\quad
 F=M_0H,\qquad T=2F,\qquad c=1/(2M_0).
\]
The cutoff on d is \(z=L_0^T\); the small part up to this cutoff is allowed to be as large as \(L_0^{cT}=L_0^H\). Let \(\nu_0=\log(\log D/\ell_0)\). The complete dyadic-log bands start at \(w_j=2^j T\ell_0\), i.e. primes in \((e^{w_j},e^{2w_j}]\), through the first upper endpoint reaching \(2D\). The number of factors assigned to band j is \(m_j\), with profile
\[
    \nu_0/2\le k=\sum_j m_j\le2\nu_0\le\ell_0,\qquad
    \sum_jm_j^2\le10\nu_0,\qquad
    W_*:=\sum_jm_j w_j\le\log(2D).                                 \tag{3}
\]
The last condition is automatic for any realizable profile, by multiplying the lower endpoints. Here \(2\nu_0\le\ell_0\) eventually even at the top of (1), because \(2\nu_0\le\ell_0-\log\ell_0+2\log C\). The number of bands is at most \(.74\ell_0\). The elementary counting and coloring claims of [factor-range](../correlation/factor-range.md) and [progression-cover](../correlation/progression-cover.md) still apply verbatim: their only upper-size uses are \(2\nu_0\le\ell_0\) and this band count, apart from the bound on individual endpoints used **only to pass to analysis**, replaced below. In particular \(k\to\infty,\ \max m_j=o(k)\), and the colored slots satisfy \(P_0=\prod V_i^{-1}\le L^{200}\) on Good as in R50.

The point is to use **different numbers of shared entries in different slots**. Denote the start of slot i also by \(w(i)\), including repeats. Let
\[
 J_i=\begin{cases}\lfloor L^{.0001}\rfloor & w(i)\le L^{.499},\\
                       1 & w(i)>L^{.499},\end{cases}
 \qquad R=\left\lfloor\frac{10^{-10}}{1+C}\sqrt{L/\ell}\right\rfloor .
                                                                         \tag{4}
\]
At least half the slots have the larger \(J_i\). Indeed if any of the other kind occur, then \(\nu_0\ge .498\ell\) eventually. The number of band indices of that kind is at most
\[
  1+\frac{\log\big(\log(2D)/L^{.499}\big)}{\log2}
      \le .002\ell
\]
for large Z. By (3) their total occupancy is at most
\(\sqrt{.002\ell\cdot 10\nu_0}<.11\ell<k/2\).
In addition
\[
 \sum_i J_i w(i)\le W_*+kL^{.4991}
                  \le C\sqrt{L\ell}+o(\sqrt{L\ell}).                 \tag{5}
\]
These two properties are quite different: the long lists give strong omission probabilities, while the short lists control the height of the shared product.

## 3. The uniform projection estimate

Use [R50 cluster](../../round50/lead/cluster.md), replacing every product or power over lists by the product with its own \(J_i\). To spell out the changes, the unordered lists have \(J_i+1\) entries, a joined pair shares \(J_i\) in each slot, and the model normalization in (4.4) of Hughes uses \(\prod_i(V_i(J_i+1))^{-1}\). The block decomposition (5.2)–(5.6) changes at most k registers per step, and the vacuum mass is \(\le\prod_i(\sum_p\nu_i(p))^{J_i+1}\le1\). The ordered pullback has \(\prod_i J_i!\) compatible orderings divided by \(\prod_i(J_i+1)!\). This still permits the two diagonal contractions by the function of the simultaneous last entries. The two Schur formulas (7.2) use independent omissions with probabilities \(1/(J_i+1)\). The first goodness test has rejected measure at most \(2\prod_i(J_i+1)Y^{-1/2}\); on active scales \(Y\ge\mathfrak f^k/4,\ \mathfrak f=L^F\). The absolute Fourier bound for the clean part now uses \(\log Y=O_C(\sqrt{L\ell})\le L^{.6}\) in place of \(L^{.06}\), which still gives \(O_H(L^{-3700H})\) with \(A_0=4000H\).

Use m for the size of a nonempty excited subset solely in this paragraph. In the second test of cluster §2 take
\[
 t=\min(m,\lfloor10^{-5} k\rfloor),\qquad
 k'=\lceil 10000t+10^9H\rceil .
\]
For large Z we have \(m\le 200000t\), and \(k'\le k/2\) since H is fixed. Open exactly \(k'\) slots among those with \(J_i=\lfloor L^{.0001}\rfloor\), freezing all the other omissions. The t largest starts among the excited subset define the same product lower bound \(Q_*=\exp(\sum_{\rm top}w(i))\) as in cluster §2. The residual starts have twice their sum \(\le .05\log Q_*\) eventually, since \(\max m_j=o(k)\) and, if there is a residual set, \(t\gg k\). The open choices have log count at most \(.0002 k'\ell<.01\log Q_*\), using \(Q_*\ge L^{Ft}\). Thus the same test with threshold \(100/Q_*\) rejects a set as small as in R50. The nonempty raw Schur sum, with \(B=kR\le L^{.51}\), is at most
\[
 O\left(P_0\left(L^{.51t-.0001k'}+B^m Q_*^{-1/4}\right)\right)
     \ll_H L^{-20000H}.
\]
The comparison term uses the full product of the m line moduli and is unchanged. This proves the projected norm \(\le L^{-3000H}\), including the sum of same-list diagonal moments. No norm assertion for a single shared superposition is being substituted.

## 4. Trace comparison and localization at the upper end

In this paragraph \(D_s\) denotes the product of the shared primes of two lists, not the ordinary multiplier scale. We have \(D_s\asymp d_0\), \(\log d_0\le2\sum J_i w(i)+O(1)\), and \(\log Y\le 2W_*+O(1)\). Put \(B_*=(1+C)\sqrt{L\ell}\). Thus \(\log(d_0Y)\le5B_*\). We need a small **fixed power** allowance instead of writing \(x^{o(1)}\) for every path cost. Here are bounds for all sufficiently large x:

* Each path of at most \(2R\) steps encounters a prime product S with \(\log S\le 2\sum_i(J_i+1)w(i)+4R W_*\le 10^{-8}L\). For one step it is \(o(L)\).
* Use the [single slope net of R48, §3](../../round48/lead/slope-net.md) **only** to count paths with nonempty parameter set, retaining boundary-only paths. The grid, initial lists and \(C_*^2=\prod_i (J_i+1)! V_i^{-J_i-1}\) together cost \(\exp(o(L))\). In fact the log of the grid size is \(O(\log(Rd_0Y))\), the initial log-count is \(\le 2\sum_i(J_i+1)w(i)\), and the log of the normalization is \(O(k L^{.0001}\ell+L^{.0001}\log P_0)\). Each step then has at most \(\prod_i(J_i+1)\exp(2W_*)\) list choices and \(O(1+Y)\) admissible positions by the determinant restriction on a fixed grid slope. The edge weights are at most \(O(P_0(1+L^{3A_0}))\). Thus the log of the full absolute path cost is \(\le o(L)+2R(4W_*+O_H(k\ell))\le10^{-8} L\).
* Each individual position's boundary description from cluster §4 uses \(\exp(o(L))\) tests and size \(\exp(o(L))\), by (5); summing the number of boundaries over all positions of a path still costs \(\exp(o(L))\). Use the actual parameter sets for evaluation. In Hughes Lemma 35 and (8.9), the error after summing residue classes and cubes is at most \(O(S^4x^{-1/600+1/1200})\) on the scale \(d_0YMN'\), besides boundary volume \(x^{-1/3600+o(1)}\). The two \(10^{-8}\) budgets therefore give the same \(x^{-1/4000}\) total error as in R50. This suffices since \(R\ell=o(L)\).
* For localization at (8.11), the number of states over each interval is \(\ll d_0Y(O(L))^{\sum_i(J_i+1)}\). Its \(1/(2R)\)-th power need no longer be bounded, but is at most \(L^{10^{12}(1+C)^2}\le L^H\), since \(\log(d_0Y)\le5B_*\) and \(R\ge 10^{-10}\sqrt{L/\ell}/(2(1+C))\). This raises the main off-major bound of R50 ordinary §3 from \(XY L^{5-3000H}\) to at most \(XY L^{5-2999H}\), still within the same target (3) there.

Ordered harmonic recovery at (8.12) uses \(C_*^2\prod_i(V_i(J_i+1))^{-1}=\prod_i J_i! V_i^{-J_i-2}\). The collision estimate uses \(\max_i(J_i+1)^2\) in place of \((J+1)^2\). In Type I and the major arcs, the size change is \(\log a,\log(2P)\le L^{.6}\) for active products and extracted primes. All remain below the rough cutoff of R50. For Hughes Lemma 34 the sole upper-size use in its proof (line 990) is an additive \(O(j+L^\vartheta)\) in the log large-value count for \(j\le (1+o(1))L/(F\ell)\); replacing \(L^\vartheta\) by \(L^{.6}\) is still \(o(L/F)\) for fixed F. Thus the proof and linear threshold there are unchanged. With (4) replacing the moment lengths only, all other size estimates of R50 ordinary §§2–3 hold. This completes the claimed transfer for (3).

## 5. Simultaneous progressions and final averaging

Fix one of the finitely many cutoffs T in progression-cover, above the thresholds of §2. For each admissible \(Q,r,h\) apply the estimate to
\[
     \gamma(n)=1_{\{n=u q:\ q\ \mathrm{prime},\ q\le 3Z/D,\ q\equiv r\bmod Q\}} .
\]
Here u is the small part of d at this cutoff. The product mask on \(a=d/u\) restricts the admissible d (including \((dr+h,Q)=1\)) and extracts the absolute errors as in R50. Among all acceptable rows, the total cost for one x and test is
\[
       \ll_H Z L_0^{-900H+H+2.21}\ll_H Z L_0^{-896H};
\]
the factor \(L_0^{H+2.21}\) is from u, the number of profiles and averaging over Good colorings. These absolute errors need not be conditioned on a progression of d.

For the model use [R50a, §3](../../round50/correlation/ordinary-rows.md) at exactly this Q. To be explicit, the primes dividing Q have prescribed admissible classes and those dividing \(2d\) already forbid no residue among the allowed primes. At the remaining model primes one reduced class is excluded. The Bonferroni terms have moduli \(Q f\le Q w^{100\ell_0+3}=\exp(O_H(\ell_0^2))\) with squarefree f coprime to Q. Use the classical prime Bombieri–Vinogradov theorem with maximum over reduced classes and endpoints; the scale is \(Z/D=Z^{1-o(1)}\) and each modulus occurs at most once per truncation. This gives the same absolute error as R50 ordinary (5) after changing the multiplier there to
\[
 \frac1{\varphi(Q)}\prod_{p\le w}(1-1/p)^{-1}
      \prod_{\substack{p\le w\\p\nmid2dQ}}\!\left(1-\frac1{p-1}\right)
  =\frac{\mathfrak S(dQ)}{\varphi(Q)}
       \left(1+O\left(\frac{1+L_0}w\right)\right).
\]
Indeed Q is below w, \(\mathfrak S(dQ)\ll\ell_0+1\), and the omitted local correction is absorbed by the error. All these estimates are for each fixed H, at each of the three dyadic scales used in R50.

Proceed exactly as in R50 ordinary §5, with the tail functions now restricted to the given progression of q and the indicated model multiplier. The proper-power and endpoint estimates there are unchanged for each test. The grid of \(O(L_0^{200H})\) endpoints and threshold \((Z/D)L_0^{-200H}\) thus give \(O_H(D L_0^{-495H+2\tau})\) acceptable rows failing any test, allowing even the union over \(O(L_0^{2\tau})\) choices on the q side. Monotone interpolation and partial summation give absolute error \(O_H((Z/D)L_0^{-200H-1})\), versus main term \(\gg(Z/D)L_0^{-2-\beta-\tau}\). Hence the common relative tolerance \(L_0^{-A-1}\) is attained outside that global exceptional set.

For each fixed \(\epsilon>0\) choose the finite trial list of progression-cover with \(\lambda=c\) as its small-part allowance and starting exponent above the threshold of §2. Use \(H=T/(2M_0)\) at each trial. The global exceptional counts just obtained sum to \(o(|I|/m)\), since \(495H-2\tau>b+\tau\). The remaining uncovered part is at most \((\epsilon+o(1))|I|/[m,2]\), **directly inside each class** by that covering result, with no union cost over the d-side moduli. Letting \(\epsilon\downarrow0\) after the upper limit in Z proves (2).

The lower condition in (1) is essential to this argument: k has to grow and the finite cutoff exponents have to be fixed before the height limit. In particular the theorem does not force a prime pair in the row \(d=1\), and the two signs need not use the same q.
