# H2 · The exact uniform absolute truncation scale on the moving HB rectangle

**Paper candidate for independent review.** This is one theorem, including both necessity and sufficiency of the cutoff. It does not give the signed Möbius cancellation asked in [HB](../batch01/targets.md). It builds on, rather than duplicates, the coarse whole-table truncation of [R10 §3](../../round10/literature/determinant-two-liouville.md). No claim of priority or formal verification.

## 1. Statement and scope

X is a large integer, L=log X. The rectangle consists of every quadruple of positive odd integers
\[
 X^{2/5}<B,Q\le X^{9/20},\quad (B,Q)=1,\quad X<Bd\le2X,\quad Qe-Bd=2 .
\]
For real J≥1 define \(s_J(d)=\sum_{k\le J:k^2\mid d}\mu(k)\), and set
\[
 \mathcal E(J)=\sum_{B,Q,d,e} \log B\log Q\,
       |\mu^2(d)\mu^2(e)-s_J(d)s_J(e)|.
\]
For every fixed A>0 and \(J=J(X)\to\infty,\ J\le L^A\),
\[
 \boxed{\quad \mathcal E(J)\asymp X L^4/J .\quad}                 \tag{1}
\]
All statements are uniform in that range as X and J tend to infinity. The supremum over point masks \(|v(B,Q,d,e)|\le1\) of the absolute error in replacing \(\mu(d)\mu(e)\) by \(\lambda(d)\lambda(e)s_J(d)s_J(e)\) in the corresponding weighted sum is exactly \(\mathcal E(J)\). Thus an o(X) error against **arbitrary** such masks holds iff \(J/L^4\to\infty\). A mask independent of the signs is a different matter. In particular J=L⁴ log L works for every bounded fixed profile V(Bd/X); failure at J=L⁴ applies to absolute control, not necessarily to the signed sum with that fixed V.

## 2. Upper bound: a short cutoff after an intermediate one

Put \(P=X^{1/30}\), eventually ≥J. Replacing the full squarefree tests by \(s_P(d)s_P(e)\) costs \(O(X^{1-1/30+o(1)})\). Indeed every discrepancy has m=Bd or n=m+2 divisible by a square k², k>P, hence there are \(O(X/P)\) possible m by summing the counts up to 3X. All row choices and both truncated divisor multiplicities together cost at most \(2L^2\tau(m)^2\tau(n)^2=X^{o(1)}\) per m by the elementary divisor bound.

Expand \(s_P(d)s_P(e)-s_J(d)s_J(e)\) over k,l≤P with max(k,l)>J. The divisibility conditions give m odd, \(Bk^2\mid m,\ Ql^2\mid m+2\). For possible terms, Bk² and Ql² are odd and coprime: their gcd divides 2. Conversely the three congruences then give a single residue class modulo \(2BQk^2l^2\), without a requirement that (B,k)=1 or (Q,l)=1. Its count is at most \(X/(2BQk^2l^2)+1\). Use
\[
 \sum_{B,Q}\frac1{BQ}\ll L^2,\quad
 \sum_{\max(k,l)>J}\frac1{k^2l^2}\ll J^{-1},\quad
 \#(B,Q)\le X^{9/10}.
\]
Since log B log Q≤L² this costs \(O(XL^4/J+X^{29/30}L^2)\). Together these estimates prove the upper bound in (1), with no correlation hypothesis.

## 3. Lower bound: a missing single square label and no other square

Write \(W=\prod_{p\le100}p\), fixed. For any dyadic U,V with both (U,2U], (V,2V] inside the B,Q ranges, first restrict \(B,Q,k\) to
\[
 B\in(U,2U],\quad Q\in(V,2V],\quad J<k\le2J,\qquad
 B\equiv Q\equiv k\equiv1\pmod W .
\]
There are \((1+o(1))UVJ/W^3\) such triples. A positive absolute fraction also satisfy
\[
 (B,Q)=(k,Q)=1,\qquad \mu^2(k)=1,\qquad
 \sum_{p\mid k}1/p\le1/4 .                                         \tag{2}
\]
To see this put \(c_*=\sum_{p>100}p^{-2}<1/100\). On an axis (H,2H], the count in the chosen class divisible by p>100 is ≤H/(Wp)+1, and for p² it is ≤H/(Wp²)+1. Thus for two axes of lengths H,K the proportion sharing a prime is at most
\[
 (1+o(1))\left(c_*+
 O_W\left(\frac{1+\log(2\min(H,K))}{\min(H,K)}\right)\right).
\]
Indeed sum the two single-prime counts multiplied together up to \(2\min(H,K)\); this also bounds the two boundary terms and the product of the two ones. The fraction with a nonsquarefree k is ≤c_*+o(1) by summing to √(2J). The mean of Σ_{p∣k}1/p is ≤c_*+o(1) by summing the weighted count to 2J. Markov costs at most 4c_*+o(1) for the final restriction in (2); all excluded triples cost ≤7c_*+o(1). All errors are uniform over the chosen U,V, since each is at least X^.4 and J tends to infinity.

For a good triple, look at \(m=Bk^2h\), \(m+2=Qe\), both odd. There are \(T+O(1)\) such m in (X,2X], where \(T=X/(2BQk^2)\gg X^{1/10}/J^2\). The successive h,e advance by \(2Q,2Bk^2\). Require (h,k)=1 and h,e squarefree. For any p∣k the failure of (h,k)=1 costs ≤T/p+1, since (Q,k)=1. For every odd prime \(p\le P\), a divisibility p²∣h or p²∣e selects at most one class modulo p² for each axis: if p divides the corresponding step, the divisibility is impossible by the determinant equation. Both axes are odd. Consequently eliminating all these events leaves at least
\[
 T\left(1-\tfrac14-2\sum_{p\ {\rm odd}}p^{-2}\right)
     -O(1+P+\omega(k))\gg T ,
\]
because \(\sum_{p\ {\rm odd}}p^{-2}\le\pi^2/8-1<.234\) and \(P=X^{1/30}=o(T)\). The large-square exclusions will be made **after summing**. There are \(\gg UVJ\) good triples per box, each furnishing \(\gg X/(UVJ^2)\) candidates and each with log B log Q≫L². There are \(\gg L^2\) disjoint pairs of dyadic boxes. Thus the weighted count with temporary label k is \(\gg XL^4/J\).

If a prime p>P has p² dividing h or e, then p² divides m or n. As in §2 this excludes at most \(O(X^{1-1/30+o(1)})\) weighted candidates in total: for fixed m the choices B,Q,k cost at most τ(m)²τ(n), and h,e are then fixed. For every remaining candidate \(d=k^2h\), h and e are squarefree, k is squarefree, and (h,k)=1. The integer k is now uniquely determined by d since it is precisely the product of primes occurring to exponent two. Thus there is no multiplicity loss in returning to the original quadruples. All r with r²∣d are the divisors of k. Every proper divisor is ≤k/2≤J but k>J, so
\[
 \mu^2(d)=0,\quad s_J(d)=-\mu(k)=\pm1,\qquad
 \mu^2(e)=s_J(e)=1 .
\]
This is exactly one unit of absolute error. It proves the lower bound and (1). Finally choose the point mask to be the sign of the real error in the Möbius product, including the factor λ(d)λ(e). This proves the supremum claim.

## 4. Transfer to the older very long row family

The upper argument also applies to bounded extra row restrictions with \(BQ\ll Xe^{-T}\), \(T=\sqrt L/\log\log L\), \(|\text{weight}|\ll L^2\) as in R10, using \(P=L^{264}\) first. Choose J=L⁴ log L. The coarse tail from R10 §3 is
\[
 \ll L^2 (X/P)^{1/2}(XL^{255})^{1/2}\ll X L^{-5/2}.
\]
Here \(\tau^8\le\tau_{256}\) by multiplying the prime-power inequality, and summing the latter up to 3X costs \(O(XL^{255})\). On the remaining crossed labels take absolute values and enlarge the actual support to the full congruence class in I. There are \(O(Xe^{-T}L)\) possible B,Q; the CRT rounding total is \(O(Xe^{-T}L^3 P^2)=o(X)\). The reciprocal term is \(O(XL^4/J)=o(X)\). A single square test instead of two only reduces the label count. Thus the simultaneous square indices in that application can be restricted to L⁴ log L at o(X) cost, without changing its remaining signed task. This is not the necessity statement of §3 for *all* profiles or for the different R10 combination.

## 5. Boundary checks and use

See h2_check.py for exact finite tests of the truncated squarefree identities, admissible congruence classes, zero and nonzero error cases and source weights. For d=45=3²·5,e=23 and J=2, s_J(d)=s_J(e)=1 while μ²(d)=0. This is an illustration of the arithmetic branch only; it does not itself meet the rectangle hypotheses. The theorem is an error-budget result. Solving HB still requires a genuine average of a two-point Liouville correlation over growing progressions. Do not use the lower bound as an obstruction to that signed estimate.
