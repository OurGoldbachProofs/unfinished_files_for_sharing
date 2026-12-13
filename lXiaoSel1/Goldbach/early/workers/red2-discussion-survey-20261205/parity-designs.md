# Two parity mechanisms tested against a specified Goldbach miss

Both designs concern a **global** miss, an even integer \(N\) with no representation anywhere as two primes. A representation outside the central third suffices here. Neither argument proves the separate all-even Red2 central count inequalities. No decomposition meets the 15-point reduction requirement.

## 1. Huang–Li with a single signed moving-cut error on misses

Take \(\theta=.495,\ \alpha=N^\theta,\ K=(N-1)/\alpha,\ y_k=N-\alpha k\). Huang–Li Corollary 1 assumes ordinary \({\rm EH}(N^\theta\log^{12+\epsilon}N)\) and twisted \({\rm EH}_\mu(N^{1-\theta})\). The former follows from ordinary Bombieri–Vinogradov since the fixed power saving .005 absorbs any fixed logarithms. The twisted level needed here is .505; .51 also suffices. Ordinary BV gives no distribution statement for the real sequence \(f(n)=\Lambda(n)\mu(N-n)\). The published hypotheses maximize over truncations, and the authors permit the fixed reduced class \(N\bmod k\) for this application. The following is a weaker, explicitly one-sided interface. [Huang–Li, Theorem 1, Corollary 1 and §§3.1–3.4](https://arxiv.org/pdf/2005.03811)

For \((k,N)=1\), let \(\Delta_i(k,y)\) be the sum of \(f(n)\log^i(N-n)\) over \(1\le n<y,\ n\equiv N\bmod k\), minus \(1/\varphi(k)\) times the unrestricted sum over \(1\le n<y\), for \(i=0,1\). The unrestricted model in this definition includes every \(n\). Define
\[
 D(N)=\sum_{k<K,\ (k,N)=1}\mu(k)
       \big[\log k\,\Delta_0(k,y_k)-\Delta_1(k,y_k)\big].
\]
Writing \(d=(N-n)/k\) in the squarefree-masked large-divisor term \(S_2\) gives \(\mu^2(N-n)\mu(d)=\mu(N-n)\mu(k)\). The condition \(d>\alpha\) gives **\(n<N-\alpha k\)**, excluding equality even when \(y_k\) is an integer. The logarithm is \(\log(1/d)=\log k-\log(N-n)\). Noncoprime moduli contribute \(O(N^{1-\theta}\log^2N)\) by the prime-power argument of Huang–Li and Moya §4.1. Subtracting \(D(N)\) leaves precisely Moya's combined main term (6.10). Interchange sums and write \(R=(N-n)/\alpha\); its coefficient of \(f(n)\) is
\[
 \sum_{k<R,\ (k,N)=1}\frac{\mu(k)}{\varphi(k)}
                \log\frac{k}{N-n}=-B_N(R)-(\log\alpha) A_N(R)
\]
in Moya's (6.15)–(6.16). For \(N-n\ge N^{(1+\theta)/2}\) their Goldston–Yıldırım divisor estimates give this as \(-\mathfrak S(N)+O_A(\log^{-A}N)\) for every fixed \(A\). The terminal terms and extension of the main sum cost \(O(N^{(1+\theta)/2}\log^3N)\), allowing a logarithm for \(\mathfrak S(N)\). Consequently
\[
 S_2=D(N)-\mathfrak S(N)\sum_{n<N}f(n)+O_A(N/\log^A N).
\]
This retains the actual discrepancy from the proof of Moya's Theorem 6.5. Its Theorem 5.2 uses partial summation and the truncation maximum of full twisted EH to pay both absolute discrepancy sums; no such hypothesis has been used to set \(D(N)\) to zero here. We use the divisor-sum estimates and the ordinary small-divisor evaluation in their stated uniform forms. Moya's correction is a preprint. [Moya, §§4–6, Theorems 5.2 and 6.5](https://zenodo.org/records/21939906)

Huang–Li (12)–(13) give \(S_1=\mathfrak S(N)N+O_A(N/\log^A N)\) under the ordinary input (available at this \(\theta\)). Restoring non-squarefree prime powers costs \(O(\sqrt N\log^3N)\). Let \(G(N)=\sum_{n<N}\Lambda(n)\Lambda(N-n)\), and let \(\mathfrak S(N)=2C(N)\) be the full dimensionless Goldbach singular series. Then
\[
 G(N)=\mathfrak S(N)\left(N-\sum_{n<N}f(n)\right)+D(N)+O_A(N/\log^A N).
\]
Their squarefree count in §3.3 and \(\mu\le\mu^2\) bound \(\sum f\le N a_N+O_A(N/\log^A N)\), where \(a_N=\prod_{p>2,\ p\nmid N}(1-1/(p(p-1)))\). Increase \(A\) to absorb multiplication by \(\mathfrak S(N)\ll\log N\). Thus **for some fixed \(0<\delta<1\), it suffices to prove at every sufficiently large global miss**
\[
 D(N)\ \ge -(1-\delta)\mathfrak S(N)N(1-a_N).
\]
Indeed this gives \(G(N)\ge\delta\mathfrak S(N)N(1-a_N)-O_A(N/\log^A N)\), while a miss has \(G(N)\le 2\sqrt N\log^3N/\log2\). The latter follows by bounding the count of higher powers on either side by \(\sqrt N\log N/\log2\) and each product by \(\log^2N\).

**Size of the allowable signed error.** Huang–Li use the first missing prime \(\le 2\log N\) to get \(1-a_N\gg1/\log^2N\). A stronger elementary floor follows by counting all missing primes in a band. Write \(t=\log N\). The PNT gives at least \(2t/\log t\) primes in \((t,4t]\) eventually. At most \(t/\log t\) of them divide \(N\), by taking their product. The rest contribute a sum of at least \(1/(16t\log t)\) of the local deficits \(1/[p(p-1)]\). Using \(\prod(1-u)\le e^{-\sum u}\) gives \(1-a_N\ge1/(32t\log t)\) eventually. In particular the concrete lower bound \(D(N)\ge-\mathfrak S(N)N/(64\log N\log\log N)\) at misses suffices with fixed slack. When \(3\nmid N\), \(1-a_N\ge1/6\), allowing for instance \(D\ge-\mathfrak S(N)N/12\). These are **error tolerances**. BV establishes the positive background and the ordinary remainder; it does not establish either lower bound on \(D\).

For an endpoint variant let \(D_{\rm end}\) use \(y=N\) and \(D_{\rm tail}\) the same signed combination on \(y_k\le n<N\). Exactly \(D=D_{\rm end}-D_{\rm tail}\). Hence a negligible endpoint error on misses plus the corresponding **upper** bound on the single signed tail suffices, with fixed room for errors. Moya Proposition 8.2 instead gives sufficient weighted absolute tail sums for both rows. Without an independent endpoint estimate it is their *difference* that must be bounded. An explicit test uses \(N=30,\alpha=2,k=7\), so \(y_k=16\). Put formal weights \(1,-2,1\) at \(n=2,16,23\), all in \(N\bmod7\). Both endpoint discrepancies vanish since \(28\cdot7=14^2\). The strict moving prefix contains only \(2\), giving \((\Delta_0,\Delta_1)=(5/6,(5/6)\log28)\) and a nonzero signed \(k\)-term. Negating the weights reverses its sign. This tests the single-modulus operation, without purporting to separate all joint arithmetic endpoint hypotheses. For the actual von Mangoldt and Möbius weights the uncut reordering already fails at \(N=10,\alpha=2\): the two nonzero extra terms have \((k,n)=(1,8),(3,4)\), both at equality and each contributing \((\log 2)^2\). [Moya, Proposition 4.2 and Proposition 8.2](https://zenodo.org/records/21939906)

Cantarini's analytic transfer averages the total \(n+m\) with a regular weight \(f((n+m)/X)\), under its analytic and regularity hypotheses; even the reported high modulus ranges leave the moving tails at a selected \(n+m=N\) unbounded. The repository's Huang–Li shadow constructs a modified prime-supported weight \(h\le2w\) with zero self-convolution at \(N\) and estimates for the *perturbation* \(h-w\). A bound for that perturbation supplies neither the value nor the sign of \(D(N)\) for the true \(\Lambda\) source. A miss removes pairs of primes, but leaves the Möbius-weighted composite complements with both signs. This branch bypasses G1–G5 only if the new signed miss estimate is proved. Parent overlap is the fixed-target distinction in R1-2.1.1-06, R3-2.2.1-01/02 and the G5 miss criterion. No source provides the signed estimate on misses. [Cantarini, §§4–5](https://arxiv.org/abs/2607.09110) · [RedTeamAHuangLiTwistedShadow](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bb976234d0b1cec93ff78adb7386aeac9bc9b2b6/lean/Conjectures/Goldbach/RedTeamAHuangLiTwistedShadow.lean)

## 2. Exceptional-zero branch and the residual class

Let a primitive quadratic character of conductor \(q=2^r q'\), \(q'\) odd, have a real zero \(1-1/(\eta\log q)\), \(\eta\ge10\). For even \(N\ge q^{10}\), let \(V=\log N/\log q\), \(d=\varphi(2^r)\). Matomäki–Merikoski Theorem 1.4 gives, with fixed \(C\ge1,\ 0<\epsilon<3/5\),
\[
 \frac{G(N)}{N\mathfrak S(N)}=F(N,\chi)+O_{C,\epsilon}(D_N e_N),\qquad
 F=1+\chi(-1)\mathbf1_{d\mid N}(-1)^{N/d}
                    \prod_{p\mid q',\,p\nmid N}\frac{-1}{p-2}.
\]
Interpret the correction as zero if \(d\nmid N\). Here
\[
 e_N=e^{-C\sqrt{V\log\eta}}+e^{-C(\log N)^{3/5-\epsilon}}+
       V(\log\eta)^6/\eta,\qquad
 D_N=\frac{N/\varphi(N)}{\mathfrak S(N)}
 =\frac1{C_{\rm twin}}\prod_{p>2,\ p\mid N}\left(1-\frac1{(p-1)^2}\right)
 \ \in[1,1/C_{\rm twin}].
\]
The product formula uses the full singular series at even \(N\); it controls the remainder uniformly without a spurious \(\log\log N\) factor. The theorem is about the actual additive reflection, with unrestricted endpoint sizes. [Matomäki–Merikoski, Theorem 1.4 and equation (2)](https://arxiv.org/html/2112.11412v2#S1.Thmtheorem4)

If \(d\nmid N\) then \(F=1\). If any odd \(p\ge5\) dividing \(q'\) fails to divide \(N\), the product has magnitude at most \(1/3\), so \(F\ge2/3\). Otherwise its sole possible nontrivial local factor is \(-1\) from an omitted \(3\), giving \(F=0\) or \(2\) when \(d\mid N\). This is exhaustive. The exact uniform minimum among *positive* local factors is \(2/3\), attained algebraically for the even quadratic character modulo 5 with \(5\nmid N\). For a global representation, the exact sufficient strict comparison for the theorem bound is
\[
 B_{C,\epsilon} D_N e_N +
 \frac{2\log^3N}{\sqrt N\,\log2\,\mathfrak S(N)}
 < F(N,\chi),
\]
where \(B_{C,\epsilon}\) bounds the implied constant. The second term removes terms having a proper prime power on either side. Thus normalized error plus that cost strictly below \(2/3\) is enough uniformly on the favorable class. For example, normalized analytic error at most \(1/3\) and proper-power cost strictly below \(1/3\) suffice. This is an explicit threshold in normalized units; the theorem's unspecified \(B_{C,\epsilon}\) does not provide a numerical starting \(N\) or \(\eta\). Uniformly for \(10\le V\le\eta^{.99}\), the last error is at most \((\log\eta)^6/\eta^{.01}\), and both exponential terms tend to zero as \(\eta,N\to\infty\). This verifies the favorable conclusion in that regime for sufficiently strong zeros. One zero at fixed \(q,\eta\) does not provide such a range for all arbitrarily large \(N\).

For \(q\mid N\), one gets \(F=1+\chi(-1)\). An odd primitive quadratic character of prime conductor \(q\equiv3\bmod4\), with \(N\) any even multiple of \(q\), makes \(F=0\). For a different structural example take \(q=8\), the even primitive real character and \(N\equiv4\bmod8\): \(d=4\), \(q'=1\), and the sign \((-1)^{N/4}=-1\) cancels the main term. These computations assert no exceptional zero at any of these conductors. A zero branch with a canceled local main term gives no positive lower bound even when its error is tiny. With no sufficiently strong zero, or with the target out of effective range, the same theorem supplies no positive lower bound either. The zero-free-band repository statement would, if granted, exclude sufficiently large \(\eta\) for the characters in its range, but contains no signed estimate for a binary prime reflection. A zero-free band leaves complex zeros elsewhere and does not imply a GRH-based pointwise correlation. [FrontierNoSiegelZero](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bb976234d0b1cec93ff78adb7386aeac9bc9b2b6/lean/Conjectures/Goldbach/FrontierNoSiegelZero.lean)

The honest residual alternative is to prove the existing \(J\le.71050M+o(M)\) **on every remaining sufficiently large global miss**, under the frozen small-class and paid bounds, or to prove the signed Huang–Li inequality above there. The first would give \(P/M\ge1-.0305-.25891-.71050-o(1)=.00009-o(1)>0\); the second would force a global prime pair. Neither follows from excluding a real zero. Global positivity on the favorable class alone does not prove the all-even central count bounds. Closest existing IDs are G5, R3-2.2.1-01/02 and R3-3.1.5-01, with R1-3.3.5-03 already distinguishing a conditional spectral/distribution assumption from a same-target estimate. Partitioning the targets is elementary. On the possible no-zero branch the residual can still contain *every* large miss, so no 15-point improvement of the hardest leaf is justified. Neither design supplies the finite bridge G6. [Frozen miss budget](../red2-missing-inputs-20261205/thresholds-author.md)
