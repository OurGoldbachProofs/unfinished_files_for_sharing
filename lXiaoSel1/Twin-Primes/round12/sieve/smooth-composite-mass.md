# R12 | Tightness of the full composite remainder under a smooth recentering

**Status.** Paper proof, independent review pending. This is a different reduction from [fixed-double-rough](../../round11/sieve/fixed-double-rough.md). It uses no large-modulus estimate or global roughness precondition. It gives uniform *absolute* tails, not the missing signed correlation and not a useful numerical value of its leading constant. The cutoff below stays fixed; there is no uniformity as its transition narrows.

## 1. Statement

Write \(L=\log X,\ \ell u=\log u/L,\ I=(X,2X],\ n=m+2,\ \omega(j)=\#\{p:p\mid j\}\).
Let \(V\in C_c^\infty((1,2))\) be nonnegative with integral one, \(S=2\prod_{p>2}(1-(p-1)^{-2})\), and \(B_V=\sum_{m\in I}V(m/X)1_{\mathbb P}(m)1_{\mathbb P}(n)\).
Fix a real smooth cutoff \(0\le\chi\le1\) equal to 1 up to .48 and 0 from .49 on. Set
\[
 A(j)=\sum_{d\mid j}\mu(d)\log(j/d)\chi(\ell d),\qquad T(j)=\Lambda(j)-A(j).
\]
For \(j>X\) prime, \(T(j)=0\) **exactly**. Then
\[
 L^2 B_V=SX+\sum_{\substack{m\in I\ {\rm odd}\\m,n\ {\rm squarefree\ composites}}}
      V(m/X)T(m)T(n)+o(X).                                      \tag{1}
\]
Write \(M_w(m)=w^{\omega(m)+\omega(n)}|T(m)T(n)|\), \(w\ge1\) fixed. On the full odd interval, uniformly for \(0<\alpha\le1\),
\[
 \sum_m M_w(m)\ll_{\chi,w} X,\quad
 \sum_{P^-(mn)\le X^\alpha}M_w(m)\ll_{\chi,w}\alpha X,\quad
 \sum_{p^2\mid mn\ {\rm for\ some}\ p}M_w(m)\ll_{\chi,w}X/L.       \tag{2}
\]
In particular a uniform tail for \(\omega(m)+\omega(n)\ge K\) is \(C_{\chi,w}Xw^{-K}\) with **any fixed** \(w>1\). All these statements remain true if \(|T(m)T(n)|\) is replaced by \(|A(m)A(n)|\).

Here is an additional projection bound. On the squarefree part, weight \(M_w\) also by the number of pairs \(d\mid m,e\mid n\) with \(\ell d\in J,\ell e\in J'\), intervals in \([a,1]\), \(a>0\), for which \(\sup J+\sup J'\le 1-c\) with \(c>0\). Then
\[
 \sum M_w(m)\,\#\{(d,e)\}\ll_{\chi,w,a,c}
       X(|J|+L^{-1})(|J'|+L^{-1}).                              \tag{3}
\]
The single-interval version omits the second factor and assumes only \(\sup J\le1-c\).
No assertion is made for simultaneous projections beyond the total exponent 1. In particular, (3) is **not** a tensor-product law.

## 2. Main terms

Expand \(\Lambda\Lambda=A\Lambda+\Lambda A-AA+TT\) over odd m. The three displayed accessible terms give \(SX+o(X)\) **each before the minus sign**, as in [R9, §2](../../round09/lead/power-fibers.md) and [R9 smooth version](../../round09/repository/smooth-cluster-budget.md). Here are details of the change in weights. Ordinary Bombieri--Vinogradov in reduced classes \(2\bmod d\) or \(-2\bmod e\), with partial summation, applies up to \(X^{.49}\) even paying one L in the coefficients; even prime powers omitted by parity are negligible. CRT for odd squarefree coprime d,e gives modulus \(2de\), with total rounding \(O_V(X^{.98}L^2)\). The local coefficients for the scalar and bivariate forms are respectively
\(\mu(d)/\varphi(d)\) on odd d and \(\mu(d)\mu(e)/(de)\) on odd coprime d,e. Factoring off \(1/\zeta(1+s)\) in each variable leaves absolutely summable kernels with \((ij)^{1/8}\) moment and sums \(S,2S\), respectively: for the scalar local factor at odd p this follows from
\((1-p^{-s}/(p-1))/(1-p^{-1-s})\), and for the double factor from
\((1-u-v)/[(1-u)(1-v)]\), \(u=p^{-1-s},v=p^{-1-t}\). At 2 divide 1 by the corresponding zeta-inverse factors.

Indeed, uniformly for \(i\le X^{.2},\ X\le x\le 3X\),
\[
 \sum_{k\ge1}\frac{\mu(k)}{k}\log(x/(ik))\chi(\ell(ik))=1+o(1).
\]
The part \(ik\le X^{.48}\) is the PNT logarithmic sum with \(Y=X^{.48}/i\) plus \(\log(x/X^{.48})\sum_{k\le Y}\mu(k)/k=o(1)\) for the additional part. On the transition, partial summation of the ordinary PNT with arbitrary log saving gives \(o(1)\). Larger i cost \(O(L^2)\) each coordinate with a power-saving coefficient tail. This argument is pointwise under the smooth integral at \(x=m\) or \(m+2\); no replacement of a logarithm by L before bounding a signed convolution is needed. The resulting parity factor \(1/2\) in AA gives S. Higher prime powers and the error replacing the two prime logarithms by L on the left in (1) are \(o(X)\) by their elementary count and the dimension-two Selberg upper bound, respectively. The squarefree restriction on the right will follow from (2).

## 3. One-level CRT upper bound with independently thinned residue classes

For \(s,t\ge0\) set \(b_s(j)=\prod_{p\mid j}w\min(2,s\ell p)\), taking distinct primes, and \(H=1+s+t\). For any fixed \(0<c<1\) and odd coprime \(d,e\) with \(de\le X^{1-c}\), put \({\cal C}(r)=\prod_{p\mid r,p>2}(p-1)/(p-2)\). We claim
\[
 \sum_{\substack{m\in I\ {\rm odd}\\d\mid m,\ e\mid n}}
        b_s(m/d)b_t(n/e)
 \ll_{w,c} \frac{X}{de L^2}\,{\cal C}(de)H^{C_{w,c}} .          \tag{4}
\]
For \(d=e=1,\ c=1/2\) the same bound holds with extra factor \(\alpha\) if \(P^-(mn)\le X^\alpha\), or \(L^{-1}\) if a prime square divides \(mn\), allowing the exponent of H to increase.

**Large factors.** Put \(Y=X^{c/(1000wH)}\). For either quotient \(U=m/d\) or \(W=n/e\), bound all prime factors above Y by \(2w\) per distinct prime. Take an integer \(h\ge 32/c\). If there are k such primes for U, the product r of the smallest \(\lfloor k/h\rfloor\) satisfies
\(r\le U^{1/h}\le X^{c/8}\) for large X, and
\((2w)^k\le(2w)^h((2w)^h)^{\omega(r)}\). Use the sum over all such squarefree r dividing U as an upper bound; use l for W. With \(B=(2w)^h\), the cost in each coordinate is at most
\[
 \sum_{\substack{r\le X^{c/8}\\P^-(r)>Y}}\frac{\mu^2(r)B^{\omega(r)}}r
       \le \prod_{Y<p\le 3X}(1+B/p)\ll_{w,c} H^B.                \tag{5}
\]
This is Mertens' estimate; if \(Y<3\) then \(L\ll_{w,c} H\). Odd m,n allow both r,l to be taken odd. For fixed r,l, nonempty support requires \((dr,el)=1\), and CRT leaves an interval of parameter length \(T_0=X/(derl)\ge X^{3c/4}\) before any additional small conditions. Ignoring parity for an upper bound does not affect the odd-prime sieve below.

**Small factors.** For each odd prime \(p\le Y\), independently forbid the congruence \(p\mid U\) with probability \(1-b_s(p)\) and the congruence \(p\mid W\) with probability \(1-b_t(p)\). These are probabilities by the choice of Y. The expected survival indicator is exactly the product of the desired small factors for the original odd m,n. Along the CRT interval U and W have steps \(el,dr\), respectively. When \(p\nmid de\), both classes exist and are distinct, since \(eW-dU=2\). If \(p\mid de\) exactly one class exists, the other form being constant nonzero. In each realization let \(\nu(p)\in\{0,1,2\}\) count forbidden classes.

For clarity, the ordinary Selberg square with support \(Z=X^{c/10}\) gives uniformly
\[
 \#\{\hbox{survivors}\}\ll T_0\prod_{2<p\le Y}(1-\nu(p)/p).
\]
Indeed ignore \(\nu=0\) primes. The main denominator sums \(\prod_{p\mid j}\nu(p)/(p-\nu(p))\) over squarefree supported \(j\le Z\). Under the untruncated normalized product weights, \(\mathbb E\log j=\sum_{2<p\le Y}\nu(p)\log p/p\le2\log Y+O(1)<\frac12\log Z\) for large X. Thus truncation retains at least half the mass. Inversion of the optimal Selberg weights gives \(|\lambda_r|\le\prod_{p\mid r}(1-\nu(p)/p)^{-1}\le3^{\omega(r)}\); counting the forbidden classes for each lcm therefore costs \(O(Z^{2+o(1)})\) in total rounding. This is absorbed since the product is \(\gg(1+\log Y)^{-2}\) and \(T_0\ge X^{3c/4}\). The same proof works for length at least \(X^{c/2}\).

By independence, the expected product is
\[
 \ll\frac{{\cal C}(de)}{(1+\log Y)^2}
   \exp\left(\sum_{2<p\le Y}\frac{b_s(p)+b_t(p)}{p-2}\right)
 \ll_{w,c}\frac{{\cal C}(de) H^2}{L^2}.
\]
The exponent is bounded by \(O(wH\log Y/L)\) if \(Y\ge3\), and zero otherwise. Summing (5) proves (4).

**Additional small-prime and square conditions.** Take \(d=e=1,c=1/2\). If \(X^\alpha>Y\) the factor \(\alpha\) is obtained at the cost of another \(O_w(H)\). Otherwise fix a prime \(p\le X^\alpha\) dividing m, retain \(b_s(p)\), and sieve the other primes after imposing \(p\mid m\) on the CRT interval. This divides the length by p and removes only one local product factor, costing at most an absolute constant. The same applies on n. Summation gives \(\sum_{p\le X^\alpha}(b_s(p)+b_t(p))/p\ll wH\alpha\); if \(X^\alpha<2\) the set is empty. For \(p^2\mid mn\) with \(p\le Y\) the same argument uses \(p^{-2}\) instead, yielding \(O(wH/L)\). The extra moduli up to \(Y^2\) keep the residual length above \(X^{c/2}\). For \(p>Y\) and \(H\le\sqrt L\), the total unweighted exceptional count is \(O(X/Y+\sqrt X)\), with \(Y\ge\exp(c\sqrt L/(1000w))\); Cauchy absorbs both weights since \(\sum_{j\le3X}(2w)^{4\omega(j)}\ll_w X L^{O_w(1)}\) by domination by a fixed divisor function. For larger H, (4) itself suffices after multiplying by \(H^2/L\ge1\).

## 4. Fourier completion and marked divisors

For \(j\in[X,3X]\) the product \(A(j)/L\) is a divisor sum of \(\mu(d)f_j(\ell d)\) with \(f_j(u)=(\ell j-u)\chi(u)\) on \([0,1.1]\), extended smoothly to compact support by a common cutoff. The same holds for \(T(j)/L\) with \(1-\chi\) in place of \(\chi\), because \(\sum_{d\mid j}\mu(d)\log(j/d)=\Lambda(j)\). Their Fourier transforms obey one common bound \(C_{N,\chi}(1+|s|)^{-N}\) for every N. Fourier inversion and
\[
 \left|\sum_{d\mid j}\mu(d)d^{is/L}\right|
   =\prod_{p\mid j}|1-p^{is/L}|
   \le\prod_{p\mid j}\min(2,|s|\ell p)
\]
show that \(w^{\omega(j)}|T(j)|\) and \(w^{\omega(j)}|A(j)|\) are dominated by \(C_{N,\chi}L\int_0^\infty b_s(j)(1+s)^{-N}ds\), even for nonsquarefree j. Apply (4) with \(d=e=1\), including its extra conditions, and integrate with N large depending only on w. This proves (2), and hence (1).

For (3), on squarefree inputs \(b_s(m)=b_s(d)b_s(m/d)\) and \(b_t(n)=b_t(e)b_t(n/e)\). Use (4) on the quotients and drop the mutual coprimality condition in the resulting nonnegative upper bound. We require
\[
 \sum_{\substack{d\ {\rm squarefree}\\\ell d\in J}}
        \frac{{\cal C}(d)b_s(d)}d
 \ll_{a,w} (2+s)^{C_w} (|J|+L^{-1}).
\]
Without restricting J, the Euler product up to \(3X\) is \(\ll_w(2+s)^{C_w}\): split the prime sum at \(X^{1/(1+s)}\), using \(\sum_{p\le u}\log p/p\ll\log u\) below and Mertens above, with \({\cal C}(p)=1+O(1/p)\). On J insert the upper bound \(1\le a^{-1}\sum_{p\mid d}\ell p\) and write \(d=pr\). For fixed r the inner sum of \(\log p/(pL)\) over \(\ell p\in J-\ell r\) is \(O(|J|+L^{-1})\) by the elementary Mertens estimate \(\sum_{p\le u}\log p/p=\log u+O(1)\). The factors \({\cal C}(p)b_s(p)\) are at most \(4w\). The unrestricted Euler bound on r proves the assertion. The same argument on e, followed by Fourier integration with N depending on \(w,c\), proves (3).

## 5. Meaning of these bounds

For any fixed absolute error in units X, it is enough to study one finite union of factor-count classes, all factors above a fixed positive power, and away from any fixed finite collection of single-divisor boundaries of exponents strictly between 0 and 1. One can take K large in (2), then \(\alpha\) small, then the widths in (3) small. This is an existence statement about a fixed finite reduction, not a practical enumeration: the constants in (5) and the required differentiability order are large. The projected estimates allow binned approximations by continuous weights on the remaining factor simplices; they do not identify the joint density in all coordinates. At fixed K and \(\alpha\), \(\omega=\Omega\) on the surviving squarefree classes.

The essential difference from [the R9 cluster argument](../../round09/repository/smooth-cluster-budget.md) is that the full recentered residue is estimated *after* summing all divisors on both sides. This permits a single sieve level, arbitrary exponential multiplicity moments, and marked small-factor/interval bounds. It gives neither an estimate after imposing a discontinuous large-product cutoff inside the divisor sums nor a numerical \(<S\) bound on the negative part of (1). The latter would be enough for twins and is not proved.
