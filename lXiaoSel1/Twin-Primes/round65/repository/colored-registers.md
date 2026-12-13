# R65 · Grouped rows by random coloring, with no additional erasure

**Status.** This is a local **proof-level modification**, not an application of the printed Hughes theorem. The hard input and its exact dependency are isolated in §1. Sections 2–4 are deductions from that input and classical estimates. They remove the two extra low erasures of [R64](../../round64/repository/rare-windows.md) in the range \(0<\alpha<1/3\). No formal or independent external verification is asserted. No argument here handles a prescribed middle-count layer below K.

## 1. Hard input: interlaced registers at comparable heights

Fix \(h\in\mathbb Z\setminus\{0\},\ 0<\alpha<1/3\), \(U=\exp(L^\alpha),\ L=\log X\). For each fixed desired saving A the following is the **only** nonclassical input needed below:

> **IR.** There exist a fixed \(0<\eta<1/4\), a fixed integer \(K\ge2\) and a sufficiently large fixed cutoff exponent B such that the following holds. Take disjoint sets of primes \(\mathcal P_i\subset(U,U^{1+\eta}]\), \(1\le i\le K\), each of reciprocal mass bounded below by a fixed positive constant. They may vary arbitrarily with X. Write \(w=L^B\), and \(\Lambda_w(n)=1_{P^-(n)>w}\prod_{l\le w}(1-1/l)^{-1}\). For all 1-bounded functions \(\xi_i,\gamma\) one has
> \[
> \left|\sum_{\substack{d=\prod_{i=1}^K p_i,\ p_i\in\mathcal P_i,\ q\ge1\\ X<dq+h\le2X}}
>          (\Lambda-\Lambda_w)(dq+h)\gamma(q)\prod_i\xi_i(p_i)\right|
>                  \ll XL^{-A}.                                     \tag{IR}
> \]
> The constant may depend on the mass lower bound. The order K is fixed before that bound is specified.

Here is the precise extra check on [R58b §2, (2)–(4)](../../round58/repository/opposite-counts.md). Choose \(\alpha<\vartheta<1/3\), then \(j+\vartheta<r<1-\vartheta\) with \(j/r>1/2\); this is possible since \((1-2\vartheta)/(1-\vartheta)>1/2\). Fix
\(1/2<\gamma_0<j/r\) and choose \(\eta\) so small that
\(\gamma_0>(1+\eta)(1-\gamma_0)\). Use the same auxiliary cutoff \(\exp(L^\kappa)\), scales \(J=\lfloor L^j\rfloor,\ R=\lceil L^r\rceil\) and fixed precision \(E_*\) as in R58b. Choose K large enough that \(s=\lceil\gamma_0K\rceil<K\) and \(jK-rs>2E_*\). For **every** choice of s anchor slots, their product exceeds \(U^s\) and the other product is at most \(U^{(1+\eta)(K-s)}\), giving a fixed positive log gap
\[
                         \Delta=s-(1+\eta)(K-s)>0.
\]
Unlike R58b, no ordering of the numerical support of the slots is imposed. The following points check where that matters:

* In [Hughes v1 §3](https://arxiv.org/html/2612.15815v1#S3), (3.1) and the progression estimates use only the sizes, total harmonic masses, absence of factors of h, and unique factorization across disjoint slots. In the register construction (§4) a prime still identifies its slot. The probabilities proportional to \(1/(p+1)\) are divided by \(V_i=\sum_{p\in\mathcal P_i}1/p\), hence have mass at most one and maximum \(O(1/U)\). Bounds depending on \(\min_iV_i\) enter only as fixed constants. The product-law normalizations are exact, not a constant loss per register.
* In the good-state conditions and the dirty-operator estimate the printed separation of slots is **not** used: [R57 §§2–3](../../round57/repository/compact-registers.md) replaces it by CRT at every excited prime for a proper nonempty excitation set, and R58b replaces the special last slot in full excitation by the anchor group. At each arriving anchor prime the old list product is a unit and gives one prescribed residue independent of the omission. The common modulus exceeds \(U^s\); the competing integers in the crowding test are bounded in number by \(U^{(1+\eta)(K-s)}\). The one-sided omission test, boundary count, full-excitation Schur cost \(O_K((KR)^s/(J+1)^K)\), and the one-step mass estimate of R58b apply with the displayed \(\Delta\). They only upper-bound the number of possible products; no interval average over these sets is needed.
* For the return to arithmetic in [Hughes v1 §8](https://arxiv.org/html/2612.15815v1#S8), the cutoff and normalization checks (U1), (U2), (U4) are unchanged. Replace (U3) by [R48 §§3–4](../../round48/lead/slope-net.md) as in R58b: the active path log bound is \(O_K((1+J+R)(L^\vartheta+\log L))=o(L)\), and \(JL^\vartheta=o(R)\). The printed (U5) is exactly the separation replaced in the preceding bullet, not a hypothesis available here. Ordered harmonic draws give the cancellation of the \(V_i^{-J}\) factors in the same way. On the major side (8.15), the Mellin extraction restricts one slot to dyadic sets \(\mathcal P_1\cap[P,2P)\); [Lemma 34, §9](https://arxiv.org/html/2612.15815v1#S9) explicitly allows arbitrary prime subsets and arbitrary bounded coefficients on them. There is no need for a prime number theorem in any chosen color.
* The remaining clean-state and Type I/II checks are exactly those invoked by R58b, including [R47 sparse operator](../../round47/lead/sparse-operator.md) and [thin transfer](../../round47/correlation/thin-transfer.md); the hard input is contingent on that full chain. It does not require an estimate for a nonseparable tensor on the K arriving slots.

Thus the grouped-register proof gives (IR) with the same power margins, assuming the upstream proof-level steps. This paragraph does **not** replace the unmodified spacing hypothesis of the published argument by mere parameter substitution.

## 2. Exact extraction without a failed-color term

Let \(\mathcal T\) be **any** set of primes in \((U,U^{1+\eta/2}]\). For n write \(C(n)\) for its whole \(\mathcal T\)-part, \(c(n)=n/C(n)\),
\(k(n)=\Omega(C(n))\), and \(l(n)=\omega(C(n))\) with and without multiplicity, respectively. Use any bounded test \(b(c,k)\) with \(|b|\le1\), vanishing at \(k<K\).

Color each prime of \(\mathcal T\) independently and uniformly with one of K colors. To each color append a **disjoint private reservoir** of primes: subdivide \((U^{1+\eta/2},U^{1+\eta}]\) into K disjoint intervals of equal exponent width and give one to each color. The enlarged slots have \(V_i\gg_{\eta,K}1\) regardless of the coloring by Mertens. Give all reservoir primes coefficient zero. They contribute nothing to the target sum.

In (IR) use the product cutoff for the nonreservoir primes, and the residual coefficient
\[
       \gamma(q)= b(c(q),k(q)+K)\,\frac{K^K}{(k(q)+K)_K},
       \qquad (j)_K=j(j-1)\cdots(j-K+1).
\]
This costs a fixed factor at most \(K^K/K!\). For a fixed integer n the expected number of factorizations \(n=dq\) with exactly one nonreservoir prime per color in d equals
\[
                          (l(n))_K/K^K .
\]
Indeed there are \((l(n))_K\) ordered choices of distinct divisors and the prescribed colors occur with probability \(K^{-K}\). In each choice \(c(q)=c(n)\) and \(k(q)+K=k(n)\). Therefore the resulting expected coefficient on n is exactly \(b(c(n),k(n))\) if \(C(n)\) is squarefree, and is that value times a number in \([0,1]\) otherwise. There is **no** probability loss for realizations with unused colors. We average the weighted *sum* before taking absolute value, not the indicator of success of one coloring.

The discrepancy on nonsquarefree \(C(n)\) is negligible, since
\(O(LX\sum_{p>U}p^{-2})=O(LX/U)\). As in [R62 §3](../../round62/repository/two-erased.md), a reduced progression \(n+h\equiv a\bmod m\) with \(m\le L^\tau\) can be inserted by characters on d modulo \(m/(a-h,m)\) and their complementary coefficients on q. Inserting an interval \(X<n+h\le X+H\), \(XL^{-\beta}\le H\le X\), costs \(O(L)\) by half-integer Perron on dq. All twists respect separability. One can equivalently perform these two operations after averaging over colors, since the unrestricted test may be multiplied by a character and imaginary power of n, decomposed between d and q. Prime powers of the output cost \(O(\sqrt X L^2)\).

Consequently for any fixed D, by choosing A large enough after \(D,\tau,\beta\), with \(\Phi(v)=1_{v\ {\rm prime}}\log v\), \(W=\Lambda_w\), we have
\[
 \frac{\varphi(m)}H\sum_{c\ge1,\ k\ge K}
 \left|\sum_{\substack{n+h\in(X,X+H],\ n+h\equiv a\ (m)\\
                  c(n)=c,\ k(n)=k}}(\Phi-W)(n+h)\right|
                            \ll L^{-D}.                              \tag{1}
\]
The test takes the phase of each row and count separately, which is permitted by the displayed \(\gamma\). This is an absolute sum over the **unaltered** complementary table. In particular, each factor in that table is known, even if it lies in a reservoir.

**Finite enlargement.** For a fixed \(\rho_0>1\) the same conclusion holds for arbitrary \(\mathcal T\subset(U,U^{\rho_0}]\) with a larger fixed lower count \(K'\). Divide its ambient exponent interval into R consecutive pieces with endpoint ratios at most \(1+\eta/2\). A piece beginning at \(U^a\) uses the proof of §1 with \(U^a\) in all log-size estimates, which only changes constants at \(1\le a\le\rho_0\). Take \(K'=R(K-1)+1\). Use the first piece with count at least K and color just that piece, multiplying by the reciprocal expected count based on its own count. The residual q identifies the earlier counts and the selected count after adding K, and the complete complement and total count are still recoverable. Reservoirs need only be disjoint from that piece, since only it contributes to the extracted d. Summing the R disjoint tests proves the assertion. This argument neither sends the number R to infinity nor places any assumption on the density of \(\mathcal T\).

## 3. Moving narrow intervals with the full exterior retained

With \(0<\alpha<1/3\), let \(\mathcal T=(U,U^{1+\varepsilon}]\) on primes. Observe the entire complementary product c, **without** either of the auxiliary erasures in R62–64. Use the prime sampling, H and m of §2. Fix any \(c_*>0\) and assume
\(\varepsilon\to0,\ \varepsilon\ge c_*\log\ell/\ell,\ \ell=\log L\).
The optimal prediction error for \(k=\Omega(C)\), or its residue modulo any fixed integer \(\ge2\), or \(\lambda(p-h)\), now satisfies
\[
  R_X\sim \frac{(\varepsilon w_*)^{3/2}}{\sqrt{\pi e}}\,
      \exp\!\left(-\frac{1/w_*-w_*}{\varepsilon}\right),\qquad
  \frac1{w_*}=2z+\log2-1+2\log(1+w_*)-\log w_*,
          \quad z=\log(1/\varepsilon).                               \tag{2}
\]
In the sign problem the equivalence with count parity is exact since the complementary sign is known.

To verify this, take D as in [R64 §1](../../round64/repository/rare-windows.md) and apply (1) at precision at least \(3D\). Eventually \(\varepsilon<\eta/2\) and \(K\varepsilon<1/2\). The ranges of \(\log_U(X/c)\) for counts \(j<K\) lie within \(O(1/\log U)\) of the intervals \([j,(1+\varepsilon)j]\). They are separated from each other and from all larger counts, so they contribute **zero** risk in either law. For the remaining counts the Bayes error (the infimum of sums of probabilities of error events) differs between the two unnormalized measures by \(O(L^{-3D})\) by (1). Uniform prime sampling contributes a relative \(1+O(1/L)\), not an additive \(1/L\): for every error event its log-weighted mass and its prime-sampling probability have that ratio whenever positive, by Siegel–Walfisz and the length of the logarithmic range.

For completeness the integer-model risk here is exactly the full-c one used in R64. The lower bound follows from [R64 §§2(c),4](../../round64/repository/rare-windows.md), with no activation restriction and no extra TV transfer: at crossings, restrict c to the reduced interval \(E_k^-\) and compare just the adjacent counts, using (3)–(4) there. A subprobability lower bound needs no control over the omitted rows. The upper bound follows by the threshold rule and the true interval estimates of R64 §§2(b),3, with \(\Delta=O(1/\log U)\). They apply here because no further low product is removed. In particular each endpoint displacement is \(o(w_k/k)\) in the central sum. The saddle term is at least \(L^{-2/c_*+o(1)}\), so the absolute comparison in (1) does not affect its equivalent. This proves (2) in **one limit** under (IR), as distinct from the iterated arithmetic reduction in R59–60.

## 4. A further consequence at fixed ratio

For any fixed \(1<\rho\le\rho_0<\infty\), take the full band \(\mathcal T=(U,U^\rho]\) on primes. For a label b on counts define \(R_X^{\ge K'}(b)\) to be the optimal error with full c **restricted to the subprobability measure** on counts at least \(K'\), without renormalizing. Then (1) with D fixed, e.g. 10, gives
\[
 R_X^{\ge K'}(b)\longrightarrow
 \frac1\rho\int_{\mathbb R}\left[
       \sum_{k\ge K'}a_k(x)-\max_j\sum_{\substack{k\ge K'\\b(k)=j}}a_k(x)
                         \right]dx,\qquad
 a_k=(1_{(1,\rho]}(u)/u)^{*k}/k!.                                     \tag{3}
\]
Indeed use the same scalar formula (3) in R64 §2(c), now for a fixed finite count range, and its quadrature (4) on each fixed compact. Each \(a_k\) is continuous for \(k\ge2\) by convolution, so the small translations vanish. The remaining large counts have arbitrarily small limiting mass by the Poisson first moment in R59 §3; truncation changes an optimum by at most that mass. This statement supplies a lower bound on the unrestricted error. It is a limit for a tail of count layers, not an evaluation of the unrestricted error at every fixed ratio. Whenever \((K'-1)(\rho-1)<1\), all lower counts are separated and (3) does evaluate that full error.

The random coloring in §2 is solely a proof device. It is averaged out exactly, and neither the prime sampler nor the predictor needs a coloring.
