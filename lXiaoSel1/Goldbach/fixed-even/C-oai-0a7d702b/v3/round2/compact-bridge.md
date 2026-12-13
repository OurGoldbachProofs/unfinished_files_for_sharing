# A hard small-prime cutoff in the marked fixed-even witness

12 December 2026. Batch 41. This deduction uses the same external inputs as [the signed criterion](bridge.md), including the Karalis–Cleveland preprint, and the upper and lower linear sieve of [Iwaniec, printed pp. 308–313](https://matwbn.icm.edu.pl/ksiazki/aa/aa37/aa37127.pdf#page=2). It does not prove the remaining signed estimate. The aim is to remove all subpower prime factors from the **test that remains to be proved**, including from the extra asymmetrically marked term.

## 1. A precise compact obligation

Use $N=2x$, $L=\log x$, $\Pi=x/(2L)$, $I=(x/2,x]$, $a,b,w=a-b,S,y,\nu,\varepsilon,z,Y,\mathcal Q_\nu$ from [the criterion](bridge.md) and [the two distributions](asym-separation.md). Let $t(d)=\log d/L$ and take the smooth cutoff $\Phi$ of [the compact proof](ford-compact.md) equal to one through $1/2-7\varepsilon/4$ on the positive axis and zero after $1/2-5\varepsilon/4$. Define
\[
 H_\Phi(n)=\sum_{d\mid n}\mu(d)1_{d_+\le Y}
        (1+1_{\Omega(d_+)=3})\Phi(t(d)),
\]
where $d_+$ retains the factors at least $z$. Put $E=.027$. For $0<\eta$ sufficiently small let $\kappa=\sqrt\eta$, $E'=E-\kappa$, and use the upper Rosser weight at level $x^{E'}$ supported on products of primes in
\[
 U_1=\{x^\eta\le p<x^{E'/2}:p\nmid N\}.
\]
Write $\Lambda_1$ for its divisor sum and put
\[
 G_1(n)=\tfrac32\sum_{q\in\mathcal Q_\nu,\ q\mid n}\Lambda_1(n/q),\qquad
 T=\sum_{\substack{n\in I\ {\rm squarefree}\\ x^\eta\le P^-(n)<z}}
             w_n (H_\Phi(n)-G_1(n)).
\]
The order is to fix $\nu$, then $\varepsilon$ small, then $\eta$ small and fixed, and finally take sufficiently large even $N$. In this order
\[
 \sum_{p\in I,\ p\ {\rm prime}} a_p+T\ \ge\
 \begin{cases}
 .000687\,\Pi&\nu=.14970,\\
 .000082\,\Pi&\nu=.14964 .
 \end{cases}                                                     \tag{1}
\]
In particular the upper targets $.000680$ and $.000080$ in units of $\Pi$ still suffice, now for $T$. There is **no** pointwise deletion of the old Rosser polynomial on small factors. We price a different global polynomial and use the hard cutoff on the resulting witness.

## 2. Restoring centering after a hard cutoff

Write $U_0=\{p<x^\eta:p\nmid N\}$. Take upper and lower Rosser coefficients on $U_0$ at level $x^\kappa$, with divisor sums $\Lambda_0^\pm$. Put $V_i=\prod_{p\in U_i}(1-1/(p-1))$ and write $Z_0^\pm,Z_1$ for the corresponding coefficient sums against $1/\varphi$. In the notation of [the two-weight calculation](two-weights.md), the subsets have exactly the same dimension-one bound. Thus, for fixed $\eta$ and $s=\kappa/\eta$,
\[
 0\le Z_0^+-Z_0^-\le (F(s)-f(s)+o(1))V_0,\quad
 Z_0^+\le(F(s)+o(1))V_0,\quad V_1\le Z_1\le(e^\gamma+o(1))V_1.
\]
Here $F(s),f(s)\to1$ as $s\to\infty$. Since the small and high supports are disjoint, the product coefficients for $\Lambda_0^\pm\Lambda_1$ are still bounded by one and supported strictly below $x^E$. The positive product $\Lambda_0^+\Lambda_1$ dominates $\Lambda_1(m)1_{P^-(m)\ge x^\eta}$. For any deleted subset of $U_0\cup U_1$ its local sum is bounded by $(F(s)e^\gamma+o(1))$ times the retained product. The probability comparison of [§§4–6](two-weights.md) with radius exponent $.065$ therefore applies. The singular product now satisfies
\[
 e^\gamma V_0 V_1=(2/E'+o(1))S/L.
\]
Consequently [the centered estimate](asym-separation.md) on a selected cell with harmonic mass $T_B$ and price $c_B$ from the signed criterion, before the multiplier $3/2$, gives
\[
 \Pi^{-1}\sum_{q\in B}\sum_{qm\in I} w_{qm}\Lambda_0^+(m)\Lambda_1(m)
 \le (F(s)E/E')\,c_BT_B+o(1).                                    \tag{2}
\]
Indeed the four-row proof uses unit coefficient bounds with the same level, nonnegativity before expansion, and the local bounds just checked. Both costs, the centered row and the joint sieve for the other three rows, scale by the same factor. In (2) one may use the outward rounded price in the grid program.

For the model $b$, expansion of either signed product gives $xT_B Z_0^\pm Z_1/(2S)+O_A(xL^{-A})$ by [the exact baseline argument](variable-rosser.md). The lower bracket is for avoidance of $U_0$ only. A prime $\ell\mid N$ below $y$ cannot divide $m$ on the support of $b_{qm}$. For $y\le\ell<x^\eta$ dividing $N$, the contribution of $b_{qm}\Lambda_1(m)$ on its multiples is negligible. Expand $\Lambda_1$ absolutely, observing that $q$ and every supported divisor $e$ are coprime to $\ell$. The bound is
\[
 \ll C_y\sum_{\ell\mid N,\ \ell\ge y,\ \ell\ {\rm prime}}
       \sum_{q\in B,\ e<x^{E'}} (x/(qe\ell)+1)
 \ll C_y L(x L/y+x^{.547})=o(\Pi).
\]
This removes the shared factors at the model end as well. On products $n=qm$ the hard cutoff on $m$ is equivalent to that on $n$. By positivity of $a,b,\Lambda_1$, replacing the upper product on the left of (2) by the hard cutoff times $\Lambda_1$ can increase the upper estimate by at most
\[
 (L/S)T_B Z_1(Z_0^+-Z_0^-)+o(1)
 \ \le\ (2/E')T_B\{F(s)-f(s)\}+o(1).
\]
The sum over the fixed cells is still $o_{\eta\downarrow0}(1)$ after taking the upper limit in $x$. So too is the change from the factor $F(s)E/E'$ in (2). No lower estimate for a signed error over primes has been assumed.

## 3. Assembly and removal of the smallest scales

Use $G^\sharp=1_{P^-(n)\ge x^\eta}G_1$ in the identity of [the paper audit §1](audit-bridge.md). It has value zero on primes. For $P^-(n)\ge z$, every relevant cofactor passes the sieve identically and all incidence counts, including the triple-overlap deduction, are unchanged. The preceding section bounds its full centered cost with arbitrarily small extra loss. For $H_\Phi$, the weights through $x^{1/2-\varepsilon}$ are bounded by two, so the same Type I sum is negligible. On rough indices any surviving divisor through $Y$ has cutoff one. Thus the same two constants $.00068977$ and $.00008296$ apply up to the old $O(\varepsilon)$ and a loss tending to zero with $\eta$.

For $P^-(n)<x^\eta$, the marked term vanishes. In [the smooth small-factor bound §2](ford-compact.md) the small-prime product is unchanged, and the large-prime divisor sum has at most $2^6$ terms of modulus at most two since $\nu-2\varepsilon>1/7$. Hence the absolute loss is $O_\Phi(\eta)\Pi$. The retained nonsquarefree indices cost $O_\eta(x^{1-\eta} L)=o_\eta(\Pi)$ by a square-divisor count and bounded multiplicity. Choosing the two fixed small parameters in the stated order proves (1).

## 4. Finite signed tests

There is a finite family of least-prime bands and bounded coefficients on the complementary integer alone that approximate $T$ to within $10^{-6}\Pi$ at the first floor or $10^{-6}\Pi/2$ at the second. Indeed, for $n=pr$ squarefree with $p=P^-(n)<z$, the $H_\Phi$ term pairs $d\mid r$ with $pd$ as in [§3 of the compact proof](ford-compact.md), retaining the common large-factor multiplier. All marked $q$ divide $r$. For each $q$ the high Rosser sum on $p(r/q)$ changes with $t(p)$ only at $E'/2$ and at tests of the form
\[
                         t(d)+3t(p)=E',\qquad d\mid r/q .
\]
This follows by descending order, since $p$ is the smallest prime. On this compact support we may discard rows with a factor dividing $N$ at cost $o_\eta(\Pi)$ by the same large-factor multiple count or the trivial $O_\eta(L)$ weight. In particular dependence on whether $p\mid N$ can be omitted.

Partition $[\eta,\nu-2\varepsilon)$ with mesh at most $\Delta$, retaining $E'/2$ as a face. Remove rows with two smallest primes in the same band. Replace $t(p)$ by its left endpoint in the coefficients only, requiring $P^-(r)$ at least the upper endpoint in exponential scale. Uniform smooth error costs $O_{\eta,\Phi}(\Delta)\Pi$. The exceptional rows lie in a finite union of slabs of width $O(\Delta)$ in ordered prime coordinates. The equations are equality of two selected coordinates or the displayed linear tests, transverse to total exponent one. For the latter there is always a prime in $q$ outside the form. The fixed-positive-floor two-root sieve majorant of the compact proof gives mass $O_\eta(\Delta)\Pi+o_{\eta,\Delta}(\Pi)$ for each slab: eliminate a remaining prime coordinate with exponent at least $\eta$, use the two linear forms in that variable with sieve level a sufficiently small power of $x^\eta$, then apply Mertens to the remaining coordinates. For equal-coordinate slabs with only two factors both cannot be below $z$. The finite union and all weights depend on $\eta$, not on the mesh. Choosing $\Delta$ last proves the approximation.

This yields the desired form $\sum_j\sum_p\sum_r A_j(r)w_{pr}$ on the stated bands with $pr\in I$, $r$ squarefree and rough. The coefficients are bounded for fixed parameters. No Type II estimate for this fixed-even sum is asserted.
