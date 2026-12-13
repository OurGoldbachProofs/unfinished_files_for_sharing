# Independent review of the marked C4 discrepancies

12 December 2026. Reviewer Astra (lean_check), non-author, audit 20. Paper audit of [marked-prime-errors](marked-prime-errors.md), SHA-256 7f1a75854951d05bf7bcca13cba9ad4c3ebe07657a39e52dd9ce86495791ba44. I also matched the pinned [affine graphs](../deep/affine-graphs.md) and [joint C4 estimates](../slopes/joint.md) to the hashes in audits 20 and batch 10.

**Decision.** Equations (1)–(5) hold with their stated quantifiers. For (3) the complete marked sum approximates $u_q(X)-h_q$ separately for each eligible prime $q$. For (4) the comparison with the original $J(Y)$ uses the existing averaged estimates and retains their $o_a(1)$ error. The block probability in (5) is valid. Section 5 below gives a stronger fixed-tolerance criterion by averaging squared entries within a slot. Neither criterion supplies the needed positive lower bound for the probability of a small signed sum.

## 1. Uniform distribution over the small moduli in (2)

Write $L=\log N$, $H=N/2$, $K_q=H/q$, $x_k=N-qk$ and $I=[N/4,3N/4]$. Then $N^a<q\le N^{1/2-a}$, $(q,N)=1$, $K_q\ge N^{1/2+a}/2$, and the support is within $K_q/2\le k\le3K_q/2$. Fix $a>0$ sufficiently small and take $N$ large depending on $a$ and the desired log savings. Throughout, the denominators $A_q,V_q,B_q,B$ have the original definitions, including the original unit restrictions wherever present.

For a nonzero entry of $w^*$, $k$ is squarefree and all its factors exceed $q$. Thus $k>1$ has a unique largest prime $r$ and $k=tr$ with $r>\max(q,P^+(t))$. The factors of $t$ are fixed, distinct primes exceeding $q$. On the resulting interval in $r$ put $X_t=3K_q/(2t)$. Any nonempty contribution has $X_t>N^a$. As a function of $\log r/L$, each of the at most $2^{1/a}$ terms of the inner profile has variation at most one. Squaring the sum changes the bound to a constant depending only on $a$. The indicator of the clipped interval costs at most two more jumps of bounded size. This proves uniform bounded variation even if the interval $J$ depends on the observed row.

Every modulus retained in (2) has primes $\ell<y<N^a$ outside $N$, hence $(d,qtN)=1$. The test becomes $r\equiv N(qt)^{-1}\pmod d$. The relevant prime distribution theorem takes **both** maxima, in the reduced class and in the endpoint, **inside** the modulus sum. A directly matching reference is [Sedunova, Theorem 1.2, printed p. 636](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.1098.pdf#page=3). It bounds the maximal $\psi(u;d,c)-\psi(u)/\varphi(d)$ with arbitrary log saving by enlarging the modulus log loss. Here
\[
 D_0\le N^{a/3}\le X_t^{1/3}\le X_t^{1/2}(\log X_t)^{-A}
\]
for any fixed $A$ eventually, uniformly in $t$. Removing proper powers from both $\psi$ sums costs at most $O(D_0\sqrt{X_t}\log^2 X_t)$ in aggregate, negligible for any fixed log saving. Dividing the prime weights by $\log r$ via partial summation costs a bounded factor because $1/\log u$ has bounded variation on $[2,\infty)$. This gives exactly the difference centered at $\pi(u)/\varphi(d)$, including the endpoint maximum. Use left limits for open endpoints. A second partial summation handles the profile above. The cost for fixed $t$ is $O_{a,T_0}(X_t L^{-T_0})$ since $\log X_t\asymp_a L$.

Finally $\sum_t1/t\le\prod_{N^a<\ell\le N}(1+1/\ell)=O_a(1)$ by the prime harmonic estimate. Summing in $t$ proves (2). The modulus is $d$ alone, with $q$ absorbed into the reduced residue. No average over labels and no estimate relative to the length of a short $J$ was used.

## 2. Choice of model, cutoff and normalization in (1)

The cutoff $y=\exp(L^{1/10})$ and the strict prime boundary $\ell<y$ agree with [Matomäki, Radziwiłł, Shao, Tao and Teräväinen, equation (1.1)](https://arxiv.org/html/2411.05770v2#S1.E1) at reference scale $X=N$. No short-interval conclusion from that paper is invoked. For a general $y$, $(\log y)\log L=o(L)$ ensures the truncated moduli are admissible and $\log y/\log L\to\infty$ makes the normalization remainder smaller than any fixed negative power of $L$.

On the support of $w^*$, no prime below $y$ divides $qk$. Therefore primes below $y$ dividing $N$ never divide $x_k$. Among the others, the local density for divisibility is $1/(\ell-1)$ by (2). These primes are odd because $N$ is even. Put $\lambda=\sum_{\ell<y,\ell\nmid N}1/(\ell-1)\le 2\log L$ eventually. Take the least even $j\ge C_M\log L$ with $C_M>2e$ and $C_M\log(C_M/(2e))>M+4$. The odd and even partial sums of inclusion-exclusion bound the actual indicator from below and above, and likewise for independent events of the displayed densities. This is the elementary bracketing step of 011, lines 268–289. Here each squarefree modulus occurs once per expansion. All are $\le y^j=N^{o(1)}\le N^{a/3}$. The aggregate error of either expansion is paid by (2) with $T_0=M+4$. The gap of the independent brackets is at most $W_1\lambda^j/j!\le W_1(2e/C_M)^j\ll_a K_qL^{-M-4}$. Positivity of $w^*$ is essential.

At 2 the normalizer contributes 2. At odd primes outside $N$ the product of the normalizer and the surviving density is
\[
 \frac{\ell}{\ell-1}\frac{\ell-2}{\ell-1}=1-\frac{1}{(\ell-1)^2}.
\]
At odd primes dividing $N$ this must be multiplied by $(\ell-1)/(\ell-2)$. Thus the main product is precisely the truncation of $S$. The missing logarithms cost $O(1/y)$ and $O(L/y)$ respectively, the second by $\omega(N)\ll L$. Since $C_y\ll \log y\ll L$ and $S\gg1$, (1) follows after division by $S$ and subtraction of $W_1$.

## 3. Returning to the signed statistic in (3)–(4)

The extension to nonunits only changes $k$ divisible by a prime of $N$ above $q>N^a$. There are $O((K_q/N^a+1)L)$ such $k$ by the union bound. On the original support $D(k)=1+O_a(N^{-a})$ by bounded factor count. Therefore $W_1=A_q+O_a((K_q/N^a+1)L)$ on the full interval. Each changed weighted entry before division by $B_q$ costs $O_a(L)$. The $x_k$ are distinct, and at most $O(\sqrt N L)$ are proper prime powers. The latter contribute at most $O_a(\sqrt N L^2/B_q)=O_a(N^{-a}L^4)$ since $B_q\ge K_q/L^2$. Both costs have arbitrary fixed log saving. Applying (1) with exponent $M+2$ to the model part now gives (3) with the indicated minus sign and $h_q=A_q/B_q$.

For the norm, $\mu_q=B_q/B$ and the removed diagonal is exactly
\[
 \sum_q\mu_q\frac{\sum_k G_{qk}^2}{B_q^2}
 \ll_a\max_q\frac{K_qL^2}{B_q^2}\ll_a L^6N^{-1/2-a}.
\]
The bound $\|u(X)\|_\infty\ll_a L^3$ permits (3) with exponent $M+4$ before squaring. This proves the first equality of (4). For the second, [joint (9)–(10)](../slopes/joint.md) give $\|u(X)\|_2=O_a(1)$, $\|v(X)-h\|_2=o_a(1)$, and $J(Y)=\|u(X)-v(X)\|_2^2+o_a(1)$. Cauchy proves the comparison. These estimates concern the full weighted sum, with its regularizers and diagonal omission intact.

## 4. Both affine maps and the probability in (5)

In a dyadic block $Q\le q<2Q$, take the auxiliary prime $2H/Q<p<4H/Q$. The largest supported $k$ is at most $3H/(2Q)<p$, and $2Q<p$ for large $N$. Thus zero padding does not identify distinct supported slopes. At one label the independent intercepts give two independent uniform slots, even after either map slope is fixed. Multiplying by $p^2$ and dropping equal slots gives exactly the intended off-diagonal mean. Before conditioning, distinct labels have independent slot pairs by invertibility of the two evaluation maps over $\mathbb F_p$. This independence need not survive conditioning.

We have $p^2/(BB_q)\ll_a L^3/Q$ and $|G_{qk}|\ll_a L$. Hence the unconditional block variance is $O_a(L^{10}/Q)$ by pairwise independence. The simultaneous restriction on the two slopes has probability
\[
 (\lfloor pQ^{-1/2+\sigma}\rfloor/p)^2=(1+o(1))Q^{-1+2\sigma}.
\]
The relative rounding loss tends to zero since $p>2Q$. The conditional mean is unchanged. Dividing the unconditional centered second moment by this probability gives $O_a(L^{10}Q^{-2\sigma})$. At threshold $Q^{-\sigma/2}$ the failure probability is $O_a(L^{10}Q^{-\sigma})$. The two geometric sums starting at $Q\ge N^a/2$ prove (5). A union bound uses only the block marginals. An arbitrary unconditional coupling followed by simultaneous conditioning need not preserve those marginals. The source explicitly prescribes the conditional block laws, which suffices.

For large central misses, after fixing $a$ as in [joint (2)](../slopes/joint.md), $J^\sharp\ge1/9-\epsilon-o_a(1)$. An event with sampled value at most $1/9-2\epsilon$ is therefore a fixed-distance deviation. The proposed lower probability $N^{-a\sigma/2}$ contradicts (5) eventually. There is no proof of such a lower probability in this argument.

## 5. Additional deduction for fixed tolerance

The following refinement uses only second moments and a two-root upper sieve. It also explains the cost of retaining both marked weights. First, uniformly in $q$,
\[
 B_q\gg_a K_q/L,\qquad \sum_k |G_{qk}|\ll_a B_q,\qquad
 \sum_k G_{qk}^2\ll_a L B_q/S.                                      \tag{A}
\]
For the first bound take prime $k$ in $[K_q/2,3K_q/2]$ outside $N$. There are $\gg_a K_q/L$ by prime counting. They exceed both $q$ and $N^\rho$, hence $w_{qk}=\min(1,\log q/(\rho L))^2\gg_a1$. For the second bound the model sum is $O_a(B_q)$ by (1) and §3. Proper prime powers are already negligible. To count prime $x_k$ split $k=tr$ as before. If $(qt,N)>1$ a common prime would divide the prime $x_k$ but would be smaller than $x_k$ since $qt\le qk/r\le N^{1-a}$. Otherwise count prime $r$ and prime $N-qtr$ up to $X_t$ with the previous interval restrictions.

For clarity, sieve the two forms at primes below $W=N^{a/20}$. Each relevant $r$ and $x_k$ exceeds $W$. The root count $\nu(\ell)$ is one at $\ell\mid N$ and two elsewhere, since every prime of $qt$ exceeds $W$. The elementary Selberg upper square of [the C4–C5 audit §2](../round2/audit-c4c5.md) gives $\ll_a S X_t/L^2$ here. Indeed the diagonal denominator is $\sum_{d<W}^{\rm sf}\prod_{\ell\mid d}\nu(\ell)/(\ell-\nu(\ell))\gg_a L^2/S$ by retaining the primes below $W^{1/8}$ in the Euler product and using the mean of $\log d$ to bound its tail. The square's rounding cost is $O(W^6)=o(X_t/L^2)$ since $X_t\ge N^a$. Summing $X_t$ in $t$ costs $O_a(K_q)$. This bounds the weighted prime part divided by $S$ by $O_a(K_q/L)$, giving the second bound of (A). The third follows by $|G_{qk}|\ll_a L/S$.

At one label the unconditional second moment of the sampled summand is bounded by
\[
 \frac{p^2}{B^2B_q^2}\left(\sum_k G_{qk}^2\right)^2
 \ll_a \frac{L^4}{S^2Q^2}.
\]
There are $O_a(Q/L)$ prime labels in the block, so the unconditional block variance is $O_a(L^3/(S^2Q))$. Condition as in §4. For **any** coupling of the prescribed conditional block marginals the $L^2$ triangle inequality over the dyadic blocks gives
\[
 \left\|\sum_Q Z_Q^\sharp-J^\sharp\right\|_2
 \ll_{a,\sigma} \frac{L^{3/2}}{S}\,N^{-a\sigma}.
\]
Consequently, for fixed $\epsilon>0$,
\[
 \Pr\left(\left|\sum_Q Z_Q^\sharp-J^\sharp\right|>\epsilon/2\right)
 \ll_{a,\sigma,\epsilon}\frac{L^3}{S^2}N^{-2a\sigma}.                   \tag{B}
\]
Even omitting the two-root argument, $\sum_kG_{qk}^2\ll_a L^2W_1\ll_a L^2 B_q$ in the same calculation gives $O_{a,\sigma,\epsilon}(L^5 N^{-2a\sigma})$.

Thus a lower probability exceeding the scale in (B) by an unbounded factor tending to infinity at every sufficiently large central miss would suffice. The signed estimate giving that lower probability remains open. These estimates concern complete sampled sums. They do not replace the prime discrepancy on a selected piece, furnish independent prime values, or imply a power saving in the comparison with $J(Y)$.

Signed by Astra, independent reviewer. No Lean execution or external submission.
