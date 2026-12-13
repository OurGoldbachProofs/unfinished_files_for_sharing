# Reflected Mangoldt moments on the ordinary Goldbach sequence

Fix \(b=5999/10000,\ t_0=b/(1+b),\ u=t_0(1-t_0)=59990000/255968001\). In this note \(n=N-p,\ L=\log n,\ X=\log N,\ H_N=C_NN/X^2\), with Guo's \(C_N\) (half the usual Goldbach singular series). We use a fixed central interval \(cN\le n\le eN\), \(0<c<e<1\), and write \(h=e-c\). Thus both \(p,n\asymp N\). All normalized leading terms below carry this length factor.

**Result.** Ordinary Bombieri–Vinogradov gives \(4uhH_N+o(H_N)\) for the short divisor part of the proposed quartic. The full reflected sum still needs a signed long-divisor estimate. Even granting the full-distribution benchmark without a loss, subtracting the rank-four term at a single tariff requires \(K_4<5.624765574\). A separate construction eliminates the long-divisor input genuinely, by a centered polynomial with a cubic zero at the square-root cutoff. For that construction, a necessary condition for the common-price positive-part method is a price **below 4 on the odd-rank nuisance alone**. This condition holds throughout a class of centered odd polynomials. These tests yield no unconditional \(G_1(1.5999)\).

## The quartic and the prime-power exceptions

Put \(\Lambda_j=\mu*(\log^j)\) and \(W=\Lambda_4-2L\Lambda_3+(1+u)L^2\Lambda_2\). The recursion \(\Lambda_{j+1}=D\Lambda_j+\Lambda*\Lambda_j\), with \(Df(n)=(\log n)f(n)\) a derivation for Dirichlet convolution, gives the exact all-integers identity
\[
W(n)-\Lambda^{*4}(n)
=uL^3\Lambda(n)+\sum_{de=n}\Lambda(d)\Lambda(e)\,[uL^2-\log d\log e].
\]
For distinct primes \(r\le q\), the normalized two-prime term is \(2t(1-t)[u-t(1-t)]\), \(t=\log r/L\). Its sign is the desired one on either side of \(t_0\); the prime term is \(u\). The excess on squarefree rank four in \(W/L^4\) is \(24\prod_{i=1}^4t_i\). All other squarefree ranks at least three contribute zero to \(W\). The exact subtraction removes rank four without any modeling approximation.

The unwanted prime powers in the **subtracted arithmetic function** contribute \(o(H_N)\) in absolute value on the central interval. Pure proper prime powers number \(O(\sqrt N\log N)\) and their normalized weights are bounded (apply the displayed divisor identity). For a mixed pair with \(d=\ell^k,\ k\ge2\), its absolute normalized weight is \(O(\log\ell\,\Lambda(e)/X^2)\). For \(d>M\), drop the prime-complement restriction and use \(\sum_{e\le N/d}\Lambda(e)\ll N/d\). The result divided by \(H_N\) is \(O(\sum_{\ell^k>M,k\ge2}\log\ell/\ell^k)\), tending to zero. For each fixed \(d\le M\) coprime to \(N\), the two-linear-form upper sieve on \(e,N-de\), both prime, gives \(O_d(C_N N/X^2)\) possibilities uniformly in \(N\). One log from \(\Lambda(e)\) leaves \(O_d(H_N/X)\) after normalization. Proper powers \(e\) here are negligible by counting, and a common prime divisor of \(d,N\) would force \(p\) to equal that divisor. Let \(M\to\infty\) after the limit in \(N\).

If one instead prices \(\Lambda^{*4}\) separately, its proper-power terms obey the analogous bound. For \(d=\ell^k>M\) use \(\sum_{e\le y}\Lambda^{*3}(e)\ll y(1+\log y)^2\). For fixed \(d\), isolate the largest of the three remaining prime powers. Its length is \(\gg_d N^{1/3}\). Fix the other two, with product \(m\). For prime largest factor the two-form estimate at length \(N/(dm)\) costs \(O_d(C_N(N/m)\log\log N/X^2)\), since the extra singular factors dividing \(m\) cost at most \(O(\log\log N)\). Multiplying by the largest-factor log and summing the other two reciprocal \(\Lambda\) masses costs \(O(X^3)\) before division by \(X^4\). This yields \(o(H_N)\). When the largest factor is a proper power, counting at most \(O((N/m)^{1/2}\log N)\) such values and using \(m\ll_d N^{2/3}\) gives \(O_d(N^{5/6+o(1)})\) before normalization.

## What BV actually evaluates

The normalized full divisor expansion is \(\sum_{d\mid n}\mu(d)F(\log d/L)\), with
\[
F(z)=(1-z)^2(z^2+u),\qquad F(0)=u,\quad F'(0)=-2u.
\]
Take \(D=N^{1/2}/X^B\), with \(B\) supplied by BV for any fixed desired logarithmic accuracy. For each \(d\le D\) coprime to \(N\), the progression is the fixed residue \(p\equiv N\bmod d\). Maximal BV and partial summation permit the bounded smooth weight in \(p\), with uniformly bounded variation on the central interval. For common prime factors of \(d,N\) there is no contribution from central prime \(p\) for large \(N\): such \(p\) divides \(N\), and \(d\ge p\gg N>D\). Hence the short-root sum equals, up to \(O_A(N/X^A)\),
\[
\int_{cN}^{eN}\frac{dy}{\log(N-y)}
\sum_{\substack{d\le D\\(d,N)=1}}\frac{\mu(d)}{\phi(d)}F(\log d/\log y).
\]
The integral sign here acts on the entire following sum.

For completeness, the Dirichlet series of the coefficients in this finite moment calculation is \(\zeta(1+s)^{-1}G_N(s)\). The local factors of \(G_N\) are \((1-\mathbf1_{p\nmid N}p^{-s}/(p-1))/(1-p^{-1-s})\). Therefore \(G_N(0)=2C_N\), including the factor 2 at \(p=2\). The zeroth coefficient moment at \(s=0\) is zero and the first log moment equals \(-2C_N\). Higher fixed log moments are \(O((\log\log N)^{O(1)})\). One uniform justification is to put \(\delta=1/\log\log N\); the series of absolute coefficients of \(G_N\) at \(-\delta\) is \((\log\log N)^{O(1)}\). The local errors at primes not dividing \(N\) are summable, while for \(p\mid N\) split the Euler product at \(X^2\) and use \(\#\{p:p\mid N\}\ll X\) beyond that point. This also bounds fixed derivatives with additional powers of \(1/\delta\). In the convolution with \(\mu(m)/m\), truncate the \(G_N\)-factor at \(\sqrt D\) by Rankin's inequality. The classical zero-free-region Mertens bound for the remaining \(\mu(m)/m\) moments up to at least \(\sqrt D\) gives error smaller than every fixed inverse power of \(X\). Equivalently one can differentiate the partial sums by partial summation.

Thus **any fixed polynomial** in this short-root calculation has main term \((-2F'(0))hH_N+o(H_N)\). For the quartic this is \(4uhH_N\), with \(4u=0.937460928954\ldots\). This also agrees with the formal full-distribution moments \(2j\) for \(\Lambda_j/L^j\), namely \(2[4-2\cdot3+(1+u)2]=4u\).

The unproved tail is precisely
\[
R_F=\sum_{p,\ cN\le N-p\le eN}\ \sum_{\substack{d\mid N-p\\d>D}}\mu(d)F(\log d/L).
\]
On squarefree \(n\), substituting \(m=n/d\) introduces \(\mu(n)\mu(m)\). The complementary kernel is \(F(1-z)=z^2[(1-z)^2+u]\), with \(F(z)-F(1-z)=u(1-2z)\). It has both arithmetic tail signs. For instance a two-prime configuration with \(t<1/2\) fixed away from the cutoff has tail \(-F(1-t)<0\). Three distinct primes with all exponents below \(1/2\) and all pair sums above it have positive tail \(\sum_i F(1-t_i)\). These are support tests, not assertions about representations for every \(N\). For nonsquarefree \(n\), \(\mu(n/m)=\mu(n)\mu(m)\) generally fails. The prime-power bound above applies to the exact full reflected function and cannot be used to discard all squareful terms from an individual truncated divisor sum.

On the unit simplex the rank-four weight cancels the angular denominators and factorial: its full unpriced mass is \(1/6\). If \(\Lambda^{*4}/L^4\) admits upper price \(K_4\) on the full range, sufficient strict positivity requires
\[
\frac{R_F}{hH_N}>\frac{K_4}{6}-4u+o(1).
\]
At \(K_4=6.633834718896\) the right side is approximately \(+0.16817819\); even an \(o(H_N)\) tail would not pay that tariff. The no-tail threshold is \(24u=5.6247655737\ldots\). On the rough simplex \(t_i\ge100/1149\) the mass is only \((1-400/1149)^3/6=0.04616726\ldots\). Keeping the rough-region price above would require an effective average price below \(5.238159\) on its complement even with zero tail. Quoting just the smaller rough mass against the unrestricted \(4u\) discards part of the original term. Ford's Theorem 2 gives abstract sequences satisfying distribution at fixed level and global Möbius cancellation while all the generalized Mangoldt asymptotics fail. It establishes no sign for this special shifted-prime tail. [Ford, Theorem 2](https://arxiv.org/pdf/math/0401215)

## A truly short polynomial and its unavoidable odd-rank cost

Let \(f(t)=t(1-t)(1-2t)[t(1-t)-u]\). For squarefree \(n\) consider the exactly folded root \(T_f(n)=\sum_{d\mid n,\ d\le\sqrt n}\mu(d)f(\log d/L)\). It vanishes on primes and has value \(-f(t)\) on a semiprime with smaller exponent \(t<1/2\). Thus bad pairs are nonpositive. Since \(f(1-t)=-f(t)\), on odd squarefree rank \(T_f\) is half the full divisor finite difference. Direct calculation gives
\[
T_3=(\prod t_i)(5\sum t_i^2+6u-3),\qquad
T_5=120\prod t_i,\qquad T_k=0\quad(k\ge7\ {\rm odd}).
\]
For \(k=3\) use the product-box integral of \(-f'''/2\), with \(f'''(1/2+v)=6-12u-120v^2\). Both displayed nonzero terms are positive, since \(u>2/9\). Integration against labelled simplex measure divided by rank factorial gives masses \(u/2-1/24\) and \(1/24\), respectively. Together they give \(u/2\).

There is an endpoint issue if BV is applied to this exact half-root: it reaches \(D\), not \(\sqrt n\). For a simple zero at \(1/2\), summing absolute errors over the intervening divisors by Brun–Titchmarsh only gives \(O(H_N(\log X)^2)\). Repair it by replacing \(f\) with \(g=(1-2t)^2f\). This preserves the semiprime sign, centered oddness and \(g'(0)=-u\), and gives a cubic zero at \(1/2\). In the gap \(D<d\le\sqrt n\) the coefficient is \(O((\log X/X)^3)\), while the sum of the absolute progression counts there is \(O((N/X)\log X)\), by Brun–Titchmarsh and the reciprocal-totient sum. The gap is now \(o(H_N)\); exceptional \(p\mid N\) in this gap are also absent on the central interval. The BV computation therefore proves **unconditionally** that the exact, all-integers half-root for \(g\) sums to \(2uhH_N+o(H_N)\).

For any fixed centered odd polynomial \(g\) with \(g(0)=0\), the *signed* angular mass of all odd squarefree ranks of its half-root is \(-g'(0)/2\); the prime contributes zero. To verify the identity, first use \(g(s)=e^{zs}\) for the **full** difference over subsets of the prime positions. At total simplex length \(y\), its value before integration is \(\prod_i(1-e^{zt_i})\). The Laplace transform in \(y\) of the sum of the integrals, with \(dt_i/t_i\) and \(1/k!\), is
\[
\exp\left(\int_0^\infty e^{-wt}(1-e^{zt})\,dt/t\right)-1
=\frac{w-z}{w}-1=-z/w .
\]
Inverting and comparing powers of \(z\) gives \(-g'(0)\) for full differences of any polynomial. Only finitely many ranks enter a fixed coefficient. At \(y=1\) the even-rank full differences of a centered odd polynomial vanish by complement pairing, and its odd-rank half-root is half the full difference. This proves the mass claim. The positive-part mass is at least its signed mass.

In particular the repaired \(g\) has unconditional normalized main \(2u\) and odd nuisance positive-part mass at least \(u/2\). Even allowing zero cost for every even and squareful nuisance, charging the positive odd types at one uniform tariff \(K\) requires \(K<4\). At \(K=6.633834718896\) the odd-only ledger already exceeds the main by at least \(0.30863964\) per unit central length. This is a restriction of common-price accounting; a different sign-sensitive estimate of the actual shifted sum, cheaper type-specific tariffs, or a different family of polynomials would require separate work.
