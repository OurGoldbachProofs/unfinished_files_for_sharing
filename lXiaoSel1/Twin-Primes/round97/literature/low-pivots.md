# R97-L18 · Two near-middle products at each high odd order of the sharp term

**Status.** Absolute localization in the low part of [R97ℓ](../lead/annulus.md), at the actual shift, and an exact choice of the remaining sign. Not a signed estimate. The high part uses [R97-L17](cap-mass.md); the two parts are disjoint. No priority claim.

## 1. One distinguished minimum, two indistinguishable sides

Use \(h=2\) or \(-2\) separately, \([f]=H^{-1}\sum_{X<n\le 2X}1_{\mathbb P}(n+h) f(n)\), \(H=\mathfrak S_2X/\log^2 X,\ \mathfrak S_2=2\prod_{p>2}(1-(p-1)^{-2})\) over primes. Take X to infinity first at **fixed** order l. On squarefree n of order \(l\ge3\), write \(x_i=\log_n p_i\) and \(x_S=\sum_{i\in S}x_i\). Let \(t=x_1\) be the minimum after relabelling, \(p=p_1,\ v=\log(1/t)\). Pair each subset not containing 1 with its extension by 1:
\[
 A(x)=\sum_{x_S<1/2}(-1)^{|S|}
   =\sum_{S\subseteq\{2,\ldots,l\}} (-1)^{|S|}1_{\{1/2-t<x_S<1/2\}}.
                                                               \tag{1}
\]
Equality at either end is impossible since n is not a square. For \(T=\{2,\ldots,l\}\setminus S\), \(a=\prod_{i\in S}p_i,\ b=\prod_{i\in T}p_i\), the test is equivalent to \(p^{-1}<a/b<p\). Both sides are nonempty since \(t\le1/l<1/2\). When l is odd, a and b have the **same** parity of order and the two terms have the **same** sign; this sign is \(\mu(a)=\mu(b)\), not \(\mu(a)\mu(b)=1\). Use \(A^\#\) for the number of S on the right of (1), counting both orientations.

Let
\[
 \alpha_l=\exp(-l^{3/4}),\quad
 Z_l(x)=\sum_i\min(x_i,\alpha_l),\qquad D_l=8l\alpha_l/\log l.
\]
Call a list accepted if
\[
           .22l<v<2.8l,\qquad Z_l<D_l .                              \tag{2}
\]
Then at all sufficiently large l
\[
 \boxed{\ \limsup_X[1_{\mu^2(n)=1,\ \Omega(n)=l,\ \neg(2)}A^\#]
                                     \ll e^{-l/50}.\ }                \tag{3}
\]
In particular, this is a bound with the absolute value **inside each paired incidence**, not just inside each order.

## 2. A pivot on each side

Write \(d\mu_l^1=\prod_{i<l}dx_i/(l!\prod_i x_i)\) on the positive simplex of total 1. We use the same actual upper transfer as [R97ℓ (3)](../lead/annulus.md): for nonnegative piecewise continuous weights on compact cuts, the bracket limsup is bounded by an absolute constant times \(l^2\) times the ordinary shape integral. Indeed hold all but a largest prime fixed (its exponent is at least \(1/l\)); apply the two-root upper sieve to that prime and its linear translate after multiplication by the fixed other primes. The extra local product tends to 1 at fixed cut. Restoring the reciprocal of the eliminated coordinate only increases the bound, and symmetry recovers the factorial. All our tests are invariant under relabelling, have only finitely many pieces at fixed l, and can be majorized from compact boxes. For the exceptional case \(Z_l=D_l\) on a positive-volume cell one can use the continuous majorant below regardless of equality.

For clarity, removing the compact lower cut at fixed l in this **sharp** application does not require continuity at zero. At \(t\le\eta<1/4\), both S and T have mass at least \(1/4\). Fix the minimum prime p and all except a largest prime on each of S and T. Both of these two primes have exponent at least \(1/(4l)\). The S pivot has reciprocal cost \(O_l((\log p+1)/\log X)\), since (1), with \(\log_X n=1+O(1/\log X)\), confines its log to an interval of length \(O(\log p+1)\); use the ordinary prime upper bound on dyads. The T pivot pays the two-root price. Each other fixed prime has harmonic cost \(O(1+\log(\log X/\log p))\) by Mertens. Thus, with \(L=\log X\), the omitted limiting price is at most
\[
 \ll_l\limsup_X\sum_{p\le(2X)^\eta}
 \frac{\log p+1}{p L}(1+\log(L/\log p))^{l-3}
 \ll_l \eta(1+\log(1/\eta))^{l-3}.
\]
For the last bound group \(\log p/L\) in dyadic intervals and use \(\sum_{p\le z}(\log p)/p\ll\log z\). The two-root correction even with small primes is \(O_l(1)\). At fixed l the extra tilt below is bounded. We may now pass to the full **ordinary upper integral** with its absolute leading constant, taking \(\eta\downarrow0\) before varying l.

For \(l\ge5\) one has \(t\le1/5\). Let \(H_0(x)\) be a continuous scalar weight between 1 and R. At fixed l, for any interval J,
\[
 \limsup_X[1_{\mu^2(n)=1,\Omega(n)=l,\ v\in J}\,A^\#\prod_iH_0(x_i)]
 \ll l^4R^3\int_{J\cap[0,\infty)}
       e^{-v}\frac{(2v+2D)^{l-3}}{(l-3)!}\,dv,\qquad
 D=\int_0^1(H_0(z)-1)\,\frac{dz}{z}<\infty .                           \tag{4}
\]
Indeed distinguish the smallest coordinate and two largest side pivots. There are \(l(l-1)(l-2)\) choices; these leave \(1/(l-3)!\) of the original factorial. Remove the two pivot reciprocals at a cost at most \(16l^2\) and the three distinguished weights at \(R^3\). Use one pivot as dependent coordinate; the other is in a range of width t by (1) after all others are fixed. This changes \(dt/t\) to dt, hence to \(e^{-v}dv\). Each of the remaining \(l-3\) coordinates has two available sides and integral at most \(v+D\) between t and 1 once all other restrictions have been dropped. No factor \(2^l\) occurs beyond these individual choices.

## 3. Two large deviations

First put \(H_0=1\). Relative to (4) the common factor is \(2^{l-3}\) and the remaining distribution is Gamma of shape \(l-2\), rate 1. For either bad endpoint \(c=.22,2.8\) use the exponential moment at \(1-1/c\), of the appropriate sign. Its half-line price is at most
\[
 \ll l^4 2^{l-3}\exp((1-c)l)c^{l-2}
 \ll l^4\exp\{(1-c+\log(2c))l\}.
\]
The exponents are less than \(-.04\) and \(-.07\), respectively.

Next set \(R=l^{1/8},\ H_0(z)=R^{\min(z/\alpha_l,1)}\). Then \(D\le R(1+l^{3/4})\) by convexity as in L17. Take the complete interval in (4) and substitute \(v+D\) to bound its integral by \(2^{l-3}e^D\). On \(Z_l\ge D_l\) the tilt product is at least \(\exp(l)\). The total price is thus at most
\[
        \exp\{-(1-\log2)l+O(l^{7/8}+\log l)\}.
\]
This proves (3). There is no assumption of uniformity in l before the X-limit.

## 4. Matching geometry, not matching signs

For retained (1) at sufficiently large l the distinguished p satisfies \(x_1<e^{-.22l}<\alpha_l\). Remove from a and b every coordinate at most \(\alpha_l\), leaving \(a_0,b_0\). Put \(m=n/(a_0b_0)\), including p. The bounds are
\[
 1/2-D_l<\log_n a_0,\log_n b_0<1/2,\qquad
 \log_n m<D_l,\quad \Omega(a_0b_0)<8l/\log l,\quad P^+(m)\le n^{\alpha_l}.
\]
Indeed for the first inequality, adding back p and all omitted coordinates from its own side gives mass greater than \(1/2\). The sign in (1) still reads the split of m, not just the two large products.

For sufficiently large J and \(J\le k+1\), keep the low orders \(3,\ldots,J-1\) in [R97ℓ (1)](../lead/annulus.md) exactly as there. At \(J\le l\le k+1\) odd use (1)–(2) in place of the old low summand. In this range (2) implies \(\min x_i>e^{-14k}\). On the high term \(k+2,\ldots,80k\) impose (1) of L17 with \(d=1/3,\gamma=1/4,C=40\). Call the resulting composite-only statistic \(Q_{J,k}^*\), keeping the original minus sign on the high part. Then
\[
  \limsup_X|B_X+[Q_{J,k}^*]|\ll e^{-k/80}+e^{-J/50}.
\]
For example \(J=\lceil\sqrt{k}\rceil\) leaves only \(O(\sqrt{k})\) unmodified low orders. This neither proves a negative value for the statistic nor licenses cancellation of one low incidence against a high incidence at a different level.

Finite checks: low_pivots97.py tests (1), the parity and exceptional signs, and the two endpoint inequalities. They do not bound the limiting number of such integers.
