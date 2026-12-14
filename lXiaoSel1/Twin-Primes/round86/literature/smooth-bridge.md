# R86 · Two exact-side substitutions: a smooth integer test and a neutral log tail

**Scope.** New derivations for this project's signed list. They are alternative representations, not improvements of the final error or claims of priority. Each uses the prime indicator, both shifts separately, with no conditioning on an unknown prime-pair count. No boundary cutoff may be imposed on the prime input to BV. References and complementary numerical tests are below.

## 1. Ledger and two targets

Set \(I=(X,2X], h=\pm2, L=\log X,\ \ell(y)=\log y/L,\ H=\mathfrak S_2 X/L^2,\ \mathfrak S_2=2\prod_{p>2}(1-1/(p-1)^2)\).
Let \({\cal P}_h(g)=H^{-1}\sum_{n\in I}g(n)1_{\mathbb P}(n+h)\).
Use the signed list of [R85a](../../round85/lead/phases.md) exactly:
\[
 w(t)=\tfrac12 1_{(.161,.170]\cup(.206,.46]}(t)+1_{(.46,\infty)}(t),\qquad
 f'(n)=-1_{\mathbb P}(n)+\sum_{\substack{n=pq\\p<q\ {\rm primes}}}w(\ell(p)).
\]
There is no square term. In the notation of [R84a](../../round84/lead/threshold.md) and [R85b](../../round85/lead/upper.md),
\[
 m=-1+\int_0^{1/2}\frac{w(t)}{t(1-t)}\,dt=-.212635489862452\ldots,\qquad R={\cal P}_h(f')-m+o(1).
\]
The benchmark \(\liminf R\le.71457\) is **not proved**. Set \(D=\sqrt X/L^C,\ Z=2X/D\), C any fixed sufficiently large BV constant below. All comparisons with real endpoints are literal. Define
\[
 b=-1_{\{1\}}+\sum_{p\le D}w(\ell(p))1_{\{p\}},\quad c=\mu*b,\quad
 T_D(n)=\sum_{d\mid n,\ d\le D}c(d),\quad S_D(n)=1_{P^+(n)\le Z}T_D(n).
\]
Here and below p always denotes a prime, * denotes Dirichlet convolution, \(P^+(1)=1\). We obtain
\[
 \boxed{R=2-m-{\cal P}_h(S_D)+o(1).} \tag{S}
\]
Thus a **lower** limsup for \({\cal P}_h(S_D)\) of at least \(2-m-.71457=1.49806548986245\ldots\) suffices in this ledger. The sign is important. This test has neither a prime n, nor any prime factor of n exceeding Z, nor any divisor label exceeding D. Smoothness of n is an actual additional constraint. It is **not** a claim of BV on a smooth subsample. Absolute price removed from the entire R at this stage: zero.

For a second test with **no smoothness constraint**, put
\[
 v(p)=\frac{w(\ell(p))}{1-\ell(p)}1_{p\le\sqrt X},\qquad
 a(d)=-\mu(d)+\sum_{p\mid d,\ p\le\sqrt X}v(p)\mu(d/p),\qquad
 A_D(n)=\sum_{d\mid n,\ d>D}a(d)\ell(n/d).
\]
Define v as zero beyond the cutoff before division. Then
\[
 \boxed{R=2+{\cal P}_h(A_D)+o(1).} \tag{A}
\]
This is the same test as (S), not a second contribution. It has a genuine shifted-prime axis, one marked prime at most in any summand, no special form on the large divisor d. The face \(d=n\) has log weight exactly zero, **for every n**, not a distribution hypothesis. In particular \(A_D(p)=0\) for every prime \(p\in I\). Neither test contains an estimated sign gain on its residual. A price on a restricted prefix must be charged on that prefix only, once.

## 2. The two uniform elementary prices used in both statements

For prime \(r\le\sqrt{2X}\),
\[
 \#\{s\ {\rm prime}:rs\in I,\ rs+h\ {\rm prime}\}\ll X/(rL^2).
\]
For r=2 there are no hits at scale. For odd r apply the upper-bound two-linear-form sieve to \(s,rs+h\) with \(s\asymp X/r\). At 2 and r the number of forbidden classes is one; at all other primes it is two. All singular factors thus have a uniformly bounded product after the usual Mertens normalization, including the single factor \((r-1)/(r-2)\le2\). Equivalently use the [fixed-U joint sieve (B)](../../round82/lead/unlocked-toolkit.zh.md) with \(U=r,\lambda=.4,K=1,Z(m)=1_{\mathbb P}(m)\), with no requirement on an unlocked divisor. The same argument with r=1 gives the prime-pair upper \(O(H)\). Consequently all semiprime hits used here, with smaller factor \(>X^{.161}\), cost \(O(H)\) by partial summation over r. Those with smaller factor in \((X/Z,\sqrt{2X}]\) cost \(O_C(H\log L/L)\), by \(O_C(1+\log L)\) dyads each with prime reciprocal mass \(O(1/L)\). These are upper estimates on actual co-prime hits, not an inference from how many semiprimes exist.

For odd moduli \(d\le D\) and any coefficients \(|\alpha_d|\le 10\), classical Bombieri–Vinogradov at each common endpoint gives
\[
 \sum_{d\le D,\ 2\nmid d}\alpha_d
 \sum_{n\in I}1_{\mathbb P}(n+h)1_{d\mid n}g_d(n)
 =
 \sum_{d\le D,\ 2\nmid d}\frac{\alpha_d}{\varphi(d)}
 \sum_{n\in I}1_{\mathbb P}(n+h)g_d(n)+O_A(XL^{-A}) \tag{B}
\]
for \(g_d=1\) or \(\ell(n/d)\), by partial summation (first sum absolute errors at each common endpoint, then integrate against the uniform derivative bound of 1/(LX) on the dyad). Use \(A\ge6,\ C=C(A)\) large, fixed. The residue \(h\bmod d\) is reduced. The usual Li comparison can be replaced by the prime counts after PNT and \(\sum1/\varphi(d)\ll L\). Even d have no hits. This is a classical moving square-root/log version; a statement only for each **fixed** exponent below 1/2 is not being silently strengthened. A source for this BV input is [Tao, Notes 3, Theorem 17 and Exercise 24](https://terrytao.wordpress.com/2015/01/10/254a-notes-3-the-large-sieve-and-the-bombieri-vinogradov-theorem/). Alternatively all limits below may be obtained by taking \(D=X^{1/2-\epsilon}\), using fixed-level BV and then letting \(\epsilon\downarrow0\); the two boundary costs are then \(O(\epsilon)+o(1)\), and the short price tends to the one stated. Do not assert a moving-level conclusion from that iterated limit alone.

## 3. Proof of (S): no extra rough mask in (B)

For \(P^+(n)=q>Z\), the factor is unique and \(n=qr\) with \(r<D\). The divisors of n at most D are **exactly** the divisors of r. Hence \(T_D(n)=b(r)\) since \(1*\mu=1_{\{1\}}\). The three exhaustive cases are:
* r=1: n is prime, value −1.
* r prime: \(r<q\); the value is 0 for \(\ell(r)\le.161\) or \(.170<\ell(r)\le.206\), is 1/2 on the two stated lower bands, and is 1 above .46. The exponent uses X, not n. There is no extra \(Y_{.161}(n)\) restriction in BV.
* r composite (including a square or any multiple of a forbidden prime): value 0 and n has at least three factors counted with multiplicity. In particular double-counting repeated factors by \(\mu(d)\) is avoided by keeping \(\mu(d/p)\) in c.

When \(P^+(n)\le Z\), n cannot be prime. Any nonzero \(f'(n)\) there has smaller factor \(>X/Z\). The preceding sieve pays this transition \(o(H)\). Thus exactly up to \(o(1)\),
\[
 {\cal P}_h(f')={\cal P}_h(T_D)-{\cal P}_h(S_D)+o(1). \tag{1}
\]
Only the first term uses BV. Its coefficients \(c(d)=-\mu(d)+\sum_{p\mid d}w(\ell(p))\mu(d/p)\) are bounded by 4 on \(d\le D\), since \(4(.161)>.5\).

Set \(M(y)=\sum_{j\le y,\ 2\nmid j}\mu(j)/\varphi(j)\). The [LD1 Euler computation](../long-divisors/ledger.md) gives \(M(y)\ll_A(1+\log y)^{-A}\) and \(\int_1^\infty M(y)\,dy/y=\mathfrak S_2\) by the Möbius PNT and partial summation. Indeed the first Dirichlet series is \(G(s)/\zeta(1+s)\), \(G(0)=\mathfrak S_2\). Now
\[
 \sum_{d\le D,\ 2\nmid d}c(d)/\varphi(d)
 =-M(D)+\sum_{X^{.161}<p\le D}\frac{w(\ell(p))}{p-1}M(D/p)+o(L^{-1}). \tag{2}
\]
Replacing \(\varphi(pj)\) by \((p-1)\varphi(j)\) when \(p\mid j\) costs \(O(L\sum_{p>X^{.161}}p^{-2})\), since \(\varphi(pj)\ge(p-1)\varphi(j)\). The marked-prime sum is **the entire leading term**, not zero. The portion \(p\le X^{.46}\) costs arbitrary inverse logs. Above it \(w=1\), and PNT gives
\[
 \int_1^{D/X^{.46}}\frac{M(t)}{t\log(D/t)}\,dt+o(L^{-1})
 =\frac{2\mathfrak S_2+o(1)}{L}.
\]
For the first equality interchange the j-sum and p-sum; both lower endpoints are \(\ge X^{.46}\) and the total \(1/\varphi(j)\) weight is \(O(L)\), so ordinary PNT with arbitrary log savings suffices. For the second, \(L/\log(D/t)\le1/.46\) and converges to 2 for fixed t. **Sign check:** \(b(p)=+w\), hence the price in \({\cal P}_h(T_D)\) is **+2**. By (1), this gives
\[
 \boxed{ R=2-m-{\cal P}_h(S_D)+o(1). } \tag{S2}
\]
The unproved sufficient lower limsup on \({\cal P}_h(S_D)\) is \(2-m-.71457=1.49806548986245\ldots\). Equivalently replace c by −c and reverse the sign of the statistic.

## 4. Proof of (A): exact endpoint, no Möbius square shortcut

The identity \(\mu*\log=\Lambda\) gives
\[
 \sum_{d\mid n}a(d)\log(n/d)
 =-\Lambda(n)+\sum_{p\mid n,\ p\le\sqrt X}v(p)\Lambda(n/p). \tag{3}
\]
There are \(O(\sqrt X L)\) nonprime powers in the first term. For \(n/p=s^k,k\ge2\), there are \(O(L\sum_{p\le\sqrt X}(2X/p)^{1/2})=O(X^{3/4}L)\) possibilities, including repetitions \(p=s\); all coefficients after division by L are bounded. The case \(n=p^2,\ p\le\sqrt X\) cannot occur on I. On a genuine semiprime with smaller \(p\le\sqrt X\), the larger \(q>\sqrt X\) so there is one mark only. Its coefficient after division by L is
\[
 v(p)\ell(q)=w(\ell(p))\left(1+\frac{\ell(n)-1}{1-\ell(p)}\right)=w(\ell(p))+O(1/L).
\]
The analogous prime discrepancy is \(O(1/L)\) per hit. By §2 these two errors cost \(O(H/L)\); missing pairs with smaller \(p>\sqrt X\) cost \(O(H/L)\) by a single dyad. Thus (3) gives \(L f'\) to total \(o(HL)\) with the *genuine* prime tester. This checks logarithmic weights rather than replacing one by a constant on all n.

For \(y\ge1\) put \(N(y)=-\sum_{j\le y,\ 2\nmid j}\mu(j)\log j/\varphi(j)=\mathfrak S_2+O_A((1+\log y)^{-A})\). In (B) use a and \(g_d(n)=\ell(n/d)\); \(|a(d)|\le7\). Uniformly on I the resulting inner principal coefficient equals
\[
 \frac1L\left[-\log n\,M(D)-N(D)
 +\sum_{p\le D,\ w>0}\frac{v(p)}{p-1}
  \{\log(n/p)M(D/p)+N(D/p)\}\right]+o(1/L). \tag{4}
\]
The repeated prime comparison is as in (2). **The M term with log(n/p) here is not negligible**: near \(p\sim D\), \(v(p)\log(n/p)=(1+o(1))L\); hence its contribution inside the brackets tends to \(+2\mathfrak S_2\) by the same integral argument. The N term tends to \(\mathfrak S_2\int_0^{1/2}w(t)dt/(t(1-t))\): use uniform convergence off a vanishing final interval and boundedness on it, then Mertens on each fixed interval. Consequently the short price is **m+2**, so that
\[
 \boxed{R={\cal P}_h(A_D)+2+o(1).} \tag{A2}
\]
The sufficient liminf on \({\cal P}_h(A_D)\) is \(\le-1.28543\). The two tests have opposite residuals up to \(-m\), not an extra saving. These endpoint terms cannot be omitted from either formula.


## 5. A common neutralization: separate the mark and the divisor cutoff

**This is the version to try.** Keep D and Z, but in both b and v set the mark to zero for \(p>D/L\); denote the resulting quantities by a superscript \(\circ\). In (1) the equality away from the smooth side still holds except when r is a prime \(D/L<r<D\). Its cost is \(O_C(H\log L/L)\) by §2, as is the cost of every dropped prime mark in (3) after dividing by L, with the same \(O(X^{3/4}L)\) prime-power exception. Pointwise claims outside this enlarged transition would be false without this qualification.

The portion \(p>X^{.46}\) of (2) now has leading integral
\[
 \int_L^{D/X^{.46}}\frac{M(t)}{t\log(D/t)}\,dt=o(1/L),
\]
since \(\int_L^\infty |M(t)|\,dt/t=o(1)\). The same estimate multiplied by \(O(L)\) holds inside (4) for its M term: \(v(p)\log(n/p)=L+O(1)\) uniformly on the high band, and the absolute-weight error uses \(\sum_{p>X^{.46}}|M(D/p)|/p\ll L^{-1}\) over \(p\le D\), by dyadic subdivision or the rapid log bound on M. The N term is unchanged in the limit. In particular
\[
 \boxed{R=-m-{\cal P}_h(S_D^\circ)+o(1)
             ={\cal P}_h(A_D^\circ)+o(1).}  \tag{N}
\]
A sufficient condition is now \(\limsup {\cal P}_h(S_D^\circ)\ge-m-.71457=-.50193451013754\ldots\), or equivalently \(\liminf {\cal P}_h(A_D^\circ)\le .71457\). **No numerical gain follows.** In fact subtracting (N) from (S), (A) proves the signed endpoint identities
\[
 {\cal P}_h(S_D-S_D^\circ)=2+o(1),\qquad
 {\cal P}_h(A_D-A_D^\circ)=-2+o(1).
\]
The first is a signed estimate on *smooth* n and the second on *long* labels, not on the whole residual. The apparent gain from discarding the endpoint is exactly offset by moving the principal comparison. Restricting these identities to a proper subfamily, an arbitrary Fourier block, or a lower-level presieve would need another proof.

### What is prior and what is being tested

The cofactor convolution and the one-dimensional joint upper sieve are classical; their precise toolkit incarnations are in [the attachment audit](../../round82/lead/integer-parity-toolkit-audit.md). The price mechanism for a single marked prime through a moving truncation is the one in [R76c §3](../../round76/correlation/qssxhh-tools.md). The signed list is fixed in R83, its phase compression in R85a, and the neutral gauge and \(M,N\) computation in [LD1](../long-divisors/ledger.md). The combination here isolates that same list on **smooth integers with only short divisor labels** by the exact complementary-factor split, identifies the common marked-endpoint price, and cancels it on both representations by leaving the displayed guard band. This is a new local derivation, not a claim that no analogous argument exists in the literature. [Numerical substitution script](trial_signed.py) checks the finite identities; it does not verify any asymptotic rate.
