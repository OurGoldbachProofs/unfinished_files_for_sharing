# Which factor boxes detect the comparison, and which prime estimates reach them?

12 December 2026, spectral. Companion to the independently frozen [maximal estimate](three-prime-direct.md) for batch 30. In the notation of [the switched model](switched-wall.md) and [its variable-cap extension](variable-cap-wall.md), both a three-prime test with positive change and a two-factor test with negative change distinguish these examples from the true primes **outside** the exceptional set of the maximal estimate. I found no deduction of an arbitrary logarithmic saving at every prescribed target in either box. Sections 1–2 give the signs, normalizations and exact quantifier of what does follow. Sections 3–4 test the obstacles to replacing the exceptional-set argument.

## 1. Positive change for three primes

Write $N=2x$, $L=\log x$, $I=(x/2,x]$, $J=[x,3x/2)$, $\Pi=x/(2L)$, $\nu=.14868$, $T=x^{.500001}$ and $X_0=x/(2T)$. Let $b_n$ be the dense model and $a_n^*$ either original dense construction, with the additional $\mathcal G$ class allowed in the second. In the first construction the increment on $\mathcal F$ is a positive constant times $b_n$ uniformly in the cells for large $x$. The second also has an increment bounded below by a fixed positive multiple of $b_n$ on $\mathcal F$, by the positive limiting numerator and bounded denominator for $\omega_J$ in §5 of that note. All increments on either quintuple class are nonnegative and at most $2.44b_n$.

Use the open logarithmic box
\[
 (.149,.14901)\ \times\ (.150,.15001)\ \times\ (.20120,.20121)
\]
for three primes $r,s,t$, and sum over $q=rst$ coprime to $N$. The disjoint intervals give unique labels. All three factors are below $T$ and $q>2T$ for large $x$. A compensator has one prime above $T$ and the product of all others below $X_0$. Hence $q$ cannot divide any compensator, including those of the $\mathcal G$ construction. No prime or triple in $I$ is divisible by $q$. The only modifications seen are additions on quintuples.

For a fixed $q$, complete it by two distinct primes, each at least $x^{.21}$. If $\sigma=\log_x(x/q)$, then $\sigma\in[.49977,.4998]$ and each complementary prime is at most $x^{.2898}$. Their product is $\le x/q<X_0$. Each cross pair has exponent at most $.20121+.2898=.49101$, and the original three pairs are smaller still. Thus all these rows are in $\mathcal F$. The fixed-divisor argument of [prime-free-wall §3](prime-free-wall.md) on just these two remaining primes gives mass
\[
 \frac{x}{2qL}\left(\frac1{\sigma}\log\frac{\sigma-.21}{.21}+o(1)\right).
\]
Here $q$ has three fixed prime factors above the model sieve cutoff. The last-prime progression estimate is uniform since the last variable has length scale at least $x^{.21}$ and the model moduli are $x^{o(1)}$. The other prime contributes its harmonic integral, with moving endpoints bounded away from zero. The factor $1/2!$ removes the two orders. Equality of the two primes costs $O((x/q)^{1/2}L)$, negligible uniformly, and both exceed all three fixed factors. The bracket is bounded below by a positive constant.

Therefore, with $T_3^{\rm box}=\sum_q1/q$ over these products,
\[
 \sum_q\sum_{\substack{n\in I\\q\mid n}}(a_n^*-b_n)\gg \Pi T_3^{\rm box}.
\]
The reciprocal mass tends to the product of the three log ratios of the interval endpoints by Mertens' theorem. Removing primes dividing $N$ has negligible harmonic cost. In the dyadic variant $r\sim x^{.149}$, $s\sim x^{.150}$, $t\sim2x^{.201001}$, with $u\sim V$ meaning $V<u\le2V$, one has $2T<q\le16T$, and the same argument applies. In particular the complementary pair product is still below $X_0$ and the cross pairs still have a fixed margin. The reciprocal mass is then $\asymp L^{-3}$, giving a change $\gg x/L^4$.

This is an additive comparison. The model main term of the first test is asymptotic to $xT_3^{\rm box}/(2S(N))$, so the above scale relative to the main term is $S(N)/L$. A fixed multiplicative upper bound larger than one does not exclude an excess of this scale.

## 2. Negative change for a pair of unrestricted integers

Take open exponent ranges $u\in(.225,.22501)$, $v\in(.27520,.27521)$ for **integers** $r,d$ and $q=rd$ prime to $N$. Count all factorizations in those ranges. Each factor is less than $x^{2\nu}$, so any composite factor contains a prime below $x^\nu$ and the modification then vanishes pointwise. On the changed support both factors are prime and uniquely labeled. The same principle allows arbitrary integer factors in the three-prime box in §1.

For two such primes, $q>2T$ and all compensators are excluded by the same size argument. Put $\sigma=1-u-v$ and $m=n/q$. Every prime $m$ making $n\in I$ gives a removed $\mathcal C$ triple, since $x^\nu<m\le x/q<X_0$, and $m$ exceeds both fixed factors. Its $b$ mass is $(1+o(1))x/(2qL\sigma)$ by the one-prime version of the fixed-divisor calculation, valid also here because $\sigma$ stays near $.5$. The class $\mathcal F$ is impossible as $q$ is already a large pair. The class $\mathcal G$ can occur. Its **positive** increment is at most
\[
            (2.44 F_3(\sigma)/6+o(1))\,x/(2qL),
\]
by forgetting all upper restrictions on the remaining three primes. The factor $1/6$ concerns just the residual factors. The ratio to the removed mass is at most
\[
 2.44\,\sigma F_3(\sigma)/6+o(1)
 \le \frac{2.44(1/2)(1/2-3\nu)^2}{12\nu^3}+o(1)
 <.091
\]
for large enough $x$. The triangle area bounds $F_3(\sigma)\le(\sigma-3\nu)^2/(2\nu^3)$. Thus both models give
\[
 \sum_{\substack{r,d\ {\rm in\ the\ box}\\(rd,N)=1}}
       \sum_{\substack{n\in I\\ rd\mid n}}(a_n^*-b_n)
 \le-(.909+o(1))\,\Pi\iint_{\rm box}\frac{du\,dv}{uv(1-u-v)} .
\]
This also holds with $r,d$ restricted to primes. The two-integer version relaxes the arithmetic mask at the cost of a larger main term. Its reciprocal sum is of size $L^2$ before the coprimality restriction, whereas the change still has size $x/L$. Consequently an estimate relative to the unrestricted integer mass must save more than the three logarithms separating the scales.

For either test the model main term for a coprime modulus is $|I|/(\varphi(q)S(N))$ up to the summed error of [switched-wall §4](switched-wall.md). The multiplicities in the integer version are at most $\tau(q)$, or $\tau(q)^2$ in the three-factor variant. For actual weights $1_{\mathbb P}(N-n)\log(N-n)/S(N)$ the discrepancy is the progression discrepancy of [the maximal bound](three-prime-direct.md) divided by $S(N)\ge1$. Choose the saving exponent larger than four. It follows that both open-box tests separate the actual data from the indicated examples outside $O(X^{.00046}\log^C X)$ targets in $[2X,4X]$. For the first dyadic test the corresponding bound is $O(X^{.000002}\log^C X)$. The construction need only satisfy the quoted model estimates. Its other properties do not imply that the real sequence is a model of this particular form.

## 3. Checks on moving-residue sources

The following is a bounded check of concrete applications. The facts used to prove the exceptional-set theorem are independent of these preprints.

* [Runbo Li, arXiv:2611.29075v2, Theorem 1.1 and Corollary 1.2, pp. 2–3](https://arxiv.org/pdf/2611.29075v2#page=2), PDF SHA-256 5fbfe6a61b67dbf3e6af909aa8add2671dfab36d76385a6f8d72971c0b168ac1. Part III has $\theta_1<1/3,\theta_2<1/5,\theta_1+\theta_2<473/896$, allowing the grouping $(.150+.161,.19)$ with room for a neighborhood. Part IV has $\theta_2<1/4,6\theta_1+\theta_2<2$, allowing the two factors $(.27521,.22501)$. Indicator weights fit in each case. The residue is a fixed nonzero integer and the implied constants depend on it. The same issue occurs in the bilinear estimate Theorem 1.3. At p. 10, dropping the extra reciprocity phase in §6.1 uses smallness at bounded $a$. For $a\asymp x$ its argument may be of order one. In addition, an estimate with uniform spectral dependence would be required. Changing the representative separately for each modulus does not preserve a common residue. The explicit trilinear regions in (64) and (96) fail even the size test since $\theta_1+\theta_2+8\theta_3\ge .5+7(.1486)>1.5$.
* [Maynard I, arXiv:2006.06572v2, Theorem 1.1, p. 3](https://arxiv.org/pdf/2006.06572v2#page=3) has constants depending on $a$. Also the condition $12u+7v<4$ with $u+v>.5$ forces $u<.1$, while $u=0$ cannot satisfy $u+2v<1$. In Maynard III, Theorems 1.1–1.2, [Oxford PDF p. 3](https://ora.ox.ac.uk/objects/uuid%3Ada3b7279-d413-4ab1-962e-afa5d67507c2/files/s6w924c97m#page=3), the residue order of quantifiers is sufficient. The first result has a weaker error and calls for a factor near or below exponent $.1$. The second needs two slots of exponents below $.05,.10$ and their combined available size is needed to reach the target. Both slots would be empty here.
* [Polymath, arXiv:1402.0811v3, Theorems 2.4, 2.8, pp. 9–11](https://arxiv.org/pdf/1402.0811v3#page=9) allows the common moving class by the CRT. Its dense divisibility requirement at $600\varpi+180\delta<7$ already fails at the first split below the smallest prime. In [equation (5.36), p. 53](https://arxiv.org/pdf/1402.0811v3#page=53) the Type II term $Q^6R^{5/2}/(M^2N_1)$ at $M,N_1\asymp x^{1/2}, QR\ge x^{1/2}$ costs at least $x^{3(.1486)+.5(.1486)-.25}=x^{.2701}$ for the smallest nonempty $Q$ here. The empty choice makes the diagonal $R/M$ too large. This tests the actual bound, without ruling out new cancellation. [Stadlmann, arXiv:2309.00425v3, Theorem 1](https://arxiv.org/pdf/2309.00425v3#page=1) supplies a small smoothness parameter and does not give the requested exponent $.1486$ or larger for the prime factors. For the seven equal factors discussed below, [Wei–Xue–Zhang, arXiv:1512.01470v1, Theorems 1–2](https://arxiv.org/pdf/1512.01470v1#page=2) imposes $(d,P(x^{1/1168}))>x^{1/8-4/1168}$, whereas the gcd is one in this box.
* [Pascadi, arXiv:2611.34917v1, Theorem 5.2 p. 48](https://arxiv.org/pdf/2611.34917v1#page=48), local text, is a convolution estimate with $|a|\le x/12$. Even allowing a constant-factor dilation, the last term in (5.1) for $|a|\asymp x$ is $\asymp x^{1/2}/N_1$, before the extra negative power, where $N_1$ is the shorter factor. [Pascadi, arXiv:2505.00653v2, Theorem 1.3](https://arxiv.org/pdf/2505.00653v2#page=2) states dependence on $a$ and uses triply well-factorable or specific sieve weights.
* [Lichtman, arXiv:2309.08522v1, Theorem 1.7 (1.7)](https://arxiv.org/pdf/2309.08522v1#page=4) permits the shift, with level below $x^{153/256}$ and **triply** well-factorable weights. Split off a slot $x^{.14}$, forcing its divisor to be one on these prime patterns. The rest then has size below $x^{.458}$, impossible. The same argument shows why arbitrary linear combinations of such weights do not recover these patterns. [Zheng, arXiv:2512.22798v1, Theorem 1.1](https://arxiv.org/pdf/2512.22798v1#page=2) has two different shifts, a polylogarithmic first shift and a well-factorable first modulus. It does not give a common shift $N$ on the desired two groups.
* [Assing–Blomer–Li, arXiv:2005.13915v1, Theorem 2.1 pp. 3–4](https://arxiv.org/pdf/2005.13915v1#page=3), PDF SHA-256 a7a0a12d7c53f69bf267384c1d72a9078f5bdf0c4f3e5d451743f5964af1a357, permits $a_1=N,a_2=1$ with room above half. Its signed modulus sum is unweighted apart from stated coprimalities, a cutoff and a small congruence. It does not count the multiplicities of $rd$ with both factors restricted. For the unweighted interval of divisors above $T$ there is a structural cancellation on the model. For a fixed $n$ each such divisor pairs with a complementary divisor $<x/T<T$. For any interval of large divisors this becomes one interval condition on $n$ for each small complementary divisor. The summed maximal estimate of the model therefore annihilates that statistic to arbitrary logarithmic accuracy if all divisors are included. This last observation is for the unrestricted divisor count, with no inference about additional congruence or coprimality masks.
* [Karalis–Cleveland, *One residue class*, v2, Theorem 1.6(b) and (4.11)](https://zenodo.org/records/24891561/files/One-residue-class-for-almost-all-moduli.pdf#page=28), local text. Under their zero-free hypothesis the marked-variable argument does reach the moving target, including the interior interval $J$ via Corollary 2.6 and Remark 4.6 as used in (4.11). Its relative error $L^{-1/2+\epsilon}$ multiplies the reciprocal totient sum of the actual subset. Sparsity thus reduces both the allowance and the model increment by the same harmonic factor. For bounded singular series the required relative error is $o(1/L)$. The unmarked quotients in §1.5 account for the stated loss. In particular our added and removed rows have no small marking prime at all. Cauchy on the subset bound alone has no access to a smaller error on these rows.

## 4. A uniform seven-factor obstruction to one grouping argument

For comparison with [direct-box §2](direct-box.md), the four strict inequalities used there take, at the level of exponents, the form
\[
    u<p,\qquad 2p+v+2w<1,\qquad
    p+u+5v+2w<57/32,\qquad 2p+u+4v+3w<2 .
\]
Here $u,v,w$ group the modulus factors into three slots, $u+v+w=\theta>.5$, and $p$ is a partial product exponent in the decomposed prime variable. For **every** three-prime modulus pattern with each prime exponent at least $.1486$, no grouping works for seven factors all within $.0008$ of $1/7$.

* A singleton forces $u=0$. Then the second inequality gives $v>2p+2\theta-1>2p$ and the fourth gives $v<2-2p-3\theta<.5-2p$, incompatible for $p>1/8$.
* A pair has $p<.2972$, so at least two modulus factors remain outside $u$. If $w>0$, then $v+2w\ge3(.1486)$ and $2p+v+2w>1$. Otherwise $v\ge2(.1486)$ and $p+\theta+4v>57/32$.
* For three factors $1-2p\le1-2(3/7-.0024)<.1486$. The second condition forces $v=w=0$, contradicting $u<p$. Four or more already have $2p>1$.

In the two-integer box of §2, $(u,v,w)=(.2752,.225,0)$ satisfies all four inequalities with room at $p=2/7$ and $1/3$. This changes the bad patterns, while leaving a further obstacle. For any two nontrivial modulus exponents with sum $\theta>.5$, take them as two indivisible slots. Covering $p=1/4$ requires the smaller factor in $u$ and the larger in $v$. Indeed $u=0$ fails the second inequality, and placing the larger in $w$ also fails it. Hence $v<(57/32-1/4-\theta)/4<.257813$ and the smaller factor exceeds $.24218$. Then $p=1/5$ forces $u=0$, which was excluded for $p>1/8$ above. For $p=2/5$, $v+2w<.2$ is impossible unless both are zero, again contradicting $u<p$. Thus this method cannot cover both four and five equal factors with the same two-slot modulus. This is a limitation of that grouping test alone. No unconditional all-target bound follows from the computations here.
