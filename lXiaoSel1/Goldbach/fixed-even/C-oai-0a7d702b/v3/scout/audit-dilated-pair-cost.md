# Audit 85. Norm losses for the reflected least-prime sum

Astra, lean_check, 12 December 2026. The four pinned hashes in audit 85 match. The [reviewed note](dilated-pair-cost.md) has SHA-256 845a54dd2939da9df3739132abbff424c91689263de330d0cb6491bdd1449cc9. This is a paper check, with no proof build.

**Verdict.** Equations (1)–(3) and the stated sufficient conditions on the blocks pass, with the inherited convention $0<\eta<.10$ from [the compact witness](../round2/full-layer.md). The condition $\eta>0$ should be stated explicitly. A constant may depend on this fixed $\eta$, on fixed $\kappa$ for folded labels and on the uniform constants of the block assumptions. No uniform result for $\eta\downarrow0$ follows. The loss concerns a bound by a single product of separate norms. It does not obstruct a proof using cancellation in a signed projection.

For the exact weight $V=P-P^\sharp$, §2 below gives a further lower bound on the absolute target. Uniformly for large even $N$,
\[
             \sum_{n\in\mathcal R}|U(n)V(N-n)|>.038\,S\Pi,
             \qquad \Pi=x/(2L).
\]
Thus even a favorable norm change that reduces the estimate all the way to the absolute sum cannot establish the present small signed thresholds.

## 1. Input and support

I checked the local Wang text, Definition 6.1 at lines 1332–1356 and Theorem 6.6 at lines 1500ff. The definition uses a symmetric real operator on edges $(n,n+2d)$, nonnegative dilation weights and a nondegeneracy condition on a specified rough-number set. The theorem has $0<\eta\le1/10$, $0<\kappa\le1-4\eta$. The reflected calculation is an independent elementary assertion with a different hypothesis on the norm of each block. It does not import that theorem, its range in $\kappa$ or its capacity denominator.

Write $I=(x/2,x]$ and $I^*=[x,3x/2)$, and let $y=\exp(L^{1/10})$, $P^\sharp(m)=C_y1_{P^-(m)\ge y}$, $C_y=\prod_{\ell<y}(1-1/\ell)^{-1}\asymp\log y$, as in [the signed window](ford-window.md). For the three-prime examples in the note take the cutoff ranges of [full-layer (4)](../round2/full-layer.md) with $0<\varepsilon<10^{-3}$. The least prime $p$ is in the small part, and $q,r$ are in the large part. With the original choices $t(p)\in(.104,.106)$, $t(q)\in(.440,.442)$, $t(r)\in[.452-O(1/L),.456]$. The factors are distinct in disjoint ranges, the singleton divisors are in the region where the first cutoff equals one, and all pairs have exponent above $1/2$. There is no three-large-prime mark. Hence $J(pqr)=1-3=-2$. The PNT on $(x/(2pq),x/(pq)]$ and the two positive limiting reciprocal prime sums give $\gg x/L$ distinct examples. The conclusion uses only the shape of the weight, independent of whether the bilinear input (T) is available.

On all of $\mathcal R$ the number of divisors is bounded in terms of $\eta$. In particular $|U|\ll_\eta1$, and the first squared mass is also $\ll_\eta x/L$ by an ordinary upper sieve at a fixed small power below $x^\eta$. For prime $m\in I^*$ one has $V(m)=\log m-C_y=(1+o(1))L$ uniformly. The PNT gives squared mass $\sim xL/2$ on primes. On all integers, the count of $y$-rough $m$ is $(1+o(1))x/(2C_y)$ by adjacent Bonferroni brackets of degree $O(\log L)$ with sufficiently large constant. The elementary symmetric gap is at most $(\sum_{\ell<y}1/\ell)^k/k!$ for degree $k$, and the total rounding cost is at most $y^{O(\log L)}=x^{o(1)}$. Hence $\|P^\sharp\|_2^2\sim C_yx/2$, and $\|V\|_2^2\sim xL/2$.

## 2. Joint upper and lower sizes

Since $|V|\le P+P^\sharp$, use the two-root upper bound [(A) in the compact audit](../round2/audit-ford-compact.md#3-the-fractional-sieve-including-true-prime-weights) with $e=1$, $U_0=x^{\min(.01,\eta/2)}$ and all omission factors zero. These sifted rows contain $\mathcal R$. The resulting mass for the normalized sum of the two weights is $O_\eta(x/L)$. Returning to unnormalized $V$ costs $S$ once. Equivalently, the prime and model unweighted counts are at most a constant times $Sx/L^2$ and $Sx/(L\log y)$ respectively, because the model's second root stops at $y$. The factors at primes of $N$, including 2, cost at most $N/\varphi(N)\ll S$. This proves the joint bound. The same calculation applies to either nonnegative term alone.

For a quantitative converse widen the example to
\[
  .103<t(p)<.123,\qquad .406<t(q)<.431,\qquad x/(2pq)<r\le x/(pq)
\]
with distinct primes. Now $.446-O(1/L)\le t(r)\le.491$. The smallest pair has exponent $>.509$ and the singleton and size cuts remain valid. Thus $J=-2$ throughout this box for all the stated $\nu$. Each represented integer has just one such labeling. Also $|V(m)|\ge P^\sharp(m)$ for large $x$ throughout $I^*$, since on a prime $\log m\ge2C_y$ and elsewhere there is equality.

For fixed $pq$ the model average on the running prime $r$ is
\[
 \sum_{x/(2pq)<r\le x/(pq)}\frac{P^\sharp(N-pqr)}S
  =(1+o(1))\frac{\Pi}{pq(1-t(p)-t(q))}.
\]
This is the proof of [the model row in the variance review §3.1](../round2/audit-ford-variance.md) at scale $X=x/(pq)\ge x^{.446}$, without needing the original narrower row range. Indeed $pq$ is a unit at each prime below $y$. Those dividing $N$ give no forbidden class, the other primes give one reduced class each. The Bonferroni moduli are $x^{o(1)}\le X^{1/3}$ eventually. The maximal prime progression estimate and PNT therefore apply uniformly in $p,q$. The Euler product below $y$ times $C_y$ is $S(1+o(1))$, with relative tail $O(L/y)$. In particular this uses no distribution conjecture for a reflected prime pair.

Mertens in the two fixed power intervals yields
\[
 \liminf_{N\to\infty}\frac{\sum |U(n)V(N-n)|}{S\Pi}
 \ge 2\int_{.103}^{.123}\int_{.406}^{.431}\frac{ds\,dt}{ts(1-t-s)}
 \ge \frac{2(.020)(.025)}{.123\cdot .431\cdot .491}
 =\frac{1000000}{26029383}>.038 .
\]
The same lower bound holds with $P^\sharp$ in place of $V$. This lower argument does not apply to $P$ alone. It proves a large absolute mass even on candidate misses and leaves the sign of the desired sum undetermined.

## 3. The matrix claim and folded labels

For the Euclidean operator norm, $\left|\langle F_n,A G_{N-n}\rangle\right|\le\|A\|\|F_n\|_2\|G_{N-n}\|_2$ termwise. Under (2), the two scale factors multiply to $1/x$. The joint bound proves
\[
 \sum_n|\langle F_n,A G_{N-n}\rangle|
    \ll_{\eta} C^2(S/L)\|A\|\|F\|_2\|G\|_2 .
\]
No disjointness is needed for this inequality. The ratio interpretation requires positive absolute block sum. This is a sum of absolute **block values**, not of absolute individual matrix entries. To apply the conclusion to the arithmetic target one must also identify what these blocks encode, including any common multiplier. Already canceling several target terms inside one block changes the assertion.

For folded indices, every positive $k\le x^{1+\kappa}$ has at most $(1+\kappa)/\eta$ prime divisors of size at least $x^\eta$. All possible $n\mid k$ from $\mathcal R$ are squarefree subset products of those primes. Thus $\sum_n\|F_n\|^2\ll_{\eta,\kappa}\|F\|^2$. For the right-hand lower bound only prime $m\mid k$, $m\ge x$, $k\le 2x^{1+\kappa}$ are used. Their number is $O_\kappa(1)$. With the stated uniform block comparisons this gives $\|F\|^2\gg B_F^2 x/L$ and $\|G\|^2\gg B_G^2 xL$, and hence (2). Extra labels attached to a coordinate preserve these multiplicity bounds if its underlying integer is fixed. Folding arbitrary dilated sums can mix contributions or cause cancellations. The block comparisons are hypotheses to check on the actual folded vectors. Independent coefficients alone do not guarantee them.

For $P^\sharp$ alone a separated lift with both-sided comparison on all model rows has $\|G\|\gg B_G\sqrt{x\log y}$. Replacing $\sqrt{xL}$ in the right-hand denominator of (2) by $\sqrt{x\log y}$ yields a loss $\gg\sqrt{L\log y}/S$. In folded coordinates one cannot count all $y$-rough divisors with bounded multiplicity by the prime argument. Under exactly the analogous lower condition only on prime $m$, the guaranteed bound is $\|G\|\gg B_G C_y\sqrt{x/L}$, giving a loss $\gg C_y/S$. Even this weaker loss diverges. For $P$ alone the original lower normalization on prime $m$ is unchanged.

## 4. What changing normalization can do

**Global normalization.** Multiplying the two vectors or operator by scalars multiplies the product bound and every absolute block by the same factor in modulus. Using probability-normalized Euclidean norms changes the induced operator and dual pairing by their corresponding conversion factors. Restoring the original target scale cancels them. In particular division by $S$, $L$, a dilation count or a common harmonic weight cannot remove the loss. More generally, with separate diffuseness constants $C_F,C_G$ the proof of (3) has multiplier $C_F C_G S/L$. For comparable precision one would need $C_F C_G\gg_\eta L/S$ or else a violation of another hypothesis. This is necessary to evade that bound alone.

**Unweighted norm changes on the direct reflection.** Let $H=x/L$, $M=|I\cap\mathbb Z|$ and $R G(n)=G(N-n)$. For arbitrary $1\le r,s\le\infty$ the product cost for the map $\ell^r\to\ell^s$ is
\[
 \|U\|_{s'}\|R\|_{r\to s}\|V\|_r
    \gg H^{1/s'} M^{(1/s-1/r)_+} L H^{1/r}\gg x.
\]
The reflection is a permutation between the two full intervals. Its norm is the displayed power of $M$ by the usual finite-dimensional inclusions, attained by a constant vector or a single coordinate. The two support lower bounds in §1 work uniformly in the exponents, including their endpoints. The product is therefore still larger than the absolute sum by a factor $\gg_\eta L/S$. This assertion concerns the direct reflection.

**Row-dependent diagonal balancing.** For $u_n=|U(n)|$, $v_n=|V(N-n)|$ one has precisely
\[
 \inf_{h_n>0}
    \left(\sum h_n^2u_n^2\right)^{1/2}
    \left(\sum h_n^{-2}v_n^2\right)^{1/2}
            =\sum u_nv_n .
\]
Cauchy gives the lower bound. Equality on the common nonzero support uses $h_n^2=v_n/u_n$ up to a common scalar. On the two unmatched supports take the corresponding limits $h_n\to0$ when $v_n=0$ and $h_n\to\infty$ when $u_n=0$. This can remove the separate-norm loss by using the actual reflected magnitudes. It still leaves an absolute bound greater than $.038\,S\Pi$, far above $.00144\,S\Pi$ and $.000080\,S\Pi$. The signed statistic is divided by $S$ in the application, so both sides must be divided by $S$ together.

**Separated blocks with general coordinate weights.** More generally, if the row restrictions are disjoint and the matched column restrictions are disjoint, any product bound by a compatible operator norm and coordinate norms monotone in absolute values dominates the sum of absolute block values. Choose unit scalars $\theta_n$ orienting the block values positively and independent random signs $\epsilon_n$. Pair $\sum\epsilon_n F_n$ against $A\sum\epsilon_n\theta_n G_{N-n}$. The expected value is the sum of the oriented blocks, while every realization costs at most the full norm product by disjointness. This proves the assertion even in the presence of off-block entries. It applies to the absolute arithmetic sum only if the blocks encode the individual terms up to a common scalar. It does not assert the same sign-randomization argument for overlapping folded restrictions.

Consequently changing coordinates or measuring a signed subspace can be useful only with an additional argument outside the applicable norm obstruction. Examples include already using cancellation inside the blocks, controlling a specific signed projection, or exploiting a known off-block contribution. The centered dispersion and the positive ordered-pair statistic are not ruled out by these estimates.
