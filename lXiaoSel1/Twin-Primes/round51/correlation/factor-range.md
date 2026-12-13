# R51a · Uniform factor coverage between superpolylogarithmic scales and a fixed log-power ceiling

**Scope.** An elementary addendum to [R50c](../../round50/correlation/finite-cover.md). It proves the wider **factor coverage**, not the shifted-prime estimate. No analytic uniformity as the number of slots increases is presumed.

Fix \(0<\rho<1/2\), \(L=\log Z,\ \ell=\log L\). Allow
\[
               D\le\exp(L^\rho),\qquad
               \nu=\log\left(\frac{\log D}{\ell}\right)\longrightarrow\infty .
\]
Equivalently \(D\) exceeds every fixed power of L eventually; there is no prescribed lower rate. All estimates below are uniform for any prescribed lower bound on \(\nu\) tending to infinity. Let \(I\subset(D,2D]\) have length \(H\ge D L^{-b}\), b fixed. Use \(F_*>10,\ 0<c\le.1\) fixed, \(F\ge F_*\) fixed, and the same \(U_F,n_F,z_F\) and full consecutive dyadic-log bands as in R50c. Write k and \(m_j\) for the counts of distinct factors of \(n_F\).

The conclusion (2) of R50c holds here with the following definition of acceptable:
\[
 U_F\le L^{cF},\quad n_F\ \text{squarefree},\quad
 \nu/2\le k\le 2\nu\le\ell,\qquad
 \sum_j m_j^2\le 10\nu.                                             \tag{1}
\]
In particular \(\max m_j=o(k)\), \(k\to\infty\), and \(\sum_{m_j>0}m_j\log(4m_j)\le20\nu\le10\ell\). The number J of full bands is \(O(\nu)\) and \(\le .74\ell\) eventually, and every band's endpoint is at most \((2D)^2\le\exp(L^\vartheta)\) for any fixed \(\vartheta>\rho\). For the same coloring as [R50b §3](../../round50/correlation/ordinary-labels.md), on Good, \(\prod V_{j,c}^{-1}\le L^{10}\), the probability of a Good successful labeling of each n is \(\ge1/(2L)\), and the number of profiles is \(\le 2^{\ell+J}\le L^{1.21}\). The aggregate cost in passing from an absolute estimate uniform in u, profile and Good coloring to the initial rows at this F is therefore \(O(L^{cF+2.21})\). Constant changes such as replacing \(2\nu\le\ell\) by \(k\le 2\log\log x\) when an analytic dyad has \(x\asymp Z\), not x exactly Z, are harmless.

## 1. A block inclusion-exclusion giving total variation

A fixed single Bonferroni order \(100\ell\) need not work at the slow lower endpoint. Instead fix \(F'\ge F_*\), set \(y=L^{F'},\ Y=\log y,\ s=\log D/Y\to\infty,\ r=\lceil\sqrt s\rceil\). Uniformly for \(1\le u\le\sqrt D\), we will show that
\[
       \#\{n\in I/u:P^-(n)>y\}
         =(1+o(1))\frac Hu\prod_{p\le y}(1-1/p).                      \tag{2}
\]
Split all primes \(\le y\) into blocks \(\mathcal B_j\) with log in \((2^{-j-1}Y,2^{-j}Y]\), \(j=0,1,\ldots\), stopping when none remain. There are \(O(1+\log Y)\) relevant blocks. Both \(\sum_{p\in\mathcal B_j}1/p=O(1)\) and \(v_j=\prod_{p\in\mathcal B_j}(1-1/p)\gg1\) hold uniformly by Mertens, with bounded bottom ranges handled directly.

Write \(I_j(n)\) for survival in a block. Form the ordinary inclusion-exclusion polynomials for that block through orders \(2(r+j)\) and \(2(r+j)+1\), denoting them by \(U_j\) and \(L_j\). Then \(U_j\ge I_j\ge L_j\), and \(U_j\ge0\). Telescoping the difference of the products and bounding the remaining factors by the nonnegative upper bounds gives
\[
 \prod U_j-\sum_j (U_j-L_j)\prod_{i\ne j}U_i
           \ \le\ \prod I_j\ \le\ \prod U_j .                        \tag{3}
\]
Each product expands into distinct squarefree moduli by the disjoint blocks. Their log is at most
\[
       \sum_{j\ge0}(2(r+j)+1)2^{-j}Y=(4r+6)Y=o(\log D).
\]
Thus all floor remainders in (3) after summation are \(D^{o(1)}\), negligible even relative to \(H/(u\log y)\ge D^{1/2-o(1)}\). Replacing counts of multiples of a modulus f by \(H/(uf)\) computes exactly the independent Bernoulli expectation of each polynomial, multiplied by \(H/u\). Within each block, the expectation of \(U_j-L_j\) is bounded by
\[
       t_j=\frac{C^{2(r+j)+1}}{(2(r+j)+1)!}
\]
for a fixed C. Since \(\sum_j t_j/v_j=o(1)\), the upper product has expectation between \(\prod v_j\) and \((1+o(1))\prod v_j\), and the deducted sum contributes only \(o(\prod v_j)\). This proves (2).

For a uniform odd \(d\in I\), compare the valuations at all odd primes \(\le y\) with independent variables of probabilities \((1-1/p)p^{-r'}\) at \(r'=0,1,\ldots\). For a specified y-smooth odd part \(u\le\sqrt D\), (2) gives its joint probability with uniform relative error \(o(1)\): the factor \(1/2\) in (2) cancels when we condition on d odd. In the independent distribution the expected log of the small part is \(Y+O(1)=o(\log D)\), so its mass above \(\sqrt D\) is \(o(1)\). Exactly as in R50c, this proves total variation \(o(1)\). Thus all finitely many trials in R50c §2 apply, giving \(U_F\le L^{cF}\) at some trial with probability at least \(1-\epsilon-o(1)\). The same proof permits an arbitrarily large but fixed trial count, never one growing with Z.

## 2. Number and entropy of larger factors

Fix one of the trial exponents F. For odd d in I there is probability \(o(1)\) of a repeated prime \(>L^F\), as before. On \(L^F<p\le D^{.05}\), the total reciprocal mass is
\[
        \log\log D-\log(F\ell)+\log(.05)+o(1)
                                      =\nu+O_F(1).
\]
For arbitrary products of up to four distinct such primes the relative error in their divisibility probabilities is \(O(D^{.2}/H)=D^{-.8+o(1)}\). The proof of R50c §3 therefore gives, for \(k_0\) the truncated count and \(T_0\) the sum of squares of the truncated counts by band,
\[
 \mathbb E k_0=\nu+O_F(1),\quad {\rm Var}(k_0)=O_F(\nu),
 \quad\mathbb E T_0\le 2\nu+O_F(1),\quad {\rm Var}(T_0)=O_F(\nu).
\]
Both \(3\nu/4<k_0<5\nu/4\) and \(T_0\le 3\nu\) hold outside probability \(o(1)\). The remaining at most twenty factors give \(\sum m_j^2\le 2T_0+800\le10\nu\) eventually. Taking the finite union of all atypical sets proves (1) under the quantifiers of R50c (2). Finally \(J\le 1+\log_2(\log(2D)/(F\ell))\) for all large D, and \(\log(4m)\le2m\) for \(m\ge1\); these prove the stated profile and coloring costs. This establishes the covering claim without invoking any additional sieve distribution result.
