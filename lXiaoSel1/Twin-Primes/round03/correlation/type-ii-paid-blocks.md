# R3. Two positive-width signed Type II subfamilies removable on the actual 2/3 shells

Paper derivation for independent audit. No full Type II bound, no prime-pair lower bound, no priority claim. We use Pascadi's published-in-preprint convolution **estimate** with its explicit ranges, not a heuristic independence of prime factors and not a bare level of distribution for primes. These subfamilies are removed from a signed sum, not credited as a positive count of twins.

## 1. Normalization and exact statement

Let \(I=(X,2X], L=\log X,\ \mathfrak S=\mathfrak S_2,\ M_0=X/L,\ H=\mathfrak S X/L^2,\ U=V=X^{.2}\). Let \(b\) be the indicator of m in I, \(\Omega(m)\in\{2,3\}\), and
\[
 X^{.175}<q=P^-(m)\le X^{.20}.
\]
Either multiplicity separately, or any further subinterval of q, also works. Let \(M_b=\sum b(m)\), \(c_V(e)=\sum_{\ell\mid e,\ell>V}\Lambda(\ell)\). By the [R2 reduction](../../round02/correlation/vaughan-reduction.md),
\[
 \sum b(m)\Lambda(m+2)=\mathfrak S M_b+{\cal T}(b)+O_A(X L^{-A}),\qquad
 {\cal T}(b)=\sum_{d>U,e>V}\mu(d)c_V(e)b(de-2).
\]
In particular the local main term has not been removed by assuming its value on the true shifted primes.

In the table, \((u,v]\) always means \(X^u<\cdot\le X^v\). The d support \({\cal D}_i\) consists of \(d=rp\), where r is an arbitrary integer in its specified band and p is a prime in its specified band. The final column is an **optional** sub-band of the factor \(\ell\mid e\).

| i | r | p | resulting d range | optional \(\ell\) | resulting \(d\ell\) |
|---|---|---|---|---|---|
| 1 | (.12,.14] | (.155,.165] | (.275,.305] | (.23,.24] | (.505,.545] |
| 2 | (.14,.165] | (.17,.19] | (.31,.355] | (.20,.21] | (.51,.565] |

Each d in the table has one label since \(p>r\) and p is the unique largest prime factor; \(\mu(d)=-\mu(r)\), with squares in r giving zero. The two d families are disjoint. They are **not all d in those exponent ranges**. Each optional box of \(d\ell\) lies entirely above the ordinary BV exponent; the second d band lies entirely above the direct \(d\le X^{.3}\) range for the full \(c_V\) estimate at this choice of V.

**Claim.** For \(i=1,2\), every fixed \(A>0\),
\[
 \sum_{d\in{\cal D}_i,e>V}\mu(d)c_V(e)b(de-2)=O_A(X L^{-A}). \tag{1}
\]
The same estimate holds if \(c_V(e)\) is replaced by \(\sum_{\ell\mid e,\ \ell\ {\rm in\ optional\ band}}\Lambda(\ell)\). For i=1 only, the q lower cutoff may also be .156. The optional estimate shows cancellation among terms with \(d\ell\) beyond BV without borrowing a cancellation from the other \(\ell\) ranges. It must **not** be deducted twice from (1).

## 2. A common signed-divisor estimate

For \(\ell\) in the optional range or for \(1\le\ell\le V\), we prove
\[
 {\cal R}=\sum_{r,p,\ell\ {\rm odd}}-\mu(r)\Lambda(\ell)
 \left(\sum_{m:\ rp\ell\mid m+2} b(m)-\frac{M_b}{\varphi(rp\ell)}\right)
 \ll_A X L^{-A}. \tag{2}
\]
The size factors in (2) are table-specific. Even divisors never occur because m and \(m+2\) are odd. We include **all** prime powers in \(\Lambda(\ell)\).

### Separating m and keeping exact labels

The exact representation of m is \(qh\) with q prime, \(X<qh\le2X,\ P^-(h)\ge q,\ h\ge q,\ \Omega(h)\in\{1,2\}\). It includes equal least factors and counts each m once. Use separate half-open rectangular cells in q and h with ratio \(1+L^{-K}\), using the enclosing dyadic scales N and M. The q range and its endpoints can be intersected exactly with each q cell. The combined boundary discrepancy in the product and order cutoffs is \(O(X L^{-K}+X^{1-.175})\) labelled products by the argument in R2 §2 (use .156 if applicable); each product has bounded multiplicity since all q are larger than a fixed power of X. One can simply take outer boxes with \(P^-(h)\) at least the lower q endpoint. The indicator on h then does not depend on q within a box. For every modulus \(k=rp\ell\) the absolute value of its combined coefficient before dyadic partition is at most \(\sum_{\ell\mid k}\Lambda(\ell)=\log k\), by uniqueness of \(rp\) at fixed \(\ell\). Thus on an integer m the absolute divisor contribution is bounded by \(O(L\tau(m+2))\). By Cauchy and \(\sum_{n\le3X}\tau(n)^2\ll XL^3\) (e.g. \(\tau^2\le\tau_4\)), the boundary costs \(O(X L^{(5-K)/2}+X^{1-.175/2}L^{5/2})\), adjusted at .156. The model boundary costs \(O((XL^{-K}+X^{1-.175})L^2)\), since \(\sum_{k\le X}1/\varphi(k)\ll L\). Choose K large after A. Hence we may prove (2) on the O(polylog) rectangles. Neither a moving q phase nor a Siegel–Walfisz estimate on the short cell length is assumed.

### Actual residue and exponents

In one rectangle apply [Pascadi v2, Definition 4.3, Proposition 4.4, (4.15)](https://arxiv.org/html/2505.00653v2#S4) at \(x=X\) with fixed residue \(-2\), \(N\) the q scale and \(M\) the h scale, \(MN\asymp X\). The q coefficient is the prime indicator on an interval in a dyad, hence supported on \(P^-(q)\ge X^{1/(\log\log X)^3}\) eventually. It satisfies Definition 4.3 by Siegel–Walfisz on both endpoints for small moduli, trivial progression size and the reciprocal totient bound for larger moduli, with an auxiliary divisor condition excluding at most \(\tau(d')\) primes at parameter \(d'\). The h coefficient, including the true multiplicity restriction, is 1-bounded. After ordinary dyadic splits take
\[
 Q_1\leftrightarrow r,\qquad Q_2\leftrightarrow\ell,\qquad Q_3\leftrightarrow p ,
\]
with separate coefficients \(-\mu(r)\), \(\Lambda(\ell)/L\), \(1_{\mathbb P}(p)\), all restricted to odd values. They are 1-bounded. The factor L and all dyadic losses can be absorbed by taking an arbitrarily high log saving. No pairwise coprimality of the three moduli is required by Proposition 4.4.

The table below bounds exponents of \(Q_1,N^2 Q_2 Q_3^2,N^2 Q_2^5 Q_3^2\) up to \(O(1/L)\) endpoint perturbations. In all cases \(N\gg X^{.175}\) (or \(X^{.156}\) for family 1).

| Family | \(\ell\) | \(Q_1\) | \(N^2 Q_2 Q_3^2\) | \(N^2 Q_2^5 Q_3^2\) |
|---|---|---:|---:|---:|
| 1 | optional | .14 | .97 | 1.93 |
| 1 | \(\le V\) | .14 | .93 | 1.73 |
| 2 | optional | .165 | .99 | 1.83 |
| 2 | \(\le V\) | .165 | .98 | 1.78 |

Thus \(Q_1\le N/X^\epsilon,\ N^2 Q_2Q_3^2\le X^{1-15\epsilon},\ N^2 Q_2^5Q_3^2\le X^{2-40\epsilon}\) even at \(\epsilon=.0001\), eventually. This proves the desired estimate with *coprime* principal mass. To replace it by \(M_b\), note that \((m,k)>1\) requires a prime \(t\gg X^{.175}\) common to m and k. At most \(O(X/t)\) such m exist for each t, up to bounded labels. The error is
\[
 \ll XL\sum_{t\gg X^{.175}}\frac1t
 \sum_{\substack{k\le X\\ t\mid k}}\frac1{\varphi(k)}
 \ll X^{1-.175}L^2,
\]
again adjusted at .156. In particular p may equal q; **we did not assume it never does**. Its effect is included in this estimate. This proves (2).

### The genuine local main term of (2)

For \(\ell=t^j\), t an odd prime, using \(p>r\),
\[
 \frac1{\varphi(rp\ell)}=\frac{1-1_{t\mid r}/t}{\varphi(r)\varphi(p\ell)}.
\]
This formula includes \(t=p\), when the numerator is 1 and \(1/\varphi(p\ell)\) must not be replaced by \(1/(\varphi(p)\varphi(\ell))\) as an equality. By the odd Möbius/totient estimate in [R2 §3](../../round02/correlation/vaughan-reduction.md), both \(\sum_r\mu(r)/\varphi(r)\) and \(\sum_{r:t\mid r}\mu(r)/\varphi(r)\) on the full odd r interval are \(O_A(L^{-A})\), uniformly in the odd prime t. Also
\[
 \sum_{p,\ell}\frac{\Lambda(\ell)}{\varphi(p\ell)}
 \le\sum_p\frac1{\varphi(p)}\sum_{\ell\le X}\frac{\Lambda(\ell)}{\varphi(\ell)}
 \ll L .
\]
Thus the entire principal term in (2) is \(O_A(XL^{-A})\), after choosing the log precision larger. This is cancellation in a signed arithmetic average; it is not a statement about an absolute value inside the r sum.

## 3. Finishing the full e part without a short-cofactor assumption

For \(m\in I\), \(rp\mid m+2\), one has \(e=(m+2)/(rp)>X^{.645}>V\). The optional \(\ell\) estimate follows at once from (2) with the evaluated principal term. For the full c use the **identity on every e**
\[
 c_V(e)=\log e-\sum_{\ell\mid e,\ell\le V}\Lambda(\ell).
\]
No term with a large \(\ell\) or short \(e/\ell\) has been discarded. The subtracted part was handled in (2). The first part has \(d=rp\le X^{.355}\), hence the ordinary product BV estimate (2) in [R2](../../round02/correlation/vaughan-reduction.md) with partial summation gives its main term
\[
 \sum_m b(m)\sum_{r,p\ {\rm odd}}\frac{-\mu(r)}{\varphi(r)\varphi(p)}
 \big(\log(m+2)-\log r-\log p\big)
\]
with error \(O_A(XL^{-A})\). The inner expression is negligible by the same r estimate and partial summation on r (the lower endpoint is a fixed positive power, so even the \(\log r\) sum on the interval is log-power small). This proves (1).

## 4. What is and is not removed

For the full \(b_{23}=1_{E_2\cup E_3}\) at \(a=.175\), take \({\cal T}_{\rm rem}\) equal to its R2 Type II sum **except** the two full d families on the small-q band treated here. The remainder on the other q bands is unchanged. Then
\[
 L N(E_2\cup E_3)=\mathfrak S M_{23}+{\cal T}_{\rm rem}+o(X/L).
\]
On the [sieve seat's .175 pack](../../round02/sieve/r2-175.md), \(M_{23}<2.155056 M_0\), \(N(R_a)>2.8618H\) and the higher shells cost less than \(.187H\) after accepting the grouped estimate. Thus \({\cal T}_{\rm rem}\le(.24-\epsilon)\mathfrak S M_{23}\) on unbounded common scales remains a sufficient, **unproved** input. The proof removes genuine positive-width exponent boxes, not a numerically certified percentage of this signed budget. It leaves, among other cases, d prime, d with no specified large prime and large parts of the d range. A moduli theorem for \(\ell\) in the optional band alone does not justify discarding the whole e sum; it is the separately proved log-complement estimate that allows that step.
