# Red Two counting route on the central interval

Author's paper derivation, 5 December 2026. The analytic inputs are Lemma 3.12 and Proposition 4.1 of the Wang–Zhu–Song preprint, taken as stated in version 1. The conclusions concern the frozen counting problem at a single even integer. The two final sufficient conditions below each contain open estimates. [Primary paper, v1](https://arxiv.org/html/2612.04863v1) · [Original numbered problems](../../tasks/red2-six-numbered-problems.zh.md)

## 1. The denominator on the same even integer

Let \(N\) be even, \(p\) prime, \(N/3<p<2N/3\), \(n=N-p\), and let \(M\) count precisely the \(p\) for which \(P^-(n)>N^{1/5}\). Write \(\Theta=C_{\rm twin}D(N)N/\log^2 N=C(N)N/\log^2 N\), the \(H_N\) of WZS (2.1). Then
\[
 \liminf_{N\to\infty,\ 2\mid N} \frac M\Theta
 \ \ge\ \frac{1792}{747}\log\frac{797}{448}
 \ >\ \frac{69}{50}.
\]

Take the single original prime in the interval above as the box variable and apply the unmarked, lower root of Lemma 3.12 at the fixed cutoff exponent \(z=1/5\). Write \(x\asymp N\) for the analytic box scale and \(X\sim N/(3\log N)\) for the number of its primes. The target residue in the progression estimates is the moving residue \(a=N\), allowed by the paper's large-residue estimates. If \(\ell\mid N\) divides \(N-p\), then \(\ell=p>N^{1/5}\), and 2 cannot divide \(N-p\) for large \(N\). Thus the source's sifted residue prime set enforces the desired roughness. A prime at the cutoff \(N^{1/5}\) would force even \(N=2^5\). Central endpoints respect the original strict interval or contribute \(O(1)\). [WZS §§2–3.3](https://arxiv.org/html/2612.04863v1#S3.SS3)

For at least three residual coarse sieve primes let \(t_1\ge t_2\ge t_3\) be the three largest exponents relative to \(x\). The original cutoff bounds \(t_1\le1/5+o(1)\), in particular \(t_1\le 21/100\) eventually. The single-variable cap is
\[
 v(t)=\min\{(1+t)/2,(32-34t)/39,57/64-3t/2\}.
\]
When \(t_1\le\mu=25/128\) the three-variable cap includes the candidate
\[
 A=\min\{(66-34t_3)/107,\ 153/256-3t_3/8,\ 1-2t_2\},
\]
which is available when \(A\ge(1+t_1)/2\). Put \(b=25/224\) and \(T_*=249/448\). Then \(b<\mu\) and
\[
 (1+b)/2 = 153/256-3b/8=T_* .
\]
The last two entries of \(v\) at \(21/100\) exceed \(T_*\), as do \((66-34b)/107\) and \(1-2b\).

To include the meeting point with uniform strict slack, fix \(T=T_*-\delta\) sufficiently close to \(T_*\), with \(\delta>0\). For \(t_1\ge b-\delta\), the first single-variable entry is at least \(T_*-\delta/2>T\) and the other two have the fixed gaps just noted. For \(t_1<b-\delta\) the first and third entries of \(A\) exceed \(T_*\); the second is at least \(T_*+3\delta/8\). The activation threshold is at most \(T_*-\delta/2\). This partition provides an actual uniform margin under perturbation \(a_R\downarrow1\), rounding of boxes, and the change of logarithm base. The root is unmarked. The lower Rosser support has the initial square test; its even-rank cube tests give the square tests at those ranks and the next odd ranks by the ordering of the primes. The box factorization and small primes can therefore be realized at slightly smaller physical levels as in §§3.3–3.11. For at most two coarse primes the actual coarse modulus is \(\le N^{2/5}\). Restoring the small-prime component gives support \(\le N^{2/5+\epsilon_0+o(1)}\), strictly below the classical half-level for small fixed \(\epsilon_0\). Apply maximal-endpoint Bombieri–Vinogradov to the bounded coefficients at both endpoints of the prime interval. There is no appeal to BV up to the nominal level \(N^T\). [WZS cap and low-rank criteria](https://arxiv.org/html/2612.04863v1#S3.SS2) · [WZS transfer lemma](https://arxiv.org/html/2612.04863v1#S3.SS12)

The root coefficient is \(4\mathfrak f(5T)/z\) in units \(C(N)X/\log N\). Here \(2<5T<3\) and the defining initial segment gives \(\mathfrak f(s)=\log(s-1)/s\). Thus the coefficient in units \(\Theta\) is \(4\log(5T-1)/(3T)\). For each fixed \(T<T_*\) sufficiently close to \(T_*\), first use the fixed transfer tolerances and take \(N\to\infty\), then send the tolerances to zero. Finally take \(T\uparrow T_*\). To prove the displayed strict rational comparison it already suffices to insert \(2(q+q^3/3)<\log(797/448)\) with \(q=349/1245\). This proves \(M\ge 69\Theta/50\) eventually on every even integer. The small-\(s\) calculation only uses the paper's initial-value definitions. It gives a count without establishing cancellation for a separately designated set of sieve weights. [WZS (3.37)](https://arxiv.org/html/2612.04863v1#S3.SS12)

## 2. Actual product counts on an exponent region

For a region of ordered distinct prime factors \(r_1<\cdots<r_k\) with \(r_i>N^{1/5}\) and \(N/3<m=\prod_i r_i<2N/3\), put \(t_i=\log_N r_i\) and \(u=m/N\). Let \(X_E\) count those tuples with \(N-m\) prime. For the finite unions of regions described below define
\[
 J(E)=\frac13\int_E\frac{dt_1\cdots dt_{k-1}}
 {t_1\cdots t_{k-1}(1-\sum_{i<k}t_i)} .
\]
Here \(E\) in the integral is the limiting ordered domain on \(\sum_i t_i=1\). At finite \(N\), the true last exponent is \(1-\sum_{i<k}t_i+\log_N u\). WZS (6.1) gives the radial factor \(\int_{1/3}^{2/3}du=1/3\) and handles this displacement of the last coordinate at order or cutoff walls. All coordinates stay bounded below by a positive constant. At the level of actual tuples we preserve strict ordering and exact prime-product cuts.

Proposition 4.1 bounds the true count on each allowed Cartesian box by \((K+o(1))C(N)\#\{\text{prime tuples in box}\}/\log N\) plus a summable additive error, \(K=6.78273257\). Cover the desired set from outside by the multiplicative boxes of §3.12 and §6. The upper radial endpoint stays strictly below \(N\) after a sufficiently fine cover. The box count is polylogarithmic and the absolute additive errors sum to \(o(\Theta)\). The fixed affine exponent faces, ordering walls, and radial endpoints have measure zero in (6.1); the exterior boundary mass tends to zero. Applying the same upper bound there, and then taking arbitrarily fine covers, gives
\[
 X_E\le(KJ(E)+o(1))\Theta .
\]
This use of positive upper estimates accounts for the primality of \(N-m\). The geometric integral by itself counts the factor tuples. On actual prime complements a factor dividing \(N\) would divide the central prime \(N-m\), which for \(k=3,4\) is larger than any factor when \(N\) is large. [WZS Proposition 4.1](https://arxiv.org/html/2612.04863v1#S4) · [WZS §6](https://arxiv.org/html/2612.04863v1#S6)

## 3. Four factors and the small three-factor region

If \(q>N^{1/5}\) and \(q^2\mid n\le N\), the total number of possible \(n\), even after summing over all eligible \(q\), is at most \(N\sum_{j>N^{1/5}}j^{-2}=O(N^{4/5})\). Prime complements \(p=N-n\) add no multiplicity. This handles repeated-prime four-factor products and the class \(D_3\) of repeated three-factor products. Their total is \(o(\Theta)=o(M)\), since \(C(N)\gg1\).

For the four distinct factors write \(s_i=t_i-1/5\). In the limiting simplex \(s_i\ge0\) and \(\sum s_i=1/5\). In the first three coordinates its unordered volume is \((1/5)^3/3!\); one order contributes \(1/4!\) of it by permutation symmetry (the induced coordinate maps have Jacobian of absolute value one). Multiplying by the radial \(1/3\) gives \(1/54000\). To control the reciprocal product weight, consider the law associated with uniform simplex volume. For \(h\ge1/10\), the four sets \(\{s_i>h\}\) have disjoint interiors. Translation followed by scaling gives
\(\Pr(\max_i s_i>h)=4(1-5h)^3\) for \(1/10\le h\le1/5\). Consequently \(\max t_i\le3/10,\ 3/10<\max t_i\le7/20,\ \max t_i>7/20\) have fractions \(1/2,7/16,1/16\), respectively, also on the ordered simplex.

Under the respective upper cap \(t_i\le m\), the product \(\prod t_i\) is minimized by making the coordinates as unequal as the lower bound \(1/5\) and the upper cap permit. Indeed, moving mass from the smaller of any two interior coordinates to the larger reduces their product, until one reaches an endpoint. At \(m=3/10,7/20,2/5\) the possible minimizing multisets are respectively \((.2,.2,.3,.3),(.2,.2,.25,.35),(.2,.2,.2,.4)\). The reciprocal bounds are \(2500/9,2000/7,625/2\). Therefore
\[
 J_4\le\frac{1}{54000}
 \left(\frac12\frac{2500}9+\frac7{16}\frac{2000}7+
 \frac1{16}\frac{625}2\right)=\frac{653}{124416}.
\]
Section 2 now gives \(B_4/M\le0.025796606+o(1)\), including repeats.

For three distinct factors write \(x=\log_N r_1,y=\log_N r_2\), and \(w=1-x-y\) for the limiting third exponent. All domains are clipped to \(1/5\le x\le y\le w\). The small region \(T_0\) has \(x+y\le5/12\). Applying §2 gives \(T_0/M\le0.004575988+o(1)\). The unrounded joint coefficient of \((B_4+D_3+T_0)/M\) is at most \(0.030372592437+o(1)\), using the certified \(J_0\le0.0009310204335\). Rational enclosures

## 4. Three of the old six triple slices can be paid in full

Use the following partition for the count \(T_h\), where \(x+y>5/12\). All splits assign an interior equality to the original lower interval. Each \(J\) entry below is a certified upper bound with the radial factor already included. Exact rational polygon calculation · Values and vertices

| Historical slice | Exponent mask on the ordered domain | \(J\) upper | Estimate used |
|---|---|---:|---|
| II low | \(x\le1/4,\ 5/12<x+y\le11/24\) | .009621722235 | actual positive count |
| II high | \(x\le1/4,\ 11/24<x+y\le1/2\) | .018530742305 | actual positive count |
| III low | \(x\le1/4,\ 1/2<x+y\le9/16\) | .0324809870285 | retained signed error |
| III high | \(x\le1/4,\ x+y>9/16\) | .024811153912 | retained signed error |
| IV low | \(1/4<x\le7/24\) | .037284012123 | retained signed error |
| IV high | \(x>7/24\) | .0118667672945 | actual positive count |

Let \(A\) denote the two II slices together with IV high, and \(S\) denote the other three. For the true positive counts we have
\[
 \frac{B_4+D_3+T_0+\sum_{i\in A}X_i}{M}
 \le \frac{K(J_4+J_0+\sum_{i\in A}J_i)}{69/50}+o(1)
 \le .2270680614153+o(1),
\]
where \(J_4\) can be replaced by its rational upper bound. For \(i\in S\), use the old \(H_i\) on exactly that slice: sum \(2C_{\rm twin}D(r_1r_2N)/\log(N-m)\) over its ordered prime triples, with \(N/3<m<2N/3\), \((r_1r_2,N)=1\), and all the stated factor cuts. Since \(D(r_1r_2N)/D(N)=1+O(N^{-1/5})\) and \(\log(N-m)=\log N+O(1)\), dropping the coprimality constraint in this upper estimate and applying (6.1) gives \(H_i\le(2J_i+o(1))\Theta\). This uses the local-model weight only after specifying its actual mask. All three retained slices carry \(\kappa=6/5\); hence
\[
 \frac{(6/5)\sum_{i\in S}H_i}{M}
 \le\frac{(12/5)\sum_{i\in S}J_i}{69/50}+o(1)
 \le .1644802661974+o(1).
\]
Use the sharp rational coefficients when summing them. Let \(R_S=\sum_{i\in S}(X_i-\tfrac65H_i)\). For every sufficiently large even \(N\),
\[
 B_2(N)\le\tfrac35M(N),\quad R_S(N)\le\tfrac7{1250}M(N)
 \qquad\Longrightarrow\qquad P(N)\ge M(N)/400 .
\]
Indeed, in the exact identity \(M=P+B_2+B_4+D_3+T_0+\sum_{A\cup S}X_i\), the total coefficient apart from \(B_2,R_S,P\) is at most .3915483276126 in the limit. The rational bounds leave more than .0003516723874 of \(M\) beyond \(M/400\), before the combined \(o(M)\), so the claimed eventual inequality follows. One may impose the two open estimates only at a hypothetical global missed even integer, in which case this implication excludes that integer. The three removed slices carry no signed error requirement and no lower bound on their models. The implication concerns a sufficient route. The former six-slice signed bound by itself need not imply the new three-slice bound, because a removed error could have been negative. The original individual arbitrary-precision bounds on the removed errors are separate statements.

With the same models, \(K\), and guaranteed mass floor, paying a fourth complete slice by this particular rule cannot be justified solely by tightening the polygon integration. Enumerating the 15 four-element subsets \(A'\) gives a lower bound .60583998, in units of \(\Theta\), on the *numerical upper-bound coefficient* \(K\sum_{A'}J_i+\sum_{i\notin A'}2\kappa_iJ_i\). Even the limiting mass guarantee above gives \(0.4\cdot1.381930539<.552773\), before charging the fourth factors and \(T_0\). This comparison is about the sufficient constants from this rule; it is not a lower bound on actual prime-complement counts. Subset calculation

## 5. Alternative use of the savings on semiprimes

Preserve the old whole-triple condition \(T_h\le59M/200\). Section 3 and the same identity give the separate implication
\[
 B_2(N)\le\tfrac23M(N),\quad T_h(N)\le\tfrac{59}{200}M(N)
 \qquad\Longrightarrow\qquad P(N)\ge M(N)/400
\]
on sufficiently large even \(N\). The exact constants leave more than .0054607408965 of \(M\) beyond \(M/400\) before the combined \(o(M)\). This alternative spends the small-class savings on \(B_2\). It supplies no combined claim with the reduced three-slice premise.

For the original full low, medium, and high semiprime masks \(B_2=Q_L+Q_M+Q_H\), the old open medium and high targets \(Q_M\le13M/100,\ Q_H\le26M/100\) would now permit \(Q_L\le83M/300\). Indeed \(2/3-13/100-26/100=83/300\). This low cap exceeds the known \(M\)-weighted asymptotic low fraction \(0.2469112\ldots\); the previous \(21/100\) is below it. Average compatibility and the sufficient implication do not establish any of those three pointwise bounds. The retained signed triple error, the all-\(N\) semiprime bound, and exclusion of all missed even integers are open. [Original three masks and their mean](../../tasks/red2-six-numbered-problems.zh.md#q2)
