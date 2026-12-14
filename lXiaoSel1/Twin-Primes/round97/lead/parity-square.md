# R97m.2 · Signed square tests at fixed shift two

**Status.** Conditional reductions, not a proved positive lower bound. We use the true sample, the isometry, and the square tail of [R97m](moment.md). The first test below needs a centered linear combination; the second only needs a Liouville sum. The arithmetic inequality for the second is unconditional relative to the listed earlier sieve inputs. The required upper estimate of that Liouville sum is **open**. The comparisons are not additive.

## 1. A square with a controlled odd leakage

Use each \(h\in\{-2,2\}\) separately, \(P=1_{\mathbb P}\), \(H=\mathfrak S_2X/\log^2 X\) with \(\mathfrak S_2=2\prod_{p>2}(1-(p-1)^{-2})\) over primes, \([f]=H^{-1}\sum_{X<n\le2X}P(n+h)f(n)\), and \(B_X=[P(n)]\). Let \(v_d=\log_X d\) and \(\lambda(n)=(-1)^{\Omega(n)}\) with multiplicities. Let g be a fixed real step function with finitely many steps on \([0,1]\), supported in \([0,a]\), \(0<a\le1/2\), and \(\int g=1\); write
\[
 f(t)=\int_t^\infty g(v)\,dv,\quad
 R(n)=\sum_{d\mid n}\mu(d)f(v_d),\quad
 I=\int_0^1g^2,\quad N=I/2-1,\quad K=3.243310.
\]
Here \(N\ge0\). Put
\[
 U_X=[\lambda(n)R(n)^2],\quad V_X=[R(n)^2],\quad
 Z_X=[1_{\lambda(n)=-1,\ n\ {\rm composite}}R(n)^2].
\]
Then
\[
 0\le \limsup_X Z_X\le K N,\qquad U_X=V_X-2B_X-2Z_X .             \tag{1}
\]
In fact \(R(n)=1\) on primes. On the simplex of the ordinary prime-factor shape with total exponent 1, \(R\) limits to \(T_y g\) of [R97m (4)](moment.md). The odd layers cost exactly \(I/2\) there by reflection; the first layer costs 1. Use the **fixed-box** upper estimate in [LD12 §3 (6)](../../round89/long-divisors/riesz.md) on each remaining odd order. Only the box estimate, not the particular test used in LD12, is needed: the least prime is the SW axis with exponent bounded by \(1/3+o(1)\), and the other product has bounded multiplicity for every fixed order. Approximate the nonnegative continuous test on compact simplexes, then exhaust using [R97m §2](moment.md) for the small factors, repeats, and order tail (take any fixed \(1<\rho<3/2\)). This step is essential: no summation with an unproved cost uniform in the order. We use \(\Omega\), not \(\omega\), only in the exact pointwise parity, since repeats have negligible square mass. At \(a=1/2\), \(g=2\,1_{[0,1/2]}\), the leakage tends to zero: \(g+Jg\) is constant and \(T_y1=0\) in every layer of order \(>1\).

## 2. A centered test with a shorter divisor range

For the single ramp \(g=a^{-1}1_{[0,a]}\), define \(J_X=U_X-V_X+1/a\). By (1),
\[
       J_X+2B_X\ \ge\ 2K-(K-1)/a+o(1).                         \tag{2}
\]
This has a positive right side for \(a>(K-1)/(2K)\); at \(a=.35,.375,.40\) it gives respectively \(>.07716285,\ >.50445999,\ >.87834499\) in the limiting lower bound. If \(\liminf_X J_X\) is strictly below the right constant, then \(\limsup_X B_X>0\). The subtraction of \(V_X\) is part of the test. **No** approximation of \(V_X\) by \(1/a\) on the genuine shifted sample has been used or obtained for these radii. The test is just the one-sided question about the odd mass in (1); it is not a short-divisor computation of an odd count.

## 3. A pure Liouville test with no subtraction of an unknown square

We can instead lower-bound the even part directly on a true semiprime sample. Take
\[
 b=.265,\quad d_*=.303,\quad \Delta=d_*-b=.038,\qquad
 d_*<a\le.5,\quad 0<c<1,
\]
\[
 g(v)=\frac c b1_{[0,b]}(v)+s1_{(b,a]}(v),\quad
 s=\frac{1-c}{a-b},\quad z=c+s\Delta,\quad I=\frac{c^2}b+\frac{(1-c)^2}{a-b}.
\]
Use \(m_0=.6001\); optionally replace it by \(m_1=.6094\) with the extra cited input. Define
\[
 \sigma(m)=m z^2-\frac K{b(1-b)}
       \left(cs\Delta^2+\tfrac23s^2\Delta^3\right)
             -K(I/2-1).
\]
Then for \(m=m_0\) or \(m_1\) with its corresponding inputs,
\[
 \boxed{\quad U_X+(1+z^2)B_X\ \ge\ \sigma(m)+o(1).\quad}        \tag{3}
\]

Indeed [R75](../../round75/lead/rolling.md) bounds the true \(b\)-rough mass from below by .91644309296 in liminf. The stronger optional [R95r-B](../../round95/repository/late.md) uses .92571983546658. Every such n has at most three prime factors including multiplicity. By [R76c](../../round76/correlation/cap.md) the three-prime part has limsup at most .316254; repeated large factors have negligible count by counting multiples of squares. Thus the prime-or-semiprime mass is at least \(m+o(1)\) in either case. All three inputs are at **each** sign with the same normalization. No one-sided extra gain for \(-2\) is used.

For \(n=pq,\ X^b<p<q\) prime and \(x=v_p\), \(q>\sqrt X\), so \(R(n)=c+s(\min(x,a)-b)\) exactly. Therefore \([1_{\lambda=1}R^2]\) is at least
\[
 z^2(m-B_X)-K\int_b^{d_*}
       \frac{z^2-(c+s(x-b))^2}{x(1-x)}\,dx+o(1).
\]
This uses the same R76c cap on each fixed box for the shortfall, exhausted by finite steps. There is no \(1/2\) in the ordered density: taking only the smaller p already sorts the factors. Since \(x(1-x)\ge b(1-b)\), the loss is bounded by the subtracted term in (3), as direct integration shows. Subtract \(B_X+Z_X\), using (1). This proves (3).

The table entries are strict lower roundings. Last column gives a lower bound for the ratio \(\sigma(m_0)/(1+z^2)\), **not** an unconditional lower bound on \(B_X\).

| a | c | \(\sigma(m_0)>\) | \(\sigma(m_1)>\) | ratio \(>\) |
|---:|---:|---:|---:|---:|
| .467 | .590 | -.000601 | .003538 | -.000416 |
| .468 | .590 | .005909 | .010044 | .004091 |
| .470 | .588 | .018786 | .022890 | .013033 |
| .480 | .577 | .081645 | .085596 | .057303 |
| .490 | .566 | .142102 | .145903 | .100874 |
| .499 | .556 | .194572 | .198241 | .139527 |
| .500 | .555 | .200292 | .203948 | .143777 |
| .500 | .530 | .192454 | .195869 | .140761 |

For example, with \(a=.48,c=.577\) it suffices to prove \(\liminf_X U_X<.081645\); \(\liminf_X U_X\le0\) would give \(\limsup_X B_X>.057303\). These are **sufficient**, not necessary. For each test (1) gives boundedness, hence the liminf is approached on some sequence \(X_\nu\to\infty\). On that same sequence (3) gives
\[
  \limsup_X B_X\ge\liminf_\nu B_{X_\nu}
       \ge\frac{\sigma(m)-\liminf_X U_X}{1+z^2}.
\]
A strictly positive value implies infinitely many prime pairs of difference two. For finitely many choices one may minimize \((U_X-\sigma(m))/(1+z^2)\) at each X, then take a liminf; one may not add the gains as though the counts were disjoint.

## 4. What must actually be estimated

The Möbius factors on the two exclusive legs cancel **exactly** against the Liouville sign. For \(G,d,e,m'\) positive integers we have
\[
 U_X=H^{-1}
 \sum_{\substack{X<Gdem'\le2X\\ \mu^2(Gde)=1}}
 P(Gdem'+h)\,\mu(G)\lambda(m') f(v_{Gd}) f(v_{Ge}).                \tag{4}
\]
Take the common factor G of the two squarefree divisors, leaving d,e. They are pairwise coprime with G and each other; \(m'\) may share factors with any of them. In \(V_X\) the coefficient in place of \(\mu(G)\lambda(m')\) is \(\mu(d)\mu(e)\). In particular on the support
\[
 Gd,Ge<X^a,\qquad m'>X^{1-2a}G,\qquad Gde<X^{2a}/G .
\]
At \(a=.48\) the last variable exceeds \(X^{.04}G\), and at \(a=.35\) it exceeds \(X^{.30}G\); the latter range applies to the **centered** question (2). This is an explicit signed shifted convolution on which to try estimates without separately approximating \(\lambda\) at each prime argument. It does not remove the prime endpoint: \(G=d=e=1\) includes all \(P(n+h)\lambda(n)\), in particular \(-B_X\) from prime n. That term and the remaining terms cannot be assigned independent small errors by (1) or by BV. No induction hypothesis about the endpoint is available.

On the ordinary simplex the model with density 1 has \(V^*=I,\ U^*=0\). The even-only model with density \(1+(-1)^j\) in order j has \(U^*=V^*=I\), so \(J^*=I\), \(B^*=0\). It passes the short-support Gram constraint at the empty label by reflection, yet fails the sufficient tests. This is only a model comparison, not an integer counterexample. In particular, neither the order-tail theorem nor knowing the Gram on the BV triangle proves the required sign. See also [LD47](../long-divisors/conditional-coupon.md) for stronger conditional model constraints.

The companion [moment97.py](moment97.py) checks the rational constants and finite identities, not the asymptotic analytic estimates.
