# R2. A prime-sensitive Type II residual with exact local main term

Paper derivation for independent audit. Neither the remaining Type II inequality nor any twin-prime lower bound has been established.

## 1. Applicable sets and the estimate

Use \(I=(X,2X]\), \(L=\log X\), \(\mathfrak S=\mathfrak S_2\), \(H=\mathfrak S X/L^2\). Let \(b\) be the indicator of composites in I with **smallest** prime \(q>X^a\), restricted to any given q interval, and optionally to any fixed list of \(\Omega\) values. Here \(a>0\) is fixed. Examples include the signed annulus by linearity with bounded coefficients, and \(a=.156\), \(\Omega=2,3\), either \(q\le X^{.2}\), \(X^{.2}<q\le X^{1/3}\) or the remaining band. Write \(M_b=\sum b(m)\). The q, h coordinates are \(m=qh\), \(q\le h,\ P^-(h)\ge q,\ X<qh\le2X\); equality includes squares exactly once. This gives unique labels, and \(M_b=O_a(X/L)\) (e.g. count ordered prime tuples with factors \(>X^a\), using \(\pi(y)\ll y/\log y\) on the last factor and \(\sum_{X^a<p\le 2X}1/p\ll_a1\) on the rest).

Take \(U=V=X^{1/5}\), \(c_V(e)=\sum_{\ell\mid e,\ell>V}\Lambda(\ell)\). For every fixed \(A>0\):
\[
 \boxed{\sum_m b(m)\Lambda(m+2)=\mathfrak S M_b+
 {\cal T}(b)+O_{A,a}(X L^{-A}),\qquad
 {\cal T}(b)=\sum_{d>U,e>V}\mu(d)c_V(e)b(de-2).} \tag{1}
\]
All b outside I vanish. The proof also works for \(U,V\ge X^\epsilon\), \(UV\le X^{1/2-\epsilon}\) with fixed \(\epsilon>0\). The inputs are ordinary SW, the multiplicative large sieve, and the PNT with an arbitrary log-power error for Möbius. This is a reduction, **not** a Type II gain. No cancellation is inferred just from writing down \(\mu(d)\).

## 2. Product sequence distribution, including endpoints

For every fixed \(A>0\) and sufficiently large fixed B,
\[
 \sum_{\substack{k\le X^{1/2}L^{-B}\\ k\ {\rm odd}}}
 \left|\sum_{m\equiv-2\bmod k} b(m)1_{m\le y}
 -\frac{\sum_{m\le y} b(m)}{\varphi(k)}\right|
 \ll_{a,A}X L^{-A}\qquad(X\le y\le2X). \tag{2}
\]
The estimate is uniform in y **outside** the absolute-value sum; no maximal inequality in y is needed. We independently checked the rectangular argument in [the repository seat's R1 note, §2](../../round01/repository/two-shell.md), including its large-sieve and SW sources. Here are the adaptations for the actual ordered q cut and moving boundary in (2).

Divide the q range and h range into half-open cells of ratio \(1+\rho\), \(\rho=L^{-K}\). Enforce q primality in its axis, \(\Omega(h)\) in its axis and replace \(P^-(h)\ge q\) by its endpoint lower or upper requirement on each q cell. For the product interval \(X<qh\le y\) take inner and outer rectangular covers. Both counts and their principal masses are nonnegative. The symmetric difference lies either in a product strip of width \(O(\rho X)\) about X or y, or has a prime \(p\mid h\) in the q cell. Each actual or outer product has only \(O_a(1)\) eligible q labels. The latter error is
\[
 \ll X\sum_{q\ge X^a}^{\sqrt{2X}(1+O(\rho))}
 \frac{1}{q}\left(\rho+\frac1q\right)\ll_a X(\rho+X^{-a}),
\]
where q is prime. This includes possible coinciding primes at boundaries; the exact labels need no square correction. Hence the inner and outer total masses differ by \(O_a(X(\rho+X^{-a}))\), costing a further \(O(L)\) in the principal-term comparison after summing \(1/\varphi(k)\). Apply (2) on both covers and squeeze between them pointwise for each k. The O(polylog) rectangles are harmless by choosing the individual log savings and B after K.

In one rectangle at scales \(Q,Y,\ QY\asymp X,\ Q,Y\gg X^a\), the h coefficient is 1-bounded and the q coefficient is prime support on an interval. Every product is rough to at least \(X^a/2\). Thus replacement of the coprime principal sum by the full mass costs in total
\[
 \ll_a X \sum_{p>X^a/2}\frac1p\sum_{p\mid k,\ k\le X}\frac1{\varphi(k)}
 \ll_a X^{1-a}L.
\]
Indeed the number of products divisible by p is \(O_a(X/p)\), not an assumption of local independence. The prime 2 has no forbidden class among these odd m; only odd moduli appear. For nonprincipal characters \(k=fl\), f the conductor, retain \(1_{(q,l)=1}\) and \(1_{(h,l)=1}\) in the respective sequences. For \(f\le L^J\), SW on the q interval with the \(O(L)\) excluded primes gives arbitrary log savings, summing at cost \(O(L^{J+1})\). For \(f\sim F>L^J\) the multiplicative large sieve and Cauchy at fixed l, before \(1/\varphi(l)\), give
\[
 \ll \frac{\sqrt{(Q+F^2)(Y+F^2)QY}}F
 \ll X/F+X/\sqrt Q+X/\sqrt Y+F\sqrt X .
\]
Sum over dyadic conductors and l at cost \(O(L^2)\); pick J and B large. This proves (2).

## 3. Exact cancellation of the two Type I pieces

Vaughan's identity follows by expanding \(\Lambda=\mu*\log\), \(\log=1*\Lambda\), and \(\mu*1=1_{\{1\}}\). At \(n=m+2>V\) it gives
\[
 \Lambda(n)=
 \sum_{d\mid n,d\le U}\mu(d)\log(n/d)
 -\sum_{d\ell\mid n,d\le U,\ell\le V}\mu(d)\Lambda(\ell)
 +\sum_{de=n,d>U,e>V}\mu(d)c_V(e).
\]
In each of the first two terms use (2): d or \(d\ell\) is odd, and for the second sum \(\sum_{d\ell=k,\ldots}|\mu(d)|\Lambda(\ell)\le\log k\). For the first term separate \(\log n-\log d\) and apply partial summation to \(\log n\); the integrated sum of absolute errors is bounded by (2) uniformly in the integration endpoint. Thus it suffices to compute
\[
 I_1(n)=\sum_{d\le U,\ d\ {\rm odd}}\frac{\mu(d)\log(n/d)}{\varphi(d)},\qquad
 I_2=\sum_{\substack{d\le U,\ \ell\le V\\d\ell\ {\rm odd}}}
 \frac{\mu(d)\Lambda(\ell)}{\varphi(d\ell)} .
\]
For \(\Re s>0\),
\[
 F(s)=\sum_{d\ {\rm odd}}\frac{\mu(d)}{\varphi(d)d^s}
 =\frac{G(s)}{\zeta(1+s)},\qquad
 G(s)=(1-2^{-1-s})^{-1}\prod_{p>2}
 \frac{1-p^{-s}/(p-1)}{1-p^{-1-s}} .
\]
The coefficients of G are absolutely summable with weight \(n^{1/4}\): each odd Euler factor has total nonconstant absolute mass at this weight \(O(p^{-7/4})\). Also \(G(0)=\mathfrak S\). For the sum with \(p\nmid d\) one multiplies G by \((1-p^{-s}/(p-1))^{-1}\), with the same absolute bound uniformly over odd primes p since \(p^{1/4}/(p-1)\le3^{1/4}/2<1\). By PNT, \(\sum_{j\le u}\mu(j)/j=O_A(\log^{-A}u)\) and \(-\sum_{j\le u}\mu(j)\log j/j=1+O_A(\log^{-A}u)\) by partial summation and the simple zero of \(1/\zeta(1+s)\) at s=0. Convolve, splitting the G index at \(\sqrt U\); the tail has a power saving. Hence \(I_1(n)=\mathfrak S+O_A(L^{-A})\), and both the full and the p-coprime d sums without a logarithm are \(O_A(L^{-A})\) uniformly. For \(\ell=p^j\) use the exact
\[
 \frac{1}{\varphi(d p^j)}
 =\frac{1-1_{p\mid d}/p}{\varphi(d)\varphi(p^j)}.
\]
Consequently \(I_2=O_A(L^{-A})\) since \(\sum_{\ell\le V}\Lambda(\ell)/\varphi(\ell)\ll L\), allowing one extra log saving. This proves (1), including the correct sign and normalization.

## 4. Local Cramér comparison and units

For any fixed \(0<\beta<1\), let \(w=\exp(L^\beta)\), \(c_w=\prod_{p\le w}(1-1/p)^{-1}\), \(\Lambda_w(n)=c_w1_{P^-(n)>w}\). Then
\[
 \sum b(m)\Lambda_w(m+2)=\mathfrak S M_b+O_{A,a,\beta}(X L^{-A}).
\]
Indeed apply Bonferroni at two adjacent parities of order \(\asymp L^\kappa\) with \(0<\kappa<1-\beta\). All moduli are \(X^{o(1)}\), so (2) pays for the remainders. The model's omitted symmetric sums are bounded by the exponential tail with parameter \(\sum_{2<p\le w}1/(p-1)\ll\log L\), smaller than every fixed log power even after \(c_w=O(\log w)\). The resulting factor is \(2\prod_{2<p\le w}(1-(p-1)^{-2})=\mathfrak S+O(1/w)\). Thus \(\sum b(m)(\Lambda-\Lambda_w)(m+2)={\cal T}(b)+O_A(XL^{-A})\); the local correction has actually been computed.

For the Boolean prime detector, using the ordinary sieve \(N(R_a)=O_a(H)\), (1) implies
\[
 L N(b)=\mathfrak S M_b+{\cal T}(b)+O_a(H+\sqrt X L^2)+O_A(XL^{-A}).
\]
Here \(N(b)=\sum_m b(m)1_{\mathbb P}(m+2)\); higher prime powers counted by the log weight and logarithm variation on primes are separately absorbed. Therefore the lead's \(.245t\) annular gate would follow along unbounded scales from
\[
 {\cal T}(1_{C_1}-(C/D)1_{D_0})\le (.245-\epsilon)\mathfrak S C ;
\]
the constant term cancels by **identical masses**, not by assuming \(C/D=1/4\). For a two-shell target \(N(b)\le(1+\delta)\mathfrak S M_b/L\), the corresponding sufficient Type II bound is \({\cal T}(b)\le(\delta-\epsilon)\mathfrak S M_b\) when \(M_b\asymp X/L\). Both are still open. The estimate applies to b supported on composite m; applying it to the prime indicator of m in order to infer the desired prime-pair conclusion would be invalid.
