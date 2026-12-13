# Audit 100 • Fourth spectra and two random affine slopes

12 December 2026 UTC. Independent reviewer lean_check (Astra). The author of [fourth-spectrum-slopes.md](fourth-spectrum-slopes.md) is erh. All six digests in audit 100 and all six in batch 58 match. The audited manuscript SHA-256 is c389bc7109886a23153331d7def2d2fb4993531e9d6b60eed8d8f40eed615831.

**Verdict.** Equations (1)–(12), including the mixed tables, the positive-block and signed density consequences, and the fixed-parameter Jordan application pass at paper level with the stated arithmetic inputs. For literal use of the triangular sieve system in §2, its equations are indexed by squarefree supported $u\le R$. There is no equation for $u>R$. The improvement controls dispersion around the true off-diagonal mean. The needed upper bound on that mean remains open. The equal-precision comparison in §6 of this review uses an explicitly different slope law.

I checked the cited local source ranges, the interfaces to [short-list](../deep/short-list.md), [its audit](../deep/audit-short-list.md), [positive-graph](../deep/positive-graph.md), [marked-prime-errors](marked-prime-errors.md), [jordan-tail](../round2/jordan-tail.md) and the [ordinary mean (B)](../round2/audit-jordan-signal.md). This is local paper review with finite checks. I take the earlier arithmetic first moments and the separately proved Jordan tail as inputs. No proof build, online check or assertion of upstream acceptance is involved.

## 1. The actual arrays and normalization

For C4 keep $L=\log N$ and $K_q=N/(2q)$. We have $p\asymp K_q$ on the dyad, $p>2Q$ eventually and each possible index $k\le3K_q/2<p$. No aliasing occurs in the zero padding. The large gap $q\le N^{1/2-a}$ ensures that prime $k$ in the central interval exceed $q$. All but $O_a(1)$ avoid the prime divisors of $N$. On them the original square, with $\rho=1/4-a$, is $\min(1,\log q/(\rho L))^2\gg_a1$, proving $B_q\gg_a K_q/L$ by PNT. For the reverse bound use the bounded weight, $D(k)\ll_a1$ and the count of integers with least prime above $N^a$ in the interval. For example, write $k=t\ell$ with $\ell$ a largest prime. On a nonempty summand $\log(K_q/t)\gg_a L$ and the sum of $1/t$ is bounded by the product over $N^a<\ell\le N$ of $(1-1/\ell)^{-1}=O_a(1)$ by Mertens. Thus $B_q\asymp_a K_q/L$ and summing reciprocal label primes gives $B\asymp_a H/L$.

The prime indicator, the truncated local model, and the prime-power correction are all multiplied by the square of the *whole* signed subset sum. Boundedness uses the fixed lower exponent on the prime factors. In particular the model has no added unit condition. With $\mu_q=B_q/B$ and $f=pF/B_q$,
\[
 \mu_q 1_{k\ne j}f(k)f'(j)=\frac{p^2}{BB_q}1_{k\ne j}F_{qk}F'_{qj}.
\]
For a single label both slots are uniform and independent by the two intercepts even conditional on the slopes. Hence averaging gives exactly (2), with ordered pairs and the diagonal actually subtracted. For $GG$ this is $J^\sharp$ with proper powers retained. The identification with $J(Y)+o_a(1)$ uses [marked (4)](marked-prime-errors.md), separately from the variance.

## 2. Fourth moment of the row

In the pinned local NumberTheory checkout, TwoPoint/Bounds/RoughFourier.lean lines 101–133 concern integer-frequency collisions integrated on the circle. TwoPoint/Bounds/RoughSieveCounts.lean lines 70–127 inject integer additive quadruples into the three-dimensional rough sample. ShortEgyptian/FiniteFourier.lean lines 12–20 give the finite additive character orthogonality and Parseval convention. The congruence with three translates and the reflected plane count below require an additional argument. They are not consequences of applying the four-form count verbatim.

With $\widehat f(h)=p^{-1}\sum_k f(k)e_p(-hk)$, four factors contribute $p^{-4}$ and the character sum contributes $p$ on a collision. This proves (4) with $p^{-3}$. For each triple in $[0,p)^3$ there is a unique fourth representative $k_1+k_2-k_3+\kappa p$ with $\kappa\in\{-1,0,1\}$. For an upper count use the union of the three sieves on full cubes. Dropping the fourth interval restriction only enlarges that union.

In C4 let $z=p^{\min(.001,a/2)}$. The inequalities $17<y<z<q$ hold eventually for fixed $a$. For primes $17<\ell<z$, the four affine forms have pairwise independent coefficient vectors over $\mathbb F_\ell$, unchanged by translating one constant. Each form must avoid zero. It also avoids $N/q$ for $\ell<z_1$, with $z_1=z$ on the prime row and $z_1=y$ on the model row. The latter test coincides with zero exactly at $\ell\mid N$. Thus there are $4j$ distinct planes, $j=1$ or 2. Intersections with the same normal and different intercepts are empty. The six pairs of different normals have $j^2$ intersections each of density $\ell^{-2}$. Bonferroni gives explicitly
\[
 \frac{4j}{\ell}-\frac{6j^2}{\ell^2}\le g_\ell\le\frac{4j}{\ell}.
\]
The error in taking the logarithm of the product is absolutely summable. The odd-prime exceptional factor is bounded using $(1-1/\ell)^{-1}\le(\ell-1)/(\ell-2)$. This proves (5). It needs no joint independence of the eight tests at a single prime.

For clarity let $\mathcal D$ be the squarefree products of the sieve primes up to $R=p^{.05}$. Invert the displayed equations for $u\in\mathcal D$ to obtain
\[
 g(d)\lambda_d=\frac{\mu(d)}{G_R}\sum_{\substack{v\in\mathcal D\\d\mid v}} h(v).
\]
Thus $\lambda_1=1$ and $|\lambda_d|\le h(d)/g(d)\le d$. In the main density expand
$g([d,e])=g(d)g(e)\sum_{u\mid(d,e)}1/h(u)$.
Then the main term is $\sum_{u\in\mathcal D} h(u)/G_R^2=1/G_R$. Under the untruncated product measure the expected log is at most $8\log z+O(1)<.01\log p$. Markov retains at least four fifths of the product mass at cutoff $R$. A joint failure modulo $t=[d,e]$ has $t^3g(t)$ residue triples by CRT. Each triple gives $p^3/t^3+O(p^2/t^2)$ points since $t\le R^2<p$. The weighted total remainder costs $O(p^2 R^6)=O(p^{2.30})$, allowing $R^2$ pairs, coefficient bound $R^2$ per pair and $t\le R^2$.

Consequently the fourth spectral sum is bounded by a constant times
\[
 T_F^4\left(\frac{S^4}{(\log z)^4(\log z_1)^4}+p^{-.70}\right).
\]
The two products of logs have sizes $L^8$ and $L^{4.4}$, respectively. They cancel the fourth powers of $L^2/S$ and $L^{1.1}/S$. For nonnegative rows the zero coefficient now controls the absolute mean. Parseval and the sup bound control the second spectral sum. Proper prime powers have at most $O(\sqrt N L)$ distinct slots per row, so their normalized mean square is $O_a(T_P^2\sqrt N L/p)=N^{-a+o(1)}$ or smaller. Their spectral fourth sum is at most the square of that mean square. By the triangle inequality this gives (3) for $P-M$ and for $G$, using separate absolute means of the positive pieces. A small signed zero coefficient alone would not justify the absolute-mean conclusion.

## 3. Restricted slope frequencies

For $(h,g)\ne0$ each fiber in the $m$ by $m$ square has at most $m$ points, so $D_{h,g}\le p/m$, including the axes. For $hg\ne0$ write $\ell$ for the shortest sup norm of a nonzero kernel vector. A shortest vector exists since $(p,0)$ lies in the kernel. If $\ell\ge m$, a fiber is a singleton or empty. Otherwise $\ell<m\le p$ and both coordinates of a shortest vector $w$ are nonzero. For a fixed point of a nonempty fiber, differences from it have determinant with $w$ in $p\mathbb Z$ and absolute value at most $2(m-1)\ell$. Each determinant specifies one real line parallel to $w$. The coordinate where $|w_i|=\ell$ separates points on that line by at least $\ell$ by minimality. No primitivity of $w$ is needed. The number of points is at most
\[
 (1+4m\ell/p)(1+(m-1)/\ell).
\]
Multiplication by $p/m^2$ gives the upper bound $p/m^2+p/(m\ell)+8$ in this branch, proving (6).

For $\ell\le R<p$ the shell of radius $\ell$ contains at most $8\ell$ vectors. Each eligible vector $(u,v)$ fixes the single ratio $g/h=-u/v$ in the field. For this ratio $\sum_{h\ne0} X_hY_{-hu/v}$ is bounded by $(\sum X_h^2\sum Y_g^2)^{1/2}=O_a(1)$. Paying $1/\ell$ per shell gives $O_a(R)$ in all. The remaining ratios cost $O_a(TT'/R)$. This proves (7) without selecting any frequency after observing the sample. With only a second-moment bound, spectra concentrated at the same single nonzero frequency with masses $T=T'$ give a counterexample to the resulting $O(T)$ bound.

Choose $R=\sqrt{TT'}$, between 1 and $p$ eventually. Include the axes using $X_0,Y_0=O_a(1)$. This gives (8). Its first term divided by $p/m$ is $(m/p+1/m)TT'$. In C4, $m\ge pD/Q\gg N^{2a}$ and $m/p\le D/Q+1/p\ll_a N^{-a}L^8$. Thus this term is absorbed by $T+T'$. The term $p/m^2$ in (6) must be retained until this comparison or the Jordan comparison has actually been made.

## 4. Completion and the explicit C4 savings

Fourier inversion on the two intercepts removes different frequency vectors exactly in the second moment. The zero vector is precisely the mean. At each remaining vector, pay the maximal point probability $D_{h,g}/p$ for the projected slope, and complete its nonnegative square over $\mathbb F_p$. Orthogonality gives $p$ times the sum over label residues of the squares of the **combined** coefficients. Cauchy inside each residue costs its multiplicity. This proves (9). An explicit necessity check uses $m=p$ and two identical nonconstant off-diagonal tables on labels $0,p$. Taking the table $1_{k\ne j}$ gives variance $4v$ instead of the naive bound $2v$, where $v=(1-1/p)/p$. The factor $M_0=2$ is sharp here.

For the full tensor the Fourier coefficient is $\widehat f(h)\widehat f'(g)$. To remove the diagonal, the sum of squared coefficients of the diagonal table is $p^{-2}\sum_k|f(k)f'(k)|^2\ll_a p^{-1}T^2(T')^2$. Even after paying $p/m$ this fits within $O_a((p/m)(T+T'))$. Subtract using the squared triangle inequality. This is a variance estimate, not an approximate diagonal correction to the exact mean.

C4 labels are distinct modulo $p$. Their count is $O_a(Q/L)$ and $\mu_q\ll_a1/Q$, hence $\sum\mu_q^2\ll_a1/(QL)$. As $p/m\le Q/D$, the common upper bound is $O_a((T+T')/(DL))$ on each block. The following orders follow directly. The last column compares the new and previous upper bounds in [positive-graph (5)](../deep/positive-graph.md).

| Product | One block | Independent sum | Ratio of bounds |
|---|---|---|---|
| $PP$ | $S/(WL^3)$ | $S/(WL^2)$ | $S/L^2$ |
| $PM,MP$ | $S/(WL^3)$ | $S/(WL^2)$ | $S/L^{1.1}$ |
| $MM$ | $S/(WL^{3.9})$ | $S/(WL^{2.9})$ | $S/L^{1.1}$ |
| $GG$ | $S/(WL^3)$ | $S/(WL^2)$ | $S/L^2$ against the earlier total $1/W$ |

The same worst bound holds with $P-M$ in either slot. The signs of the four expanded terms are $+,-,-,+$. No independence between these terms is available or needed. Both mixed means at a miss equal $4/3+o_*(1)$ by the separate arithmetic input. The signed benchmark therefore includes $16/9-8/3+1=1/9$.

## 5. Trimming, density and selection

There are $O(1+Qm/p)=O(1+D)$ joint branches. The short branches in each dyad contain at most $O((1+D)(Q/(DL^9)+1))$ integer labels. The conservative bound $O_a(L^5/Q)$ per label gives $O_a(L^{-4}+DL^5/Q)$ per dyad and $O_a(L^{-3})$ summed over the $O(L)$ dyads. This uniform absolute bound permits trimming *after* variance and survives conditioning on arbitrary nonempty events. Trimming before (9) would make the Fourier tables depend on the seed. The surviving polynomial expressions follow by subtracting the relevant integer wrap multiples of $p$ before multiplying by $q$. Zero leading coefficients remain allowed.

At a central miss choose $a$ small relative to the fixed gap $\epsilon$, then $N$ large. The old signed first moment gives $J^\sharp\ge1/9-3\epsilon/4$ and trimming costs at most $\epsilon/4$. The low event in the manuscript differs from the untrimmed true mean by at least $\epsilon$. At $W=L^4$ Chebyshev gives $O_{a,\epsilon}(S/L^6)$, smaller than $L^{-6+\tau}$ for every fixed $0<\tau<6$ since $S\ll\log L$.

For $PP$ a fixed $c/L$ deficit in one block costs $O_{a,c}(S/L^5)$. Every block is nonnegative, with mean $O_a(1/L)$ from the row absolute-mean bound. A fixed global deficit forces $\gg_{a,\epsilon} L$ deficient blocks after ignoring fluctuations at most $\epsilon/(4C_0 L)$ in each of at most $C_0 L$ blocks. Independence gives an upper bound $2^{C_0L}(C_{a,\epsilon} S/L^5)^{c_{a,\epsilon}L}$, of the stated exponential order. These are upper bounds on the low events.

For a block event of probability $\rho_Q$ one has
\[
 |\mathbb E(Z_Q\mid E_Q)-\mathbb E Z_Q|
 \le \sqrt{\operatorname{Var}Z_Q}\sqrt{(1-\rho_Q)/\rho_Q}.
\]
Thus $\rho_Q\ge L^{-5+\tau}$ yields an aggregate shift $O_a(\sqrt S\,L^{-\tau/2})$ at $W=L^4$, proving (10) for fixed $0<\tau<5$. The old block estimate required density at least $L^{-3+\tau}$ for the analogous sufficient test. The new one is per block. There is no lower bound here on the product probability or existence of events with the requested arithmetic conditional means.

## 6. Equal precision under a different slope length

One can read the cost saving directly from the general block bound. If the objective is only the old total $O_a(1/W)$, a separate experiment with
\[
 D'=L^2 W/S,\qquad m'=\lceil pD'/Q\rceil
\]
also works for $1\le W\le L^4$. It satisfies the two polynomial scale bounds of §3. In §4 the worst block bound becomes $O_a(1/(WL))$, and the §5 deterministic estimate holds with $D'$ also substituted into the length threshold. The branch budget is reduced by the ratio $S/L^2$ up to constants. This comparison changes the allowed slopes and therefore cannot transfer an event or its probability from the original experiment. In particular the enhanced densities of §5 above were proved at the original $D$.

## 7. Common-cofactor application

Now $L=\log x$, $s\ge1$ and $0<d_0<\nu\le .1663$ are fixed. A row sharing a prime divisor with $N$ is zero because that divisor is at most $r<x\le N-rk$. Otherwise $p\asymp U$ safely contains every candidate prime index, and $m_r\asymp_{d_0}U/L$. In (9) use label $r\bmod p$ and the stated $\mu_r,f_r$. Direct averaging cancels $D_r^2$ and both factors of $p$, leaving exactly $A_s(r)/(\Pi m_r)$ times the distinct ordered pair sum. A repeated or zero label does not affect this expectation.

With $z=p^{.001}$ the first exclusion holds for the prime index $k$ and the second for the reflected prime, both eventually larger than $z$. The second test disappears at $\ell\mid r$ and coincides with the first at $\ell\mid N$. The density product in §2 has cost at most $S^4D_r^4/(\log z)^8$. The extra $D_r^4$ is paid by $f_r\ll_{d_0} L^2/(SD_r)$. Thus the uniform bounds (3) hold with $T=L^2/S$. Here $m=\lceil TW\rceil$, giving $T/m\le1$ and $mT/p=o(1)$, exactly the two comparisons needed to absorb the first term of (8). The diagonal estimate still holds since $p\gg x^{d_0}$.

For $r\le x$,
\[
 J_{2s}(r)/J_s(r)=\prod_{\ell\mid r}(1+\ell^{-s/L}).
\]
Each factor is at least $1+e^{-s}$. All but finitely many primes depending on $s$ therefore pay the corresponding factor of $D_r^2$, proving $J_sD_r^2\ll_s J_{2s}$. The ordinary mean (B) applies at $R=x/U\in[x^{.7},x]$. It follows by expanding $J_{2s}$ as a Möbius divisor sum, replacing the floor for divisors up to $\sqrt R$ and using partial summation of the summatory Möbius bound for larger divisors. In particular $\max\mu_r\ll_{s,d_0}U/x$ and $\sum_{X_r\sim U}\mu_r\ll_{s,d_0}1/L$.

The multiplicity is $\le1+x/(Up)\ll x/U^2$ since $U\le x^\nu$. Consequently (9) costs at most a constant times
\[
 (x/U^2)(p/m)T (U/x)\sum_{X_r\sim U}\mu_r
 \ll W^{-1}\sum_{X_r\sim U}\mu_r.
\]
The independent sum gives (12). Only the initial slope interval is short. A full long row label interval can wrap repeatedly. To reach the untruncated arithmetic statistic use the separate positive tail $O(s^2d_0)$, choosing $d_0$ after $s$ and the tolerance and before the large-$N$ limit. No bound uniform in growing $s$ or in a shrinking lower exponent follows.

## 8. Finite cross-checks actually executed

All computations were local and in memory. The proof above does not depend on the finite samples.

* For every prime $2\le p\le53$, every nonzero $g\bmod p$, and $1\le m\le p$, I normalized $h=1$ and enumerated fibers of $A+gC$. All 12894 cases passed the integer line-count bound in §3. The largest observed ratio to $1+p/m^2+p/(m\ell)$ was $444/451$ at $(p,g,m,\ell)=(37,6,8,6)$. This does not prove an implied constant of one.
* For $\ell=19,23,29$, second roots $0,1,5$ and translations $-31,0,31$, direct cube counts passed both plane bounds in all 27 cases. I also checked the sieve inversion and the density $1/G_R$ using exact rational arithmetic in 144 cases. The four primes were $19,23,29,31$, independently assigned local densities $4/\ell$ or $8/\ell$, with $R=18,19,24,31,440,672,1024,20000,600000$.
* For $p=3,5,7,11$, each $1\le m\le p$, one or five labels from the prefix of $(0,p,1,p+1,2)$ and four table choices, I enumerated all slopes and intercepts. At label $r$ and case $t=0,1,2,3$ let $u=r$ except $u=r\bmod p$ for case 1. The two arrays are $A_k=\operatorname{rem}_7((u+2)(k+1)+k^2+t)-3$ and $B_j=\operatorname{rem}_5((u+3)j+2j^2+4)-2$, taking least nonnegative remainders. In case 2 replace $B$ by $A$ and in case 3 use absolute values of both. Use their product off the diagonal and zero on it. Across 208 cases and 556696 seeds the largest discrepancy between enumerated variance and the spectral identity was below $8\cdot10^{-14}$ in floating arithmetic. The multiplicity-aware bound held throughout. Omitting the multiplicity failed in 36 cases, in agreement with the exact obstruction in §4.
