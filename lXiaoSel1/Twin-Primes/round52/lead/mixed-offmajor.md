# R52 · Mixed off-major estimate with a moving precision

This note supplies (2), **not the major term**, in [exceptional-rows](../correlation/exceptional-rows.md). We work in the upper-range application that needs this change. The notation of [wide](../../round51/lead/wide.md) and [cluster](../../round50/lead/cluster.md) is used below; equation numbers in parentheses otherwise refer to [Hughes v1](https://arxiv.org/html/2612.15815v1).

## 1. Precise family

Put \(L=\log x,\ell=\log L\). Allow
\[
  1\ll H\le10^{-12}\ell,\qquad
  B_*=10^{-7}\sqrt{HL\ell},\qquad
  R=\lfloor10^{-10}L/B_*\rfloor.
\]
This covers \(H\to\infty,\ H=o(\ell)\); it also covers a sufficiently small constant times \(\ell\) for the off-major calculation. Take \(F=M_0H,\ M_0>10^{12}\), with \(A_0=4000H,\ E_*=3000H\). Use the disjoint slots of wide with prime lower bound \(\mathfrak f=L^F\), dyadic-log starts \(w(i)\), \(0<V_i\le1\), and
\[
 .2\ell\le k\le\ell,\quad
 \sum_jm_j^2\le 6\ell,\quad P_0=\prod_i V_i^{-1}\le L^{200},\quad
 W_*=\sum_i w(i)\le B_*.
\]
In particular the transfer is for these profiles, **not every conceivable profile with \(W_*\le L^{.6}/3\)**. No upper bound in terms of k is implicit in the constants being interchanged here.

With \(Z_s=\exp(L^{.98})\), on \(M,N\ge x^{1/6}\), \(MN=X\asymp x\), let \(F_\chi\) be the normalized sum in exceptional-rows §1. Use any two characters there (not required to coincide), any 1-bounded twist on the full active product, and \(\nu=\pm2\). Then uniformly
\[
 \sum_n F_\chi(n)\overline{F_{\chi'}(n)}
        -Q_{\chi,\chi'}^{\rm maj}\ll XY L^{-2200H}.                  \tag{1}
\]
Here the major term is the arithmetic comparison integral for the same mixed quadratic form. In particular the arithmetic restrictions on n have already been expanded; we do **not** multiply an individual path by a function of n depending on both endpoints.

## 2. Register and slope bounds

Take \(J_i=\lfloor L^{.0001}\rfloor\) for \(w(i)\le L^{.499}\), and 1 elsewhere. At most \(.002\ell\) band indices are above the threshold. Their total multiplicity is \(\le\sqrt{.002\cdot6}\ell<.11\ell\); hence at least \(.09\ell\) large-list slots are available. Use the same top-t test as in wide §3 with
\[
 t=\min(m,\lfloor10^{-5}k\rfloor),\qquad
 k'=\lceil10^4t+10^9H\rceil
\]
for an excited set of m slots. There are enough large-list slots: \(k'\le .1 k+.001\ell+1\), which is less than \(k-.11\ell\) on the stated range. Also \(m\le200000t\), and if any excited indices remain outside the top t, their start sum times two is \(o(\log Q_*)\) uniformly by \(\max m_j\le\sqrt{6\ell}\), where \(Q_*=\exp(\sum_{\rm top}w(i))\).

The logarithm of the count of open omission choices is at most \(.0002 k'\ell < .01\log Q_*\), since \(\log Q_*\ge M_0Ht\ell\). Thus cluster (3) and its proof by integration of the weighted exceptional probability give failing measure \(\ll 2^k\mathfrak f^{-.63}\) for the second test. The first test costs \(\le2\prod_i(J_i+1)Y^{-1/2}\), with \(Y\ge\mathfrak f^k/4\) on any nonzero active scale. Together these are \(O(L^{-10^7H})\).

For the raw part the forward Schur bound when the forward set is nonempty is
\[
 \ll P_0\{L^{.51t-.0001k'}+(kR)^m Q_*^{-1/4}\}
 \ll L^{-20000H},
\]
and for the comparison it is
\(O(P_0L^{3A_0}(kR)^m(\mathfrak f^{-m}+Y^{-.1}))\ll L^{-40000H}\).
These are precisely the cluster bounds using (i) the simultaneous line congruences, (ii) the frozen omissions and harmonic free-arrival average, (iii) the remaining \(1/\prod_{\rm open}(J_i+1)\) with at most one successful open choice, and (iv) CRT separately in the two pivot coordinates for the comparison. They use no constant depending on H. For empty sets the bounds are \(O(1)\) and \(O(L^{3A_0})\); use their backward versions also. The clean ordered-list calculation has bound
\[
 \ll P_0\left(L^{-A_0}\log(2Y)+Y^{-.1}\log(2Y)+
                 L^{3A_0}/\mathfrak f\right).
\]
Indeed the Dirichlet denominator in Hughes §6 is in \((L^{A_0},\lceil Y/L^{A_0}\rceil]\), and a fixed number of integrations by parts in the smooth cutoff suffices for the Fourier tail, since the truncation itself is \(L^{A_0}/2\) and the trivial bound **after normalization** is bounded. The two diagonal contractions of [R49](../../round49/repository/tensor-rows.md) cost nothing and the norm bound is \(O(L^{-3700H})\). The sector sum with at most \(4^k\le L^3\) terms therefore gives norm \(\le L^{-3000H}\). As in wide, we apply this to each same-list diagonal moment separately, then sum their initial squared norms, which total at most 1.

## 3. Moving trace and endpoints

There are no moving-order derivative or divisor bounds in this part. We give the numerical envelopes to make clear the uniformity relative to wide §4:

* \(\sum_iJ_iw(i)\le B_*+kL^{.4991}=B_*+o(B_*)\), \(\log(d_0Y)\le5B_*\). The path product has log \(\le 2\sum_i(J_i+1)w(i)+4RW_*\le10^{-8}L\). The total log-count and absolute weight bound, using the same one slope grid as [R48](../../round48/lead/slope-net.md), is \(o(L)+2R(4B_*+O((k+H)\ell))\le10^{-8}L\). This includes the list normalization since its logarithm is \(O(kL^{.0001}\ell+L^{.0001}\log P_0)\); \(O(H\ell)\) per step pays the kernel size \(O(P_0(1+L^{3A_0}))\).
* The boundary count per state has log \(O(B_*+kL^{.0001}\ell+H\ell)=o(L)\), by enumerating products and comparisons in the two tests. The threshold on a weighted probability is evaluated between those boundaries, not by enumerating subsets of the outcomes. The grid in counting paths still includes all boundary-only occurrences. The two power allowances thus leave the relative trace and one-step comparison error \(O(x^{-1/4000})\) as in wide §4. It is negligible for the moment since \(RH\ell=O(B_*)=o(L)\), even after the normalization and log powers in §2.
* Localization in (8.11) uses
\[
  \frac{\log\max_j\#_j}{2R}
  \le \frac{5B_*+O(kL^{.0001}\ell)}{2R}
  \le 6\cdot10^{10} B_*^2/L\le H\ell .
\]
Thus the local loss is at most \(L^H\), and \(O(L)\) dyadic shared-product scales are sufficient. In the pairing put the first endpoint function in the trace inequality (using its squared norm and supremum) and the second in the neighboring-interval norm. The proof uses only Hölder with exponents \(2,2R/(R-1),2R\), not equality of the functions. Specifically for \(P=(D_s b m,s')\), \(Q=(D_s a r,j)\) the two amplitudes are
\(\alpha_m\chi(m)\overline{\beta_{s'}\chi'(s')}\)
and
\(\alpha_r\chi'(r)\overline{\beta_j\chi(j)}\)
respectively, with conjugation of the second in the pairing. Their product is the required twist \(\chi(mj)\overline{\chi'(rs')}\) on the two products. Each is bounded by \(L^2\), with the original support and coprimality restrictions.

Finally the ordered harmonic identity uses \(\prod_i J_i! V_i^{-J_i-2}\) as in wide. As in [ordinary §3](../../round50/lead/ordinary.md), rejected roots, zero determinant, shared-draw collisions and common active primes cost at most
\[
 O\big(XY L^{3A_0+1000}(\mathfrak f^{-1}+L^{-10^7H}+x^{-1/4000})\big).
\]
All constants here can be taken absolute for the given smooth cutoffs: shared draws lose at most \(O(k\max_i(J_i+1)^2P_0/\mathfrak f)\); the zero determinant uses \(4^k\le L^3\), the common-prime calculation uses the ordinary second divisor moment, and \(P_0^2\le L^{400}\). The remaining off-major contribution is \(O(XY L^{5-2999H})\), proving (1).

For the application \(\sqrt{L\ell}\le\log D=o(\sqrt L\,\ell)\), one may for example take \(H_{\rm base}=10^{16}(\sqrt\ell+\log D/\sqrt L)\), then any fixed finite multiples \(\ge1\). Indeed \((\log(2D))^2/(L\ell)=o(H_{\rm base})\), so all actual profiles meet \(W_*\le B_*\). The bounds \(k\in[.2\ell,\ell]\), \(\sum m_j^2\le6\ell\) in this range follow by taking the typical profiles of wide with \(\nu_0=(1/2+o(1))\ell\), allowing \(\ell\) rather than \(2\nu_0\) at the very top if necessary. Equivalently use \([.6\nu_0,1.5\nu_0]\) in the moment proof; this leaves a strict margin. For moving H the other ingredients (in particular characters, major terms and the final trial coverage) are required separately and are not assumed in establishing (1).
