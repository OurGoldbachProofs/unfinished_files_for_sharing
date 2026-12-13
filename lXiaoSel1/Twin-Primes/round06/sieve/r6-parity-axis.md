# R6: independent check of the rough sign gate and choosing the best prime axis

**Paper derivation, not a twin-prime theorem.** This audits [the lead's baseline](../lead/rough-parity-gate.md) and gives a separate strengthening using the same genuine triple shell. Use its notation \(X,L,S,H,T_a,D_a,B,C_{j,a}\) and \(\mathcal L(a)\). In particular \(D_a\) is the **signed** prime count with input \(\lambda(p-2)\), not an absolute sum, and \(B\) is the twin count.

## 1. Independent check

* The start at \(b=1/7\) in [the lower BFI argument](../../round02/sieve/r2-bfi.md) is inside its contract for every fixed \(\sigma<4/7\) sufficiently close to the endpoint. The lower coefficient \(2\log(\sigma/b-1)/\sigma\) tends to \((7/2)\log3\) from a calculation with \(s<4\), without assuming distribution at \(4/7\). The shifted prime p is in residue \(+2\).
* The decreasing mark budget is \(t(v)=(1-v)/2\) to \(1/4\), then \(1-5v/2\). On any fixed cell \(b\le l<u\le a<4/15\), both \(2t(u)+u\le1\) and \(2t(u)+5u\le2\) hold. In particular \(t(a)>1/3\), leaving uniform room for the medium coordinate up to exponent \(1/3+\delta\) after the \(50\delta\) deduction. Routing the marked q alone to slot 2 and the remaining upper weight to slots 1 and 3 gives both bounds with \(98\delta\) slack, as required in [Pascadi, Prop. 4.4, (4.15)](https://arxiv.org/html/2505.00653v2#S4). Every odd prefix has the upper cubic test and every even prefix inherits a square bound from the preceding odd test. The two-bin placement is therefore valid. The no-medium analysis of [the prime transfer](../../round05/repository/prime-support-transfer.md) has total modulus exponent at most \(5/8-49\delta\), still inside its one- and two-long bounds. For the h upper sieve take a cutoff exponent slightly below \(\min(l,(t(u)-50\delta)/2)\). The ratio at the unshortened choice is in \([2,3)\) as \(t(u)/l\le(1-b)/(2b)=3\). Hence one can arrange \(2<s<3\). Shortening is valid for the upper sign only. The sieve range excludes q, repeated q is allowed in h, and the least factor partition is exact before enlargement. At \(a=4/15\) the uniform slot-3 room would vanish; no extension to equality is inferred.
* Integrating the upper coefficients yields \(4\log 2\) to \(1/4\) and \(2\log((3a/2)/(1-5a/2))\) above it. The opposite residue \(-2\) on \(m\) belongs to a separate triple-product upper estimate, not to the sieve on p. At \(a=1/4\) four-factor products are possible but cancel from \(T_a-D_a\), and fifth factors are impossible. It follows that \(D_a+2B=T_a-2C_{3,a}\) exactly. The share of even inputs is \((1+D_a/T_a)/2\).
* Replayed [ratio-check.py](../lead/ratio-check.py). Its double truncation is justified by the positive series for \(\operatorname{atanh} y\) times \(1/(1-y)\); integrating a supremum bound over length h gives at most the stated remainder. Its .265 relative test uses the separate assertion \(7\mathcal L/16-U>.001\); the printed .09 test at that a is an additional absolute test, not the relative one. My independent axis_check.py uses instead \(y=1-1/z\) in \(\int_1^{1/a-2}\log z\,dz/(1+z)\). The new integrand is \(-\log(1-y)/((1-y)(2-y))\). Its coefficient of \(y^n\) satisfies \(b_n=(H_n+b_{n-1})/2\le n\), with \(H_n\) harmonic, so the integrated remainder at \(h\le1/2\) after n=48 is at most \(h^{50}/(1-h)\). All three original tests pass this replay as well.

## 2. Better triple budget

On an ordered exponent triple with sum 1 and all exponents \(\ge a\), give each factor of exponent t the score
\[
 R(t)=\min(1-t,(2+3t)/5).
\]
If the highest score is at most .6, keep the original coefficient \(10/3\) by using the least prime as SW coordinate. Otherwise choose a factor maximizing the score, breaking ties by order. Then \(1/3<t<2/5\) and the coefficient can be reduced to \(2/R(t)\).

Here is the analytic justification. Use a finite partition and the [R2 product-box setup](../../round02/repository/pascadi-upper.md) with the indicated distinguished prime in each ordered box. Restrict a cell to the **best** axis by the partition of the exponent simplex before forming outer boxes, not by imposing a varying extra condition on the SW coefficient. Hyperplane boundaries have zero limiting mass. Boxes of ratio \(1+L^{-5}\) meeting two regions can be counted in both leading mass sums at cost \(o(M_0)\); the prime-hit estimate applies on each whole outer box, so we do not divide a bare \(o(M_0)\) by H. Two primes in one such cell, including repetitions, have the stronger elementary \(O(XL^{-4}+X^{1-a})=o(H)\) exceptional bound as in [R2 literature §2](../../round02/literature/pascadi-two-factor.md).

For the new boxes use a large positive Rosser level \(D=X^\theta\) with \(\theta\) strictly below the infimum score in the cell by \(50\delta\). Choose the presieve level \(X^{\delta/10}\) and the large-prime sieve cutoff as in R2, with limiting argument 2 (one may use an argument a little larger than 2). The coordinate \(N=X^{t+o(1)}\) is a genuine prime in a fixed small box, satisfying [Def. 4.3](https://arxiv.org/html/2505.00653v2#S4) by SW at both endpoints; the remaining two primes in disjoint ordered cells give a 1-bounded coefficient. As in [R4 §3](../../round04/repository/adaptive-double-hit.md) split the unmodified positive upper support between capacities \(NX^{-\delta}\) and \(DX^\delta/N\), putting the presieve part in slot 1 and 1 in slot 3. The same square-prefix proof gives the split. The two exponents in (4.15) are at most
\[
 t+\theta+\delta+o(1), \qquad 5\theta-3t+5\delta+o(1).
\]
They pass with fixed slack by the two definitions in R(t). Dyadic freezing, Fourier separation of cross-group comparisons, and removing the coprimality correction are exactly the R2 procedure. The last error uses \(P^-(m)>X^a\) with positive fixed a. No general three-group distribution beyond .6 is used. In order take X to infinity, remove presieve and distribution losses, then refine the fixed cells. This yields the claimed coefficient.

For the gain over the old triple budget select t as above and let u be the smaller of the remaining exponents. The limiting mass element is
\[
 \frac{dt\,du}{t u(1-t-u)},\qquad a\le u\le(1-t)/2.
\]
This is the usual ordered triple mass, symmetric under permuting axes by a Jacobian of absolute value 1. There is **no extra division by three** after choosing a unique winning factor. Since \(u\le1/3\), only the third factor \(1-t-u\) can outrank t. It does so precisely when
\[
 R(t)-t<u<1-t-\frac{5R(t)-2}{3}.
\]
Indeed \(R(s)>R(t)\) means \((5R(t)-2)/3<s<1-R(t)\). Ties affect no limiting mass. Let \(A(t)=\max(a,R(t)-t)\), \(J(t)=1-t-(5R(t)-2)/3\). In this t-range \(J(t)\le(1-t)/2\): the two branches are \(1-2t\) and \(2t/3\). Consequently
\[
 \limsup C_{3,a}/H\le \tfrac{10}3c_3(a)-G(a),
\]
\[
 G(a)=\int_{1/3}^{2/5}
 \frac{10/3-2/R(t)}{t(1-t)}
 \left\{\log\frac{1-t-a}{a}-
 \left[\log\frac{J(t)(1-t-A(t))}{A(t)(1-t-J(t))}\right]_+\right\}dt .
\]
The positive part simply omits an empty losing interval. In the full range \(A(t)<1-t\), so all displayed logs are defined.

## 3. Outward margins and scope

Run **py -3 -B axis_check.py**. Split at \(3/8\) and take 512 rational intervals per side. For a cell \([s,t]\), use the smaller endpoint score, the right denominator \(t(1-t)\), the right full log, and remove the enlarged losing interval from \(A(t)\) to \(\max(J(s),J(t))\), if nonempty. This is valid since A decreases weakly and J is affine on either side. Use the right endpoint in the loss integrand \(1/u+1/(1-t-u)\), which increases in t at fixed u. The resulting lower sum uses rational positive logarithm series with explicit tails from [R5](../../round05/sieve/check_marked.py). The following are deliberately rounded outwards:

| a | gain G exceeds | triple upper below | lower coefficient of \(D_a+2B\) exceeds |
|---|---:|---:|---:|
| .250 | .006097 | .484638 | .10327 |
| .258 | .005506 | .392163 | .11561 |
| .265 | .005011 | .320021 | .10525 |

Thus the one-sided **open** test at .258 may be relaxed to \(D_{.258}\le .115H\) and the relative one at .265 to \(D_{.265}\le.14T_{.265}\), i.e. up to 57% even inputs. The latter gives \(B/H\ge .43\mathcal L(.265)-.320021+o(1)>.0004+o(1)\). Even the slightly looser .141 threshold has positive margin by the script. These are individual sufficient conditions on unbounded scales. None is asserted true. This is an improvement of a sufficient sign gate, not a proof that the signed mean is controlled.
