# DZ · A real turning-point test with no prime–prime term

**Status.** The test in (1) is OPEN. The conditional transfer, sharp abstract threshold and counterchecks here are proved by finite algebra. The arithmetic calculations use [R76 §1](../../round76/lead/signed.md) as an internal input, not a published theorem.

## 1. A genuine arithmetic question

Let \(X\) range over positive integers, \(L=\log X,\ H=2\prod_{\ell>2}(1-1/(\ell-1)^2)X/L^2\), with primes \(\ell\). Count \(X<n\le2X\) for which **every** prime factor of \(n(n+2)\) exceeds \(X^{.265}\). Let \(A_j\) be the number with \(\Omega(n(n+2))=j\), divided by H; multiplicities count. For sufficiently large X only \(2\le j\le6\) occur. Write
\[
 p(x)=\sum_{j=2}^6 A_j x^{j-2},\quad
 D(r)=\tfrac12 p'(-r)=A_3/2-rA_4+3r^2 A_5/2-2r^3 A_6 .
\]
Is it true that
\[
 \boxed{\displaystyle \limsup_{X\to\infty}\min\{D(1),-D(6/5)\}\ \ge\ 3/100?}       \tag{1}
\]
This tests the same dyads; two separate upper limits do not suffice. The whole observable uses only \(j\ge3\). It asks about actual integers, not tables of independent one-site densities. For a positive solution one can equivalently produce, for each \(\epsilon>0\), arbitrarily large X on which both signed sums are at least \(3/100-\epsilon\). To refute it one must bound at least one of them away below the threshold for every sufficiently large X, allowing which one fails to depend on X.

The first-order strategy is to estimate the **strip for \(A_4\)** induced by the other three classes:
\[
 \frac{A_3/2+3r^2A_5/2-2r^3A_6+\eta}{r}\Big|_{r=6/5}
 \ \le A_4\le\ A_3/2+3A_5/2-2A_6-\eta,\quad \eta=.03-\epsilon .
\]
The strip is nonempty exactly when
\[
 A_3/2\ge(3r/2)A_5-2r(r+1)A_6+\frac{r+1}{r-1}\eta,\qquad r=6/5.
\]
Proving this necessary condition on real dyads is a useful smaller milestone; it is not sufficient. A suggested approach is to pair the \((2,2)\) and \((1,3)\) pieces of \(A_4\) *before* pricing the opposing \((1,2)\) and \((2,3)\) terms. In particular a prime endpoint must not be inserted into every class. The bound on the sum \(J\) below only supplies an upper price and does not give this strip.

## 2. How much additional information is needed?

Use [the three bounds and notation (1)](../../round77/sieve/zero-disk.md) with the numerical constants there. In this notation
\[
 (A_2,A_3,A_4,A_5,A_6)=(B,2u,d+2v,2e,h).
\]
Suppose in addition that on the same sequence as in (1),
\[
                   \max_{1\le r\le6/5}p(-r)\ge-.620-o(1).                           \tag{2}
\]
This is a very weak but still **unproved** lower test somewhere in the interval. In fact just \(D(1)\ge.03-o(1)\) suffices for the following implication in conjunction with (2). The role of the other endpoint of (1) is to force an interior minimum for the separate root approach in §3.

Here is the sharp joint price for (1) and (2) in the closed arithmetic bounds. Put
\[
 a=t-g,\quad \eta=.03,\quad E_0=(\eta-t+3g)/6,\qquad
 B_0=\frac{.96a+1.44\eta+.096 E_0-.620}{1.944}
       =.000194769420905\ldots.
\]
Then along such a sequence \(\liminf B\ge B_0\). To check this it suffices to use the closed finite tests, since any violating subsequence admits a convergent subtable with \(B\le B_0\) (the other entries are bounded by \(J\)), and the maximum is continuous. Assume \(B\le B_0\). Write \(s=r(2-r)\), \(l=r^2(3-2r)\), so \(s-l=2r(r-1)^2\ge0\). Eliminating \(A_4\) using \(D(1)\) gives
\[
 p(-r)=B-su-r^2D(1)+le+r^2(r^2-2)h .
\]
We have
\[
 u\ge a-B+e+h,\qquad
 3u\ge 2(t-B)+\eta-3e+2h
\]
by \(T\ge t,\ U\le g\) and \(D(1)\le u-2v+3e-2h\). To upper bound \(p(-r)\), drop the nonpositive h term and set h to zero in the bounds for u. As e increases, the lower envelope cost \(su-le\) is minimized at the crossing \(e=E_0+B/6\) since the two affine slopes are \(-s-l\) and \(s-l\). Consequently
\[
 p(-r)\le W_B(r)=(1+s)B-sa-r^2\eta-(s-l)(E_0+B/6).
\]
The polynomial \(W_B\) is convex on this interval since
\(W_B''=2(a-B)-2\eta-(12r-8)(E_0+B/6)>1\). Its maximum is therefore at an endpoint. Now \(W_B(1)=2B-a-\eta<-.620\) and \(W_B(6/5)=1.944(B-B_0)-.620\). This proves the implication. Omitting the second bound for u loses the .096 correction and would not suffice at .620.

The bound is attained in the finite model. Choose \(B=B_0,\ d=h=0,\ e=E_0+B/6,\ v=g-e,\ u=t-B-v\). Then \(T=t,\ U=g,\ J<1,\ D(1)=.03,\ D(6/5)<-.078,\ p(-6/5)=-.620\). This is not an assertion of realizability by primes.

## 3. What the test cannot establish

1. **Derivative alone.** Take \(B=0,\ u=1.02,\ v=.0975,\ d=u^2,\ e=uv,\ h=v^2\). All three prices hold and both derivative tests exceed .06 in their respective directions. The constant term remains zero. Replacing only B by one preserves the derivative data and also obeys the three inequalities.
2. **Value alone.** Take \(B=0,\ u=t,\ d=2t,\ v=e=h=0\). Then \(T=t,\ J=3t<j\), and \(p(-r)=2tr(r-1)\ge0\) throughout the interval, but \(D(1)=-t\). These two obstructions concern the given data, not impossibility of stronger estimates.
3. **Near collision.** If both derivative signs hold, \(p(-r)\) has an interior minimum. If that minimum also tends to zero in absolute value on the same sequence, the near-collision test of [R77s §5](../../round77/sieve/zero-disk.md) applies. In fact the real stationary point is already in \([1,6/5]\) in radius. Passing to a limit as above and using R77s §4 gives the stronger bound
\(\liminf B\ge H_0(6/5)=(6/11)(t-1.44g)>.251\). Neither a sign change of \(D\) by itself nor an approximate zero of \(p\) without simultaneous derivative information implies this result.

The one-site independence heuristic \(p(x)=(1+mx+nx^2)^2\), \(m\approx1.02,\ n\approx.0975\), only motivates the scales in (1) and the interval in (2). The first obstruction preserves exactly the nonconstant terms of that square. Therefore it would be invalid to deduce a value estimate merely by fitting its derivative.
