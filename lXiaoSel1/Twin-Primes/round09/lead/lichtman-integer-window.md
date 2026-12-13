# R9 | An integer determinant-2 transfer without the function-field short-divisor input

**Scope.** This is an elementary reduction, not a proof of the missing long correlation. Source for the algebraic idea: J. D. Lichtman, [A short proof of the twin prime and Goldbach conjectures over Fq[T], v1](https://hexagonmath.org/pdf/2612.01398v1), pp. 1, 4–6, in particular (5), SHA256 9faf52e091bb8466ee8511dd2c351182e9b67be47cbe7fe8ac93a6c7465c4b6f. Only the affine parametrization is needed. The new cut is an integer argument and does not invoke the field's Proposition 1 or Proposition 2.

## 1. Exact normalization and the short term

Let \(X\) be a large integer, \(I=(X,2X]\), \(L=\log X\), \(n=m+2\),
\[
 S=2\prod_{p>2}(1-(p-1)^{-2}),\quad H=SX/L^2,\quad
 w=L^{1/10},\qquad D=\sqrt X e^{-w},\qquad z=\exp(L^{9/10}).
\]
Write \(\ell_m(d)=\log(\sqrt m/d)\). The divisor convolution, centered at the square root, gives for \(m>1\)
\[
 \Lambda(m)=\sum_{d\mid m}\mu(d)\ell_m(d).
\]
Indeed the added constant multiplies \(\sum_{d\mid m}\mu(d)=0\).
Let B count true twin pairs with smaller member in I. Then
\[
 {\cal T}=\sum_{m\in I}1_{P^-(n)>z}\Lambda(m)\Lambda(n)
           =L^2B+o(X).                                                \tag{1}
\]
Both bases of a true twin exceed z, and higher powers contribute \(O(\sqrt X L^3)\). Replacing the twin logs by L costs \(O(BL)=o(X)\) by the ordinary two-form upper sieve. Throughout (1), \(n\) is odd, hence so are all divisors of m and n. No condition on the input m other than its interval and parity is inserted.

Expand only the first von Mangoldt function. The contribution with \(d\le D\) is
\[
 \sum_{\substack{d\le D\\d\ {\rm odd}}}\frac{\mu(d)}{\varphi(d)}
       \int_X^{2X}\log(\sqrt t/d)\,dt+o(X)=SX+o(X).                    \tag{2}
\]
For the first equality initially replace the output by the prime-only log weight: higher powers cost \(X^{1/2+o(1)}\) even with the divisor weights, by the pointwise divisor bound. Its residue class is 2 mod odd d, and [ordinary Bombieri–Vinogradov](https://arxiv.org/html/2505.00653v2#S1) with partial summation pays the \(O(L)\) sup norm and bounded variation, since \(D\le\sqrt X L^{-A}\) for every fixed A eventually. Shifting interval endpoints by 2 does not alter the integral in the variable t=m.

For clarity the main-term constant is not an independence guess. Factor
\[
 \sum_{d\ {\rm odd}}\frac{\mu(d)}{\varphi(d)d^s}
    =\zeta(1+s)^{-1}A(s),\qquad
 A(s)=(1-2^{-1-s})^{-1}
   \prod_{p>2}\frac{1-p^{-s}/(p-1)}{1-p^{-1-s}}.
\]
The product for A has absolutely summable Dirichlet coefficients even with an \(n^{1/4}\) weight, by expanding each quotient. Thus \(A(0)=S\). In the convolution cut its index at \(\sqrt D\); the tail is \(O(D^{-1/8}L^2)\) with up to one log. For the remaining terms, the classical PNT bound for the Möbius summatory function, by partial summation, gives \(\sum_{k\le Y}\mu(k)/k=O_A((\log Y)^{-A})\) and \(\sum_{k\le Y}\mu(k)\log k/k=-1+O_A((\log Y)^{-A})\), uniformly for \(Y\ge\sqrt D\). This proves (2), including the sign.

## 2. An absolute bridge across the square-root cut

In the longer d terms pair complementary divisors of the output:
\[
 \Lambda(n)=\sum_{\substack{QZ=n\\ Q<Z}}
                  (\mu(Q)-\mu(Z))\ell_n(Q).
\]
At equality the omitted coefficient is zero. We can discard **all** pairs with \(D<d\le Qe^w\) at absolute cost
\[
                      O(XL^{-1/20}).                                 \tag{3}
\]
This distinction is essential: in the field proof the short range runs to degree \(101n/200\). We do not assume any such distribution statement for ordinary integers.

To see (3), put \(J=[\sqrt X e^{-2w},\sqrt X e^{2w}]\) and \(\tau_J(m)=\#\{d\mid m:d\in J\}\). In the discarded region \(d,Q\in J,\ \sqrt X<Z\le3\sqrt X e^{2w}\), and both centered logs are \(O(w)\). First,
\[
 \sum_I\tau_J(m)^2
 \le2X\sum_{d,d'\in J}\frac1{[d,d']}
 =2X\sum_{k\le\max J}\varphi(k)
       \left(\sum_{k\mid d,\ d\in J}\frac1d\right)^2
 \ll XL w^2 .                                                       \tag{4}
\]
The inner sum is at most \((1+4w)/k\); the use of \(2X/[d,d']\) bounds raw counts from 1, so no spurious sum of rounding errors occurs.

For the other side the genuinely needed bound is a **second moment**, not merely a pair count:
\[
 \sum_{n\in I+2,\ P^-(n)>z}\tau_J(n)^2
  \ll X\left(\frac{w}{(\log z)^2}+
             \frac{Lw^2}{(\log z)^4}\right)
  \ll X L^{-17/10}.                                                \tag{5}
\]
For two divisors \(Q,Q'\in J\), let \(k=(Q,Q')\), \(Q=kq_1,Q'=kq_2,n=kq_1q_2h\). Every one of the four factors is 1 or z-rough and greater than z. If \(q_1=1\), then \(q_2\le e^{4w}<z\), so \(q_2=1\) as well, and conversely. Also \(k/h=QQ'/n\) lies between \(e^{-4w}/3\) and \(e^{4w}\), so \(k=1\) if and only if \(h=1\). Each of these degenerate cases is just a factorization into two z-rough numbers of size in \([\sqrt X e^{-3w},\sqrt X e^{3w}]\), costing \(O(X w/(\log z)^2)\) by dyadic boxes. In the remaining case all four factors exceed z. There are \(O(L)\) dyadic scales for k, then \(O(w)\) scales for each \(q_i\), and \(O(1)\) for h. For each tuple of scales the count is \(O(X/(\log z)^4)\), even ignoring coprimality. Here and in the degenerate count we only require
\[
 \#\{Y<t\le 2Y:P^-(t)>z,\ t>z\}\ll Y/\log z \qquad (Y\ge z/2).
\]
This follows by the ordinary upper sieve to \(z^{1/10}\), or to a small fixed power of Y when smaller. There is no relative estimate in a short interval. This proves (5), including potentially unbounded divisor multiplicity.

Cauchy–Schwarz applied to (4),(5) now gives the absolute bound
\(O(w^2\sqrt{XLw^2\cdot XL^{-17/10}})=O(XL^{-1/20})\).
One may instead impose the simpler fixed \(z=X^{1/10}\): then the multiplicity of \(\tau_J(n)\) on the rough set is bounded, and the same bridge is even smaller. The subpower choice keeps later small-prime expansions inexpensive.

## 3. What remains after the bridge

Write \(m=B_0d\) with \(B_0,Q\) odd, \((B_0,Q)=1\), and \(P^-(Q)>z\) (allow Q=1). Let \(u\in[0,Q)\) satisfy \(B_0u\equiv-2\bmod Q\) and \(v=(B_0u+2)/Q\), taking \(u=0,v=2\) for Q=1. Thus
\[
 d=u+Qj,\qquad Z=v+B_0j,\qquad Qv-B_0u=2.                          \tag{6}
\]
Take all integers j in the interval determined by \(X<B_0d\le2X,\ d>D,\ d>Qe^w,\ Z>Q\). Restrict to \(P^-(Z)>z\) in the summand, which also enforces parity. There is no blanket lower bound on the number of rough Z or on their distribution inside a particular interval. **Before that restriction**, discard intervals of fewer than \(e^{w/2}\) integers. Indeed \(B_0Q<2Xe^{-w}\), so the total number of row indices is \(O(XLe^{-w})\). Since each summand is \(O(L^2)\), the extra cost is \(O(XL^3e^{-w/2})=o(X)\).

For the retained row family define
\[
 {\cal R}=\sum_{B_0,Q}\ \sum_j
  1_{P^-(Z)>z}\,
  \mu(d)(\mu(Q)-\mu(Z))\ell_m(d)\ell_n(Q).
\]
Unique factorization of the two complementary factors with \(Q<Z\) and (6) give
\[
                       L^2 B=SX+{\cal R}+o(X).                     \tag{7}
\]
Consequently \({\cal R}\ge-(S-\epsilon)X\) for a fixed positive \(\epsilon\) on unbounded scales would suffice. It is **not** proved; the estimate merely \({\cal R}\ge-SX+o(X)\) reproduces nonnegativity. This asks for a one-sided aggregate, not power cancellation on every affine pair. In particular (6) alone says nothing about cancellation. The polynomial derivative fibers \(r+s^p\), quadratic-discriminant formula and finite-field trace bounds on pp. 5–6 have not been imported.
