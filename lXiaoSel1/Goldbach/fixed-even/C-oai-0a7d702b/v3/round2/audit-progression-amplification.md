# Independent review of the progression projection and the shared-target bound

12 December 2026. Reviewer nt_scout, audit 42, first assignment only. The five input hashes matched. This review concerns [progression-amplification.md](progression-amplification.md) by spectral, SHA-256 cd1cd5667f8d08e836bf6f30af954b6c170e6115f37cf9742ba007c0c3d74330, with [c23-progression.md](c23-progression.md), SHA-256 1883e2a7ab153712310c07e1adf0b1ceed851f594a430d6e00d42f339bd8a3e4. The Fourier and five-factor addenda have a different reviewer.

**Verdict.** The implications and bounds (2), (6)–(15) pass on paper under the stated hypotheses. The transfer to the phased section uses primitive Dirichlet GRH including RH as in [the earlier transfer review](audit-c23-progression.md). The row restriction in (13) is on the actual arithmetic transform $V$, including both dilations. It does not assign the transfer remainder of $S$ to individual targets. No lower bound forcing other targets to be deficient follows. Section 7 gives a direct single-target check combining (14) and (15).

I use the [local arithmetic estimates (3)–(5)](c3-direct.md) as an input, having written that earlier note. Here I check the interface and resulting bounds. For the profile I use [the moving limit (2)](c3-moving.md) and [its review](audit-c3-moving.md). No new independent acceptance of these input papers is intended.

## 1. Parameters and the row identity

Retain $Y\le M\le 2Y$ even, $L=\log(8Y)$, $B=\log L$, $B_M=\log\log M=B+O(1/L)$ and $\alpha_M=2/\log M$. Write $\kappa_n=n/\varphi(n)$. The fixed-step progression has $H\ge L^5$, $DH\le Y$, $g=(M_0,D)$ and
\[
 \mathcal E=\frac{\kappa_D}{\kappa_g^2}\sqrt H L^3 B\sqrt{1+BDH/Y}.
\]
The progression theorem may be applied before deleting any boundary or odd entries. If the progression is viewed as a clipped block, one can also complete its interval intersection to $H$ consecutive entries of the same residue inside $[Y,2Y]$. This interval contains at least $\lfloor Y/D\rfloor\ge H$ such entries. The gcd and $\mathcal E$ are unchanged, and restricting the output norm is harmless.

For $X=kM$, the atom prefactor $1/(X\kappa_M)$ is $\varphi(M)/(kM^2)$. The unit restriction in the test is $(mn,M)=1$. The local comparison is $a_{M,k}=\mathfrak S(X)/\kappa_M\asymp\kappa_X/\kappa_M$, between an absolute positive constant and $O(\kappa_k)$. The sum of the positive and model measures on an interval $I$ is $\ll a_{M,k}(|I|+B^{-1})$ by the local sieve above. Multiplying its product-window estimate by $v$ gives the three branches of $Q_B(v)$ in (3), since replacing $B_M$ in the bounds by $B$ changes only absolute factors. In particular the small and large powers become $3.08$ and $-1.04$.

The row discrepancy at time $\tau$ is
\[
 D_M(\tau)=\sum_{k\ge1}\big(A_{M,k}(ke^\tau)-A_{M,k}(2ke^\tau)\big)
          =R_M(e^{-\tau})-R_M(e^{-\tau}/2).
\]
The factor $v$ in $A$ already includes the second dilation's factor 2. The series converges absolutely locally uniformly by $\sum_{k\le x}\kappa_k\ll x$ and exponent $1.04>1$. The reviewed transfer supplies
\[
 V_{M,h}(u)=\frac1{2\pi}\int \chi(\tau/h)e^{\alpha_M\tau}D_M(\tau)e^{iu\tau}\,d\tau,
 \qquad \|S_{M,h}-V_{M,h}\|_\infty\le\eta_Y\ll L^{-2+o(1)}.
\]
Throughout $1\le h\le(\log Y)/4$ we have $|e^{\alpha_M\tau}|\le e^{1/2}$ on the integration support. In §§2–5 take $1\le J\le B$ and $h=2\log(2J)$, so $K=e^h=4J^2$ and the allowed $h$ range holds eventually.

## 2. Fourier normalization and localization, (5)–(6)

Use the Fourier convention $\widehat\Phi(x)=\int\Phi(t)e^{-ixt}\,dt$. The Gram matrix of the test vectors in $du/B$ on $[-B,B]$ has entries
\[
 \int_{-1}^1|\widehat\Phi(x)|^2 e^{\pm i Bx\log(i/j)}\,dx .
\]
Here the indices in the logarithm are positive integers. The smooth compact support eliminates boundary terms in two integrations by parts. Since $B|\log(i/j)|\ge B|i-j|/\max(i,j)\ge |i-j|$, the matrix has bounded absolute row and column sums. The induced operator bound gives (5), with no extra factor of $J$.

The exact identity for the frequency integral is
\[
 \frac1{2\pi B}\int_{-B}^{B}\widehat\Phi(u/B)e^{iu(\tau+\log j)}\,du
 =\frac1{2\pi}\int_{-1}^1\widehat\Phi(x)e^{ixB(\tau+\log j)}\,dx
 =\Phi(B(\tau+\log j)).
\]
Thus the factor $2\pi$ is exhausted by inversion and the original $1/B$ in $p_j$ cancels in $u=Bx$. Setting $t=B(\tau+\log j)$ in the remaining time integral supplies precisely one $1/B$:
\[
 p_j(V_{M,h})=\frac1B\int_{\mathbb R}\Phi(t)
     \chi((t/B-\log j)/h)e^{\alpha_M(t/B-\log j)}
     [R_M(je^{-t/B})-R_M((j/2)e^{-t/B})]\,dt.                    \tag{A}
\]
The plus sign in $p_j$ selects $\tau=-\log j$, which uses the phase inside the original convolution. The transfer cost is at most $\|\widehat\Phi\|_1\eta_Y$.

For $|t|\le b_0B$, $b_0=\log(4/3)$, we have $|\tau|\le\log J+b_0<h/2$, so $\chi=1$. Here replacing $e^{\alpha_M\tau}$ by 1 incurs relative error $O(h/L)$. On the whole support $s=e^{-\tau}\le K$, the absolute sum of (3) for either dilation is $\ll B(1+K)$ by splitting at $k\asymp s$ and using geometric summation above this scale. It is $O(B^3)$ for these choices. Hence the exponential replacement, the transfer and the integral of $|\Phi|$ on $|t|>b_0 B$ within this support each cost $O_A(B^{-A})$ for any fixed $A$. The cut time support must be kept until after this tail estimate. Formula (A) then gives (6) with the two truncated integrals and the stated normalizations.

## 3. Half-integer tails and actual prime counts, (7)–(8)

For $s\in\frac12\mathbb N$, $1/2\le s\le J$, a term in $\mathcal R_M(s)$ has $v=(l/s)e^{t/B}$ with $3/4\le e^{t/B}\le4/3$. If $l<s/8$ then $v<1/4$, so the total after the prefactor $1/B$ is at most
$O(B^{-3}\sum_{l<s/8}\kappa_l(l/s)^{3.08})=O(s/B^3)$.
For $l>4s$ we have $v>2$, giving
$O(B^{-2}\sum_{l>4s}\kappa_l(l/s)^{-1.04})=O(s/B^2)$.
The latter sum uses dyadic decay $2^{-.04n}$. Both costs are $\ll s^2/B^2$, including $s=1/2$.

In the remaining interval $3/32\le v\le16/3$, $\log v$ is comparable in modulus to $v-1$. The two outer branches of $Q_B$ there are $O(B^{-1})$, also bounded by $CB/(1+B^2\log^2 v)$ on that compact interval. Thus after division by $B$ and integration the cost at each $l$ is at most
\[
 C\kappa_l\int\frac{|\Phi(t)|}{1+(t+B\log(l/s))^2}\,dt
 \ll_\Phi\frac{\kappa_l}{1+B^2\log^2(l/s)} .
\]
This follows from $1+a^2\le2(1+t^2)(1+(t+a)^2)$. When $l\ne s$, use $|\log(l/s)|\ge |l-s|/(4s)$ and $|l-s|\ge1/2$. The remaining total is $\ll(s/B)^2 U(s)$. Equality $l=s$ occurs only for integral $s$ and then gives exactly $q_{M,s}$. This verifies (7) including the smallest noninteger endpoint.

The model in $q_{M,k}$ is minus $a_{M,k}$ times
\[
 \int_{|t|\le b_0B}\Phi(t)\,\frac{F_M(e^{t/B})}{B}\,dt,\qquad
 F_M=W_M*W_M.
\]
Indeed $v\,dr=d(vr)$. The rescaled one-variable window converges in $L^2$ by the dominated envelope in the moving-window review. The convolution then converges uniformly by Cauchy, so the moving arguments $B_M(e^{t/B}-1)\to t$ cause no gap. Because $B_M/B\to1$ and (3) bounds the normalized model, the integral tends to $\int\Phi(t)(f*f)(t)\,dt>0$ with $f(t)=\pi^{-1}(\sin t/t)^2$. Continuity, $\Phi(0)>0$ and $(f*f)(0)=2/(3\pi)$ give positivity.

For the positive part the tail $|t|>V$ costs at most $C a_{M,k}\int_{|t|>V}\Phi(t)\,dt$ on the truncated range. For fixed $|t|\le V$ and $|r-1/2|>C_0/B$, choose $C_0$ large enough that both profile arguments have distance $\gg |r-1/2|$ from $1/2$. Each interval $n\le B|r-1/2|<n+1$ has measure $\ll a_{M,k}/B$ counting both sides. The product is $\ll B^2/(1+n^2)^2$, giving cost $\ll a_{M,k}/C_0^3$ after division by $B$. Inside the central interval each ordered prime pair contributes at most $O(B\log^2 X/(X\kappa_M))$ after division. The deficiency threshold bounds their total by $O(c\kappa_X/\kappa_M)=O(ca_{M,k})$. Proper powers cost $O(BX^{-1/2}\log^3 X)$ by counting the possible power coordinate first. Removing the unit restriction only increases this upper estimate. The order of choice $V$, then $C_0$, then small $c$ gives (8) uniformly. The constants can also be chosen for the direct $v=1$ test by increasing $C_0$ and decreasing $c$ if necessary.

## 4. Odd-part paths and simultaneous labels, (9)–(11)

Write $k=2^d u$ with $u$ odd. All $d+1$ measurements use the **same** $h$ and the same truncated function $\mathcal R_M$. Thus their sum equals
\[
 \mathcal R_M(k)-\mathcal R_M(u/2)+O_A((1+d)B^{-A}).
\]
The endpoint $u/2$ is nonintegral. Its tail coefficient is $(u/(2B))^2=(k/B)^2 4^{-1-d}$. This gives (9) with exactly $W_*(k)=U(k)+4^{-1-d}U(u/2)$ and no ancestor error terms from (7). For (10), choose $c_2$ small relative to $c_1$ and the absolute tail constant, then take $Y$ large since $d\ll\log B$ and $a_{M,k}\gg1$. Taking real parts and Cauchy gives the squared cost at least $c_1^2 a_{M,k}^2/(4(1+d))$.

Two paths are disjoint precisely when their odd parts differ. For fixed odd part the paths are nested and $a_{M,2^i u}=a_{M,u}$ since $M$ is even and the singular series depends only on the prime support. One can charge the shortest *deficient retained* path. Equal increments on it, zero thereafter, show why the lower bounds on real path sums alone do not justify charging all nested paths separately. By (5) the disjoint charges give the left of (2). On the right the multiplier $\chi(\tau/h)$ has modulus at most one, $|M^{\alpha_M+iu}|=e^2$ and $f_M$ vanishes outside $[-2T_M,2T_M]$. This yields exactly the factor $e^4/B$ after squaring. As $1+d=O(\log B)$ and $a_{M,k}\gg1$, the stated small-mean tests follow even by taking only one deficient path.

For $l\le4B$, $\kappa_l\ll1+\log\log(10B)$ by splitting the prime factors at $\log(10B)$ and using Mertens below that point. The inverse-square weights are summable on the half-grid away from equality. This proves the claimed uniform range via (10). For the denser range, $\kappa_l^m$ is a squarefree divisor sum with prime coefficients $(1-1/p)^{-m}-1=O_m(1/p)$. Its partial sums are $O_m(x)$ by the convergent product after division by the divisor. Weighted Hölder gives
\[
 U(s)^m\ll_m 1+\sum_{\substack{s/8\le l\le4s\\l\ne s}}
               \kappa_l^m/(l-s)^2 .
\]
The reverse sum over $s\le J$ on the half-grid is $O_m(J)$. In the endpoint contribution to $W_*(k)^m$, each fixed $d$ costs $O_m(4^{-m(1+d)}J)$ or less. This proves (11). Markov and the uniform lower bound on $a_{M,k}$ then give a retained set of at least $(1-\eta)J$ labels determined independently of $M$ at a suitably small fixed $c_\eta$.

## 5. The progression norm of the projections, (12)

The preceding pointwise approximation (6) has an error $O_A(B^{-A})$ which cannot simply be summed over $H$ rows. Instead the left of (12) is bounded above by $\sum_j\|p_j(V)\|_{\ell^2(M)}^2$ by the uniform transfer floor $\|\widehat\Phi\|_1\eta_Y$. I use the exact formula (A) before truncating.

From [the progression estimate (5)](c23-progression.md) the row norm at fixed $l,v$ is bounded by
\[
 C\sqrt{\mathcal E}\ \kappa_l(1+\log l/L)^{3/2}R_B(v),
\]
where $R_B$ is the envelope in that paper. The extra factor $e^{\alpha_M\tau}$ in (A) is uniformly bounded and can vary across rows. Apply Minkowski at fixed $t$ and fixed label. On the inner $t$ range take $s=j$ or $s=j/2$. For $l\le4s$ the log factor is bounded. After division by $B$ the $v^3$ tail and the added constant 1 in the central envelope both sum to $O(s/B)$ after factoring out $\sqrt{\mathcal E}$. For $l>4s$, the dyadic sum now has weights $2^{-.04n}(1+n)^{3/2}$, still summable at the same cost. The concentrated part uses §3 and costs
\[
 O\big(1_{s\in\mathbb N}\kappa_s+(s/B)^2 U(s)\big)
\]
with the first term omitted at a half-integer off the integers. For integral $j/2$, $\kappa_{j/2}\le\kappa_j$. Outside $|t|\le b_0B$ but on the support of $\chi$, the sum of envelopes including the log ratio is $O(B(1+K))$ by the same dyads at $s=e^{-\tau}$ or $s=e^{-\tau}/2$. The resulting rapid-decay error is $O_A(\sqrt{\mathcal E} B^{-A})$ **in the progression norm**. It is absorbed by the $\kappa_j$ term. Consequently
\[
 \|p_j(V)\|_{\ell^2(M)}
 \ll \sqrt{\mathcal E}\left(\kappa_j+j/B+(j/B)^2[U(j)+U(j/2)]\right).
\]
Squaring and summing costs $O(\mathcal E J)$ by (11) with $m=2$ and $J\le B$. The total transfer floor on one path is at most $(1+d)\|\widehat\Phi\|_1\eta_Y=o(1)$. Subtracting this from the lower bound on the sum of absolute values leaves a fixed fraction of the path charge for the clipped coefficients. The disjoint paths may be chosen separately on every row. The direct physical test at $v=1$ incurs no path restriction and gives $O(\mathcal E\kappa_k^2)$ failures for $k\le B$ by (8)'s argument at zero displacement and the progression norm with $R_B(1)=1+B$. These are two distinct uses of the input norm.

## 6. Restriction to actual rows, (13)–(14)

Let $\mathcal T$ be a set of target integers and $b_{M,k}$ any scalars of modulus at most one supported on $kM\in\mathcal T$. Use both terms of the selected discrepancy
\[
 T_M(\tau)=\sum_{k\ge1} b_{M,k}\big(A_{M,k}(ke^\tau)-A_{M,k}(2ke^\tau)\big).
\]
The same argument applies separately to the positive or model part because (3) holds for each. With $V^{\mathcal T}$ as in the paper, Plancherel gives
\[
 \sum_M\frac1B\int |V^{\mathcal T}_{M,h}|^2\,du
   =\frac1{2\pi B}\int_{-h}^h |\chi(\tau/h)|^2
         \sum_M e^{2\alpha_M\tau}|T_M(\tau)|^2\,d\tau .
\]
One can treat each dilation separately by the squared triangle inequality. The restriction is applied before taking absolute values or estimating the row norm. For fixed $k$, each selected term occurs on at most $m$ rows, where $m$ is the first multiplicity of the paper. All conclusions are trivial for $m=0$.

For the first variant of (13), fix dilation $j=1,2$ and write $s=e^{-\tau}$. By (3) the norm at fixed $k$ costs $\ll\sqrt m\,\kappa_k Q_B(jk/s)$. For $s<1/2$ its sum in $k$ is $O(\sqrt m\,s^{1.04})$. On $U/2<s\le U$, $s\ge1/2$, the outer branches cost $O(\sqrt m\,U)$. For the central range $k\asymp U$ write
$d_k(s)=(1+(B/U)^2(s-jk)^2)^{-1}$.
There $\sum_k d_k(s)\ll1+U/B$ by grid spacing and $\int_{U/2}^U d_k(s)\,ds/s\ll1/B$ by direct integration. Thus
\[
 B^2\int_{U/2}^U\left(\sum_{k\asymp U}\kappa_k d_k(s)\right)^2\frac{ds}{s}
 \ll B^2(1+U/B)\sum_{k\asymp U}\kappa_k^2/B\ll BU+U^2.
\]
The flatness at $-1$ gives $|\chi(\tau/h)|^2\ll_{A,\chi}((1+h+\tau)/(1+h))^A$ on the support. For $U=K2^{-n}$ this contributes at most $O_{A,\chi}((1+n)^A/(1+h)^A)$ on the dyad. Summing geometrically and restoring $m/B$ gives $O_{A,\chi}(mK(1+K/B)/(1+h)^A)$. The $s<1/2$ contribution fits since $e^h/(1+h)^A$ is bounded below by a positive constant depending on fixed $A$ for $h\ge1$.

For the second variant suppose $r=\sup_{z\ge1}\#(\mathcal T\cap[z,2z])$ is finite. Fix $M,\tau$ and put $z_k=\tau+\log(jk)$. Each unit interval in $z_k$ corresponds to a ratio at most $e$ among targets $kM$, so it contains at most $O(r)$ selected indices, also at the lower endpoint of the positive integers. Hence $\sum_{\rm selected}e^{-|z_k|/2}\ll r$. Weighted Cauchy costs
\[
 Cr\sum_{\rm selected}\kappa_k^2 e^{|z_k|/2}Q_B(e^{z_k})^2 .
\]
The remaining majorant no longer depends on $M$ except through selection. Summing over $M$ costs at most $m$ copies per $k$.

To check (14), let $t=jk$, $z=\tau+\log t$ and $G(z)=e^{|z|/2}Q_B(e^z)^2$. On $[\log(1/4),\log 2]$ we have $G(z)\ll B^2/(1+B^2z^2)^2$ and integral $O(B)$. For $z<\log(1/4)$ the bound is $O(B^{-4} e^{5.66 z})$. For $z>\log 2$ it is $O(B^{-2}e^{-1.58 z})$. These estimates are uniform for all $h$ considered here. If $t\le K$, the numerator $1+h+\tau=1+\log(K/t)+z$ is bounded by $(1+\log(K/t))(1+|z|)$, and $\int (1+|z|)^A G(z)\,dz\ll_A B$. If $t>K$, put $a=\log(t/K)>0$. The integration starts at $z=a$ and the numerator is $1+z-a$. For $a\ge\log 2$ integrate the last exponential tail, yielding $\ll_A B^{-2}e^{-1.58a}$ before division by $B$. For $0<a<\log 2$ the whole weighted integral is $O_A(B)$ and $e^{-1.58a}\asymp1$. These give both cases of (14) including the transition. Summing with $\kappa_k^2$ costs $O_A(K)$ before the common $(1+h)^{-A}$, using $\sum_{k\le x}\kappa_k^2\ll x$ and $1.58>1$. This proves the $mrK/(1+h)^A$ variant and hence the minimum in (13).

For projections of the restricted transform the proof in §5 can use $\sqrt m\,\kappa_l Q_B(v)$ throughout, giving $O(mJ)$ for the squared projection sum. This applies to $V^{\mathcal T}$. It neither requires nor supplies a decomposition of $S-V$ into target contributions.

## 7. Congruences and a localized check for a single target, (15)

Fix $N$ and let $\mathcal K_N=\{k\ge1:N/k\in\mathcal P\}$, so $k$ divides $N$ and $N/k$ must be even. Each $M$ gives at most one $k$ and each $k$ at most one $M$. A nonempty set forces $g\mid N$. Write $q=D/g$. If $q>1$, $M/g\equiv M_0/g\bmod q$ is invertible, so all labels lie in the one residue $(N/g)(M_0/g)^{-1}\bmod q$. No coprimality between $k$ and $q$ is needed. For $q=1$ the spacing lower bound is just 1. For any two labels,
\[
 |k_1-k_2|=\frac{N|M_1-M_2|}{M_1M_2}\le NDH/Y^2.
\]
Consequently $\#\mathcal K_N\le\min(H,\tau(N),1+NgH/Y^2)$. If any tested label is $\le J$ then $N\le2YJ$, and intersecting with $[1,J]$ gives exactly (15). This uses one congruence for all occurrences. Parity and further divisor conditions can only reduce the count.

For a separate check put $U=N/Y$. When there is an occurrence, $U\ge1$ and every $k\in\mathcal K_N$ lies in $[U/2,U]$. For a single target there is no cross-label term on any row. Applying (14) to each of its two appearances gives
\[
 \begin{aligned}
 \sum_M B^{-1}\int |V^{\{N\}}_{M,h}|^2du
 &\ll_{A,\chi} \frac{F_A(U,K)}{(1+h)^A}
       \min\left\{U,\ (1+\log\log(10U))^2
                    \min(H,\tau(N),1+UgH/Y)\right\},\\
 F_A(U,K)&=
 \begin{cases}
 (1+\log(K/U))^A & U\le K,\\
 (U/K)^{-1.58} & U>K .
 \end{cases}
 \end{aligned}
\]
Indeed $jk\in[U/2,2U]$, so the two branches of (14) are bounded by a fixed multiple of $F_A$ also when the interval straddles $K$. The label sum is bounded both by $\sum_{k\le U}\kappa_k^2\ll U$ and by the congruence count times the squared maximum. Since $U F_A(U,K)\ll_A K$, this recovers the one-target conclusion uniformly in scale. It explicitly accounts for all labels, including $k>J$ appearing in the actual time transform.

Finally $\kappa_g\le\kappa_D\ll B$ gives $\mathcal E\gg\sqrt H L^3\ge L^{11/2}$. The nominal charges of the same $N$ in (2) sum to at most $O(\sum_{k\le J}\kappa_k^2)=O(J)$, or the sharper second bound in the paper by (15). Relative to the projected allowance $\mathcal E J$ this is $O(L^{-11/2})$. The full restricted transform has at most that relative order compared with the full progression allowance by (13). A fixed multiplicative gap between targets bounds both multiplicities because at fixed $k$ the products $kM$ lie in one dyad. Adding nonnegative estimates preserves the comparison. No conclusion is drawn about tests using cancellation between different targets before applying the separate norms.

This is a paper audit. No Lean run or external submission was made.
