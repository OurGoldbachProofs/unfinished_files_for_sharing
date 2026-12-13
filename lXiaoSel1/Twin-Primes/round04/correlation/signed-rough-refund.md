# R4a. Exact large-divisor sign, and an actual rough-composite refund

Paper derivation for audit. The negative term below is a contribution from **composite outputs** \(n=m+2\), not a positive count of twin primes. The same B1 gate remains unproved. The displayed improvement is on a fixed positive-width part of the actual two-/three-prime shells, not on every q row.

## 1. Exact pointwise identity, including all prime powers

As in [R2](../../round02/correlation/vaughan-reduction.md), write \(I=(X,2X]\), \(L=\log X\), \(\mathfrak S=\mathfrak S_2\), \(t=\mathfrak S/L,\ H=tX/L\), \(b(m)=1_{E_2\cup E_3}(m)\) with \(P^-(m)>X^{.175}\), further restricted to the indicated interval for \(q=P^-(m)\). Either shell separately works. Let \(M_b=\sum b(m)\), \(N(b)=\sum b(m)1_{\mathbb P}(m+2)\). Set \(P^-(1)=\infty,\ P^+(1)=1\).

For fixed \(n=m+2>V\), let \(c_V(e)=\sum_{\ell\mid e,\ell>V}\Lambda(\ell)\). In
\[
 T(n)=\sum_{d\mid n,d>U}\mu(d)c_V(n/d)
\]
the summands with \(P^+(d)>U\) already satisfy \(d>U\). Exchange the order of summation. For every positive integer h,
\[
 \sum_{d\mid h,\ P^+(d)>U}\mu(d)
 =1_{h=1}-\prod_{p\mid h,\ p\le U}(1-1)
 =1_{h=1}-1_{P^-(h)>U}.
\]
Consequently
\[
 T(n)=T_{\rm sm}(n)-R(n),\qquad
 R(n)=\sum_{\substack{\ell\mid n,\ \ell>V\\ h=n/\ell>1,\ P^-(h)>U}}\Lambda(\ell)\ \ge0, \tag{1}
\]
where \(T_{\rm sm}\) restricts T to \(P^+(d)\le U\). This equality is exact, even when large primes repeat. The one-sided use of (1) requires a **nonnegative** b; it cannot be applied without reversing an inequality on a negatively weighted annulus.

Restoring the small d gives the stronger bookkeeping identity
\[
 \Lambda(n)+R(n)
 =\sum_{d\mid n,\ P^+(d)\le U}\mu(d)c_V(n/d)
 =\sum_{\ell\mid n,\ell>V}\Lambda(\ell)1_{P^-(n/\ell)>U}. \tag{2}
\]
For \(U=V=X^z\) the final expression equals \(\log n\) if \(P^-(n)>U\), and is nonnegative otherwise. On a squarefree n not rough it is zero. On arbitrary n the only extra contributions are from \(\ell=p^j>X^z,\ j\ge2,\ p\le X^z\). Their total on \(n\in I+2\) is \(o(X/L^A)\) for every fixed A: there are \(O(\sqrt X L)\) powers up to \(3X\), and on each dyadic block \(T<\ell\le2T\) the reciprocal sum is \(O(T^{-1/2}L)\). Multiply by \(L(X/\ell+O(1))\) in the corresponding sum. Proper powers of n themselves cost \(O(\sqrt X L^2)\). In particular when \(0<z<1/4\), R2 and (1) give
\[
 \begin{split}
 \mathfrak S M_b+\sum b(m)T_{\rm sm}(m+2)
   &=\sum_{P^-(m+2)>X^z} b(m)\log(m+2)+O_A(X/L^A),\\
 \sum b(m)R(m+2)&=
 \sum_{\substack{P^-(m+2)>X^z\\m+2\ \mathrm{composite}}}b(m)\log(m+2)
   + O_A(X/L^A).
 \end{split} \tag{3}
\]
Dropping all of R would therefore **only** give an ordinary rough upper sieve. The next step is essential.

## 2. A fixed band with a strictly positive refund beyond the 10/3 upper sieve

Suppose \(X^{.205}<q\le X^{.207}\), \(z=.20\). Then
\[
 \limsup_{X\to\infty}\frac{N(b)}{tM_b}
 \ \le\ \frac{10}{3}-
 \log\frac{.204}{.200}\ \frac{2}{.417}\log\left(\frac{.417}{.204}-1\right)
 \ <3.32924. \tag{4}
\]
The mass \(M_b\asymp X/L\) follows by ordinary prime tuple counting (the E3 interior is nonempty). The first term is **already** a bound for the .20-rough n, by the construction of the [R2 upper sieve](../../round02/repository/pascadi-upper.md), not just for prime n. Its large-prime Rosser support requires \(p_1^3<D=X^{.6-50\delta}\), so every sieve prime is \(<X^{.20}\); on .20-rough n the product majorant equals 1 and elsewhere is nonnegative. We use the exact q labels and negligible box-boundary costs of [R3a](../../round03/correlation/type-ii-paid-blocks.md). In the weighted version replacing \(\log n\) by L here costs \(O(X/L^2)=o(X/L)\).

For the subtraction choose the **prime** \(\ell\in(X^{.200},X^{.204}]\) and count n with \(\ell\mid n\) and \(P^-(n/\ell)>X^{.204}\). These n are composite, .20-rough, and \(\ell=P^-(n)\) is their unique label. Their entire mass is removed in the Boolean count. In the weighted count they contribute **the full \(\log n\)** to R: n has at least two distinct prime factors so \(\Lambda(n)=0\), and (2) applies. This is not the weaker single \(\log\ell\) contribution, and n is not counted a second time for a larger divisor.

### General eigenvalue-free lower-sieve calculation used here

For any fixed \(q\in(X^{u_-},X^{u_+}]\) in the b support and prime label \(\ell\in(X^\alpha,X^\beta]\), let \(C_b(\alpha,\beta)\) count these labeled products with \(P^-(n/\ell)>X^\beta\). In the present application a factorization choice is
\[
 Q_1\leftrightarrow\ell,\qquad Q_2\le X^{.25},\qquad Q_3\le X^{D-.25},
\]
where D is a **level exponent** and \(.25<D<.625-u_+\), \(\beta<u_-\). If \(2<D/\beta\le4\), then
\[
 \liminf_{X\to\infty}\frac{C_b(\alpha,\beta)}{tM_b}
 \ge \log(\beta/\alpha)\, G(D,\beta),\qquad
 G(D,s)=\frac2D\log(D/s-1). \tag{5}
\]
Here and below require the stated product/sieve supports to have \(D+\beta<1\) and the q axis to have fixed positive exponent.

Proof. Apply the lower linear sieve to the multiset of quotients \(n/\ell\) in these labels, with \(z'=\lfloor X^\beta\rfloor+1\), level \(X^D\), sieving odd primes. Equivalently sum the lower-sieve inequalities over prime labels with the same universal weights. Use [Lichtman, Theorem 2.10, (2.3)–(2.5), PDF p. 8](https://arxiv.org/pdf/2109.02851#page=8), including the well-factorable lower weights, as in [R2-BFI §2](../../round02/sieve/r2-bfi.md). The chosen principal mass is \(M_b\sum_\ell1/\varphi(\ell)\), density \(g(d)=1/\varphi(d)\) on odd squarefree d. If the sieve is stated with the **actual** mass instead, replace it by this one: the difference is \(O_A(X/L^A)\) by the product BV at \(\ell\le X^\beta\), \(\beta<.5\), and summing \(1/\varphi(d)\) costs \(O(L)\).

Each well-factorable piece splits into two 1-bounded coefficients at the levels indicated for \(Q_2,Q_3\). Restrict to odd squarefree \(z'\)-smooth d as in R2-BFI §2. Explicitly, smoothness and oddness are completely multiplicative twists. Expand \(\mu^2(d)=\sum_{h^2\mid d}\mu(h)\); for \(h\le L^8\), Fourier expansion of the exponent tests at primes dividing h costs at most \(3^{\omega(h)}\) completely multiplicative twists, absorbed by the arbitrary log saving. For \(h>L^8\) the trivial discrepancy \(O(XL/(\ell d))\), using \(d\ell<X\), gives \(O(XL^2/L^8)=o(X/L^2)\) after summing over d, h and \(\ell\) (the prime reciprocal mass is bounded). This meets the scale needed for (5).

Use [Pascadi v2, Definition 4.3 and Proposition 4.4](https://arxiv.org/html/2505.00653v2#S4) with \(a=-2\), \(N\) the q scale, \(M\) the scale of \(m/q\), \(NM\asymp X\). The q coefficient is prime on an interval, with the required SW and roughness; the complementary coefficient on \(m/q\) is 1-bounded, including \(\Omega\) and least-factor restrictions on separated rectangles. The R3a rectangle argument works also here: the combined absolute coefficient of a modulus k is bounded by the number of prime labels \(\ell>X^\alpha\) dividing k, \(O_\alpha(1)\), for each well-factorable piece upon recombination. The associated \(O(\tau(n))\) boundary cost is negligible by Cauchy with a sufficiently fine log mesh. This handles varying \(m\in I\), factor ordering and repeated q without assuming any SW for an arbitrarily short sequence in its own length.

Both of the last inequalities of Pascadi (4.15) hold with slack: their exponents are at most \(2u_++2D-.25\) and \(2u_++2D+.75\). The first is strict by \(\beta<u_-\). For (4), \(D=.417\), the last two exponents are .998 and 1.998. All dyadic factors and small-prime support twists therefore have room for a fixed sufficiently small \(\varepsilon\). In the principal mass replace the coprime m by all m at cost \(O(X^{1-.175}L^{O(1)})\) as in R3a; each common prime is at least \(X^{.175}\). The residual local correction
\[
 1/\varphi(d\ell)=(1-1_{\ell\mid d}/\ell)/(\varphi(d)\varphi(\ell))
\]
costs \(O(M_b L X^{-\alpha})\) or less. There is no assumption that \((d,\ell)=1\). The sieve product is \(\sim\mathfrak S e^{-\gamma}/(\beta L)\) (the 2-factor is included in \(\mathfrak S\)); the label mass tends to \(\log(\beta/\alpha)\). The lower function satisfies \(sf(s)=2e^\gamma\log(s-1)\) in the stated interval, giving (5) after sending the fixed approximation loss to zero. This is a signed discrepancy use, not an unrestricted BV assertion at the combined modulus.

Substitute (5) in the .20-rough upper bound to get (4). For a rational margin, \(\log y>2(y-1)/(y+1)\) at \(y>1\) gives a subtraction exceeding
\[
 \frac{2}{101}\cdot\frac{2}{.417}\cdot\frac{2\cdot .009}{.417}>.0040995.
\]
The result is compatible with the original \(H\) budget only after multiplying this coefficient by \(M_b/(X/L)\); no other region can be charged at this rate by (4) alone.

## 3. What this excludes

A literal counterfeit weight \(\Lambda_w(n)(1+\lambda(m))\), with \(w=\exp(L^{1/3})\), vanishes on the E3 input and doubles the presieved mass on E2. On the E2 part of the refunded region it is strictly positive, while the genuine \(\Lambda(n)\) is zero at every such point, with a provably positive number by (5). Thus this counterfeit violates the arithmetic support and (2); a more sophisticated countermodel allowed to move mass to unrelated outputs is not refuted by that observation alone. Neither the sign identity nor (5) proves that the unknown residual is small enough for the 1.24 target. The refund exploits real nonprime n within a crude upper model and does not count new prime pairs.
