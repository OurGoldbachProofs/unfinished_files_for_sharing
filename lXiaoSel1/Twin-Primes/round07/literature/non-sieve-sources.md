# R7 / Non-sieve source audit, a scalar tolerance and adaptive multiplicative tests

This worksheet records the support and precision checks relevant to the third-integer residual. It is not an exhaustive bibliography, priority search or verification of every cited preprint. Primary source statements are distinguished from applications below. Write \(L=\log X,\ S=2\prod_{p>2}(1-(p-1)^{-2}),\ M_0=X/L,\ H=SX/L^2,\ W_w(n)=1_{P^-(n)>w}/V(w)\), \(V(w)=\prod_{p\le w}(1-1/p)\), and \(\theta(n)=(\log n)1_{\mathbb P}(n)\).

## 1. The strongest multiplicative input tested and its exact price

[Hughes, 2612.15815v1, Theorems 3 and 7](https://arxiv.org/html/2612.15815v1#S1), at fixed coefficients \((\mathfrak a,\nu)=(1,-2)\), permits scale-dependent multiplicative tests on \(m=n-2\). Take \(w=\exp(L^{1/3})\) on the whole interval; it lies in the permitted range at both endpoints. Theorem 7 allows \(F\le d_C\) majorizing the test with a lower prime-harmonic exponent \(\delta\) as in (1.1). The error is
\[
 O_\eta\left(X L^{-1-\delta/2+\eta}
                   \exp\big(\sum_{p\le 2X+2} F(p)/p\big)\right).
\]
For \(F=1_{P^->X^l}\) with fixed \(l>0\) use \(C=1,\delta=0\). Its prime harmonic sum is bounded, giving \(O_{l,\eta}(X/L^{1-\eta})\) for every fixed small \(\eta>0\). Since F vanishes on all primes up to \(X^l\), a fixed positive \(\delta\) is impossible. Inflating F to admit one does not help: (1.1) then forces \(\exp(\sum F(p)/p)\gg L^\delta\). The \(\eta\) may not be sent to zero as a function of X. Proposition 4 also warns that fully unrestricted multiplicative tests can have larger errors; that proposition alone does not settle our restricted tests.

### One real signed gate

The [R6 one-sided parity gate](../../round06/lead/handoff.md) at \(a=.265=53/200\) needs \(D_a\le T_a/8\), where \(D_a,T_a\) sum the Liouville sign and the constant 1 respectively on \(m\in(X,2X], P^-(m)>X^a,\ m+2\) prime. Define
\[
 f(m)=1_{P^-(m)>X^a}\big(\lambda(m)-1/8\big).
\]
This is a **linear combination of two** admissible multiplicative tests, not a single normalized multiplicative function. An explicit sufficient signed bound is
\[
 \boxed{\ \liminf_{X\to\infty}
 \frac{\sum_{X<m\le2X} (\theta(m+2)-W_w(m+2)) f(m)}
      {S M_0} \ \le .342\ }.                                       \tag{1}
\]
Indeed only shells 1 to 3 occur. The [R3 last-prime calculation](../../round03/literature/liouville-short-divisor-barrier.md) applies at this fixed cutoff, with \(W_w\)-main term in \(S M_0\) units
\[
 -9/8+(7/8)c_2(a)-(9/8)c_3(a)<-.34203 .
\]
Here \(c_2=\log(147/53)<1.02015\). By [the positive c3 series](../../round05/repository/low-row-occupancy.md), with \(s=41/147,\ d=\log(147/106)>.32699\),
\[
 c_3\ge ds+(d+1/2)s^3/3+(d+7/12)s^5/5>.09748 .
\]
Both logarithm bounds follow by taking 16 terms of \(2\sum_{j\ge0} t^{2j+1}/(2j+1)\), \(t=(y-1)/(y+1)\) for \(\log y\), and bounding the positive remainder by \(2t^{33}/(33(1-t^2))\). Substitution gives an upper bound \(-.34203375\). The log-to-count correction is \(O(T_a)=O(H)=o(SM_0)\) by the pooled rough cap. Thus (1) would imply strictly negative \(D_a-T_a/8\) along unbounded scales. Hughes's error here is larger than the needed scale by a possible \(L^\eta\), **not** an asymptotic with a harmless tiny constant. This single scalar condition is open.

### Adaptive q selector via finite Fourier extraction

For the [R6 h-shell residual](../../round06/literature/third-integer-covariance.md) with \(a=.175\), restrict to a fixed q cell \((X^l,X^v]\), \(v<1/2\), and \(|\xi_q|\le C\) with \(C\ge1\). For sixth roots z,r define the completely multiplicative function on primes by
\[
 F_{z,r}(p)=\begin{cases}
 0&p\le X^l,\\ z\xi_p/C&X^l<p\le X^v,\\ r&p>X^v .
 \end{cases}
\]
All surviving m have \(\Omega(m)\le5\) since \(6l>1\). The exact Fourier combination
\[
 \frac C{36}\sum_{z^6=r^6=1} z^{-1}(r^{-1}+r^{-2})F_{z,r}(m)
\]
therefore selects **one occurrence** of a cell prime q, with weight \(\xi_q\), and one or two larger primes, retaining ties above the cutoff. On positive terms q is the least factor of m. The omission of two cell factors costs \(O(\sigma SM_0)\) across the finite partition of mesh \(\sigma\) by the losing-slope estimate in R6 for \(\theta\). For \(W_w\) the same bound follows by [the last-prime estimate](../../round03/literature/liouville-short-divisor-barrier.md) on each lost semiprime h: fixing q and the smaller prime of h costs a harmonic sum \(O(\sigma)+o(1)\), with arbitrary log savings in the final prime variable. Since \(v<1/2\), all prime slopes exceed \(X^v\). The broad \(\gamma=.4\) convention in R6 for \(v>.4\) makes no difference, since h is then necessarily prime in the retained population.

Thus even the secant selector depending on the observed true rows is accessible to Theorem 7 at its stated **insufficient** precision, by applying the theorem to only 36 tests per cell with the majorant \(1_{P^->X^l}\). The model main term is known by the same last-prime calculation. A sufficient improvement would bound the total signed comparison for this Fourier combination below the budgets of [R7](covariance-witness.md). Neither a uniform \(o(X/L)\) for arbitrary multiplicative functions nor independent sign bounds after every dyadic split are required.

## 2. OpenAI sources: why the third integer is different

The links below pin tree 0a7d702ba75db81ba09de7600adeefcd637588c1. The repository listing was used for discovery; only targeted sources were read.

* [Ordinary two-point correlations, introduction](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Ordinary-two-point-correlations-of-multiplicative-functions-September-24-2026/build/introduction.tex). Its quantitative affine theorem concerns **two Liouville labels** on fixed nonproportional affine forms, saving an unspecified positive log power; the implied constant can depend on the forms. It does not authorize a growing q uniformly or either a weighted prime or power-rough restriction. Hughes's stronger fixed-form Theorem 2 saves almost a full log on this different, unrestricted two-sign problem.
* [Prime Predecessors, weights](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Prime-Predecessors-with-an-Even-Number-of-Prime-Factors-September-17-2026/build/sections/04-weights.tex). The ordinary slots and the graph marks are different families. The latter require prime bands with logarithms in \([L^{.1},L^{.2}]\) and \([L^{.3},L^{.4}]\). Fixed-power rough inputs lack such divisors, and predecessor \(p-1\) is not \(p-2\).
* [Poisson--Dirichlet for prime predecessors, extraction](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-Poisson-Dirichlet-Law-for-Prime-Predecessors-September-24-2026/build/sections/07-extraction.tex). The interior statistic tests d fixed distinct prime slots in \(p-1\) with product of upper endpoints below \(X^{1-\epsilon}\), smooth compact cutoff and \(o(X/L)\) count error. It does not test a complete factorization or a boundary layer at the twin scale. Its disjoint marking arrays and mean-square removal are the precedent for [our normalization](../../round06/literature/third-integer-normalization.md); the new application separates the two sieve roots from the mark on \(qh-1\), and uses a Selberg majorant rather than a claimed law on genuine hits.
* [Weighted dilation graphs, Type II](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Weighted-Dilation-Graphs-Smooth-Shifted-Primes-and-Totient-Fibers-September-24-2026/build/sections/05-type-ii.tex). The relation is \(mn=2u+1\); u carries multiple bands below \(\exp(L^{.47})\). Their compulsory small factors are absent from the target rough m. [Joint Dickman, introduction](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-joint-Dickman-law-for-consecutive-integers-September-24-2026/build/sections/introduction.tex) treats consecutive integers in ordinary density at fixed largest-factor thresholds; it is not a shrinking window with a full primality requirement. [Large prime gaps](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Positive-lower-density-of-large-prime-gaps-September-25-2026/build/sections/01-introduction.tex) concerns gaps exceeding a fixed multiple of \(\log p_n\), not a prescribed small difference.
* [Artin primitive roots, coefficient criterion](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Primitive-roots-for-every-admissible-integer-base-October-4-2026/build/sections/08-type-ii.tex#L99-L123) is transferable precisely because it applies to a marked **different integer**, \(qh-1\), with completely erased weight \(F\) and flexible rough coefficients. [Our coefficient check](../../round06/literature/third-integer-covariance.md), [adaptive cuts](sharp-erased-fiber-tests.md), and [quantifier audit](quantifier-ledger.md) give the import and residual. No theorem about primitive roots or GRH was inserted.

## 3. Fixed shift versus average multiplier or additive-shift results

* [Bansemer--Breyer, *Shifted primes: further consequences*, pp. 45–47, Theorem 5.3](https://zenodo.org/records/24986379) (author PDF MD5 68a4dd097745042e41bff07dce0b27f5). Part (c) gives a mean cofactor comparison on \(d\le x\exp(-L^\theta)\) for a common prime prescription and the permitted cofactor weights, **assuming** the unproved T1* hypothesis. Even granting the comparison, its error contains \(L^{-\theta+\epsilon}\sum_{d\in\mathcal D}\pi(x)/\varphi(d)\), \(\theta\le1/2\). For prime d in a fixed exponent band this allows size \(X/L^{3/2-\epsilon}\) unweighted versus \(H\asymp X/L^2\). Part (d)'s constant prescription still assumes T1. Theorem 1.8 averages over particular subpower multipliers; its even-shift counterpart is cited in that paper as Main Corollary 7.2. It does not allow all our prime q or fixed unit multiplier. This is a Zenodo/aiXiv manuscript, not a verified arXiv paper at the same numerical aiXiv identifier.
* [Li, 2611.29075v2, Theorem 1.1(III)](https://arxiv.org/html/2611.29075v2#S1.SS2) advertises fixed-residue bilinear modulus weights \(Q_1=X^u,Q_2=X^v\) at \(u<1/3,v<1/5,u+v<473/896\) with slack. For example \(u=.332,v=.175\) meets the constraints, but only divisibility of \(p-2\) by the marked product is imposed; the remaining quotient need not be prime or a specified exact factor count.
* [Matomäki--Radziwiłł--Tao, 1707.01315](https://arxiv.org/abs/1707.01315) treat almost all additive shifts in a range of length at least \(X^{8/33+\epsilon}\); the particular shift 2 may be exceptional. [Short-interval Gowers estimate, 2610.03707](https://arxiv.org/abs/2610.03707) concerns the von Mangoldt function minus a Siegel-corrected model on intervals of length at least \(X^{5/8+\epsilon}\). The forms \(h,qh+2\) have parallel linear parts for fixed q, so direct generalized von Neumann counting for finite-complexity systems does not supply the required same-variable correlation. Letting q vary makes the relation bilinear, not an affine-linear progression.

These comparisons identify a missing statistic; they do not rule out all methods using the same sources.
