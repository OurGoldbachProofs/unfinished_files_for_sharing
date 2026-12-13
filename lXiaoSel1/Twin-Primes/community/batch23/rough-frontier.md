# RF · Where does divisor support start to matter?

**Open here.** Keep \(L,l,h\), the uniform progression test (1) and all-interval Gowers comparison (2) of [the model](matching-model.md), for every fixed choice of the parameters there. Is there one nonnegative sequence F satisfying both tests with
\[
 F(n)\le\frac{\log n}{\sqrt{\log_3 n}},\qquad
 F(n)>0\ \Longrightarrow\ P^-(n)>n^{1/\log_3 n}
 \quad(n\text{ sufficiently large})?                               \tag{RF}
\]
Here \(\log_3 n=\log\log\log n\), and (2) means for every sufficiently large fixed D for the prescribed accuracy. No target pair count, primality, monotonicity or upper-sieve representation is assumed. No uniformity of implicit constants as \(\delta,\varepsilon\downarrow0\). Only (1) with the singleton is asked, **not** (3).

## 1. Why a fractional problem?

A positive answer still permits exact absence of every fixed gap (eventually in n for that gap). Set \(p_n=F(n)/\log n\) and use §2 of the model with gap cutoff \(\lfloor\sqrt{\log h(n)}\rfloor\), \(h(n)=\log_3 n\). An endpoint probability is at most \(\exp(-\sqrt{\log h(n)}/4)\), so exclusive pairs work. Concentration there, with deterministic F in place of \(\widetilde W\), gives (1)–(2) for the rounded labels and gaps tending to infinity. This implication only needs \(p_n=o(1)\): for any such envelope use a nondecreasing integer cutoff tending to infinity sufficiently slowly compared with \(-\log\sup_{v\ge n}p_v\). For RF itself one can of course take the displayed cutoff. The original support is retained, as is uniform comparison with \(\Lambda\) on the intervals of §4. We do not assert the converse reduction.

A weaker exponent \(\sqrt h/l\) is already feasible for RF: take the unrounded dyadic \(\widetilde W\) there. More generally take any eventually increasing cutoff z with \(\log z/\log X=o(h/l)\) and \(\log z/\log\log X\to\infty\). In (5) this gives \(X^{o(1)}\) for every fixed K; the tail estimate, size condition and eventual inclusion of \(L^D\) still hold, so the proof is unchanged. For \(z=X^{1/h}\) that *specific estimate* would instead pay \(X^{2r/h+o(1)}\) with \(r\sim K l/h\), not a usable bound. This is not a necessary barrier: ruling out this truncation doesn't rule out (RF).

## 2. Why not simply ask for a small fixed power?

There are two different obstructions. With the cap in (RF), for fixed \(\eta>0\) one cannot even get the total mass if \(P^->n^\eta\) is required. The elementary upper-bound sieve gives \(O_\eta(X/L)\) such integers in a dyad (alternatively group the bounded number of prime factors, count the last by \(\pi(T)\ll T/\log T\), and use \(\sum_{X^\eta<p\le2X}1/p=O_\eta(1)\) on all the others). Multiplying by the cap gives \(o(X)\).

Even if the cap is replaced by \(\log n\), an infinite set A with (1) for \(F(n)=1_A(n)\log n\) and fixed power support \(P^-(n)>n^\eta\) cannot have its successive gaps tend to infinity. Here is the precise adaptation of [Maynard, *Small gaps between primes*, arXiv:1311.4600v2, Propositions 4.1, 4.3 and Lemma 5.2, pp.5–6,10–11](https://arxiv.org/pdf/1311.4600v2#page=5). This is not invoking the conclusion for A without checking the weights.

Choose fixed \(0<\rho<\min(\eta,1/4)\), set \(R=N^\rho\), and use the source weights and modulus W there, with \(W=N^{o(1)}\). The exponent of distribution parameter for the original proposition can be any fixed number strictly between \(2\rho\) and \(1/2\); ordinary BV suffices, with the slack giving exactly R. Take k sufficiently large that a fixed test function in the proposition has \(\rho\sum J_i/I>1\) (Proposition 4.3(3)); take a fixed admissible tuple, e.g. k distinct nonnegative multiples of \(\prod_{p\le k}p\). Use the sum of nonnegative weights \(S_1\) there and let \(S_2(A)\) count the shifted hits in A with the same weights. Then
\[
                       S_2(A)/S_1=\rho\sum J_i/I+o(1).
\]
To see this, after expanding the square at a tested index i, every divisor tuple has product at most R and the entries are squarefree and coprime to W. Inconsistent classes contribute zero since W contains all fixed prime factors of shift differences eventually. At i all terms with \(d_i e_i>1\) vanish for A by support, as for primes. On all remaining compatible terms the tested class modulo \(q=W\prod_j[d_j,e_j]\le WR^2\) is a unit. By (1) with \(H=N\), the sum of F in it is \(N/\varphi(q)+O_C(N/(q(\log N)^C))\), up to \(O(\log N)\) for endpoint shifts. The latter is absorbed since \(q\le N^{2\rho+o(1)}\). The expansion has coefficients \(O_k((\log N)^{2k})\) and per q multiplicity at most \(\tau_{3k}(q)\) as in the source (5.18)–(5.19), so all these errors are negligible by \(\sum_{q\le N}\tau_{3k}(q)/q=O_k((\log N)^{3k})\). This leaves the identical main sum in (5.18), with prime count in the dyad replaced by N. The source evaluation thus gives the same limiting ratio after dividing by \(\log N\): replacing \(\log(n+h_i)/\log N\) by 1 in the unexpanded sum costs a relative \(O(1/\log N)\) by positivity. The strict ratio forces two distinct shifts on some common n in each sufficiently large dyad. This gives **some** bounded gap, not necessarily 2.

## 3. A falsifiable route

On each dyad first try a nonnegative reweighting according to the largest factors of the survivors \(P^->z(2X)\), rather than a fixed scalar. Target simultaneous unit-class counts on every subinterval with length at least \(X^\delta\), keeping a smaller power of X in reserve for edge pieces; the cube discrepancy with \(W_{L^D}\) must be checked separately. A partial result is a rigorously larger cutoff still permitting super-logarithmic precision. In the other direction an explicit combination of the linear progression constraints and the cap that excludes all such weights would already suffice: on a finite list of tests write their matrix as T, their target as b and tolerance vector e, and let \(c_v\) be the cap (zero off the permitted support). Then feasibility requires, for every real vector y,
\[
                  y\cdot b\le |y|\cdot e+\sum_v c_v((T^t y)_v)_+ .
\]
Conversely this family implies feasibility for the listed linear tests by separation of the compact convex set \(T[0,c]+[-e,e]\). A disproof by this route must force a violation along arbitrarily large scales for fixed test exponents and with tolerances allowing the implied constants, not merely at one scale. Neither this dual nor the bounded-gap argument above resolves (RF).
