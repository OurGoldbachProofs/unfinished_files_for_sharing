# R5. A .6 prime-distribution transfer for the actual sieve sums; a least-factor lower bound

**Paper candidate for independent review.** The proof here uses a support argument, [Pascadi v2, Propositions 4.4 and 5.2](https://arxiv.org/html/2505.00653v2#S5.SS1), and [Maynard II v1, Proposition 5.2](https://arxiv.org/pdf/2006.07088v1#page=7). It is **not** a substitution of an arbitrary sieve weight into Pascadi Theorem 1.3(ii). No twin-prime asymptotic, formal verification, or priority claim.

## 1. Statements

Use $L=\log X$, $M_0=X/L$, $S=2\prod_{p>2}(1-(p-1)^{-2})$, $H=SM_0/L$, $I=(X,2X]$, $R_a=\{m\in I:P^-(m)>X^a\}$, $N(A)=\#\{m\in A:m+2\ \mathrm{prime}\}$. At $a=7/40$ the claimed upper cap is
$$
\limsup N(R_a)/H\le U_{.6}:=\frac{10}3
 \left(1+\int_0^{3/7}\frac{\log(1+y)}{2+y}\,dy\right)<3.451873.\tag{1}
$$
For every fixed $.175\le l<u<.2$, let $\mathcal Q=\{q\ \mathrm{prime}:X^l<q\le X^u\}$. Define the **subpopulation**
$$
D(l,u)=\{m=qh\in I:q\in\mathcal Q,\ P^-(h)>X^u\}.
$$
Here $q=P^-(m)$ uniquely; $h$ may be prime **or composite**. Then
$$
\liminf N(D(l,u))/H\ge
\log(u/l)\,b(u),\qquad b(u)=\frac{2}{.6-u}\log\left(\frac{.6-u}{u}-1\right).\tag{2}
$$
A weighted version, uniform for $0\le\xi_q\le1$, is $H^{-1}\sum_{m\in D(l,u),\ m+2\ {\rm prime}}\xi_{P^-(m)}\ge b(u)\sum_{q\in\mathcal Q}\xi_q/\varphi(q)-o(1)$. Thus (2) also holds for the larger full least-factor band. Finite partitions followed by mesh tending to zero give an integrated bound $\int_l^u b(v)\,dv/v$ for the **full band**, not necessarily for the stricter single set $D(l,u)$. At a limiting endpoint $.2$ take $u\uparrow .2$ after the large-$X$ limit. The same mechanism works at other positive exponents with $2<(.6-u)/u\le4$.

## 2. A common signed distribution lemma

Fix $0<\delta<10^{-5}$ and put $D=X^{3/5-50\delta}$, $D_0=X^{\delta/10}$, $v=X^\eta$ with $\eta>0$ fixed sufficiently small relative to $\delta$. The only weights needed are products of:

* one arbitrary 1-bounded odd small-prime divisor coefficient on $d_0\le D_0$ with prime factors $<v$;
* a bounded list of odd primes $\ge v$ whose **sorted** product belongs to the upper support $\mathcal D^+(D)$ of [Pascadi, (5.1)](https://arxiv.org/html/2505.00653v2#S5). The list has length $O_\eta(1)$; it can have a distinguished prime $q$ with arbitrary 1-bounded weight. Other weights are fixed signs per list length. We need only fixed order, interval and prefix-product tests as specified in §§4–5; **not arbitrary functions of the product**.

Sum over the labelled factorizations to get $\lambda(d)$, $d=d_0\prod p_i$. Its absolute bound is $O_\eta(1)$: the small-prime part is determined, the undistinguished list strictly ordered, and there are boundedly many choices for a distinguished label. The claim is
$$
\sum_{d}\lambda(d)
\left(\pi(2X+2;d,2)-\pi(X+2;d,2)
 -\frac{\pi(2X+2)-\pi(X+2)}{\varphi(d)}\right)\ll_A X L^{-A}.\tag{3}
$$
All constants may depend on the chosen fixed small parameters. We prove this directly.

### 2.1 The medium axis

For a dyadic $X^{2\delta}\le N\le X^{1/3+\delta}$, [Pascadi v2, Prop. 5.2, (5.3)](https://arxiv.org/html/2505.00653v2#S5.SS1) places the sorted large primes of each admissible tuple in three groups with products $d_i$ satisfying
$$
d_1\le NX^{-\delta},\qquad N^2d_2d_3^2\le X^{1-\delta},\qquad N^2d_2^5d_3^2\le X^{2-\delta}.
$$
The proposition allows equal primes. Sort ties deterministically. Group each prime in an ordinary dyadic interval; for each occupied tuple of dyadic cells and each order type freeze the assignment on **one** admissible witness. All products on that tuple of cells change by bounded factors depending only on $\eta$. Append $d_0$ to the first group, and partition each group product dyadically. The extra factor $X^{\delta/10}$ still leaves the margins in [Pascadi Prop. 4.4, (4.15)](https://arxiv.org/html/2505.00653v2#S4), with $\epsilon=\delta/100$. A singleton 1 has dyad $(1/2,1]$.

For clarity, the separated coefficients required by that proposition exist for the **actual** cuts. Inside each group maintain strict order for the undistinguished primes. Separate cross-group order (including the position of the marked prime), and Rosser prefix conditions on the appropriate unmarked indices, by the finite Fourier construction in [R2 §4](../../round02/repository/pascadi-upper.md). All comparisons reduce to products with integer inputs, including at most a square in addition to the total tuple product. Round strict cutoffs to half-integers; weak integer comparisons use the opposite half-integer offset. In log coordinates the gaps are $\gg_\eta X^{-5}$, so grid $X^{-10}$ preserves the inequalities. On a cyclic group of size $O_\eta(X^{10}L)$ an interval has normalized Fourier coefficient norm $O_\eta(L)$. The number of tests is bounded in terms of $\eta$. A group product determines its small-prime part; the marked prime if present has $O_\eta(1)$ choices and the other strictly ordered primes are then determined. Thus each factor sequence is bounded by $O_\eta(1)$ and can be normalized. Overlap across groups in the separated sums is permitted by Prop. 4.4; recombination restores the exact labels. No simultaneous factorization for every $N$ is required. The original weight itself does not change.

It follows that $\lambda$ is admissible for the convolution discrepancy of Prop. 4.4, with fixed residue **+2**, a 1-bounded SW rough coordinate of scale $N$ as above, and a bounded complementary coefficient. A fixed power of $L$ in a coefficient is harmless by normalization. Coefficients bounded by fixed divisor powers are handled by truncation as explained next.

### 2.2 Prime decomposition and endpoint control

It suffices by partial summation to use $\Lambda(n)$, $X<n\le t\le2X$, imposing $P^-(n)\ge z_0=X^{1/(\log L)^3}$. This does not remove primes under consideration. Proper powers cost $O(X^{1/2+o(1)})$ using the divisor bound for $n-2$ and $\sum_{d\ll X}1/\varphi(d)\ll L$; moving the endpoints by 2 costs $X^{o(1)}$. For the non-prime expansion retain the principal comparison $1_{(n,d)=1}/\varphi(d)$ inside each sum. In the final prime sum $d<X$ so this reduces to $1/\varphi(d)$.

Use the exact threefold Heath-Brown decomposition. Put $B=(2X)^{1/3}$, $\mu_B(m)=\mu(m)1_{m\le B}$ and $\mathbf 1(n)=1$. Since $\delta_1-\mu_B*\mathbf 1$ vanishes through $B$, its third convolution power is zero through $2X$. Expanding after convolution with $\Lambda$ and using $\Lambda*\mathbf 1=\log$ gives on the required range
$$
\Lambda=\sum_{j=1}^3(-1)^{j-1}\binom3j\,\mu_B^{*j}*\mathbf 1^{*(j-1)}*\log .
$$
This derivation fixes the sign directly. Roughness is imposed separately on each of the at most six factors. Split them into dyads, keeping their product in the actual interval. If a factor scale is in $[X^{2\delta},X^{1/3+\delta}]$, take it for §2.1, with coefficient a clipped rough $\mu$, rough 1 or rough $\log$ (normalized by $2L$). The complementary product has bounded divisor multiplicity at most $\tau_5$ times $2L$.

To reduce to rectangles, one can impose the full-product interval by geometric cells of relative width $L^{-K}$ on the two grouped axes. The lost full products lie in endpoint strips containing $O(XL^{-K}+1)$ integers. For each integer $n$ the multiplicity times the absolute accumulated discrepancy is $\ll_\eta L\tau_6(n)(\tau(n-2)+L)$, using the **original recombined** modulus coefficients. Fixed divisor moments and Cauchy give an arbitrary log saving for $K$ large, uniformly in $t$. Likewise the set where the complementary divisor coefficient exceeds $L^C$ has size $\ll X L^{-J}$ for arbitrarily large fixed $J$ by choosing $C$ after $J$: sum its divisor majorant over the products with multiplicities, or bound it by $2L\tau_6(n)$ on each product. The same Cauchy argument discards this set. Normalize the remaining coefficient and use §2.1 with enough extra log savings to cover the cells, dyads, and all Fourier coefficients.

### 2.3 SW check on a rough axis

We record the check since unfiltered SW is not automatically inherited by every subfamily. For small progression modulus $b\le L^C$, every prime dividing $b$ is below $z_0$. A nonprincipal character modulo $b$ suffices. For the rough $\mu$ axis with an auxiliary coprimality condition $(m,d')=1$ the exact convolution is
$$
\mu(m)1_{P^-(m)\ge z_0}1_{(m,d')=1}
=\big(\mu*1_{\{k:\ p\mid k\Rightarrow p<z_0\ {\rm or}\ p\mid d'\}}\big)(m).
$$
The right hand side cancels the forbidden Euler factors. For the rough 1 axis use instead $\mathbf 1$ convolved with $\mu(k)$ on the same support. For the rough $\log$ axis use partial summation. For subproducts $k\le\sqrt N$ apply classical SW cancellation of $\mu(n)\chi(n)$, or the period bound for $\chi$ alone, to the other factor up to the relevant dyadic endpoints divided by $k$. The total reciprocal cost is $O(L\,\tau(d')^{O(1)})$ by Mertens. For $k>\sqrt N$, Rankin with $\sigma=1/\log z_0$ gives
$$
\sum_{k>\sqrt N\ {\rm on\ that\ support}}\frac1k
\ll N^{-\sigma/2}\prod_{p<z_0}(1-p^{-1+\sigma})^{-1}\prod_{p\mid d'}(1-p^{-1+\sigma})^{-1}
\ll e^{-\delta(\log L)^3}L^{O(1)}\tau(d')^{O(1)}.
$$
Indeed $p^\sigma\le e$ in the first product and each factor of the second is bounded. This absorbs all fixed log powers. The nonprincipal character estimate gives the reduced-class difference by orthogonality. The underlying Möbius SW bound is standard (also [Maynard II, Definition 3 and following sentence](https://arxiv.org/pdf/2006.07088v1#page=6)); its use is at length at least $\sqrt N$ and modulus a fixed log power. For larger $b$ the trivial progression bound $O(N/b+1+N/\varphi(b))$ suffices after increasing the split exponent. These are bounds at dyadic scale, uniform for clipped subintervals.

### 2.4 No medium axis

All restricted $\mu_B$ factors now have scales $<X^{2\delta}$. There can be at most two scales $>X^{1/3+\delta}$, and each such variable comes from $\mathbf 1$ or $\log$, with the rough cutoff $z_0$. At least one is required since the product is $\asymp X$.

* **One long variable.** Its length scale is $\gg X^{1-10\delta}$. At fixed remaining product $m\ll X^{10\delta}$ and modulus $d\le DD_0$, the discrepancy vanishes when $(m,d)>1$. Otherwise use Bonferroni on primes below $z_0$ for the long variable, as in [R4 §4a](../../round04/repository/adaptive-double-hit.md). Each selected squarefree subproduct $j$ coprime to $d$ gives equal main terms on the two sides and rounding error $O(1+\tau(d)/\varphi(d))$. If $(j,d)>1$ both sides vanish. With $k=\lceil C_A\log L\rceil$, $z_0^{k+1}=X^{o(1)}$ and the Bonferroni gap is smaller than any prescribed log power times the harmonic main scale upon enlarging $C_A$. The total rounding error is $O(X^{10\delta+3/5+o(1)})$, allowing all fixed divisor powers and logs. A log on the long variable is handled by partial summation.
* **Two long variables.** The remaining product has scale $M\ll X^{8\delta}$ with a divisor-bounded coefficient (normalize any small log factor), and the two long unrestricted factors run through their original full dyads with the cutoff $P^-\ge z_0$ and the full product interval. Apply [Maynard II v1, Proposition 5.2, p. 7](https://arxiv.org/pdf/2006.07088v1#page=7), **not** its well-factorable Type II estimate. The two rough restrictions are on the two large factors, as is also clear from [the proof applying Lemma 6.11 twice, pp. 14–15](https://arxiv.org/pdf/2006.07088v1#page=14). The proposition allows the additional $\log n_1$ on either long factor by relabelling. With $\epsilon=.001$, both long scales exceed $X^{3\epsilon}$, while the modulus dyads are bounded by $DD_0\le X^{.6}<(X/M)^{2/3-3\epsilon}$ for large $X$. The sum is absolute over moduli, so the bounded original $\lambda$ coefficients are harmless. Use the small-product coefficient on disjoint dyads, including the possible singleton 1. No coefficient on a long factor except the specified roughness and optional logarithm was inserted.

This proves (3). In particular no appeal to a prime theorem for **all** upper-support sign sequences is needed.

## 3. Main terms and pointwise ordering for both signs

Let $g(p)=1/(p-1)$ at odd primes and $V(z)=\prod_{2<p<z}(1-g(p))\sim S e^{-\gamma}/\log z$. Use a finite independent Bernoulli divisor model only to evaluate the signed **main term**: an odd prime is selected with probability $g(p)$. Independence is never assumed for the actual shifted primes.

Write $U_0,L_0$ for pointwise upper and lower sieve divisor sums on odd primes $<v$, with 1-bounded coefficients at depth $D_0$. They have respective model expectations at most $V(v)(F(s_0)+o(1))$ and at least $V(v)(f(s_0)+o(1))$, $s_0=(\delta/10)/\eta$, by [Wu, Lemma 3.1](https://doi.org/10.1017/S144678871800023X) as in [R2 §3](../../round02/repository/pascadi-upper.md). Here $F,f$ are the upper and lower linear sieve functions. Equivalently take the two main-term bounds by applying the pointwise weights to the finite product model with zero remainders. We need $F(s_0)-f(s_0)=o(\eta)$ as $\eta\downarrow0$ with $\delta$ fixed. This follows directly from the differential equations: for $s>3$, $G(s)=s(F-f)(s)$ satisfies $G'(s)=-G(s-1)/(s-1)$. It is nonnegative and decreasing for $s>3$, hence $G'(s)\le-G(s)/(s-1)$ for $s>4$. Thus $F(s)-f(s)=O(s^{-2})$, more than enough. Also $f\le1\le F$.

On the primes $v\le p<z$ use ordinary Rosser weights at depth $D'$: the coefficient of $d=p_1\cdots p_k$ with $p_1>\cdots>p_k$ is $\mu(d)$ when
$$
p_1\cdots p_{j-1}p_j^3<D'
$$
for every odd $j$ (upper sign $U_1$) or every even $j$ (lower sign $L_1$), and zero otherwise. Include $d=1$. These pointwise inequalities are [Motohashi, Lemma 8, (2.1.12)–(2.1.14), printed pp. 44–45](https://www.math.utoledo.edu/~codenth/Spring_13/3200/NT-books/Lectures_on_Sieve_Methods_and_Prime_Number_Theory-Motohashi.pdf#page=56) with $\beta=2$. Their supports have $d<D'$ in the uses below; when an index is unchecked the preceding cubic condition suffices, and for a single prime in the lower weight we have $z<D'$.

For bounded $s=\log D'/\log z\ge2$ put $w_*=\exp(\log D'/(\log\log D')^2)$. On $[w_*,z)$ rather than $[v,z)$, the expectations equal $(V(z)/V(w_*))(F(s)+o(1))$ and $(V(z)/V(w_*))(f(s)+o(1))$, by [Motohashi (3.1.10), (3.3.5) and the displayed estimate for $K_\nu$ before Thm. 9, printed pp. 60, 75, 78](https://www.math.utoledo.edu/~codenth/Spring_13/3200/NT-books/Lectures_on_Sieve_Methods_and_Prime_Number_Theory-Motohashi.pdf#page=90). The local assumptions follow from Mertens and $\sum_{p>2}\log p/(p(p-1))<\infty$. For large $X$, $w_*<v$. On the event of no selected prime in $[w_*,v)$ these sums reduce to $U_1,L_1$ respectively, and the event has probability $V(v)/V(w_*)$. On its complement the original upper sum is nonnegative and the original lower sum is nonpositive. Thus
$$
\mathbb E U_1\le\frac{V(z)}{V(v)}(F(s)+o(1)),\qquad
\mathbb E L_1\ge\frac{V(z)}{V(v)}(f(s)+o(1)).
$$
If $I_0,I_1$ are the respective actual survival indicators on the two prime ranges, then pointwise
$$
U_0U_1\ge I_0I_1,\qquad U_0L_1+L_0-U_0\le I_0 I_1.
$$
For the second inequality, $U_0L_1+L_0-U_0\le I_0-U_0(1-I_1)\le I_0 I_1$. This avoids multiplying two signed lower bounds. For $s>2$ fixed the lower large expectation is eventually positive, so $\mathbb E U_0\ge V(v)$ gives an overall lower expectation at least
$$
V(z)(f(s)+o(1))-V(v)(F(s_0)-f(s_0)+o(1)).
$$
The last relative cost is $O((\log z/\log v)s_0^{-2})+o(1)$, tending to zero by taking $X\to\infty$ and then $\eta\downarrow0$ at fixed $\delta$. For the upper product the factor $F(s_0)$ similarly tends to 1.

## 4. Application to the full rough total

Take $z=\lfloor X^a\rfloor+1$, $D'=D$ and $U_0U_1$ on $m=p-2$ for primes $X+2<p\le2X+2$. Every large tuple meets the upper support of §2 directly, with the extra cutoff $p_i<z$ imposed individually. Equation (3) evaluates the actual remainder, and §3 gives the main term at $s\to(3/5-50\delta)/a$. Taking $X\to\infty$, $\eta\downarrow0$, then $\delta\downarrow0$, one obtains $e^{-\gamma}F(24/7)/a$. Since $sF(s)=2e^\gamma$ on $1\le s\le3$ and $(sF(s))'=2e^\gamma\log(s-2)/(s-1)$ on $3<s<5$, this is (1). The extra small-prime level is absorbed within the margins, not included a second time in $s$.

## 5. Application to a marked prime and a negative sieve

Fix $l,u$ as in (2); take $\delta$ small enough that $3u<.6-50\delta$. Put
$$
z=\lfloor X^u\rfloor+1,\quad D'=D/(2 X^u),\quad s=\log D'/\log z.
$$
For every $q\in\mathcal Q$ apply the lower product in §3 on $h=(p-2)/q$ subject to $q\mid p-2$. The modulus is now $qd_0d$ with $d$ the large-prime part. The correction terms $L_0-U_0$ have no large unmarked prime, and the marked prime alone satisfies $q^3<D$.

**Why the changed parity fits the positive support.** Write the unmarked large primes of $d$ as $p_1>\cdots>p_k$. Sort $q$ into this list, placing ties deterministically. For the first index the largest prime cubed is at most $X^{3u}<D$. At any odd position $j\ge3$:

* If $q$ was inserted strictly earlier, the tested product is $q p_1\cdots p_{j-2} p_{j-1}^3<q D'$ by the even position $j-1$ of the lower weight.
* If $q$ is inserted at $j$, the tested product is $p_1\cdots p_{j-1}q^3\le p_{j-1}p_1\cdots p_{j-2}p_{j-1}^3<p_{j-1}D'$.
* If $q$ comes later, replace $q^3$ in the preceding comparison by $p_j^3\le p_{j-1}^3$.

Each bound is $\le X^uD'\le D/2$. Thus the combined list belongs to $\mathcal D^+(D)$ **even if the marked prime is not the largest**. Its coefficient is still the sign of the *unmarked* list times $\xi_q$, and remains a separated admissible weight by §2. Repetitions at $q=p_i$ are allowed, not silently discarded.

The event $d_0d\mid h$ is exactly $qd_0d\mid p-2$, even when $q\mid d$. Its main denominator is $\varphi(qd_0d)$ by (3). Replacing it by $\varphi(q)\varphi(d_0d)$ is exact except at $q\mid d$, where the relative correction to the factored inverse is $-1/q$. With the original 1-bounded coefficients, the aggregate cost is at most
$$
O\left(M_0\sum_{q\in\mathcal Q}\frac1{q\varphi(q)}\sum_{k\le X}\frac1{\varphi(k)}\right)=O(X^{1-l})=o(H).
$$
Apply the lower model bound of §3 with $s\to(.6-50\delta-u)/u>2$. Let $\eta\downarrow0$ and $\delta\downarrow0$ after the large-$X$ limit. The coefficient becomes
$$
\frac{e^{-\gamma}}u f((.6-u)/u)=b(u).
$$
For unit weights, $\sum_{q\in\mathcal Q}1/\varphi(q)\to\log(u/l)$ by prime harmonic measure. The roughness cutoff makes the selected $q$ unique. This proves (2) and its uniform nonnegative weighted version.
