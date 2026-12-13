RIGOROUS_PARTIAL_RESULT

# Audit 71a. The asymmetric arithmetic reduction and movable divisor weights

12 December 2026. Independent paper review by synthesis_audit. I matched all five inputs of audit 71, SHA-256 `16cf73ac6dc5f10a8c9720fce5291677b50c18ef2555806836f1beda623b6285`. The [reviewed derivation](asym-four.md) hashes to `55c0fc3cdcf4ec818e80a56b31fd965c9224b03224a65f4affc6eef9cd692a1c`.

**PASS for (2) and the arithmetic cover of §6 under its additional weight hypotheses.** Use the displayed upward grid $\alpha=10^{-5}\lceil 10^5 a\rceil$ or any fixed finite partition assigning an upper endpoint $a\le\alpha\le.156$ to each cell of (1). All subsequent constants referring to that cell stay fixed during the sums. Each $N$ may have its own independent real unit-bounded array on $e\le x^{.027}$, $(e,N)=1$, common to the labels in that cell. The cover needs the nonnegative majorants and the joint estimate in §6. An arbitrary signed array only gives the identity. This is a paper implication with [Karalis–Cleveland, Proposition 7.1](https://zenodo.org/records/24956994/files/A-prime-plus-a-product-of-two-or-three-large-primes.pdf#page=18) as a preprint input and [Assing–Blomer–Li (ABL), Theorem 2.3](https://arxiv.org/pdf/2005.13915v1#page=4) as the spectral input. No GRH clause is used. Section 2 below gives an additional way to use ABL that also meets the coprimality condition internal to its proof.

## 1. The moving modulus ranges in K5

I used the same p. 18 PDF checked for [audit 68](audit-rough-separation.md), SHA-256 `c4c9d7d25e9a7af9dda4399cdb4d043853a1e1954848bb485d623aa358f66d55`, and the extraction, SHA-256 `cd2a94615bd8ed1779b2bbb10b208291aaae93fc66cc0641f1f3881cec2bded4`. For the selected factor of $v$ use exponent $u$. A full rectangle has product scale $X=PM\asymp x$, and the single residue $N=2x$ is at most $X\log^2 X$ eventually. For slot exponents $i,j,k$ the four unbuffered margins are
\[
 u-i,\quad 1-2u-j-2k,\quad 57/32-u-i-5j-2k,\quad 2-2u-i-4j-3k .
\]
The third has already paid $7/32$ for the moving shift. Let $E=.027$, $s=a+b+c$, $U_w=w/2+.5-s$, $V_w=57/32-2s-3w$, $Z_w=1-3s/2-w/2$ and
\[
 W_w=\min(U_w,V_w-E,Z_w-E/2).
\]
Putting $(i,j,k)=(t,w,s-t-w+E)$ gives $0<u-t<W_w-E$. Putting $(i,j,k)=(t+E,w,s-t-w)$ gives $E<u-t<W_w$. These conditions cover the whole $e$ support even when $e$ is far below its ceiling. The nominal empty slot 1 has dyadic scale $1/2$. The two intervals overlap because $W_w>2E$.

I independently minimized the margins on the closed polytope of (1), in units $10^{-6}$. The 12 vertices were found by intersecting triples of the eight boundary planes
\[
 a=.14868,\ a=.156,\ a=b,\ b=c,\ s=.500001,\ s=.520,\
 a+b=.33330,\ c=.21550
\]
with rational arithmetic and retaining the feasible intersections. Each expression below is affine or the minimum of affine functions, so checking its minimum on the vertices suffices on the full polytope.

| Expression | Minimum in millionths |
|---|---:|
| $Z_c-E/2-U_c$ | 11000 |
| $V_b-E-U_b$ | 88080 |
| $W_a-2E,\ W_b-2E,\ W_c-2E$ | 340, 2125, 13750 |
| $W_c-.06760$ | 150 |
| $W_c-(b-a),\ W_c-(c-b)$ | 37410, 4500 |
| $W_b-(b-a)$ | 36370 |
| $c+W_b-.25530$ | 50 |
| $.33331-a-b$ | 10 |

Since $a\le b\le c$, $W_a=U_a$, $W_b=U_b$. The first band's start has room $.00001$, and $A-a\ge.00001$ where $A=\alpha+.00001$. For the last endpoint,
\[
 b+c+W_a-g=(\alpha-a)/2+.00001\ge .00001,\qquad g=.5-\alpha/2-.00001.
\]
This verifies all three covers, including the transition from $(a+c,b)$ to $(b+c,a)$. One can shrink every open interval at both ends by $2\cdot10^{-6}$ and still cover the required closed ranges. A sufficiently fine fixed subdivision, then the rectangular prime grids, keep one choice valid across each retained box with room for the four K5 losses at $\epsilon=10^{-8}$ and $O(1/L)$ base changes. No choice has to depend on the running $e$ or on the actual factor inside a box.

## 2. Type I at the needed exponent

I checked the statement on [ABL pp. 4–5](https://arxiv.org/pdf/2005.13915v1#page=4), the [reduction in §3.1](https://arxiv.org/pdf/2005.13915v1#page=6), the local extraction with SHA-256 `0e494f9e69db5063943c812bf44ca226780c15526509ca2222921a381734c669`, and the [existing prime argument](../scout/abl-divisor.md) with [its review](audit-abl-divisor.md). Theorem 2.3 has no bound on the shift and no GRH assumption. Its squared expression uses the full factor $a_{\rm ABL}^{7/32}$ on the first group, the contracted norms with $\ell^{7/32}$, and the last term $D^2 N_{\rm ABL} R_{\rm ABL}$ without a denominator $S_{\rm ABL}$.

Write $t=p_a$, $m'=p_bp_ce$, $Q=m't$. On independently retained prime boxes the condition $Q\le x^{.547}$ holds on the whole Cartesian support. Also $m'\le x^{.39832}$ since $s-a+.027\le.520-.14868+.027$. For the divisor bound $u_0=.5981$, $v_0=.547$, $w_0=.14868$, $w=.156$, put $h_0=u_0+v_0-1=.14510$. The four margins in the [prime calculation, §5](../scout/abl-divisor.md) are
\[
 w_0-h_0=.00358,\quad 25/32-h_0-3w=.16815,\quad
 2-u_0-2v_0-w=.15190,\quad 3-3u_0-v_0-w=.50270.
\]
For geometric blocks of scales $D,M,T_0$ on the divisor, $m'$ and $t$ respectively, take smoothing exponent $\epsilon_0'=10^{-5}$ and $Y_0=DMT_0$. Small blocks $Y_0\le x^{1-\epsilon_0'}$ admit the elementary bounded-variation error. Otherwise $M\ll D$ since $.547+.39832<1$, $M$ is polynomially large since $.5981+.156<1$, and $M\ll T_0^3$ since $.39832<3(.14868)$. The Fourier cutoff $H_0=\lceil x^{2\epsilon_0'}Y_0/x\rceil$ satisfies $2H_0<t$ eventually. Partial summation in both outer coordinates at common endpoints costs $O((x/Y_0)x^{4\epsilon_0'})$. The resulting inner coefficients indexed by $t,h$ are independent of the running divisor and $m'$. Cauchy in those two variables removes their arrays before the smooth enlargement of a nonnegative square. The endpoint smoothing error is uniform on all common subintervals, by bounding the two strips with divisor powers, even when they overlap.

For equal marked primes the identical frequency contribution normalized by $DM T_0^2$ is $O(x^{o(1)}H_0/T_0)$. At different frequencies $t\nmid N(h-h')$. [Weil completion](https://arxiv.org/pdf/1502.00769v1#page=28) in the divisor and summing the gcd against $1/m'$ gives at most $x^{o(1)}(T_0H_0^2/D+(H_0/T_0)^2)$ in that normalization. For distinct primes take $s'=tt'$, $\Delta=t'h-th'\ne0$. The phase is $e_{m's'}(N\Delta\bar d)$ on $(d,m's')=1$. For a fixed sign and ordered pair of primes the frequency pair is determined by $\Delta$, since $2H_0<\min(t,t')$.

The statement in the cited arXiv version of ABL allows $r=2$, $R_{\rm ABL}=1$, $a_{\rm ABL}=2N$, $n=|\Delta|$, as in the prime argument. The resulting condition $(2d,m's')=1$ enforces odd $m'$ and the phase is correct. In checking this use I also tested the stronger condition $(rs',a_{\rm ABL})=1$ in the spectral lemmas after ABL §3.1. It fails at 2 with that particular parameter choice. The statement of Theorem 2.3 itself does not impose it, and §3.1 addresses general coefficients. The following alternative avoids any reliance on a reduction that could rescale $R_{\rm ABL}$ below 1.

* Before Cauchy, partition $m'$ by the least prime $p\nmid Nm'$. This depends on the $m'$ side alone. Such $p\ll L$ by the primorial bound since $Nm'$ is polynomially bounded. It is odd, and $p$ divides neither $t$ nor $t'$ by size.
* For each fixed $p$, extend the nonnegative square over all $m'$ coprime to $p$ with the same smooth majorant. Oddness can be dropped in this version. Take $q_{\rm ABL}=c_0=d_0=1$, $C=M$, $c_{\rm ABL}=m'$, $r=p$, $R_{\rm ABL}=p/2$, $a_{\rm ABL}=N$, $n=p|\Delta|$, $N_{\rm ABL}\asymp pT_0H_0$ and $S_{\rm ABL}\asymp T_0^2$ in a bounded number of dyads for $s'$. Then $(ps',N)=1$ and $(pd,m's')=1$ is exactly the required pair of restrictions. Cancelling $p$ in the phase gives the required numerator and inverse. Treat negative frequencies by conjugation of the sum and coefficients.
* All scales are at least 1. Smooth cutoffs equal to one on the coefficient support in $r,s',n$ may use fixed dilates of their scales, with a fixed lower cutoff below 1 in $n$. In $c_{\rm ABL},d$ take compact supports strictly inside the doubled intervals after placing the original blocks in $[1.2,1.5]$ times their scales. These satisfy the derivative assumptions with uniform constants. The extra $p$ factors and number of classes cost only powers of $L$.

For $\ell\mid N^\infty$, divisibility by $\ell$ of $p\Delta$ is equivalent to divisibility of $\Delta$, since $p\nmid N$. Therefore the contracted squared norm is bounded by
\[
 x^{o(1)}T_0^2H_0^2(1/\ell+1/T_0).
\]
Indeed $f=(h,\ell)$ forces $f\mid h'$, and then $t'$ lies in one residue class modulo $\ell/f$. Count $O(H_0^2/f^2)$ pairs, $O(T_0)$ choices of $t$ and $O(T_0 f/\ell+1)$ choices of $t'$ and sum over $f\mid\ell$. Each $s'$ admits at most two prime orders. Nonzero contracted norms require $\ell\ll T_0 H_0\ll T_0^2$. The factor $\ell^{7/32}$ is harmless and the number of such $\ell$ is $x^{o(1)}$ by Rankin's bound for integers supported on primes of $N$.

Up to subpowers the squared off-diagonal bound is consequently
\[
 T_0^2H_0^2\left[
 x^{7/32}(MT_0^4D+xT_0^3H_0)+ M^2DT_0^3+D^2T_0H_0
 \right].
\]
Dividing by $(DMT_0^2)^2$ gives the last three margins above less at most $6\epsilon_0'$. Two square roots and the $4\epsilon_0'$ derivative loss leave spare power. The normalized diagonal needs one square root and has margin $.00358-2\epsilon_0'$ beforehand. Choose ABL's small loss parameters sufficiently small. A per-box saving $5\cdot10^{-6}$ in the exponent is safe after smoothing and logarithms.

On the modulus side use ratio $1+x^{-\xi}$ with, for example, $\xi=10^{-6}$. Tied bins or crossed fixed linear cuts have reciprocal mass $O((x^{-\xi}+x^{-.14868})L^2)$ by fixing two primes and restricting the third in a coordinate with nonzero coefficient. The number of retained boxes is $O(x^{3\xi}L^3)$ and the preceding per-box estimate applies to each. Discarded actual incidences cost $O(x^{1+o(1)}/Q)$ per modulus by summing multiples and bounding the number of divisors of $v$. The sum of $1/e$ is logarithmic, and the main term obeys the same estimate. This yields a fixed positive power saving for the whole cell. In particular it justifies the absolute error in §6, even if the cell has very small harmonic mass. There is no need to use the same power-size partition in K5.

## 3. Center, frozen weights and restoration of the cutoffs

Write the initial residual as
\[
 F_*(v)=\sum_{q,e}\lambda_e
 \left(1_{qe\mid N-v}-\frac{1_{(v,qe)=1}}{\phi(qe)}\right).
\]
The labels are unique by ordering and the size of $e$. If $(d,qe)>1$ both parts vanish on $d\mid v$, since $(qe,N)=1$. On compatible pairs the local term sums to $|J'|/(dqe)+O(\tau(qe)/\phi(qe))$ for each common interval $J'$. The summed endpoint error through $u_0$ is $O(x^{u_0}L^4)$ by $\tau(n)/\phi(n)\le\tau_4(n)/n$. Only after reaching $\sigma$-rough $v$ does the $e$-indicator become identically one. Against bounded multipliers the remaining $q$-part can be replaced by $1/q$ at cost $O(Tx^{1-.14868}L^{O(1)})$ by counting multiples of each of the three prime labels. This produces $M_\lambda$ as printed.

Fix a cell, hence its $Z=x^g$, and freeze $Y_*=v_*/Z$, $R_*=\sqrt{v_*}$ at the left endpoint $v_*$ of a short common subinterval. The first sum in (3) now has coefficients $1_{b\le Y_*}C_{R_*}(b)$ on $b\in\mathcal D$. They depend on $b$ alone once $v_*$ and the cell are fixed. In the second sum $p>R_*$ exceeds every prime allowed in $d\in\mathcal D$, so $pd\mid v$ exactly when $p\mid v$ and $d\mid v$. The product $pd$ recovers $p,d$ uniquely. Its coefficient is $-\mu(d)$ with the two fixed cuts. No term of the first sum contains this $p$. Both arrays are supported on divisors with prime exponents at least $\sigma$ and size
\[
 \le Y_*\le(3/2)x^{1-g}\le (3/2)x^{.57801}<x^{.579}
\]
eventually. The Möbius sums in $C_{R_*}$ have size at most $\sum_{j\mid b}(1+\tau(j))$, bounded by an absolute constant since the number of prime factors is bounded. Normalize by that constant in the transfer.

The [stopped proof](stopped-presieve.md) and [its extension](../scout/audit-stopped-presieve.md) apply after these substitutions. The unstopped product has exponent at most $.579+.0005=.5795<.5981$ and disjoint small and rough factors. The crossing product's rough part has exponent between $.0004$ and $.00051$, within the first band of §1 here. Its smooth part is folded into the other factor to retain $PM\asymp x$. Fixing all but its largest prime leaves a prime interval of log scale $\gg L/(\log L)^3$ and fixes its Möbius sign. For an auxiliary modulus and exclusion integer the fixed product either contributes zero to both sides or transforms the reduced residue by its inverse. Prime Siegel–Walfisz with a larger saving absorbs the $O(L)$ reciprocal sum of fixed products. The lower rough cutoff $x^{2/(\log L)^3}$ exceeds the K5 threshold uniformly. The subsequent marked primes through $\sigma$ divide no supported divisor and can be counted with the usual reciprocal of the number of choices. The threshold change affects the absolute bound on factor count, now at most 14 on the $\sigma$-rough support since $15\sigma>1$.

On the K5 side use relative mesh $\omega=L^{-D_0}$. The total harmonic loss of modulus labels from ties and crossed cuts is $O((\omega+x^{-.14868})L^2)$. Actual lost multiplicities before the $v$-side weights are bounded by the sum of $O(x/(qe))$. With multiplicities from the stopped step one may use the set with a lost incidence and Cauchy twice, giving
\[
 \sum_{v\in\mathcal E}\tau(v)^2(\tau(N-v)+O(L^2))
       \ll |\mathcal E|^{1/2}x^{1/2}L^{68}.
\]
The lost comparator uses the harmonic mass directly with the divisor moments. This also controls the crossing, ordering and truncation errors in the stopped argument. Choose $D_0$ sufficiently large in terms of the desired final power, then increase the K5 saving to absorb the fixed powers from bins, dyads and coefficient normalizations.

Restoring $R,Y$ after the transfer has **two** distinct costs. For $R$ the comparisons include $j<R$ at every inner divisor $j\mid b$ in $C_R(b)$, as well as $p>R$. Each changed comparison involves a divisor $h\mid v$ with $h^2/v=1+O(\omega)$. Writing $v=hk$ gives $|h-k|\ll \omega\sqrt x+1$ and $O(x\omega+\sqrt x)$ possible pairs globally. For $Y$ let $h=b$ or $pd$. The test $h\le v/Z$ says $v/h\ge Z$. If replacing $Y_*$ changes it, the complementary divisor lies in a relative $O(\omega)$ strip at $Z$. Summing multiples gives $O(x\omega+x^{1-g})$ possible integers globally. These bounds already cover the union over short intervals. The comparisons $j/d\ge Z$ inside $K_R$ have a fixed threshold. All later crossings of fixed cuts $x^\theta$ cost $O(x\omega+x^{1-\theta})$ by the same argument. Bounded multiplicity on the rough support and $|F_*|\le\tau(N-v)+O(L^2)$ give arbitrary logarithmic accuracy.

For deletion after restoration, use prime rectangles with the first offending subset and $H$ constant off those strips, including strips at the ends of $J'$ and all band thresholds. Expand with ordered prime lists and divide by their factorial. Repeated primes cost $O(x^{1-\sigma})$ integers before weighting. On the retained rectangles the chosen product has a bounded convolution coefficient, is rough, and has uniform Siegel–Walfisz data by fixing all but one prime of exponent at least $\sigma$. The complementary product coefficient is bounded. The independent modulus slots are decoded from disjoint bins, with the short factor $e$ recovered by size. This verifies (4) after partial summation for the logarithm. At no stage does the running $v$ remain in the divisor coefficients of a Type I or stopped call.

## 4. What (3) does on admitted integers

Let $b$ be the product of all the non-$G$ primes. With at least one $G$ factor we have $b\le Y$. The family of divisors of $b$ is closed downwards, so the first sum is $K_R(b)$ by Möbius inversion.

* A prime gives $b=1$, first sum 1 and empty second sum since $v>Y$.
* For $v=pb$ with one $G$ prime and $b>1$, only $p$ can exceed $R$. This is equivalent to $b<R$. For each $d\mid b$, the second cutoff $pd\le Y$ is exactly $b/d\ge Z$. The sums agree, including equality at $Z$.
* For two $G$ primes, $b\le(3/2)x^{1-2g}<Z$. The first sum is $1_{b=1}$. At $b=1$ the larger prime lies strictly above $R$ by squarefreeness and is at most $Y$ since the smaller prime is at least $Z$. For $b>1$ any prime above $R$ leaves another factor at least $Z$, so all $d\mid b$ pass the second test and their Möbius sum is zero. Three $G$ primes exceed the total size.

Now assume there is no $G$. A low small exponent $t_0\le A-\sigma$ can only pair with another small exponent to give a sum in $S$, since $2A-\sigma\le.24442<m$. Each other small exponent is therefore at most $A-t_0\le A-\sigma$. If three such factors existed, summing the pair upper bounds would give triple sum at most $3A/2<m$, but the triple sum is at least $3\sigma>A$. This contradicts admission. There are at most two small factors. For their maximum exponent $t$, every middle exponent $u$ obeys $A<t+u\le A-\sigma+B\le.42172<g$. Admission forces $t+u\le B$. Four middle factors exceed 1 by fixed slack, so for large $x$ the total exponent is at most $2t+3(B-t)=3B-t<1$. This excludes even the single-low case and the case of no middle factors.

It follows that each small pair has sum above $A$ and below $g$, hence lies in $M$. Each mixed pair has sum greater than $A-\sigma+m\ge.33639>B$, hence reaches $g$. Each small triple reaches $g$ by the pair lower bounds and $3m/2>B$. To check exhaustion independently, I enumerated $0\le i\le14$, $0\le j\le3$ with necessary bounds
\[
 \max\big(i\sigma,\; im\,1_{i\ge2}/2,\; i(.42199)\,1_{i\ge3}/3\big)
   +jm\ \le\ 1\ \le\ i(.15601)+jB.
\]
All strict exclusions have fixed slack, so this limiting test applies for $\log_x v=1+O(1/L)$. The only survivors are $(1,3),(3,2),(5,1),(7,0)$.

On these rows the second sum is empty. The types $SM,S^3$ lie in $[Z,R)$ and their proper subproducts lie below $Z$. The types $M^2,S^2M,S^4$ lie above $R$ by $2m>.5$ and below or at $Y$ by their complements $SM$ or $S^3$. Every larger type contains $M^3,SM^2,S^3M$ or $S^5$, of exponent at least $3m,g+m,g+m,5g/3$ respectively. Each of these exceeds $.579$. All required divisors and no higher types enter the first sum. In particular one never needs a uniform Type I allowance through $2B$.

For a retained divisor with $k$ small and $l$ middle factors, $K_R$ is the indicator of $(k,l)\in\{(0,0),(1,1),(3,0)\}$. Thus
\[
 C_R(k,l)=\sum_{(u,w)\in\{(0,0),(1,1),(3,0)\}}
     (-1)^{k+l-u-w}\binom{k}{u}\binom{l}{w},
\]
omitting inadmissible binomial indices. My integer calculation in order $1,S,M,S^2,SM,M^2,S^3,S^2M,S^4$ gives $1,-1,-1,1,2,1,0,-3,-3$. Summing these with multiplicities $\binom ik\binom jl$ gives $6,-6,-30,-90$ in the four rows. Since the prime coefficient is 1, transposition proves (2).

## 5. Additional assumptions for the cover and reporting boundary

For §6 require $\sum_{e\mid n}\lambda_e\ge0$, a nonnegative Selberg square that is one on the $.065$-rough support, the stated joint density bound and the indicated support and coefficient bounds. The [common weights](audit-two-weights.md) and the [proposed variable choice](variable-rosser.md) use the requisite separate arrays. The latter's new constant, baseline and numerical price have a separate review. I make no inference here from that numerical computation.

For each of $32,51,70$, pairing the remaining small primes after marking three leaves exactly two blocks when middle primes are included singly. The minimum marked exponent appended to each block gives a mixed pair or a small triple. This proves (5). The weight $6\binom i3$ covers the corresponding coefficient in each disjoint row. Enlarge the support while the summands are nonnegative. On the enlarged set every prime of $d$ has exponent at least $g-2A\ge.10997$, and
\[
 \log_x(df)\le 3A+.130\le.59803<.5981.
\]
Here $f$ only has factors below $x^{.065}$. Hence $(d,e)=(f,q)=1$ and the remaining compatibility condition is exactly $(d,q)=(f,e)=1$. The coefficient on $df$ is subpower bounded and independent of all modulus labels within the cell. The condition $(d,q)=1$ cannot be removed from the actual expansion, since a marked prime could equal a modulus prime. After Type I, the joint $e,f$ term is nonnegative by the weight hypothesis and the remaining positive harmonic sum may drop $(d,q)=1$. This gives precisely the upper bound in §6 with its absolute power error. A common finite subdivision is harmless. The result does not justify running cutoffs or coefficients selected jointly with $v$ or $q$ inside a cell, a relative error on arbitrary shrinking subfamilies, or a numerical conclusion about all allocations. The parent problem remains open.

~~~json
{
  "verdict": "PASS",
  "critical_errors": [],
  "gaps": [],
  "repair_hints": "",
  "covered_scope": "Audit 71 first assignment. Cellwise identity (2) with the upward grid, sharp moving cutoffs, no-G and low cases, Type I, K5 slots, and the section 6 cover assuming its positive joint weights.",
  "residual_risk": "External K5 and ABL inputs taken as stated. No reconstruction of their spectral proofs, second-assignment verdict, formalization, priority or Goldbach claim."
}
~~~
