# Two separating tests and their limits

Use the global sequences, $L,\ell,\nu,z,y$ of [global.md](global.md). Put $I=[N/4,3N/4]$, $H_0=N/2$, $m=N-x$. The weighted mass of a set in this note is its sum of $A(x)$ over $x\in I$. These tests compare exactly stated statistics. Neither model is asserted to pass a spectral hypothesis.

## 1. A genuine cross-scale support check

Take $\nu=2$, so $z=\exp(L/\ell^2)$, and put $T=\exp(L/\ell^{3/2})$. For $z\le t\le T$ consider
$$
 \mathcal D_t(A)=\frac1{H_0}
 \sum_{x\in I} A(x)\,
 1_{\exists q\in(z,t]\ \mathrm{prime}:\ q\mid x,\ A(q)>0}.
$$
The same sequence is tested at a large argument and a much smaller divisor. Real prime support gives $\mathcal D_t(P)=0$ for large $N$ by $t<N/4$. The full and localized examples with $\nu=2$ both satisfy
$$
 \mathcal D_t(A)=1-\frac{C_z}{C_t}+O_B(L^{-B})
 \qquad(B>0).
\tag{1}
$$
In particular at $t=z^2$ the limit is $1/2$, and at $t=T$ the limit is 1. This also verifies that the selected points are mostly composite at these scales.

Indeed the frozen boundary is below $z$ and $T$ lies below the new true-prime cutoff. All primes in $(z,T]$ have $A(q)=\log q$. Selected central points are already $z$-rough. The indicator therefore equals $1-R_t(x)$ on their support. In the means, inserting $R_t(x)$ replaces $C_zR_z(x)$ by $(C_z/C_t)C_tR_t(x)$. Apply [means.md, §2](means.md#2-simultaneous-progressions-for-the-outer-variable) at outer cutoff $t$ with the old signed cutoff $y\le z$. The proof is uniform because $t^{J+1}\le T^{J+1}=N^{o(1)}$, $1/t\le1/z$ and all reciprocal sums are bounded by those for $T$. The selection test already includes $R_t(x)$. Subtract from (2) of the global note at $a=b=W=1$ and use Mertens for the limits.

**Retest.** Build the full-parity sequence with $\nu=3/2$ instead. It satisfies the original full-parity estimates (1)–(4) of the global note, since the sum over $b$ only grows before restriction and the full-parity slope coefficients do not depend on $z$. Now $\mathcal D_T(A)=0$ exactly. More generally, for every finite list of exponents $\nu_j>1$ we can screen all those bands with the smallest $\nu_j$. We can require the two sequences to have the same selected even integers by taking the larger of their finite construction thresholds at each stage. Thus the separating test has independent evidence and is genuinely sensitive to the first construction. Adding it does not force the desired conclusion from those other estimates. This argument says nothing about sieving the entire initial segment up to a fixed power of $N$.

## 2. A signed test with exact loss by scale

For $1\le t\le z$ let
$$
 K_N(t)=\prod_{p\le t,\ p\nmid N}(1-1/(p-1)),\qquad
 X_t=\frac1{H_0}\sum_{x\in I} A(x)R_t(m),\qquad
 Y_t=\frac1{H_0}\sum_{x\in I} A(x)\lambda(m)R_t(m).
$$
For either model, simultaneously in these $t$,
$$
 X_t=K_N(t)+O_B(L^{-B}),\qquad
 Y_t=K_N(\max(t,y))+O_B(L^{-B}).
\tag{2}
$$
To see this, expand (5) of the global note. The terms with one Liouville factor have zero main term by [means.md, §2](means.md#2-simultaneous-progressions-for-the-outer-variable), using $R_tR_y=R_{\max(t,y)}$. The remaining terms come from one or zero roughness filters on $m$. For the filter $R_u(m)$, impose $R_z(x)$ and remove the extra class $x=N\bmod p$ at $p\le u$, $p\nmid N$. It is distinct from the class $0$ removed at every $p\le z$. The same truncated inclusion-exclusion with at most two classes per prime gives the product
$$
 C_z\prod_{p\le z}(1-1/p)
 \prod_{p\le u,\ p\nmid N}\frac{1-2/p}{1-1/p}=K_N(u).
$$
Discarding $x$ with a common factor $>z$ with $N$ is negligible as before. Apply the tests $R_t(m)$ and $\lambda(m)R_t(m)$ in the selection argument. In fact $Y_z=X_z$ exactly by the support of (5). On this rough layer every selected complement has even factor count.

For comparison the **unsigned** formula for $X_t$ with $P$ in place of $A$ follows independently by ordinary maximal Bombieri–Vinogradov. Remove the $O(L)$ primes dividing $N$, then expand $1_{p\nmid N-x}$ at primes $p\le t$ not dividing $N$. Products of at most $J$ such primes are $\le z^J=N^{o(1)}$, all classes are reduced, and the order-$J$ main tail is bounded by $(\sum_{2<p\le t}1/(p-1))^J/J!$. This gives the stated accuracy. No signed estimate follows from that calculation.

For the full-parity model $Y_t=X_t$ throughout. The [conditional projection argument](../../../C-complete-kc-empty.zh.md), §3, gives the opposite behavior $Y_t/X_t=o(1)$ for actual primes at $t=\exp(L^\gamma)$, $0<\gamma<1/2$, **under its project Dirichlet GRH and column inputs**. Its weight $L1_{\mathbb P}(x)$ can be replaced by $P(x)$ with relative error $O(1/L)$ on this interval. No independent verification of those inputs is asserted here. 

**Retest.** In the localized example $y=z$. For each fixed $0<\gamma<1$ and $t=\exp(L^\gamma)$ we get
$$
 \frac{Y_t}{X_t}=(1+o(1))\frac{\log t}{\log z}
 =(1+o(1))L^{\gamma-1}\ell^\nu=o(1).
\tag{3}
$$
Indeed $K_N(u)=(S_N/C_u)(1+O(L/u))$ at these two cutoffs by the Euler factors and $\sum_{p\mid N,\ p>u}1/p\ll L/u$. The denominator is $\gg 1/L$, so arbitrary inverse-log accuracy allows division. This matches the **scalar sign consequence**, including an odd fraction tending to $1/2$, without matching every distribution covered by the projection. The row change is explicit in (3) of the global note. All prime slopes retain double size. The construction can use the same even sequence as before.

## 3. The remaining arithmetic price

The independent comparison scale for a prime complement in this conditional population is $S_N/(L K_N(t))\sim e^{\gamma_{\rm E}}L^{\gamma-1}$ at $t=\exp(L^\gamma)$. This is the usual prime-pair benchmark divided by the rough mass, not an asymptotic for real pairs. The error size allowed by (3) is larger by order $\ell^\nu$. At $t=z$ the conditional prime benchmark itself has size $\asymp\ell^{-\nu}$. Even an odd complement there need not be prime, since $z^3<N$.

For real primes, let $X_t^P,Y_t^P$ denote the quantities above with $P$, let $J_t^P$ be the same normalized mass restricted to odd $\Omega(m)\ge3$, and take $t<N/4$. Then exactly
$$
 \frac1{H_0}\sum_{\substack{x\in I\\N-x\ {\rm prime}}}P(x)
 =\frac{X_t^P-Y_t^P}{2}-J_t^P .
$$
Sign cancellation without an upper bound on $J_t^P$ leaves this subtraction unpaid. At a threshold with $t^3>N$ the term $J_t^P$ vanishes, but then requiring the right side positive simply requires a prime complement. For the sparse models this identity concerns a mixed prime test if the outer weight changes, and we do not identify it with a count of real prime pairs.

**Decision.** A common sequence, all intermediate fixed-modulus first moments, binary log weights, the specified growing-modulus tests, the diagonal, and large simultaneous tilted rows admit empty sums. The first separator is automatic for primes and can itself be screened out. The second distinguishes unrestricted parity, but its relative zero limit permits localization at a thinner layer. Neither gives an independent decomposition reducing the maximal unresolved estimate. A further test needs an estimate that controls the residual contribution of odd composites or a genuinely stronger multiscale statistic. No negative conclusion about unrelated zero statistics or stronger large-modulus hypotheses follows.
