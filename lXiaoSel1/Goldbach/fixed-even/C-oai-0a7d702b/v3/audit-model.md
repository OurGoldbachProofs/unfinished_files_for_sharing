RIGOROUS_PARTIAL_RESULT

# Independent audit of the parity models

12 December 2026. Reviewer model_review. Author route_design. The four SHA-256 values of [original](model/original.md), [global](model/global.md), [means](model/means.md) and [separators](model/separators.md) match audit-02.json, whose SHA-256 is B24BC3A73FF3B5906E73DF6ED59D80351D5F91D0040E530E312D3E96FC174EE4.

**PASS for the four scoped model claims.** Each rough construction has one sequence, exact exclusion at infinitely many selected even integers, the all-scale fixed-modulus law, and (2)–(4) along those integers. The original mean gives the stated $b=1$ variant on a divisible subsequence. The two separators measure real differences. Neither supplies an estimate for the remaining odd composites. The last section below is a separate reviewer construction.

## 1. Deterministic means

Use the notation of the frozen files. With $N-x=at$, the compatible class has step $W'b$ in $t$, $W'=W/(W,a)$, hence step $[a,Wb]$ in $x$. The unsigned sieve removes one class exactly at $p\nmid aWb$. The factor left by $C_z$ is $\prod_{p\mid aWb,\ p\le z}p/(p-1)$, giving the stated totient after a relative $O(L/z)$ correction. For $p\mid N$ above $z$, removing $p\mid t$ costs $O(T/(bp)+1)$ points per prime, $T=N/a$. In the signed term $R_y(a)=0$ kills the sum. Otherwise a prime dividing $W'b$ has its $t$ condition fixed. A prime dividing $W$ but missing from $W'$ divides $a$, so cannot impose a further condition. Away from the fixed class one removes at most the zero root and one distinct nonzero root. Splitting them as $h,c$ gives $t=hu$ with $u$ a unit modulo $bc$.

For $J=\lceil K\ell\rceil$, the absolute order-$J$ tail is bounded pointwise by the number of $J$-fold intersections, also for signed sums. The density bound $(4\ell)^J/J!\le (4e/K)^J$ pays any prescribed log loss by choosing $K$ first. The rounding count $2^{J+1}z^{J+1}=N^{o(1)}$ works for each fixed $\nu>1$. Each $v=bc$ has at most $J+2$ admissible decompositions. Enlarge the supremum over $a$ to a sum over dyadic $T$ blocks with maxima inside, retaining the sum over $b$. At a block endpoint $U$, $U/h\ge N^{\delta/2}$, and normalization gives $\sum_{h\le z^J}1/h=O(L)$. The losses are fixed log powers. No variable $a$ multiplicity is needed.

For [means (6)](model/means.md), dividing out the fixed-class gcd preserves units at $v$. Induction to primitive characters and divisor removal cost at most $O_W(2^{J+1}\log(2Q_0))$ by the squarefree Euler product. For $d\le L^{D_1}$ the periodic Fourier expansion costs $O_W(d)$. In the square-divisor identity at prefix $u\ge\sqrt T$, split at $u^{1/4}$ so every short-square Möbius length is at least $T^{1/4}$. [Davenport's estimate, Theorem 8](https://terrytao.wordpress.com/2015/03/30/254a-notes-8-the-hardy-littlewood-circle-method-and-vinogradovs-theorem/) gives arbitrary savings after $D_1$ is fixed.

For larger conductors the displayed convolution identity follows by expanding $\mu*1$. The two short terms cost $O_W(P_0^{1/4}+\sqrt{P_0}\,d)$ since the product character is nonprincipal. In the remaining term both lengths exceed a constant times $P_0^{1/4}$. Half-integer cutoff spacing gives Perron error $O(P_0^{-3})$ per pair, and absolute integration removes dependence on the moving endpoint. The primitive large sieve follows here from Gauss expansion and orthogonality, then the Gram row bound $M+O(Q^2\log(2Q))$ from spacing $\gg Q^{-2}$ of reduced fractions. With the divisor second moment, Cauchy gives $P_0L^{O(1)}/Q$. Summing the other costs over square divisors and blocks gives $O_W(Q_0 T^{19/20}+\sqrt T Q_0^2 L^2)$, harmless since $Q_0\le T^{1/100}$. Thus one may choose $D_1$ large enough.

In a prime row discard $q\le z$ and $q\mid N$ once. Among unit $q$ the forbidden root at $p\nmid Nkb$ costs $1/(p-1)$. All retained and remainder classes are reduced. [Maximal Bombieri–Vinogradov, Theorem 1.3](https://scholar.harvard.edu/files/pspark/files/bv.pdf#page=3) applies by enlarging the modulus cap to $\sqrt T/\log^{D+6}T$ for the $\Lambda$ estimate. Subtract prime powers only over the original $N^{o(1)}$ moduli. The local multiplier at 2 is 2. At odd $p$ it is $1-(p-1)^{-2}$ times $D(p)$ if $p\mid Nkb$, with the same base alone otherwise. In particular $D(b)/\varphi(b)=1/(b-2)$, including 1 at $b=3$.

For the [original mean](model/original.md), eventually $W\mid N$ and $(a,W)=1$. On writing $N-x=at$, expand the remaining factor as $\sum_{d\mid t}g(d)$ with squarefree coefficients $0,-1,1/(p-2)$ on primes dividing $aW$, dividing $N$ outside $W$, and all others respectively. The unsigned product $S_ND(a)\sum g(d)/d$ equals $aW/\varphi(aW)$. The bound $\sum |g(d)|/\sqrt d=N^{o(1)}$ pays rounding and the tail $d>T^{1/4}$. For smaller $d$ use fixed-modulus Liouville cancellation with prefix maximum up to $T/d$. The prime-row correction from $D(kq)/D(k)-1$ and $q\mid N$ is polylogarithmic, uniformly on intervals.

## 2. Simultaneous selection and extension

The marginal probabilities sum to $o(1)$ on each high orbit. The midpoint and all partners of fresh primes above $z$ have zero mean. Forced high corrections lie in the last $z$ positions, or the last $M$ for the original mean. Each test uses at most $|E|$ independent orbit variables of range $\le2L^2$. The stated Hoeffding bound beats the polynomial number of tests. Low-end spacing $jb$ gives an aggregate $O(L^2(H/N)(1+\ell)+L^2zN^{-\delta})$. Once $1/i<\delta$, every inner $q<H$, and changing $P(q)$ to $A(q)$ for $q\le M$ costs a **separate** $O(zML^2N^{-\delta})$. Together with concentration all errors have arbitrary fixed log savings eventually.

The stage-$i$ precision $NL^{-4i}$ is imposed for finitely many fixed moduli before advancing $i$. Dividing by $X\ge H$ costs at most $O(L^i)$ relative to $N$. Below the next $H$, use the last boundary and fixed-modulus prime counts on the fresh segment. This closes the all-scale quantifier. Partial summation against $\log x\, W_0(x/N)^2$ costs one log and proves (4). The construction makes no claim of exact prime agreement on every old prefix.

## 3. Separators and a stronger stress test

The divisor test is $1-R_t(x)$ on selected central points since $(z,T]$ lies in the fresh prime segment. Raising the outer cutoff replaces the mass by $C_z/C_t$ up to the stated error. The signed test uses $\lambda^2=1$ and yields $K_N(\max(t,y))$ while the unsigned mass is $K_N(t)$. [Mertens' product, Theorem 1.1](https://math.colgate.edu/~integers/graham17/graham17.pdf#page=1) gives both limits. The [conditional comparison](../../C-complete-kc-empty.zh.md) uses the same interval, with $O(1)$ endpoint count difference and relative $O(1/L)$ weight change. Its GRH and column premises remain conditional here.

**Reviewer extension.** Even very accurate scalar cancellation can coexist with empty sums if small changes to composite rows are allowed. Set $w=\exp(L/\ell^{\nu+5})$ and
$$
\beta=\frac{K_N(z)}{K_N(w)-K_N(z)}\sim\ell^{-5},\qquad
f=(1+\beta)R_z-\beta R_w .
$$
Replace $R_y$ in (5) by $f$. Its values are $0,-\beta,1$, so positivity and the fresh-prime exclusion above $z$ persist. Linearity in the signed term, with the common unsigned part counted once, preserves (1), (2), (4) and gives (3) with $f(k)$ replacing $R_y(k)$. Uniformly for $t\le w$,
$$
Y_t=(1+\beta)K_N(z)-\beta K_N(w)+O_B(L^{-B})=O_B(L^{-B}).
$$
All prime tilts remain doubled. Only $w<P^-(k)\le z$ changes relative to the localized coefficients. Even the normalized sum of suprema of the main-term changes is $O(\beta\ell^3)=o(1)$ since $S_N,D(k)\ll\ell$ and $\sum_b D(b)/\varphi(b)\ll1+\ell$. **This loses the original arbitrary log accuracy against the old composite profile.** Increasing the outer sieve alone to any fixed larger cutoff of exponent $\nu'>1$ with $\nu'<\nu$ screens the corresponding finite divisor bands as well. The remaining real-prime gap is an upper bound on $J_t^P$ strictly below $(X_t^P-Y_t^P)/2$, or a different input that avoids that subtraction.

Finite cross-check by exact residue enumeration with primes through 7, even $8\le N\le42$, $a,W\le7$, $k\le12$, and admissible $b\in\{1,3,5,7\}$ gave 4,382 unsigned and 21,910 signed progression checks and 598 row checks, including 42 at $b=3$. No mismatch. The proof above supplies the general argument.

~~~json
{"verdict":"PASS","first_error":null,"critical_errors":[],"gaps":[],"repair_hints":"","covered_scope":"Four frozen model notes, including the stated conditional comparison as an implication","residual_risk":"No verification of GRH or column hypotheses, no Lean or priority audit, no parent proof. Reviewer extension is separate and not independently reviewed."}
~~~
