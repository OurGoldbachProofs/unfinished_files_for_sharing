# Two least divisors in one congruence row

**Scope.** We give a genuine arithmetic comparison, a permissive unconditional bound and a failure result for a translation model. The strong square estimate (Q) and the lower estimate (F) are **not proved**. We do not assign them as two unrelated tickets: (Q) is a sufficient route to (F) with a different acceptance test.

## 1. Sample and a raw target

Use integer \(X\to\infty,\ L=\log X,\ \mathfrak S=2\prod_{\ell>2}(1-(\ell-1)^{-2}),\ H=\mathfrak S X/L^2\). The bracket \([A,B]\) is \(H^{-1}\sum_{X<n\le2X}A(n)B(n+2)\). Write P for prime indicator, \(PP=[P,P]\), \(a=1/12,\ Y=1_{P^->X^a},\ C=Y-P\), \(c=\lim (L/X)\sum_{X<n\le2X}C(n)\).

For prime p put \(A_p=\#\{X<n\le2X:P^-(n)=p\}\). For **ordered** distinct primes
\[
 X^a<p,q\le\sqrt X,\quad pq\le X^\theta
\]
put
\[
 N_{pq}=\#\{X<n\le2X:P^-(n)=p,\ P^-(n+2)=q\},\quad
 M_{pq}=\mathfrak S A_p A_q/X.
\]
The second marginal is deliberately defined on the same interval, not shifted by two. The count \(N_{pq}\) is not a product. It can be computed by writing \(n=pr,\ n+2=qs\): this is \(qs-pr=2\) with \(P^-(r)\ge p,\ P^-(s)\ge q\). Here only, \(P^-(1)=\infty\). Both inputs are necessarily composite. Each integer occurs in at most one row. Set \(F_\theta=\sum N_{pq}/H,\ J_\theta=\sum M_{pq}/H\).

For \(\theta=.70\) the following open estimate would suffice for infinitely many twin primes:
\[
                             \limsup F_{.70}\ \ge31.93.                 \tag{F}
\]
In fact
\[
 31.91293-o(1)\ \le [C,C]-PP\ \le31.92522+o(1),
 \qquad 27.86-o(1)\ \le F_{.70}-PP\ \le31.92522+o(1).                 \tag{1}
\]
Thus (F) would imply \(\limsup PP\ge.00478\).

To prove (1), use \([C,C]-PP=[C,Y]-[Y,P]\). From [R35 §3](../../round35/lead/caps.md) the ordinary half-level upper and lower prices for Y are \(U<6.73831551,\ V'>6.73671693\), and \(5.7374015<c<5.7376261\). They apply to P by ordinary BV and to C by its bounded-factor decomposition: [R31 §2](../../round31/repository/signed-second.md) on each fixed length at cutoff a, using a prime as a Siegel–Walfisz coordinate and bounded complementary coefficients, just as in [R36 §2](../../round36/lead/rows.md). The roughness cutoff a need not exceed 1/6; a fixed positive lower exponent suffices for this **half-level** step. Sharp dyads follow by positive smooth bracketing or the clipped-product version, and either sign of shift works. This gives the first interval \([cV'-U,cU-V']\), rounded outwards. It alone gives the upper bound used for (F). The restriction \(p,q\le\sqrt X\) discards only \(o(1)\) in the bracket: a missed input is the product of two primes in a fixed multiple of \(\sqrt X\), in an exponent strip of vanishing width; first use a fixed strip with an upper sieve on the other input, then shrink. The two endpoints with \(n+2\) outside the dyad are harmless. A repeated least divisor across the two sides would divide 2 and so is impossible.

To lower-bound the raw observable, the omitted region \(u+v>.70\), \(u=\log_X p,\ v=\log_X q\), forces both exponents above .2, at least one above .35. It costs at most \(2\cdot3.269\log(.65/.35)+o(1)\), using the [R20 upper test A](../../round20/correlation/folded-semiprime.md) and [fourth term](../../round20/correlation/fourth.md) on \(Y_{.2}\) against the opposite true two-prime product with both factors above .35. Use its balanced-input HB3 transfer as in [R35 §2](../../round35/correlation/single-tags.md), not a medium-prime assertion for an exponent above .35. The elementary half-level upper sieve price 4 instead would still give \(F_{.70}-PP>26.96-o(1)\). None of the improved omitted-region cost is needed for the sufficiency of (F).

## 2. Why .70, not two thirds?

Uniformly on the full p range,
\[
 A_p=\frac X{pL}\big(g(u)+o(1)\big),\qquad
 g(u)=\frac{\omega((1-u)/u)}u,
\]
where \(\omega\) is Buchstab's function (\(t\omega(t)=1\) for \(1\le t\le2\), derivative \((t\omega(t))'=\omega(t-1)\) thereafter). Indeed \(A_p\) counts \(X/p<r\le2X/p,\ P^-(r)\ge p\). The prime quotient alone has density \(1/(1-u)\) in these units even at \(u=1/2\). For composite quotients sandwich their exponent sets between upper and lower fixed boxes and apply the ordinary ordered-simplex argument of [R35 §3](../../round35/correlation/single-tags.md) at scale \(X/p\ge\sqrt X\). Uniformity follows by taking any sequence with u tending to a limit: freeze the roughness exponent on either side, then let the box widths and the frozen gap shrink; at 1/2 sandwich only the composite part. Repeated factors or the exact prime p in the quotient cost \(o(X/(pL))\) uniformly by the large-square sum and \(O(X/p^2)\). Thus every \(M_{pq}>0\) eventually and
\[
 \lim J_\theta=c^2-
 \iint_{\substack{a\le u,v\le1/2\\ u+v>\theta}}f(u)f(v)\,du\,dv,
 \qquad f(u)=\frac{g(u)}u.                                            \tag{2}
\]
This is an ordinary marginal-product identity by Mertens' reciprocal prime sum; the omitted equal-prime terms have reciprocal-square mass \(o(1)\). It is **not** the expected value under a theorem about the actual translates.

Upper and lower enclosures by tail.py:

| cap | excluded product mass | visible product scale |
|---:|---:|---:|
| 2/3 | 1.31394 to 1.35371 | 31.56406 to 31.60642 |
| .695 | .99880 to 1.01457 | 31.90320 to 31.92156 |
| .700 | .95157 to .96443 | 31.95334 to 31.96878 |

The last two thresholds are a pressure test of the **same 31.93 target**, not a proof that any actual row sum is too small. Two thirds already misses the scale by a substantial amount.

For the enclosures: on \(u\ge1/3\), \(f=1/(u(1-u))\); from \(1/4\) to \(1/3\) multiply that by \(1+\log((1-2u)/u)\). Both are decreasing on their intervals. Below \(1/4\) use \(.5/u^2\le f\le.568/u^2\): the bounds on \(\omega(t)\) follow on \([2,3]\) by elementary calculus (\(\log(125/71)<71/125\)) and persist by the delay equation. On mesh \(1/60000\), include cells crossing the sum diagonal in the upper sum only. For column i the first accepted row index is \(\theta N-i-1\) above and \(\theta N-i\) below. Use scale \(10^{14}\), 24 directed atanh terms with argument at most 1/2 and 128 extra upper units as in R35. The script option **--sources** checks the upstream rational constants by hash and replay.

## 3. The proposed question: fluctuation on actual rows

Fix the cap .70. Consider
\[
 \mathcal E_X=\frac1H\sum_{p,q:M_{pq}>0}\frac{(N_{pq}-M_{pq})^2}{M_{pq}} .
\]
The following is OPEN:
\[
                          \liminf_X\mathcal E_X\le10^{-5}.               \tag{Q}
\]
It implies (F) by \(|F_{.70}-J_{.70}|\le\sqrt{\mathcal E_X J_{.70}}\), since \(31.952<\lim J_{.70}<5.7376261^2\). The diagonal in the expanded \(N_{pq}^2\) is \(o(1)\) in these units: \(\min M_{pq}\gg X^{.30}/L^2\) and \(F_{.70}\) is bounded. The cross term \(-2\sum N_{pq}/H\) is **not** discarded: (Q) is a stronger estimate with a genuinely unknown first moment. One may instead study \(\sum_{k\ne l}(I_{pq}(k)-M_{pq}/T)(I_{pq}(l)-M_{pq}/T)\) on the actual length T progression, where I indicates survival in that progression. Its difference from the row square after restoring diagonals is bounded in absolute value by \(2N_{pq}+2M_{pq}^2/T\), again negligible after weighting and summing. This does not amount to an estimate on uncentered pairs alone.

A coarse unconditional comparison is \(\limsup\mathcal E_X<7700\). For completeness, on each progression there are \(T=X/(pq)+O(1)\) consecutive k. Sieve only through \(z=X^{.049}\), with divisor bound \(D=X^{.147}\). For primes up to z there are \(\nu(2)=1,\nu(\ell)=2\) forbidden classes. On squarefree d made from these primes put \(g_d=\prod_{\ell\mid d}\nu(\ell)/\ell,\ h_d=\prod_{\ell\mid d}\nu(\ell)/(\ell-\nu(\ell))\). The Selberg upper price is \(T/G+O(D^2(1+\log D)^2)\), \(G=\sum_{d\le D}h_d\). Indeed for weights on such d the main quadratic form is
\(\sum_{d,e}\lambda_d\lambda_e g_{[d,e]}=\sum_r h_r^{-1}(\sum_{r\mid d}g_d\lambda_d)^2\).
Set the inner sum to \(\mu(r)h_r/G\) for \(r\le D\), zero otherwise. Inversion gives \(\lambda_1=1\) and \(|\lambda_d|\le1\), since \(\prod_{\ell\mid d}(1+h_\ell)\sum_{j\le D/d,(j,d)=1}h_j\le G\). The rounding errors sum to at most \((\sum_{d\le D}\tau(d))^2\).

Now \(G\prod_{\ell\le z}(1-g_\ell)\) is the probability that the independently selected product with inclusion rates \(g_\ell\) does not exceed D. Its expected logarithm is \(2\log z+O(1)\), so that probability is at least \(1/3-o(1)\). As \(\prod(1-g_\ell)\sim\mathfrak S e^{-2\gamma}/\log^2 z\) and \(g(u)\ge1.5\) on our band, these bounds give \(N_{pq}/M_{pq}<200\) uniformly for large X (use \(e^{-\gamma}<3/5\)). Consequently \(\mathcal E_X\le198 F_{.70}+J_{.70}\), with \(F_{.70}\le[C,Y]\le cU+o(1)\). This shows the **order** only: the available estimate does not approach the required constant.

## 4. Where the new correlation is needed

The row p,q is a single determinant-two progression, not a random phase. In the exact square one may group by \(d=l-k\); the four tested integers are \(n,n+2,n+pqd,n+pqd+2\), with the same two least divisors prescribed. Compute the local two-hit factors first, including \(2,3,p,q\). [The finite theorem](finite-interfaces.md#3-application-to-two-hits-in-the-same-congruence-row) controls their mean uniformly even for the complete set of tested primes. But [the translation check](translation-test.md) shows that adopting those local means for the true row is inconsistent with (Q) in a specific rectangle. A successful dispersion argument must reproduce the finite-length Buchstab correction in the square and in the mixed terms. A proof only for translated rows, separate one-tag exceptions, or a presumed product rule for least divisors does not pass this test.
