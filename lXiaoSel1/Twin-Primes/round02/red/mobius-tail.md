# R2 red: paying specified portions of the large-divisor Möbius discrepancy

**Status:** paper draft for independent review. Target \(m\in(X,2X]\) prime and \(m+2\) prime. The discrepancy reductions here are not a twin-prime proof or a priority claim. No new distribution theorem is asserted. The gain is an explicit application of known distribution results to a specified signed support; an arbitrary subset of a factorable support cannot be substituted. All logarithms are natural.

## 1. Exact interface and center

Write \(L=\log X\), \(D=X^{1/2}/L^B\) for a fixed \(B\) large enough for Bombieri–Vinogradov with exponent 6 at both endpoints. Set
\[
 P_X=\pi(2X+2)-\pi(X+2),\qquad
 E(k)=\pi(2X+2;k,2)-\pi(X+2;k,2)-P_X/\phi(k)
\]
for odd \(k\). Let \(S=2\prod_{\ell>2,\ \ell\ {\rm prime}}(1-(\ell-1)^{-2})\). With \(A(m)=1_{\mathbb P}(m+2)\), define
\[
 \mathcal R(\mathcal K)
 =\sum_{\substack{D<k\le2X\\k\ {\rm odd}\\k\in\mathcal K}}
      \mu(k)\log(k/D)E(k).
\]
For \(m>1\), \(\Lambda(m)=\sum_{k\mid m}\mu(k)\log(D/k)\). This identity includes prime powers and has no squarefree exception. A hit has odd \(m\). Thus
\[
 \sum_{X<m\le2X} A(m)\Lambda(m)
 =S P_X-\mathcal R(\mathbb N)+O(X/L^5).
 \tag{1}
\]
Indeed, after subtracting the center at every odd modulus, the part \(k\le D\) of the discrepancy costs \(O(X/L^5)\) by ordinary [Bombieri–Vinogradov, e.g. Maynard I (1.2)](https://arxiv.org/pdf/2006.06572#page=2), since \(|\log(D/k)|\le L\). For the whole deterministic center use
\[
 F(s)=\sum_{k\ {\rm odd}}\frac{\mu(k)}{\phi(k)k^s}
 =\frac{G(s)}{\zeta(1+s)},\quad
 G(s)=\frac1{1-2^{-1-s}}\prod_{\ell>2}
 \frac{1-\ell^{-s}/(\ell-1)}{1-\ell^{-1-s}}.
\]
The coefficients \(g(v)\) of \(G\) satisfy \(\sum |g(v)|v^{1/4}<\infty\): at an odd prime, the first nonconstant coefficient is \(-1/(\ell(\ell-1))\) and subsequent ones gain powers of \(1/\ell\). The classical quantitative PNT in Möbius form and partial summation give, for every fixed \(N\),
\[
 \sum_{n\le y}\frac{\mu(n)}n=O_N((\log y)^{-N}),\qquad
 \sum_{n\le y}\frac{\mu(n)\log n}n=-1+O_N((\log y)^{-N}).
\]
Convolving with \(g(v)\), separating \(v>\sqrt y\) by absolute bounds, gives the analogous statements for odd \(\mu(k)/\phi(k)\) with limits \(0,-G(0)=-S\). It follows that the center over \(k\le 2X\) is \(P_X(S+O_N(L^{-N}))\). **We keep this one global center throughout.** No claim is made that the center on any restricted support below vanishes.

Prime powers with exponent at least 2 contribute \(O(\sqrt X L^2)\). Thus an upper bound \(\mathcal R(\mathbb N)\le(S-\eta)X/L\) for fixed \(\eta>0\) on unbounded \(X\) would imply \(\gg_\eta X/L^2\) twins on those scales. Conversely a fixed positive proportion of this scale of twins implies a one-sided gap of that form. The total tail inequality is therefore a reformulation of a **quantitative** target. Merely writing it down would not be parent progress.

## 2. Parts which can be removed from the discrepancy

For \(k>1\) let \(p_1\ge p_2\ge\cdots\) be its prime factors counted with multiplicity and define 
\[
 J_j(k)=\max_i p_1\cdots p_{i-1}p_i^{\,j}.
\]
Consider the three exact sets
\[
 \mathcal G_2=\{k\le X^{.56}:J_2(k)\le X^{.568}\},\qquad
 \mathcal G_3=\{k\le X^{.60}:J_3(k)\le X^{.62}\},\qquad
 \mathcal M=\{k=q_1q_2:q_1\le X^{.05},\ q_2\le X^{.47}\}.
\]
All sums still require \(D<k\le2X\), odd. We claim
\[
 \boxed{\mathcal R(\mathcal G_2\cup\mathcal G_3\cup\mathcal M)
           \ll_N X/L^N\qquad (N>0\ \text{fixed}).} \tag{2}
\]
In particular \(\mathcal G_3\) contains all \(k\le X^{.60}\) with largest prime factor at most \(X^{.01}\), since \(J_3(k)\le k(P^+(k))^2\). There are also many permitted patterns with larger factors, not all. For example, three prime factors of logarithmic sizes near .18 satisfy the triple condition at size .54; two near .27 satisfy the double condition but violate the triple one. The window \(k>X^{.51}\) is genuinely represented.

**Black boxes.** For any 1-bounded-convolution well-factorable weight of level \(Q_2=X^{.570}\), use [Bombieri–Friedlander–Iwaniec, Thm 10, in the form Maynard II, Definition 1 and Theorem A](https://arxiv.org/pdf/2006.07088#page=2), with \(.570<4/7\). For any triply-well-factorable weight of level \(Q_3=X^{.623}\), use [Pascadi, Definition 1.1, Theorem 1.3(i)](https://arxiv.org/pdf/2505.00653#page=2), with \(.623<5/8\). Both give \(\sum_{k\ {\rm odd}}\lambda_k E(k)\ll_A X/L^A\) for each fixed \(A\), by differencing at the two endpoints with fixed residue 2. Here \(j\)-fold well-factorable means **for each** real factorization \(Q_j=\prod_{\ell=1}^j Q_\ell'\) into factors at least 1, a fixed coefficient sequence can be written as the Dirichlet convolution of \(j\) sequences each bounded by 1 and supported up to \(Q_\ell'\). Complex coefficients can also be treated by real and imaginary parts of each factor in the underlying estimates; we use the usual complex formulation.

For \(\mathcal M\), [Maynard I, Thm 1.1](https://arxiv.org/pdf/2006.06572#page=3) gives an absolute discrepancy bound, since
\[
 .05+2(.47)=.99<1,\quad 12(.05)+7(.47)=3.89<4,\quad
 20(.05)+19(.47)=9.93<10.
\]
One can take the theorem's \(\epsilon=10^{-5}\). Every such odd \(k\) is counted at least once by its double sum. Any subset of \(\mathcal M\) is allowed, at a cost \(O(L)\) for the log weight. This flexibility applies to the absolute Maynard bound, **not** to the other two black boxes.

## 3. Proof of the factorable part of (2)

We prove the desired bound separately for \(\mathcal G_2,\mathcal G_3\) and their intersection. In the intersection use \(j=2\), enforce both families of inequalities, and keep the smaller size cap. Write \((\sigma,\tau)=(.56,.568)\) or \((.60,.62)\) according to the chosen \(j\). Fix target saving \(N\). The small numerical constants below are for slack, not optimization.

### A. Removing the oversized tiny-prime part

Put \(h=\rho=.001,\ H=M\log L,\ Y=X^{1/H}\) where \(M\) is a sufficiently large **constant** depending on \(N\), e.g. \(hM>N+20\). Let \(s\) be the full \(Y\)-smooth part of \(k\) (1 permitted). Discard \(s>X^h\). Indeed for \(k\le 2X\), \(|E(k)|\ll X/k\) by the trivial progression count and \(k/\phi(k)\ll\log\log(3k)\). For \(\xi=1/\log Y\), Rankin's bound gives
\[
 \sum_{\substack{s>X^h\\P^+(s)\le Y}}\frac1s
 \le e^{-hH}\prod_{\ell\le Y}(1-\ell^{-1+\xi})^{-1}
 \ll e^{-hH}\log Y,
\]
where the Euler product runs over primes. For the last bound compare with Mertens' product using \(\sum_{\ell\le Y}(\ell^\xi-1)/\ell\ll \xi\sum_{\ell\le Y}(\log\ell)/\ell\ll1\) and bounded higher powers, for \(X\) large. Summing the other factors reciprocally costs \(O(L)\) and the log weight costs \(O(L)\). The discarded part is \(O(X L^3 e^{-hH})\). The Möbius factor of \(s\) is kept as a **single bounded coefficient** for \(s\le X^h\).

### B. Patterns and finite inequalities

For primes \(p>Y\) divide the exponents \(v=\log p/L\) into disjoint intervals with endpoints in ratio \(1+\rho\), from \(1/H\) to 1, splitting additionally at \(h\). Use right-closed intervals with the left endpoint excluded. The number of bins is \(O_\rho(1+\log H)\). A pattern specifies the multiplicity \(m_b\) of each bin, with at most \(.60H\) factors altogether. The number of patterns is at most 
\[
 (2+H)^{O_\rho(1+\log H)}=\exp(O_\rho((1+\log H)^2))=L^{o(1)}.
\]
Retain only patterns admitting some product of the required size and prefix inequalities with \(s\le X^h\). Equivalently one may keep a superset satisfying the corresponding lower-endpoint tests; no actual search for the products is needed.

* For **macro** factors \(p>X^h\) use labelled prime slots in decreasing order of bin, imposing strict decreasing order within bins. There are \(R\le600\) macro slots, a fixed bound. Enforce all prefix inequalities on these slots. Repetitions here give zero as required by \(\mu\).
* For **middle** factors \(Y<p\le X^h\) order the bins but do not sort inside a bin. Use \(m_b\) labelled slots and divide by \(m_b!\). Prefix tests on all these factors and on \(s\) are automatic for products at most \(X^\sigma\): \(p_1\cdots p_{i-1}p_i^j\le k p_i^{j-1}\le X^{\sigma+(j-1)h}\le X^\tau\). This holds for both families in the intersection.
* Each prime slot contributes a minus sign. On squarefree middle parts, summing the permutations cancels the factorials exactly. A repeated middle prime gives, in place of zero, coefficient magnitude at most 1 before the log weight, by the factorial normalization. Such products contribute at most \(O(XL^2\sum_{p>Y}p^{-2})=O(XL^2/(Y-1))\), smaller than any required log saving. This estimate is made for the **unseparated** exact indicators before applying any Fourier approximation. Macro, middle and \(s\) have disjoint prime supports.

The remaining sharp conditions are \(D<k\le X^\sigma\), the order constraints on the macro slots, and at most two prefix inequalities per macro slot. Their total count is bounded independently of \(X\); no inequality per middle slot is needed.

### C. Separating sharp cutoffs at a controlled total cost

Each sharp constraint can be expressed as \(z>1\) with \(z\) a constant times a monomial in the slot variables (allow negative exponents). For integer product \(n\le T\), use \(z=(\lfloor T\rfloor+1/2)/n\), and a reciprocal for \(n>T\). For strict prime ordering \(p>q\), use \(z=(1-1/(2X))p/q\), since all slots are at most \(X\). Thus for sufficiently large \(X\), \(X^{-5}\le z\le X^5\) and \(|\log z|\gg X^{-5}\) on the boxes below. For example a prefix product is at most the product of all slots times \(X^2\), and all boxes have full product \(<X\) by the exponent bounds in part D. With \(c=1/L\), truncated Perron yields
\[
 1_{z>1}=\frac{1}{2\pi}\int_{-X^{20}}^{X^{20}}
          \frac{z^{c+it}}{c+it}\,dt+O(X^{-14}).
\]
Every integrand splits into one factor per slot. The sum of absolute coefficient masses of this integral is \(O(L)\) after normalizing each slot to modulus at most 1: the positive real powers contribute a bounded factor since the sum of all slot exponents is bounded and monomial exponents are bounded. This remains true with the fixed number of constraints, with larger constants. The product of the finitely many truncated approximations differs from the exact indicator by \(O(X^{-14})\) pointwise, because each truncated approximation is itself \(O(1)\) at the admissible separation from the jump. There are \(O(X)\) effective tuples per pattern after the middle factorials, up to the fixed factor \(600!\), by unique factorization, and \(|E(k)|\ll X\). Hence their total truncation error is negligible even after summing all patterns.

Finally expand \(\log(k/D)\) as \(-\log D+\log s+\sum\log p_i\). Each summand is a scalar of size at most \(L\) times a bounded one-slot weight. There are \(O(H+1)\) terms. The total normalization and integral cost over all patterns and choices is \(L^{O(1)}\), with the exponent allowed to depend on the fixed parameters. This is precisely where separating the growing number of middle slots **without** an order constraint on each one matters.

### D. Every resulting box is actually factorable

The upper endpoints of macro slots, in logarithmic base \(X\) units and descending order, are \(w_i\). Since each upper endpoint is at most \(1+\rho\) times its lower endpoint, every retained pattern satisfies
\[
 \sum_{\ell<i} w_\ell+jw_i\le (1+\rho)\tau<\log_X Q_j,\qquad
 \sum_{\text{all prime slots}} w_\ell\le(1+\rho)\sigma.
\]
For the remaining single \(s\) slot use cap \(h\), even though it need not be smaller than the middle slots. In particular the full product is at most \(X^{(1+\rho)\sigma+h}<X\).

Take any factorization \(Q_j=\prod_{\ell=1}^j Q'_\ell\). Treat \(\log_X Q'_\ell\) as capacities. Place macro slots in descending order, each in any group with sufficient remaining capacity. If no group takes slot \(i\), the remaining sum is \(<jw_i\), contradicting the prefix bound. Place middle slots in any order and \(s\) last. Throughout this phase the remaining sum before each placement is at least \(\log_X Q_j-(1+\rho)\sigma>jh\), while every slot has size at most \(h\). Thus all placements are possible, including zero-capacity groups (empty convolution is mass 1 at 1).

Group the separated one-slot sequences by this placement. For a fixed integer output of one group, its \(s\) value, when present, is unique and its prime multiset is unique. The only multiplicities are assignments to labelled slots. Before normalization each grouped coefficient is bounded by \(R_\ell!\prod_b m_{b,\ell}!\), where \(R_\ell\) counts its macro slots and \(m_{b,\ell}\) its middle slots in bin \(b\). The product of these bounds over groups is at most \(600!\prod_b m_b!\). Therefore the **same original sequence** divided by \(600!\prod_b m_b!\) in raw slot notation is \(j\)-fold well-factorable: divide each group by its own bound, then multiply one group by the remaining scalar at most 1. The sequence does not depend on the placement. The middle factorials are already present in the desired weight; the extra cost \(600!\) is independent of \(X\). The log-slot choice and Perron twists do not alter this counting argument.

Applying the black box with a sufficiently large fixed saving \(A\) absorbs all powers of \(L\) above. This proves the estimate for both supports and their intersection. Inclusion–exclusion, followed by Maynard on \(\mathcal M\setminus(\mathcal G_2\cup\mathcal G_3)\), proves (2). The allowed supports have been constructed explicitly, not inferred from the existence of a convenient factorization of an individual modulus.

## 4. Exact unpaid input, and why this is not yet a solution

Let \(\mathcal B=\mathbb N\setminus(\mathcal G_2\cup\mathcal G_3\cup\mathcal M)\). Equations (1)–(2) leave only \(\mathcal R(\mathcal B)\). This includes **every** \(k>X^{.60}\) and, for example, prime \(k>X^{.47}\) above \(D\). For a localized target define
\[
 R_K=\sum_{K<k\le 2K,\ k\in\mathcal B,\ D<k\le2X,\ 2\nmid k}
 \mu(k)\log(k/D)
 \left(\sum_{X<kd\le 2X}1_{\mathbb P}(kd+2)-\frac{P_X}{\phi(k)}\right)
\]
for dyadic \(K=2^j\). A sufficient **strictly local** hypothesis, not claimed here, is \(R_K\le cX/L^2\) simultaneously for these blocks on an unbounded sequence of \(X\), with \(0<c<S\log 2\). There are at most \(L/\log 2+O(1)\) blocks; this deliberately loose count preserves a fixed gap. Unlike a total signed inequality, the block upper bounds are stronger and do not permit compensation between blocks. Other nonuniform budgets with controlled total are possible. In particular \(k>X^{.60}\) forces \(d<2X^{.40}\); this is a varying cofactor problem, not one fixed shift. The individual \(d=1\) piece of the raw sum contains \(\mu(m)\) with \(m+2\) prime and a weight of order \(L\). Even if one imports a claim \(o(\pi(X))\) for an unweighted shifted Möbius sum, that estimate alone is too weak after multiplication by \(L\) at the required \(X/L\) scale; a sign change of the shift also needs proof.

**Decision.** A genuine piece of the discrepancy has been paid, not an unconditional lower bound for the prime pairs. The high, inflexible factors cannot simply be dropped or handled by pointwise absolute values. A subsequent test must exploit additional cancellation in those blocks, or switch to a different signed object. See also [Lü–Wang–Wu v2, Thm 1 and Remarks 1–3](https://arxiv.org/pdf/2610.20242v2#page=3) for the distinct direction \(\mu(p+2)\); no theorem of that preprint is used in (1)–(2).
