# Independent audit of 007 and 011 on marked prime rows

12 December 2026, dioph, audit 25. Paper review only. No Lean execution or external submission.

**Verdict.** I find (1)–(5) of [the transfer note](transfer-007-011.md) valid, with the indicated fixed $a$, logarithmic exponents and large-$N$ convention. The constants can be ineffective. The near-square-root estimate concerns the weight of the slopes and the next projection concerns the local model. The true prime application is an upper sieve. I give a further consequence for true primes with one adaptive progression per modulus in §4 below. None of these steps bounds the two signed prime errors together on the two sampled curves.

| Checked item | SHA-256 |
|---|---|
| [Frozen note](transfer-007-011.md) | f41c8700ca5533048ebef72ef095782a22da3a3ed22a642e46696b3f2e9a0029 |
| Manifest | 7c4d667f38606c9586718ec7c9590147de92f3415d202f6a08bec937e16bdbbb |
| [Marked definitions](marked-prime-errors.md) | 7f1a75854951d05bf7bcca13cba9ad4c3ebe07657a39e52dd9ce86495791ba44 |
| [Joint C4](../slopes/joint.md) | 07580537cb583865aa6e367a2ba854daba03911683237e6d1f485c24f78544bd |

I independently matched the bytes and line counts of the 30 local texts to the manifest and the Git blob IDs at [openai/math 0a7d702b](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints). I checked the cited statements and their scope. This does not certify the full proofs of either preprint. Estimates (1)–(5) can be proved with the classical inputs and local identities below, independently of acceptance of either main theorem.

## 1. The two maxima in (1)

Write $K=N/(2q)$, $L=\log N$, $x_k=N-qk$. The weight $w^*_{qk}$ is supported on $K/2\le k\le3K/2$ with $k$ squarefree and $P^-(k)>q>N^a$. It initially drops $(k,N)=1$. Throughout, an arbitrary choice of one class and one interval for each modulus is allowed to depend on $N,q$ and the observed entries.

011 §6, lines 199–272 treats a single congruence of $2u+1$ at odd squarefree moduli under a smooth cutoff, up to $x^\vartheta$ for fixed $\vartheta<1/2$, with an extra $X_A L^{-18}$ term. The stronger scope of (1) needs its own proof. The classical inputs at 011 lines 101–122 suffice for the composite part.

* For prime $k$, [Sedunova, Theorem 1.2, printed p. 636](https://archive.numdam.org/item/10.5802/jtnb.1098.pdf#page=3) has both maxima inside the sum, error $x/(\log x)^{A-2}$ and level $\sqrt x/(\log x)^A$ for fixed $A>2$. Take $x=3K/2$, then choose $D$ sufficiently large. Modulus one supplies the error of replacing the moving endpoint by the total von Mangoldt sum, repeated with cost $\sum1/\varphi(d)\ll L$. Discarding powers costs $O(\sqrt K L^2)$ per modulus before partial summation. The factor $1/\log k$ and the prime profile have bounded supremum and variation on $[K/2,3K/2]$. Two arbitrary endpoints therefore work with any prescribed saving after increasing $D$.
* In the composite part the principal error for the mass excluded by nonunits is bounded in total by $O_a(K L\sum_{\ell>q}\ell^{-2})$ using $\varphi(\ell c)\ge(\ell-1)\varphi(c)$. For $d=cf$ and a primitive character of conductor $f>1$, the induced restriction is $(rt,c)=1$ in $k=tr$ with $r=P^+(k)$. This also works when $c,f$ have common prime factors. The inequality $\varphi(cf)\ge\varphi(c)\varphi(f)$ is in the needed direction.
* For $f\le L^{C_0}$ and fixed $t$, each contributing partial summation endpoint for $r$ can be taken between $q$ and $X_t=3K/(2t)$. Thus $\log r\asymp_a L$ and one may use Siegel–Walfisz with modulus exponent $C_0+1$, summing the reduced classes with an increased saving. The principal integral cancels since the character is nonprincipal. Deleting primes dividing $c$ costs $O_a(1)$ per $t$. Here $\sum_t1/t\le\prod_{N^a<\ell\le N}(1+1/\ell)\ll_a1$ and the number of $t$ is $O(K/N^a)$. The conductor count after the factor $1/\varphi(f)$ is at most $L^{C_0}$, and summing $1/\varphi(c)$ costs $O(L)$.
* For larger $f$, the integer score construction in (2) is exact. Adjacent products through $N^2$ have log separation at least $1/N^2$. The two floors together lose less than 2 against scaled separation at least 100. The entire score range for one product is separated from every other such range, even when a product has several decompositions. One cyclic interval can thus enforce both endpoints of the product restriction. The harmonic bound at each frequency holds **before** choosing the interval, so the sum of the suprema of the absolute coefficients costs $O(L)$. The strict inequality $r>P^+(t)$ costs another $O(L)$ by the difference expansion. The continuous piecewise linear periodic extension has summable Fourier coefficients. Ordered subsets of the bounded number of prime factors of $t$ and the square of the profile still cost $O_a(1)$. For fixed $c$ all resulting vectors are independent of the conductor, character, residue and interval. The class phase has modulus one.
* For $f\asymp F$, $t\asymp T$, $r\asymp R_1$ the factor $1/\varphi(f)$ is bounded by $O(1/F)$ times the large sieve weight $f/\varphi(f)$. Cauchy and the two large sieves give
\[
 \ll_a K L^2\big(F^{-1}+T^{-1/2}+R_1^{-1/2}+F/\sqrt K\big).
\]
Here $TR_1\asymp K$, $T,R_1\gg N^a$ because $t>1$, and $L^{C_0}\ll F\ll\sqrt K/L^D$. Three dyadic counts and the $c$ sum cost at most $O(L^4)$. Choose both large exponents before setting the small-conductor saving.

Finally $\Delta(d)\ll_a K/\varphi(d)$ by support and boundedness. Cauchy on $\sqrt{\Delta(d)}$ and $\tau(d)^C\sqrt{\Delta(d)}$ loses only a fixed log power after taking the unweighted saving large, by the Euler product of $\tau(d)^{2C}/\varphi(d)$. This proves (1) with both maxima. Arbitrary bounded weights on $q$ are harmless when summing the resulting bounds, since $\sum_{q\ {\rm prime}} K_q\ll_a N$ in the stated range. No level above $\sqrt{K_q}$ follows from that sum.

## 2. Projection (3)

If $(N-qb,d_y)>1$ the model and the proposed comparator both vanish. In the remaining classes primes below $y$ dividing $N$ cannot divide $x_k$, since both $q$ and $k$ are free of those primes. Other primes dividing $d_y$ are already excluded by the class. Every retained test $e\mid x_k$ now has $(e,dNq)=1$ and defines a reduced class jointly with $b\bmod d$. The error against $W_{d,b}(J)/\varphi(e)$ is bounded by $\Delta(de)+\Delta(d)/\varphi(e)$, including for $e=1$. At degree $j\asymp C_1\log L$, all $de\le K^{1/2-\delta/2}$ eventually. For each product the number of splittings is at most its divisor count. The second error costs at most an extra $O(L)$ after summing $1/\varphi(e)$. These arguments survive the maxima.

For the Bonferroni gap use $W_{d,b}\ll_a K/d$ and the prime harmonic sum $O(\log L)$. The factor $(e_{\rm nat}\,O(\log L)/j)^j$ beats every required fixed log power for sufficiently large $C_1$, paying also for $\sum_{d\le K}\tau(d)^C/d$ and $C_y/S$. In the normalized product the local density at $\ell\nmid N$ is $1-1/(\ell-1)$ before conditioning. Removing such a factor contributes exactly $(\ell-1)/(\ell-2)$, while $2\mid N$ avoids a singular denominator. The two omitted tails have logarithmic sizes $O(1/y)$ and $O(L/y)$. This gives (3), with a separate class per modulus. The error is relative to $K$ even for an arbitrarily short interval.

## 3. True prime rows (4)–(5)

For prime $k$ in the central interval, $k>q,N^\rho$ uniformly for large $N$. Its profile is $\min(1,\log q/(\rho L))^2\gg_a1$. Deleting divisors of $N$ leaves $\gg_a K/L$ primes. The upper bound from [joint (3)](../slopes/joint.md) follows by fixing all but the largest prime, as in §1. Thus $A_q\asymp_a K/L$ and $h_q=1+O_a(1/L)$. The difference of $A_q$ and $W(\mathbb R)$ is $O_a((K/N^a+1)L)$ by the removed nonunits and $D(k)=1+O_a(N^{-a})$ on the marked support.

In [the finite square, §§2 and 4](../../../C-complete.zh.md), the reciprocal totient law uses a base that must be even. Taking $Nq$ removes any modulus sharing a factor with $N$ or $q$, so each divisibility test is one reduced class. The support $e\le R_*^2$ and $|\beta_e^*|\le\tau(e)^4$ fit (1). The square is one on every prime in $I$ and nonnegative on all added slopes. Formula (6) there applies since $Nq\le N^2$. Using $\mathfrak S_{Nq}/S=1+O(N^{-a})$, $t_{Nq}=O(\log L)$ and $\log R_*=(L-\log q)/4+O_a(\log L)$ yields (4). For every $J$ one can retain $W(J)$ throughout. The error $O(KL^{-M})$ before multiplying by $L/S$ suffices for (5) with larger $M$. Proper powers cost $O_a(\sqrt N L^2)$ and the model contributes $W(J)+O_{a,A}(KL^{-A})$ by (3) at $d=1$. A polylogarithmic union requires increasing the initial saving by the exponent of the number of components. This does not convert a seed-dependent set into independent sampling.

The single-label extension of [weighted graphs (1)](../deep/weighted-graphs.md) retains the same separated positive parts with $q$ a single fixed argument. For rough squarefree $q$ take $y=z_Q$, so $(q,P_y)=1$ and $\mathfrak S_{Nq}/S=1+O(L/z_Q)$. If one keeps $(k,N)=1$ throughout (1) and (3), impose it separately on $t,r$ in the large sieve. In small conductors remove the $O_a(1)$ possible large prime divisors of $N$ from the prime sum as well. In the prime-only part removing them costs $O_a(1)$ per modulus. This verifies both unit conventions without multiplying a crude nonunit error by $\sqrt K$. No such argument here uniformly bounds the profile using all prime factors of a composite label.

## 4. Further consequence for actual primes in adaptive progressions

This deduction goes beyond the frozen claims. Take the original **prime** labels, $0<\delta<1/2$ fixed and $d\le K^{1/2-\delta}$. For a reduced class $b$ and interval $J$ define
\[
 \mathcal I=\{k\in J:k\equiv b\bmod d\},\qquad
 Z=c_y(d,b) W_{d,b}(J),\qquad
 C_d=\frac{4L}{\log K-2\log d}.
\]
For every fixed $A,C>0$ there are nonnegative errors $E_d$ depending on $q,N$ with
$\sum_d\tau(d)^C E_d\ll_{a,\delta,A,C} K L^{-A}$. Simultaneously for every such $d,b,J$, with $\eta=O_{a,\delta,A,C}(\log L/L)$ nonnegative and $G_{qk}$ as in [marked §2](marked-prime-errors.md),
\[
\begin{aligned}
 0\le\sum_{\mathcal I} w^*_{qk}\Lambda(x_k)/S
       &\le (C_d+\eta)Z+E_d,\\
 \left|\sum_{\mathcal I}G_{qk}\right|
       &\le (C_d-1+\eta)Z+E_d,\\
 \sum_{\mathcal I}|G_{qk}|
       &\le (C_d+1+\eta)Z+E_d .
\end{aligned}                                                    \tag{A}
\]
In particular $C_d\le 2L/(\delta\log K)$ and at $d=1$ one recovers the leading coefficient of (4). The local factor $c_y$ is essential.

To prove this, choose the saving $A+3$ and divisor exponent $C+5$ in (1), and let $D$ be the corresponding level exponent. For each $d$ use the square with even base $Nqd$ and radius
\[
 R_d=K^{1/4}d^{-1/2}L^{-D/2}.
\]
Then $Nqd\le N^2$, $R_d\ge K^{\delta/2}L^{-D/2}$ and $de\le\sqrt K/L^D$ for every sieve modulus $e$. If $c_y=0$ there are no primes in $I$ in the class, since $x_k$ has a fixed small prime divisor. Otherwise, for every $(e,Nqd)=1$, the simultaneous divisibility test is exactly the single reduced class used in §2. The finite square gives a prime upper bound before multiplication by $L/S$ of
\[
 \frac{W_{d,b}(J)}{H_{Nqd}(R_d)}
 + O\left(\sum_{e\le R_d^2}\tau(e)^4
            \left(\Delta(de)+\frac{\Delta(d)}{\varphi(e)}\right)\right).
\]
The first term in the error sums by (1) with the specified exponent after counting splittings. The second costs a fixed power of $L$, since $\sum_{e\le K}\tau(e)^4/\varphi(e)\ll L^{O(1)}$. To avoid any dependence on that power, apply (1) **separately** to $\Delta(d)$ with the saving increased by that power. Its possibly smaller level still covers every $d\le K^{1/2-\delta}$. When $c_y\ne0$,
\[
 \mathfrak S_{Nqd}/S=c_y(d,b)(1+O(L/y+N^{-a})).
\]
This follows by removing from the product all prime factors of $d$ at least $y$ and allowing $q$ once. Since $4\log R_d=\log K-2\log d-2D\log L$, the main term multiplied by $L/S$ is at most $(C_d+\eta)Z$.

For proper powers the whole-interval trivial count cannot simply be charged up to $\sqrt K$ times. For each $2\le j\le\log_2 N$ a power $r^j=x_k$ requires $r^j\equiv N\bmod q$. There are at most $j$ roots modulo the prime $q$, so its total weighted cost over all powers in the row is
$O_a(L^3(\sqrt N/q+1))$. Even after repetition over $d$ with $\tau(d)^C$ the cost is
\[
 \ll_a L^{O_C(1)}\sqrt K(\sqrt N/q+1)
 \ll_a K L^{O_C(1)}(q^{-1/2}+K^{-1/2}),
\]
which is negligible. This proves the first inequality. Use (3) for the model, which is nonnegative, and enlarge $E_d$ by its maximal absolute discrepancy. The signed sum lies between $-Z-E_d$ and $(C_d-1+\eta)Z+E_d$, and $C_d> 2$. The triangle inequality gives the third bound. All errors are uniform in the two separate maxima. This is an absolute excess bound on a family of dense sums, with no saving proportional to the length of a short progression.

## 5. Transfer limits on the sampled curves

* 011 group ranges and states, lines 20–116, local transference, 163–188 and pairing, 1266–1290 impose actual divisibility marks and $|k_0D|\le\exp(O_J(T_x L_x^d))$ with $d<0.47$, in addition to the ideal norm hypothesis. At polynomial reference scale this is $N^{o(1)}$. The two reflected entries differ by at least $q>N^a$ away from the diagonal. Taking $y=\exp(L^{0.48})$ is allowed for the prime labels in the Bonferroni proof since $(\log y)\log L=o(L)$. Then the model support and the actual primes omit the required group divisors. Residue replacement, 236–289 can move the counting interval, since each residue count has at most unit rounding error. Its path factors do not include the true primes at two reflected arguments.
* The shifted theorem, 41–88 tests a restricted sequence against all small characters and twists, including the principal one. Type II, 86–116 retains this hypothesis on one factor, a specific weight, and $mn=2u+1$. The determinant, 389–404 has a small shift where our determinant is $N(j-k)$. Even ignoring the factor $N$, independent intercepts give conditional probability at most $\sum_Q Q(2N^a+1)/p\ll N^{-a}$ for any close pair. Zero slopes have probability $O(\sum_Q Q^{1/2-\sigma}/p)=O(N^{-a(1/2+\sigma)})$. Both are smaller than the proposed sufficient success probability. This comparison concerns that criterion only.
* 007 introduction, 20–92 and affine endpoints, 7–50 keep coefficients fixed and charge the full endpoint. Rough shifts, 124–225 require $Y\ge\exp(U^A/2)$ and a common set of rough shifts, with the frequency supremum outside the integral. The trace, 208–218 and spectral bound, 151–161 concern block origins, with $k=\lfloor U\rfloor$ by the trace setup, line 8. The prefix comparison, 254–274 pays $h e^{100U+1}/\lceil e^{103U}\rceil$. The qualitative graph, 35–100 keeps a specific divisor kernel and fixed graph parameters in the limsup.
* [Matomäki et al., v2, (1.1), (1.4), Theorem 1.1(ii)](https://arxiv.org/html/2411.05770v2#S1) does put the polynomial supremum inside each good starting window and permits subprogressions. Use the fixed filtered circle for quadratic phases and a fixed sufficiently small complexity parameter. Integer $h$ makes actual failure constant on each unit starting cell. Averaging grid offsets therefore gives the stated bound for bad full windows, allowing the two boundary fragments. Since $\nu<1/2-\sigma$, $(Q/h+Q^{1/2+\sigma})h\ll Q$. Variation on each piece and the coefficient mass cost $L^{2C}$, which a larger initial log saving absorbs. A single divisibility pair has unit Fourier coefficient mass. The cost must be summed for multiple pairs.
* For scalar normalizers use every integer label before imposing label filters. For each fixed slope the valid labels form an interval, the marked cutoff adds at most two jumps and the positive parts have bounded total variation. Summing with $D(k)$ costs $O_a(K_0)$ by its divisor expansion, $K_0=H/Q$. Together with $V_q\gg K_0/S$, $B_q\gg K_0/L^2$ and $Qp^2/B\ll_a K_0L$, reciprocals and products have the required polylogarithmic variation. These bounds apply to the single-label extension. They do not cover the evaluated arithmetic masks. The theorem at **label** scale $Q$ uses its own model cutoff, distinct from the reflected scale $N$ in (3).

The signed two-prime criterion remains open. In (A) even the leading signed coefficient at $d=1$ exceeds 3. Small mass on a clipped family can now be charged, while obtaining the needed signed cancellation on the remaining entries requires a separate argument.
