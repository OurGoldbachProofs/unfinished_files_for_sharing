# R3 lead: true shared-prime pairs, admissible row tests, and a rough substitute

**Status.** Paper derivations for independent review. The estimate for pairs of actual prime values in §1 is **not proved**. In §3 the substitute has normalized rough values, not prime values. In §4 the short-divisor terms are paid even with outcome-dependent row signs, not the final two long factors. No use of an assumed prime-pair asymptotic.

## 1. Shared *least* prime and one raw scalar target

Use [the R2 baseline](../../round02/lead/handoff.md). Write \(L=\log X,\ M_0=X/L,\ S=\mathfrak S_2,\ H=SX/L^2\). Put \(a=7/40\), and for every **prime** \(X^a<q\le\sqrt{2X}\) put
\[
 {\cal H}_q=\{h:X<qh\le2X,\ P^-(h)\ge q,\ \Omega(h)\in\{1,2\}\},\qquad M_q=|{\cal H}_q|.
\]
The label is unique, including \(m=q^2,q^3\), because the other factors are not given additional labels. Empty rows are omitted from quotients. Then \(M=\sum_q M_q=|E_2\cup E_3|<2.155M_0\) eventually. Let \(A_q(F)=\sum_{h\in{\cal H}_q}F(qh+2)\), \(A_q=A_q(\Lambda)\). Define the raw **ordered**, off-diagonal pair sum
\[
 {\cal P}(F)=\sum_{q:M_q>0}\frac1{M_q}
 \sum_{h\ne h'\in{\cal H}_q}F(qh+2)F(qh'+2).
\]
For real \(F=O(L)\) on this window, \(\sum_q A_q(F)^2/M_q={\cal P}(F)+O(\sqrt X L^2)\). This bound costs at most \(O(L^2)\) per nonempty row, even when it has just one candidate. The signed denominator is never a shifted hit count.

A sufficient **open** target on unbounded scales is
\[
 \boxed{{\cal P}(\Lambda)\le 3.25 S^2 M_0+o(M_0).}\tag{A}
\]
Indeed \(L N(E_2\cup E_3)\le\sum_q A_q\le\sqrt{M({\cal P}(\Lambda)+O(\sqrt X L^2))}\). Thus the [audited upper and lower sieves](../../round02/lead/two-shell-audit.md) give
\[
 B/H>2.6479-\sqrt{2.155\cdot3.25}+o(1)>.0014
\]
eventually. Positivity means that no unverified prime-power subtraction is needed for this direction. Relative to the local prediction \(S^2M\), this allows an excess of about 50.8%, since \(M/M_0\to2.154883825\ldots\). The [red-team check](../red/positive-second-moment.md) uses the slightly stronger \(1.4884S^2M\). The second moment is **stronger** than the required first moment: it also charges across-row variance. No low first moment is assumed. Neither a favorable model nor the fact that a constant margin is allowed proves (A).

## 2. Exact local centering, including very short rows

Take \(w=\exp(L^{1/3})\), \(F_w(n)=\prod_{p\le w}(1-1/p)^{-1}1_{P^-(n)>w}\). Then, for every fixed \(J\),
\[
 A_q(F_w)=S M_q+O_J((X/q)L^{-J}),\qquad
 {\cal P}(F_w)=S^2M+O_J(XL^{-J}). \tag{B}
\]
For the first formula write \(h=t\) or \(h=rt\), where \(t\) is prime and, in the latter case, \(q\le r\le t\) are primes. Put \(Y=X/q\), \(Z=Y\) or \(Y/r\), respectively. In either case the t interval is an intersection of \((Z,2Z]\) with a lower cutoff. It can be taken half-open on the left by moving an integer endpoint down by one. In the second case \(q^3\le2X,\ r\le\sqrt{2Y}\), so \(Z\gg X^{1/3}\); in the first case \(Z\gg X^{1/2}\). Thus all endpoints of nonempty intervals are of size comparable to Z. For each relevant odd modulus d composed of primes \(\le w\) there is one reduced residue on t, as \(q,r>w\); 2 is absent. Use Bonferroni at consecutive orders \(\lfloor L^{1/3}\rfloor,\lfloor L^{1/3}\rfloor+1\). The moduli are \(\exp(O(L^{2/3}))\), so the **maximum over residue classes inside the sum** in [ordinary BV, immediately after Pascadi (1.1)](https://arxiv.org/html/2505.00653v2#S1.E1) at each endpoint supplies \(O_J(ZL^{-J})\) after allowing the extra factor \(O(\log w)\). The omitted elementary symmetric sum is bounded by the exponential tail of parameter \(O(\log L)\), smaller than every inverse log power. The local constant is \(2\prod_{2<p\le w}(1-(p-1)^{-2})=S+O(1/w)\). Sum the errors using \(\sum_{q\le r\le\sqrt{2Y},\ r\ {\rm prime}}1/r=O_a(1)\).

For the second formula use \(|A_q(F_w)|/M_q=O(L)\), even when \(M_q\) is tiny. Factor the difference of squares and use \(\sum_{q}X/q=O_a(X)\). The diagonal is negligible. The same reasoning shows
\[
 \sum_q\frac{A_q A_q(F_w)}{M_q}=S\sum_q A_q+O_J(XL^{-J}).
\]
Notice that this is **not** an evaluation of the mixed term to \(S^2M\): the unknown prime first moment survives.

## 3. A larger-cutoff proxy for which the raw inequality can actually be proved

Define \(G(n)=e^\gamma L\,1_{P^-(n)>X^{1/18}}/18\). Then
\[
 {\cal P}(G)\le \big((2e^\gamma/3)^2+o(1)\big)S^2M<3.04 S^2M_0 .\tag{C}
\]
Use the same prime-t intervals as in §2. Sieve \(qt+2\) or \(qrt+2\) as t runs over these primes, with threshold \(z=\lfloor X^{1/18}\rfloor+1\) and depth \(D=X^{1/6}/L^B\). The local density is \(1/(\ell-1)\) at odd primes below z, zero at 2. All its squarefree supported moduli are coprime to qr (or q alone); BV with maximum over residue classes gives total remainder \(O_J(ZL^{-J})\) for sufficiently large fixed B because \(Z\gg X^{1/3}\). In fact \(q,r>X^{.175}>D\). Apply [the dimension-one sieve, with constants and references here](../../round01/lead/BV-sharp-and-limit.md), at \(s\to3\). The product is \((1+o(1))S e^{-\gamma}/\log z\), the upper factor \(F(3)=2e^\gamma/3\). Consequently \(0\le A_q(G)\le(F(3)+o(1)) S M_q+O_J(YL^{-J})\) uniformly. The same short-row difference-of-squares argument gives (C); numerically \(e^{-\gamma}>.56145\) and \(2.155(2/(3\cdot .56145))^2<3.04\). Thus (A) would already follow from \({\cal P}(\Lambda)-{\cal P}(G)\le .20 S^2 M_0\) on unbounded scales. This is **another open estimate**. On prime output \(G\) is only about 9.9% of \(\Lambda\); no pointwise majorization or passage to true prime values follows from (C).

## 4. The short terms remain controllable under *arbitrary row signs*

Here is a reduction for (A) which does not assume that the unknown rows are unbiased. For each candidate \(m=qh\), let \(n=m+2\). Choose \(U,V\) as follows:

* If h is prime, choose \(U=V=X^{.2}\). More generally any fixed positive exponents with sum strictly below .5 work.
* If \(h=rt,\ q\le r\le t\) primes, subdivide \(u=\log r/L\) into fixed intervals \([u_0,u_1)\) of width .00025 starting at .175. The last endpoint may go slightly beyond .4125 because \(r\le\sqrt{2X/q}\). Set
\[
 \log_X U=u_0-.0005,\qquad
 \log_X V=\min(1-2u_1,(2-2u_1)/5)-.0005.
\]
Both exponents are positive and below .42; their sum exceeds .503 on every box, since \(\min(1-u,.4+.6u)\ge .505\) on \([.175,.413]\). These are **box-specific** cutoffs, not one pair shared by the whole shell.

Put \(c_V(e)=\sum_{\ell\mid e,\,\ell>V}\Lambda(\ell)\), and
\[
 Z_q=\sum_{h\in{\cal H}_q}\sum_{\substack{de=qh+2\\d>U,e>V}}\mu(d)c_V(e),\qquad R_q=A_q-SM_q-Z_q .
\]
Then for every fixed \(J\)
\[
 \boxed{\sum_q |R_q|+\sum_q |R_q|^2/M_q\ll_J X L^{-J}.}\tag{D}
\]
The conclusion uses no outcome-independent sampling of q. The following details are important for the placement of signs.

**Proof of the first bound.** Multiply each row by any complex \(\xi_q\), \(|\xi_q|\le1\), and bound the sum uniformly. Expand Vaughan's identity as in [R2 §§2–3](../../round02/correlation/vaughan-reduction.md). The short terms are \(\sum_{d\mid n,d\le U}\mu(d)\log(n/d)\) and minus \(\sum_{d\ell\mid n,d\le U,\ell\le V}\mu(d)\Lambda(\ell)\). Outside the progression discrepancies, the Euler factors computed there yield S and 0, respectively; their power-log errors sum trivially against the bounded signs. The scalar coefficients S and 0 do not depend on \(\xi_q\); the first weighted main sum is \(S\sum_q\xi_q M_q\). The residue for the product m is \(-2\) at odd moduli; 2 never divides n.

Partition the ordered prime coordinates q,t or q,r,t into geometric cells of ratio \(1+L^{-K}\), with r intervals clipped to the chosen boxes. Impose strict ordering of the cells; products with some prime pair in the same cell and the moving outer product cutoff cost \(O(XL^{-K}+X^{1-a})\) labels: for a close prime pair one sums \(O(X/p)(L^{-K}+1/p)\) over \(p\ge X^a\). Each product has boundedly many labels. The same bound applies to the moving cutoff \(m\le y\) uniformly as needed for partial summation of \(\log n\). For short divisors the absolute cost per label is \(O(L\tau(m+2))\); Cauchy and \(\sum_{j\le3X}\tau(j)^2\ll XL^3\) absorb these boundary errors for large K. The modeled terms cost at most \(O(L^2)\) per label. Thus separated rectangles, polynomially many in L, suffice. If different axis cutoffs are used, first refine to common cells.

On **both** types of row the short single d term uses ordinary product BV on the rectangle, with the large prime t as the Siegel–Walfisz coordinate, and the bounded signed q or qr coefficient in the other coordinate. For h prime, the dℓ term also uses this BV since \(UV=X^{.4}\); its combined coefficient at modulus k is bounded by \(\sum_{\ell\mid k}\Lambda(\ell)=\log k\). To see that the [product-box proof](../../round01/repository/two-shell.md) still applies, for conductor f below a log power use SW on t alone (primes dividing the extra modulus removed), bounding the whole remaining coefficient absolutely. For larger \(f\asymp F\), both 1-bounded rectangle coefficients have the same large-sieve norm bounds as before; both ranges are at least a fixed power of X. Principal coprimality costs \(O(X^{1-a}L^2)\) per rectangle even with signed coefficients, by absolute preimages of multiples of primes \(\gg X^a\). The interval boundary argument above avoids squeezing a signed sum by nonnegative covers.

For the **three-factor** dℓ term use [Pascadi v2, Def. 4.3 and Prop. 4.4, (4.15)](https://arxiv.org/html/2505.00653v2#S4), taking \(N\) the r scale, \(M'\) the qt scale, and \(Q_1,Q_2,Q_3\) the dyadic d, ℓ and singleton 1 scales. The SW coefficient is now the *median prime r*, not q. It has the required roughness and SW by the interval prime theorem for polylog moduli (excluding primes in an auxiliary divisor costs at most its divisor count), and trivial progression bounds for larger moduli. Each qt is unique in its disjoint ordered pair of cells, so the coefficient \(\xi_q\) is arbitrary 1-bounded there. Dyadically separated \(\mu(d),\Lambda(\ell)/L\) are 1-bounded and odd-supported. Use \(Q_3=1/2\) with the convention \(Q_i<q_i\le2Q_i\). No coprimality between d and ℓ is assumed. At \(\epsilon=10^{-5}\), the exponent inequalities hold with slack:
\[
 Q_1\ll N X^{-.0005},\quad
 N^2 Q_2 Q_3^2\ll X^{1-.0005},\quad
 N^2 Q_2^5 Q_3^2\ll X^{2-.0025}.
\]
Fixed constants and dyadic losses are absorbed by the slack and arbitrary log precision. The same principal correction applies after recombining by k, as \(|\sum_{d\ell=k}\mu(d)\Lambda(\ell)|\le\log k\) also with the independent cutoffs. This proves the signed bound; taking \(\xi_q\) equal to the row discrepancy sign proves the first part of (D).

**Proof of the second bound.** Pointwise \(|R_q|\ll L\sum_{h\in{\cal H}_q}\tau(qh+2)\), since \(c_V(e)\le\log e\). By Jensen and uniqueness of labels,
\[
 \sum_q M_q(|R_q|/M_q)^3\ll L^3\sum_{j\le3X}\tau(j)^3
 \le L^3\sum_{j\le3X}\tau_8(j)\ll X L^{10}.
\]
Here \((k+1)^3\le\binom{k+7}7\) at every prime power, and the last bound follows by summing seven reciprocal divisor variables. Interpolate the first and third moments by Cauchy, choosing the first exponent as large as necessary. This proves (D).

In particular, by the same divisor moment bound and Cauchy,
\[
 {\cal P}(\Lambda)= S^2 M+2S\sum_q Z_q+\sum_q Z_q^2/M_q+O_J(X L^{-J}).\tag{E}
\]
A sufficient **remaining** inequality is \(2S\sum Z_q+\sum Z_q^2/M_q\le 1.095 S^2 M_0\). It is crucial to keep the linear term, with its sign. An absolute upper bound for the centered square alone would require a much smaller constant if one has no sign control of that term. This calculation shows exactly which adaptive short terms can be discarded before squaring. It proves no saving for the actual remaining pair of long factors.

## 5. Why the other second moment has a different cost

See [the rotated-label sieve note](../sieve/r3-kernel.md). There h is a small prime \(\le X^{.49}\), q is the **entire remaining quotient**, and the estimating sum is enlarged to all \(X^{1/3200}\)-rough q. Its model cross-term is evaluable using \(hd\le X^{.495}\) and the deterministic prime-row length weight. This is attractive for access to BV, but the estimate sought is an **additive** .00008 \(Q(X/Q)^2/L^3\) on every nonempty dyadic block, on top of its own main term; that is not a 0.008% relative allowance. On interior blocks the latter term has a large factor \(e^{-\gamma}/\sigma\) with \(\sigma=1/3200\). By contrast (A) keeps the exact least-prime q, asks for a single aggregate with roughly 50.8% relative headroom, but supplies no evaluation of its true mixed term without the unknown first moment. Neither raw upper bound follows from the other by relabeling. The two proxies must not be added, and no balanced-edge subtraction from the rotated route is required in (A).
