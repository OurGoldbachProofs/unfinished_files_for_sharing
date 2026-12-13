# Independent audit of the reflected Hughes consumer

12 December 2026. Reviewer dioph. Third assignment in audit 47. All six frozen hashes matched. The reviewed [consumer](hughes-consumer.md) has SHA-256 B14A256358E1DDE9FBFBC77C38DFFEE5C79716A8A244D140E885A3F99DAAAAB1. The local Hughes text matches 095A0FC473FA5C1A0B2FFD3DEF514CF9BDC042D9799FA5A839690AC5941063F0, and the [variance review](audit-ford-variance.md) matches 992F492170804F7F143B21E7040A04F04354360E98C31B16FB63468B21210D6A.

**Decision.** Equations (1)–(13) pass at paper level with the scope in draft §6. I found no need to modify the mathematics. Uniformity in (4) concerns $2\le Z\le R$ at fixed $\eta$. In (12) the small-multiplier bounds hold simultaneously, while the Type II cofactor weight may be chosen after seeing the signs. The vanishing estimate against a predetermined compact test concerns a test fixed independently of that randomness. It does not provide simultaneous cancellation against arbitrary cofactor masks on the large prime support. Neither comparison measure gives a counterexample to a statement about true primes.

## 1. Source scale and actual support

[Hughes, Theorem 12, p. 5](https://arxiv.org/pdf/2612.15815v1#page=5), local lines 304–327, puts the absolute value inside the cofactor sum, the coefficient product on a fixed number of bands and the prime comparison on $x<ah-\nu\le2x$. The shift is fixed. The range in the model cutoff and the parameter bounds agree with the draft. See also [Theorem 36, p. 40](https://arxiv.org/pdf/2612.15815v1#page=40), lines 3615–3622, and [Remark 44, p. 44](https://arxiv.org/pdf/2612.15815v1#page=44), lines 3881–3886. The reflected comparison is treated hypothetically here. The arguments for the actual marked mass and the artificial measures do not require the conjectural extension.

Write $N=2x$, $I=(x/2,x]$, $L=\log x$, $\Pi=x/(2L)$, $y=\exp(L^{1/10})$. Prime powers on the reflected interval cost $x^{1/2+o(1)}$ including their logs and the multiplicity of a product factorization. Division by $S=S(N)$ and $\Pi$ converts $O(xL^{-A})$ into $O(L^{1-A}/S)$. All logarithmic band lengths add to at most $8c L^\vartheta/(8c-1)$ by the geometric spacing. For fixed $0<\vartheta<1/2$, the whole product lies below $\exp(\sqrt L)$ eventually. In (1) the Rankin shift is $1/\log Z$, with $Z=\exp(L^\vartheta)$. Each prime ratio $\ell^{-1+1/\log Z}$ is at most $e/\ell$ and the finitely many small factors are uniformly bounded for large $x$. The Euler product is therefore at most a fixed power of $\log Z$. Also
\[
 \sum_{r:\,mr\in I}\tau(r)|w_{mr}|\ll xL^2/m
\]
by the uniform $O(L)$ heights and the elementary divisor count. This proves the negligible cost in (1) even for the given divisor-bounded tests.

The compact product $pr$ has no prime below $x^\eta$, whereas each nontrivial band product contains one. No change of the marked divisor inside the same $pr$ can alter this. In (2) the [compact frequency proof](ford-compact.md#2-a-uniform-small-factor-estimate) can be used with $T=1+|\xi|$, $U=x^{.01/T}$. For $Z\le U$ the marked cost is $O(T\log(2Z)/L)$ by Mertens. For $2\le U<Z$ the same expression up to a factor 100 dominates one. For $U<2$ we have $T\gg L$, so $T^{17}\Pi\log(2Z)/L$ dominates $xL^2$. Integrating after the product over distinct small primes is formed proves (2), with dependence on the fixed smooth cutoff. It gives no corresponding sharp-boundary estimate without smoothing.

## 2. Genuine primes on marked rows

Use the notation of (3), with $R=x^{\eta/2}$ and $\mathcal E_Z$ the union of the rows with a prime divisor $\ell\le Z$. As $\eta$ is fixed, $m_r\gg_\eta x^\eta/L$ and $G(R)\asymp_\eta L$. The weight $W$ is a square of a divisor sum over squarefree $d\le R$ with coefficients bounded by one. All required complete means refer to uniform residues at finitely many primes. CRT is used with explicit rounding in the actual interval.

### 2.1. Forced factors

At $\ell\mid r$ the terms $j$ and $\ell j$ with $\ell\nmid j$ and $\ell j\le R$ cancel in the unsquared polynomial. For squarefree $e$ prime to $\ell$, impose $e\mid r$ as well. Write a surviving squarefree $d=uv$ with $u=(d,e)$, $(v,e\ell)=1$. Then $c_u(r)=\varphi(u)$, and the $u$ part of $\mu(d)c_d(r)/\varphi(d)$ contributes just $\mu(u)$. Cauchy on $u\mid e$, followed by the conditional orthogonality on the remaining primes, bounds the complete mean of $W$ by
\[
 \frac{\tau(e)}{G(R)^2}
  \sum_{u\mid e}\ \sum_{R/(\ell u)<v\le R/u}\frac{\mu(v)^2}{\varphi(v)}.
\]
Dropping the coprimality exclusions is harmless after orthogonality. If $R/(\ell u)\ge1$ the inner sum is $O(\log(2\ell))$ by $G(t)=\log t+O(1)$. Otherwise $R/u<\ell$ and the same bound holds, including the empty interval. This gives (5). In particular $e=1$ and the density $1/\ell$ give the required $V_{\mathcal E_Z}$ after summing over $p$ and $\ell$, since $\sum_{x^\eta<p\le x^\zeta}1/p\ll_\eta1$ and $\sum_{\ell\le Z}\log(2\ell)/\ell\ll\log(2Z)$. The interval rounding $O(x^\zeta ZR^2)$ is negligible uniformly in the stated $Z$ range.

### 2.2. Two forms and the conditional upper square

On a dyad $M\le x/r<2M$, the primes $p,q$ are in $[M/2,2M]$ and $m_r^{-1}\ll L/M$. Bound that factor before expanding either square. All quantities requiring this majorization are nonnegative. Thus one need not bound the variation of $1/m_r$ in the CRT rounding. The same observation covers the log factors $O((L/S)^2)$. For the chosen $\ell,p,q$ take the auxiliary square of radius $D=x^{1/20}$ on the used primes $s$ in lines 93–96. The exclusion of $N\ell pq(p-q)$ makes the two forbidden classes of $r$ distinct and nonzero.

Under the complete mean, condition on every prime divisibility indicator of $r$ used by the weights. At a used $s$ with $s\nmid r$ the hit probability is $2/(s-1)$, and at $s\mid r$ it is zero. These indicators remain independent across primes under this conditioning. The law of the forbidden hits is the independent Bernoulli law with $g_s=2/(s-1)$ conditioned to have zero hits at the latter primes. Its probability cost is
\[
             \prod_{\substack{s\mid r\\s\ {\rm used}}}(1-g_s)^{-1}
                  =\prod_{\substack{s\mid r\\s\ {\rm used}}}(1+2/(s-3)).
\]
For any nonnegative square this is an upper bound on the factor by which its mean can increase. The actual square $W$ is measurable with respect to the conditioning indicators. This argument would not be justified with unconditioned probability $2/s$ in place of $g_s$.

Set $h_s=g_s/(1-g_s)$ and use the squarefree multiplicative extensions on the used primes. The coefficients at line 105 have $\lambda_1=1$, $|\lambda_d|\le h(d)/g(d)\le d$ and
\[
 \sum_{d\le D,\ k\mid d}\lambda_d g(d)=\mu(k)h(k)/H
\]
for supported $k\le D$, by interchanging the two divisor sums and Möbius cancellation. Consequently the independent square mean is $\sum_{k\le D}h(k)/H^2=1/H$. The product-law expected logarithm is $\sum g_s\log s\le .02\log D+O(1)$, so a fixed fraction of the weight is available below $D$. The relative local error comparing $1-g_s$ with $(1-1/s)^2$ is $O(1/s^2)$ for $s\ge5$. Removing primes of $N(p-q)$ costs $O(\rho(N)^2\rho(|p-q|)^2)$ with $\rho(t)=t/\varphi(t)$, and omitting $\ell,p,q$ and the finitely many small primes costs an absolute factor. This yields the asserted $1/H$ bound.

Expanding just the loss product in the complete mean now gives factors $2/(s-3)$ for $s\mid e$. Since $(e,\ell)=1$, the joint density is $1/(\ell e)$. Bound its conditional $W$ mean by (5). The additional Euler product
$\prod_{s\ge5}(1+8/(s(s-3)))$ over primes converges. Thus the main density for the two squares with $\ell\mid r$ is at most
\[
 \ll_\eta \frac{\log(2\ell)}{\ell L^2}
              \frac{\rho(N)^2\rho(|p-q|)^2}{L^2}.
\]
For actual interval errors expand the original two squares, without the extra Euler product. At most $R^2D^2$ tuples occur, with coefficient cost $\le D^2$ and at most $D^2$ congruence choices. The forced $\ell$ adds one class. Summing over dyads, $\ell\le Z\le R$ and the slopes gives the exponent $2\zeta+3\eta/2+.30+o(1)$, less than $.758$ eventually under the displayed parameters. This proves the claimed rounding estimate.

### 2.3. The last average and logarithms

In the expansion $\rho(n)^2=\sum_{d\mid n}b(d)$, $b$ is supported on squarefree $d$ and $b(d)\le C^{\omega(d)}/d$. For $0<|p-q|\le 2M$ the tail $d>\sqrt M$ costs $M^{-1/2+o(1)}$ per pair by the elementary divisor bound. For $d\le\sqrt M$, $p>d$ for large $M$. The one-root sieve on $q\equiv p\bmod d$ has length $O(M/d)$, retains a fixed Euler fraction at the draft's radius and costs $O((M/d)^{.6})$ in rounding. It gives $O(M/(\varphi(d)\log M))$ including this error. Summing first over $p$ and then $d$ uses $\sum b(d)/\varphi(d)<\infty$. Thus the sum of $\rho(|p-q|)^2$ on ordered distinct pairs is $O_\eta((M/L)^2)$.

Multiplying the preceding factors for a fixed $\ell$ and one dyad gives
\[
 \frac{x}{M}\frac{L}{M}
 \left(\frac{L}{S}\right)^2
 \frac{\log(2\ell)}{\ell L^2}
 \frac{\rho(N)^2}{L^2}
 \left(\frac{M}{L}\right)^2
 \ll_\eta \frac{x\log(2\ell)}{\ell L^3}.
\]
The $O(L)$ dyads and the prime sum give $O_\eta(\Pi\log(2Z)/L)$. Finally the diagonal of $F_r^2$ costs at most $O(L^2)\sum_{\mathcal E_Z}W(r)\ll_\eta L^3x^{-\eta}V_{\mathcal E_Z}$. As $F_r,m_r\ge0$, $(F_r-m_r)^2\le F_r^2+m_r^2$. This proves (4), including its variance term. Restricting a marked pair sum by bounded masks can only decrease the absolute majorant. At $Z=\exp(L^\vartheta)$ this is $O_\eta(\Pi L^{\vartheta-1})$, whereas the compact signed support is disjoint from every such mark.

## 3. The original alignment and the prescribed compact signed weight

The region in $H_0$ has two labeled primes and one free real coordinate. When $v\in I$, $\log v/L=1+O(1/L)$ uniformly. Mertens on the two fixed exponent ranges and a fixed-strip sandwich around the limiting edges imply the stated limit uniformly. Without the cuts at $.01,.499$ the half-simplex integral is
\[
 \frac13\int_0^{1/2}\frac{-\log(1-2u)}{u(1-u)}\,du
 =\frac13\left(\frac{\pi^2}{6}+\frac{\pi^2}{12}\right)
 =\frac{\pi^2}{12}.
\]
The integrals over the three lower strips cost together at most $.02/(.98\cdot.99)$ by $-\log(1-2u)\le2u/(1-2u)$. The upper strips cost at most $.001(1-\log(.002))/(.499\cdot.5)$. The resulting lower bound exceeds $.772$, while the full integral is below $.823$. Thus $.60<C(v)<.65$ eventually. The one-coordinate mass in $J_d$ has integrand $s/(2t(s-t))$ over a symmetric interval, bounded in integral by $\log(.499/.01)$. Compactness away from zero and uniform Mertens justify this uniformly even when the allowed interval collapses. It follows that $J_d<2.6$. The limited variation of each summand follows from its one interval of support and monotone bounded log ratio. The sums of reciprocal weights are bounded and $H_0$ is bounded away from zero, so $C,J_d$ have variation bounded independently of $d,x$.

For a changed triple, each pair product is at least $x^{.501}/2>\sqrt x$ eventually. For a changed pair $ds$, $s$ has that same lower bound and $d$ is unique. On the prime line $n>x/2>\sqrt x$. Hence every nonunit divisor at most $\sqrt x$ of a changed number is an individual prime from $\mathcal D_P$. In particular $w^{(0)}_{ah}=0$ on $I$ for $2\le a\le\exp(\sqrt L)$, since all prime factors on the changed support exceed that threshold. The multiplier $D_0$ is nonnegative, at most 3.6, and zero on all prime indices. Its fourfold upper estimate follows from the [model polytope identity](../scout/mu-window.md#2-a-fourfold-upper-bound-on-each-fixed-factor-region) by positivity.

For (8), each $h=1,d,de$ is invertible modulo every prime below $y$. At any such prime dividing $N$, $N-hs$ is automatically a unit for the last prime $s\ge x^{.01}$. At every other prime exactly one reduced class is forbidden. The Bonferroni brackets through $O_A(\log L)$ primes have product modulus $x^{o(1)}$, safely below a fixed power of $x/h$ whenever the interval is nonempty. The maximal prime-count estimate and normalized Euler product argument of [variance review §3.1](audit-ford-variance.md#31-the-model-on-one-right-row) give (8) on every subinterval with an arbitrary fixed log saving. Endpoint differences and partial summation against the bounded-variation functions retain this uniformity. Shared primes of $h$ and $N$ above $y$ do not affect the small-prime model. The singular-series tail is $O(L/y)$.

At $k=d$ in (7) the removed triple is counted twice by the ordered choices of the other two primes. Its unsigned density is
\[
 \frac{C(v)}{2d}\sum_e\frac{1}{e\log(v/(de))}
     =\frac{J_d(v)}{d\log(v/d)} ,
\]
with the indicated restrictions. This is precisely the added pair density. The error after summing absolute suprema over $d$ costs $O_A(xL^{-A})$ by the bounded harmonic mass, including the two-index error sums. Repetitions introduced by allowing all labels cost $O(x^{.99} L^{O(1)})$ since there are at most $O(x\sum_{d\ge x^{.01}}d^{-2})$ such integers with bounded labeling multiplicity. At $k=1$ the six orderings of triples give removed density $C(v)H_0(v)/\log v=1/(2\log v)$. Summing the preceding pair densities gives three times that. The net gain $1/\log v$ cancels the loss of prime indices. This is a pointwise identity in the size variable before integration. A replacement of $C(v)$ by its limiting constant would not justify the claimed arbitrary logarithmic saving.

For an eligible changed triple, only one factor can lie below $x^\zeta$ since $2\zeta+.499<1$. For either larger prime with exponent $t_i=\log r_i/L$, the mesh bound gives
$t_i+u_j\ge .501-.00025-O(1/L)>.5$ and $t_i\le .499<.5-2\varepsilon$. Its coefficient is $-1$ in both windows. The unit difference vanishes and the product of the two larger primes is beyond the cutoff. Thus the prescribed $A_j=-2$. A changed pair has remaining prime beyond $\sqrt x$ and gives zero. On the prime line there is no compact term. On $\mathcal R_0$ the labels have $p>x^{.11}/2$ and $p\le x^{.13}$, hence they are eligible in their respective bands under either proposed $\zeta$. The other two primes are much larger and belong to disjoint size intervals, so the ordering has no factorial penalty. The model row asymptotic and Mertens give (9), with
\[
 c_0\ \ge\ \frac{.0001}{.44\cdot.45\cdot.13}>.00388,\qquad
 1.2c_0>.00466.
\]
The lower coefficient $1.2$ in (10) is $2C$ bounded from below. Other changed triples give the same sign. For the sharp boundary, $r_i\le D$ and $pr_i>D$ on the contributing triples by the same strict margins. This verifies (10) for the fixed test and the claimed sign on the sharp boundary. It uses the original factorization $ah=n$. There is no conclusion about all its translations for this measure.

## 4. The translated norm, simultaneous signs and arbitrary right weights

Now take the different measure $a^{(1)}$ of lines 250–259. Each $n\in E$ admits just one row $r(n)$ by the three disjoint prime ranges. Conditional on the independent row signs, the entries based on $U_n$ are independent. Their means are $D_1(n)b_n$ and they have heights bounded by $O(L)$. The Bernoulli threshold is at most $2C_y/\log x=o(1)$ and vanishes outside the model support. Thus $u$ is the sum of the row sign term and the conditionally centered error in the draft.

### 4.1. Translation direction and uniformity

The test uses $n=\sigma ah-\Delta$, so $n+\Delta=\sigma ah$ and the reflected value is $N+\Delta-\sigma ah$. This sign also governs the presieve in §5. For a fixed positive $h$ different multipliers produce distinct indices. If two such entries in $E$ share a row $r$, then $r\mid(a-a')h$. Every prime of $r$ exceeds $A_1$, so $r\mid h$ and $r\mid\Delta$. At $\Delta=0$ no entry in $E$ admits a multiplier $2\le a\le A_1$. For nonzero $\Delta$ there are at most $\tau(|\Delta|)=x^{o(1)}$ exceptional rows. Each has at most $x^{.13}$ labels, each label at most $A_1$ representations for a fixed shift and orientation. Removing their sign term therefore costs $x^{.13+o(1)}$. The conditional errors can be kept on all rows.

For each fixed test use second moments at a single $h$ on the remaining independent signs, and separately on the independent centered errors conditional on signs. No independence between different $h$ is required. There are at most $O(xL/A_0)$ values of $h$ and $O(x\sqrt L)$ terms in total. Consequently
\[
 \mathbf E\mathcal H(u)
 \ll L\sqrt{(xL/A_0)x\sqrt L}+x^{.13+o(1)}
 = O(x L^{7/4}/\sqrt{A_0}+x^{.13+o(1)}).
\]
This is stronger than needed for the logarithmic part of (12).

For the *actual* norm based on the independent primitives $U_n,\epsilon_r$, a change of one uniform affects at most $A_1$ terms and one sign affects at most $A_1 x^{.13}$. The $O(L)$ height gives summed squared changes $\le x^{1.26+o(1)}$. The bounded-differences exponent for $x^{.93}$ is at least $x^{.60-o(1)}$. A disc net of width $x^{-2}$ in the multiplier coefficients costs $\exp(O(A_1 L))=\exp(x^{o(1)})$ choices and adds $O(x^{-1}L^{3/2})$ in norm. Shifts, orientations, interval intersections with $I$ and effective cutoffs have only polynomially many further choices. This proves the simultaneous upper bound in (12) with probability tending to one. Absolute values over $h$ also permit arbitrary cofactor phases by duality. For $A_0\ge L^{2A+10}$ the term $xL^2/\sqrt{A_0}$ is at most $xL^{-A-3}$.

### 4.2. Type I and the two lower bounds on the same sample

For a fixed modulus $k$ and subinterval, at most $O(x/k)$ entries occur. If $b_r'$ is the affected cardinality of a given sign, then $\sum_r (b_r')^2\le x^{.13}\sum_r b_r'\ll x^{1.13}/k$. With the uniform entries included, squared changes sum to $O(L^2 x^{1.13}/k)$. The unconditional mean vanishes. The proposed threshold $L^2(x^{1.13}/k)^{1/2}$ gives tail $\exp(-cL^2)$, sufficient for all intervals and $k\le\sqrt x$. Summation in $k$ costs $x^{.565} x^{.25} L^2=x^{.815}L^2$.

Given the signs, each row $r\in\mathcal R_0$ has mean $(1+\epsilon_r)(1+o(1))m_r$ by the model formula. The threshold $m_r/L$ gives conditional tail at most $2\exp(-c m_r/L^4)$, sufficient simultaneously because $m_r\gg x^{.11}/L$. These events and the preceding two high-probability events hold together by a union bound. Thus one realization can be used for all the claims.

For the Type II lower bound choose $\xi_m=1_{\mathbb P}(m)$ and $\kappa_r=\epsilon_r1_{\mathcal R_0}(r)$. Each selected row contributes $(1+o(1))m_r$ after subtracting its actual model row sum. The full interval lies inside both stated Type II ranges. This gives the lower bound in (12). The cofactor sign is chosen using the realization. For any independently preassigned compact coefficient, every index has at most one eligible least-prime representation, with coefficient $O_\eta(1)$. The same bounded-differences calculation as for $k=1$ gives $o(\Pi)$ for that test, as an additional high-probability event. The conclusion also holds for any fixed finite collection of such tests by a union bound. It does not follow for arbitrary tests selected after seeing the signs.

For the pair bound, expand $W$ as in [variance review §3.2](audit-ford-variance.md#32-the-unrestricted-first-moment-of-the-true-weights). The moduli are $p[d,e]\le x^{.34}$ with multiplicity at most $\tau^3$. The power saving in (7) absorbs this $x^{o(1)}$ loss. The model contribution remains $V+o(\Pi)$. The diagonal is negligible by the height bound. Hence the variance is $Q^{(1)}-V+o(\Pi)$. On $\mathcal R_0$, $W=1$ and $(F_r^{(1)}-m_r)^2/m_r=(1+o(1))m_r$, independent of which sign was drawn. This gives the other lower bound in (12). No inference that $a^{(1)}$ vanishes on all prime indices is needed or justified here.

## 5. Presieve replacement, thinning and local zeros

For (13) put $T=N+\Delta\ne0$ and $Z_*=\min(y,z)/2$. For a dyad $M\le a<2M$ the number of discarded slopes with a common prime at least $Z_*$ with $T$ is at most $\sum_{\ell\mid T,\ \ell\ge Z_*}2M/\ell\ll ML/Z_*$. Each contributes at most $O(xL/M)$ in the absolute norm. This step uses the nonzero shifted target explicitly. The permitted condition $|\Delta|\le xL$ ensures $\log |T|\ll L$ for $|T|>1$.

For a remaining pair $a\ne a'$ the two affine forms are $T-\sigma ah$ and $T-\sigma a'h$ on a common interval of length $O(x/M)$. Below $Z_*$ the four products in the expansion of the difference correlation share exactly the same survival factors, with product bounded by $O(L^2)$. A local full obstruction makes all four vanish there. At or above $Z_*$ a prime at which either form is identically zero is excluded by the discarded slopes. Away from prime divisors of $aa'(a-a')T$ one sifted form has normalized local factor one and two have factor $1+O(1/\ell^2)$. There are $O(L)$ exceptional primes, each costing $1+O(1/\ell)$. Thus the four signed products cancel to $O(L^3/Z_*)$ in density. This works for either sign $\sigma$ and either cutoff convention. Bonferroni brackets with degree $O_F(\log L)$ have gap $O_F(L^{-F})$ after the two normalizers, and their CRT rounding costs $L^2(2\max(y,z))^{O_F(\log L)}=x^{o(1)}$ for fixed $\kappa>0$. These estimates prove the proposed off-diagonal bound.

There are $O(xL/M)$ possible $h$. In Cauchy's inequality the diagonal gives $O(xL^{3/2}/\sqrt M)$ per dyad, summable geometrically. The $O(M^2)$ distinct pairs contribute
\[
 O_F\big(x L^2/\sqrt{Z_*}+x L^{(1-F)/2}+x^{1/2+o(1)}\big)
\]
per dyad. There are $O(\sqrt L)$ dyads. With the discarded slopes this reproduces line 309, including $xL^{5/2}/Z_*$. The proposed $F>2A+4$ and lower cutoffs suffice for (13). Multiplication back by $S$ permits increasing the requested initial saving as stated. This is a comparison of two models, so no large-shift prime theorem has entered.

For thinning $D_0 b_n$, the centered independent error alone has the same translated concentration bound. Its deterministic remainder cancels on the original alignment, and the height remains zero on prime indices almost surely. The fixed compact signal and each fixed-polytope estimate change by $o(\Pi)$. For simultaneous box control, the number of distinct box intersections in fixed dimension is polynomial in $x$. Use the concentration estimate on these boxes, followed by fixed finite approximations to any fixed polytope with vanishing boundary volume. In the second model the sign region has a coordinate below $.15$ for sufficiently large $x$, so there is no row bias on these polytopes.

Finally, erasing $(n,N)>1$ outside existing small-prime zeros affects $O(xL/y)$ indices. In Type I their aggregate multiplicity is at most $\tau(n)$ per affected index, and in (11) at most $\tau(|n+\Delta|)$ for represented nonzero arguments. Cauchy and the divisor second moment give $O(xL^{O(1)}y^{-1/2})$ after heights. This preserves arbitrary logarithmic savings. A power-saving claim after this modification is unnecessary. The first-moment transfer still works by the divisor-weighted Cauchy argument with the trivial progression bound and arbitrary log savings. On $\mathcal R_0$ uniqueness gives an aggregate $o(\Pi)$ change in the signed row sum. Cauchy against the same signs gives variance at least $(c_0+o(1))\Pi$ after erasure, since the squared signed sum is divided by $\sum_{\mathcal R_0}m_r=(c_0+o(1))\Pi$. No uniform pointwise row asymptotic after erasure is assumed.

## 6. Scope of the obstructions

| Input or outcome | Original alignment, (6) | Translated tests, (12) |
|---|---|---|
| Prime indices vanish | Yes, including after thinning | Not stipulated |
| Maximal Type I on multiples through $\sqrt x$ | Yes | Yes |
| Small multipliers | Exact zero discrepancy at $ah=n$ before thinning for the original model cutoff | Simultaneous bounds with both signs and $\lvert\Delta\rvert\le xL,\ N+\Delta\ne0$ |
| Specified compact test | Positive lower bound in (10) | No such lower bound, each preassigned test is small with high probability |
| Adversarial cofactor and positive pair obstruction | Not needed | Both lower bounds in (12) |

The two constructions cannot be combined merely by exchanging their quantifiers. In particular the arguments do not preclude a proof using several translated tests for the particular predetermined signed sum. No new prime correlation hypothesis, Lean verification, publication or proof of the parent is claimed.
