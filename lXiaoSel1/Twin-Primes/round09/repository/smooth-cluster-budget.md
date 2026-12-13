# Determinant two: an absolute budget after grouping the small factors

**Status:** independent paper argument, to be checked. This is a smooth *alternative* decomposition, not an estimate for the sharply cut sum in [power-fibers](../lead/power-fibers.md). It does not prove twins. All constants below can depend on the fixed smooth functions. No uniformity in their derivatives and no useful numerical leading constant is asserted.

## 1. The long kernel

Write \(L=\log X,\ \ell(d)=\log d/L,\ n=m+2\), odd \(m\), and use the positive test \(V\) and normalization \(S\) in the lead's note. Take a smooth decreasing cutoff \(\chi(u)=1\) for \(u\le .48\), \(=0\) for \(u\ge .49\), between zero and one. Put
\[
 A(m)=L\sum_{d\mid m}\mu(d)(.5-\ell(d))\chi(\ell(d)),\qquad R=\Lambda-A .
\]
Thus \(R(m)=L\sum_{d\mid m}\mu(d)f(\ell(d))\), where \(f(u)=(.5-u)(1-\chi(u))\) on \([0,1.1]\), extended smoothly by a cutoff to zero beyond 1.2. Indeed \(\sum_{d\mid m}\mu(d)\log(\sqrt X/d)=\Lambda(m)\) for \(m>1\).
Use \(\Lambda\Lambda=A\Lambda+\Lambda A-AA+RR\). The first three terms give \(SX+o(X)\) together: the short cut is within ordinary BV, and the main coefficients are unchanged. For precision, replacing either hard weight at \(X^{.48}\) by the new one does not change the logarithmic convolution limit. If
\(J_i=L\sum_{k\ge1}\mu(k)g(\ell(ik))/k\), with \(g(u)=(.5-u)\chi(u)\), then for \(i\le X^{.2}\) partial summation and the PNT compare this to
\(\sum_{k\le X^{.48}/i}\mu(k)\log(X^{.48}/(ik))/k + .02 L\sum_{k\le X^{.48}/i}\mu(k)/k =1+o(1)\)
uniformly. The tail \(i>X^{.2}\) costs \(O(L^2)\) per coordinate times the power-saving absolute coefficient tail in the bivariate convolution of the lead's §2; the same argument applies to the scalar convolution. The smooth CRT rounding error \(O_V(X^{.98}L^2)\) is negligible.

Let \(\eta(t)=0\) below \(1.01\), \(=1\) above \(1.015\), with a fixed smooth transition. Use the following long kernel:
\[
 F(u,v)=f(u)f(v)\eta(u+v),\qquad
 \mathcal T=L^2\sum_{m\ {\rm odd}}V(m/X)\sum_{d\mid m,e\mid n}
              \mu(d)\mu(e)F(\ell(d),\ell(e)).
\]
The complementary part \(f(u)f(v)(1-\eta(u+v))\) costs \(o(X)\) signed. Indeed §3–4 of [power-fibers](../lead/power-fibers.md) applies with \(d,e\ge X^{.48},\,de\le X^{1.015}\). The zero-frequency estimate uses the same fixed-d coprime Möbius PNT; all logarithmic derivatives of the cutoffs are bounded. For nonzero frequencies no Perron step is needed, since the smooth weight can be inserted into partial summation. On intersecting dyadic rectangles \(MN\ll X^{1.015},\ M+N\ll X^{.535}\), giving
\[
 .85(1.015)+.25(.535)=.9965,\qquad
 .875(1.015)+.125(.535)=.955 .
\]
Here the second expression is exactly .955. Large dual frequencies are harmless by the same Schwartz bound. This uses [Bettin–Chandee, Thm 1](https://arxiv.org/pdf/1502.00769#page=2) only as a bilinear estimate. Consequently
\[
                  L^2 B_V=SX+\mathcal T+o(X).                 \tag{A}
\]

## 2. Partition by smooth mass before expanding the divisors

Let \(c=10^{-5},\,\kappa_j=c2^{-j},\,y_j=X^{\kappa_j}\). For large \(X\) stop at the first J with \(2^J\ge\log L\). Each y tends to infinity. For m,n let \(a_y,h_y\) be their complete y-smooth parts (product of all prime powers with prime at most y, **including multiplicity**). Use the least j in \([0,J]\) for which \(a_{y_j}h_{y_j}\le X^{.003}\). Failure even at J is negligible before grouping. Indeed for \(t=1/\log y_J\),
\[
 \#\{m\le3X:a_{y_J}>X^{.0015}\}\le
 3X X^{-.0015t}\prod_{p\le y_J}(1-p^{-1+t})^{-1}\ll X L^{-149}.
\]
The product is \(O(\log y_J)\) since \(\sum_{p\le y}(p^{1/\log y}-1)/p=O(1)\) by the mean-value theorem and Mertens. The other side is identical. Cauchy–Schwarz with \(\sum_{m\le 3X}\tau(m)^4\ll XL^{15}\) absorbs the weight \(O_V(L^2\tau(m)\tau(n))\). This last bound follows, for example, by domination by the 16-fold divisor function on each prime power.

Fix the chosen level and write \(y=y_j,\ a=a_y,\ h=h_y\). Every divisor of m has the form \(d=d_* b,\ b\mid a,\ d_*\mid m/a\), and similarly \(e=e_* q,\ q\mid h\). Thus \(d_*,e_*\) are y-rough. Put \(B=m/(a d_*),\,Q=n/(h e_*)\); B,Q are also y-rough, and all the two sides' factors are relatively prime across the sides. Define the cluster
\[
 H_{a,h}(u,v)=\sum_{b\mid a,q\mid h}\mu(b)\mu(q)F(u+\ell(b),v+\ell(q)).
\]
The whole contribution for this fixed m, level, B,Q is exactly
\(L^2 V(m/X)\mu(d_*)\mu(e_*)H_{a,h}(\ell(d_*),\ell(e_*))\).
The selection of j is independent of b and q. A nonzero cluster forces
\[
 d_*e_*>X^{1.01}/(ah),\quad a h B Q < 5 X^{.99} a h \le 5 X^{.993},
 \quad \min(d_*,e_*)>X^{.477}.                            \tag{B}
\]
In particular each underlying row \(h Q e_*-a B d_*=2\) still has polynomial raw length. No pointwise smoothness of μ is assumed.

## 3. Fourier and sieve bounds

**Claim.** After grouping, even the sum of absolute cluster contributions is \(O_{F,V}(X)\):
\[
 L^2\sum_{\substack{m\ {\rm odd}\\j\ {\rm selected}}}|V(m/X)|
  \sum_{\substack{B\mid m/a\\Q\mid n/h}}|H_{a,h}(\ell(d_*),\ell(e_*))|
 \ll X.                                                       \tag{C}
\]
This removes four crude logarithms of combinatorial cost. It does not assert that the implied constant is less than S.

Use ordinary two-variable Fourier inversion with phases \(e^{itu}\). For
\(P_t(a)=\prod_{p\mid a}\min(2,|t|\log p/L)\) there is the uniform bound
\[
 |H_{a,h}(u,v)|\le (2\pi)^{-2}\iint |\widehat F(t,s)|P_t(a)P_s(h)\,dt\,ds.
\]
This follows from \(\sum_{b\mid a}\mu(b)b^{it/L}=\prod_{p\mid a}(1-p^{it/L})\), including nonsquarefree a. It is crucial that F is smooth across *both* boundaries.

For each fixed \(a,h,B,Q\) allowed by (B), count \(m\in(X,2X]\) with \(aB\mid m,\ hQ\mid n\) and rough \(d_*,e_*\). CRT gives an integer progression of parameter length \(T=X/(ahBQ)\gg X^{.007}\). Each odd prime \(p\le y\) excludes two classes of the parameter if \(p\nmid ah\) (they are distinct because \(p\nmid 2\)), one otherwise. In the latter case the other linear form is constant and nonzero modulo p. Disregard p=2. Consequently the count is
\[
 \ll \frac{X}{ahBQ\log^2 y}\,\mathcal C(ah),\qquad
 \mathcal C(r)=\prod_{p\mid r,\ p>2}\frac{p-1}{p-2}.             \tag{D}
\]
The same estimate with an extra denominator \(r_1r_2\) holds when \(r_1\mid d_*,r_2\mid e_*\) are y-rough and \(r_1r_2\le X^{.001}\): replace B,Q by \(Br_1,Qr_2\), with the count zero if the two moduli are not coprime. Remaining length is \(\gg X^{.006}\).

For completeness, (D) needs only the elementary Selberg upper sieve: let \(g(p)=\nu(p)/p\) for the one or two forbidden residues, \(k(p)=g(p)/(1-g(p))\), extended multiplicatively on squarefree divisors of the odd primorial to y. Sieve by a square of divisor weights with support \(d\le R=X^{.001}\). The minimum main factor is \(G(R)^{-1}\), \(G(R)=\sum_{d\le R}k(d)\); indeed by \(g([d,e])=g(d)g(e)\sum_{r\mid(d,e)}1/k(r)\) (all sums over squarefree supported d) take \(\sum_{r\mid d}\lambda_dg(d)=\mu(r)k(r)/G(R)\) for fixed r, the sum on the left here ranging over its multiples d. Inverting gives \(\lambda_1=1\), \(|\lambda_d|\le\prod_{p\mid d}(1-g(p))^{-1}\le3^{\omega(d)}\). Congruence rounding thus costs \(O(R^{2+o(1)})\), negligible. The product-model mean of \(\log d\) under weights k is \(\sum g(p)\log p\le2\log y+O(1)\), so at least half its mass lies below R by Markov. Hence \(G(R)^{-1}\ll\prod_{2<p\le y}(1-g(p))\ll\mathcal C(ah)/\log^2y\).

Uniform harmonic bounds, with \(t_0=1/\log y\), are
\[
 \sum_{a:\,P^+(a)\le y}\frac{\mathcal C(a) P_t(a)}{a^{1-t_0}}
       \ll (2+|t|)^C,\qquad
 \sum_{\substack{B\le 3X\\P^-(B)>y}}\frac{1}{B}\ll\frac L{\log y}.
\]
The first follows by logarithm of the Euler product, since \(p^{t_0}\le e\) and the tail of powers \(\nu\ge2\) is bounded. For the linear terms split at \(p=X^{1/\max(1,|t|)}\); below, use \(\sum_{p\le z}(\log p)/p\ll\log z\), above use \(\sum 1/p\le \log(2+|t|)+O(1)\) over the relevant interval. The second follows by taking the product over \(y<p\le3X\). It remains valid with an extra weight \(B_{\rm band}^{t_0}\) on the full prime-power part of B supported in \(y<p\le y^2\), because \(\sum_{y<p\le y^2}1/p=O(1)\) and \(p^{t_0}\le e^2\). Likewise the harmonic sum over integers composed only of band primes, with that extra weight, is \(O(1)\).

Using (D) without the level-selection condition now costs at most \(O(X\kappa_j^{-4})\) per j, integrating the polynomial factors against the rapidly decreasing \(\widehat F\). To sum over j, for \(j>0\) the previous threshold \(y^2\) failed. Thus one of
\[
           ah,\quad (BQ)_{\rm band},\quad (d_*e_*)_{\rm band}
\]
exceeds \(X^{.001}\). In the first two cases harmonic Rankin with \(t_0\) gains \(\exp(-.001/\kappa_j)\). In the last, multiply band-prime factors with multiplicity until their product r first exceeds \(X^{.0005}\). Then \(r\le X^{.0005}y^2<X^{.001}\), and \(r=r_1r_2\) with \(r_1\mid d_*,r_2\mid e_*\). Sum over all such pairs by the enhanced (D) and apply harmonic Rankin in both band variables, gaining \(\exp(-.0005/\kappa_j)\). This overcount is legitimate for absolute values. Since \(\sum_{j>0}\kappa_j^{-4}e^{-.0005/\kappa_j}<\infty\), (C) follows.

## 4. What is and is not bought

A fixed finite collection of levels suffices at any given absolute accuracy in units X. For those levels all rough factors have bounded multiplicity (the constants are not small). Fourier tails can be discarded uniformly by rapid decay. In particular the *necessary next estimate* is not a uniform log-power gain for each moving pair of Möbius sums: it would suffice to control the signed aggregate of the bounded-mass clusters at finitely many levels below the negative threshold \(-(S-\epsilon)X\) in magnitude on the negative side, with all discarded tails smaller than the margin. None of (A)–(D) controls that sign. In particular the small-factor-free cluster \(a=h=1\) survives; its true rough restriction is not removable using a fixed-form unweighted correlation theorem. This is a new budget for a different regrouping, not a proof that arbitrary individual determinant-two rows are small.
