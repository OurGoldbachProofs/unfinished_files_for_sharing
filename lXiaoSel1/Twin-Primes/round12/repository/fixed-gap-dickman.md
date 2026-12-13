# R12 | From consecutive bin laws to a fixed gap and a signed, genuinely shared large-prime row test

**Paper transfer candidate; independent review requested.** The pinned Lean solution is for consecutive integers. It does **not** state the result below. The deductions below use the specific lower-profile, block-comparison and coarse short-mean inputs in [the source ledger](jd-source.md) as mathematical lemmas. This is not an independent kernel check or a new Lean formalization. Fix h before any limit. In particular nothing below is uniform as h grows with X. No assertion at the prime-pair scale follows.

## 1. Result and a concrete row test

For fixed \(J\ge2\) let \(b_X(n)\) be the vector of counts with multiplicity of prime factors in
\[
 (X^{k/J}, X^{(k+1)/J}],\qquad 1\le k<J .
\]
Let \(\nu_J\) be the one-dimensional limiting law from the source (the limit over \(1\le n\le AX\) is the same for every fixed positive A). Throughout, \(h,d\ge1\) are fixed integers. Let \(|f_X|\le1\). The only invariance required on this first label is

> For every fixed positive integer a coprime to d, for all sufficiently large X depending on a, \(f_X(am)=f_X(m)\) whenever \(am<X\), \(m\ge1\).

In particular the label may depend arbitrarily on the *actual identities* and multiplicities of all prime factors \(>Y_X\) with \(Y_X\to\infty\), and on \(\gcd(n,d)\). No smoothness or convergence in X of the row selection is needed. Let \(|\psi|\le1\) be any function of \(\gcd(k,d)\). For every **fixed** event E of the second vector we obtain the paper implication
\[
 \sum_{1\le n<X}\overline{f_X(n)}\,\psi(\gcd(n+h,d))
     \big(1_{\{b_X(n+h)\in E\}}-\nu_J(E)\big)=o(X).                 \tag{1}
\]
The little-oh is for each allowed family, hence in particular uniform over arbitrary selectors on the large factors above a prescribed threshold \(Y_X\to\infty\): a bad sequence of selectors could be joined into one family. The event is bounded in dimension and precision; no growing modulus, growing J, arbitrary second-axis sign, or quantitative rate is claimed.

**Genuine +2 instance.** Take \(h=d=2\), odd n selected by the first label, and one prime \(Q\in(X^{.55},X^{.70}]\) dividing n. There is at most one such prime. Select \(f_X\) by the phase of the centered sum of its row (zero elsewhere). Invariance holds: every fixed odd multiplier preserves oddness and eventually has no such prime factor. Thus
\[
 \sum_{X^{.55}<Q\le X^{.70}\atop Q\ {\rm prime}}
 \left|\sum_{\substack{u\ge1,\ Qu<X\\u\ {\rm odd}}}
    (1_{\{b_X(Qu+2)\in E\}}-\nu_J(E))\right|=o(X).                 \tag{2}
\]
This is a *sum of absolute row discrepancies*, not cancellation between Q rows. Its underlying mass is asymptotic to \(\frac12 X\log(.70/.55)\) by Mertens. Choosing J=2 and E “no factor in \((\sqrt X,X]\)” gives \(\nu_2(E)=\rho(2)=1-\log2\); the possible \(Qu+2>X\) boundary costs O(1). The other factor u is genuinely unrestricted apart from parity; (2) does **not** assert cancellation when u is required to be prime.

## 2. Fourier labels and a bad scale

It suffices to test \(z_X(k)=\prod_{j=1}^{J-1}\zeta_j^{b_{X,j}(k)}\) at \((J+1)\)-st roots of unity, centered by \(\mu=\int z\,d\nu_J\). Indeed on \(k\le AX\), for X large, the total count is at most J since \(J+1\) factors above \(X^{1/J}\) have product \(>X^{1+1/J}>AX\). The discrete Fourier inversion is on a fixed finite group. Set
\[
 G_X(k)=\psi(\gcd(k,d))(z_X(k)-\mu),\qquad |G_X|\le2 .
\]
For every fixed integer a coprime to d, \(G_X(ak)=G_X(k)\) for all k≥1 once X is large (all factors of a eventually lie below every bin). The convention at k=0 is immaterial. The centered-prefix hypothesis of the repository holds for \(z_X-\mu\) for all fixed positive dilation constants by the finite-bin marginal lemma. We will impose ψ by finite residue splitting, not by pretending a new centered marginal.

We can take the bin scale \(X=N=hM\) with integer M. For general X use \(N=h\lfloor X/h\rfloor\), retain the first label of the original problem on \(n<N\), and change only the bin cutoffs. The two endpoints differ by O(h); each of the finitely many power cutoffs crosses O(1) integers, all \(\gg X^{1/J}\), so at most \(O_{h,J}(X^{1-1/J}+1)\) arguments are affected. The inherited first label has exactly the same fixed-a invariance on this restricted range. If the conclusion fails, choose a subsequence with M strictly increasing on which \(N^{-1}\sum_{n<N}\overline f_N(n)G_N(n+h)\to\beta\ne0\), defining \(f_N(0)=0\). The symbol \(f_N\) now denotes the retained label.

## 3. Transport the amplifier, not just the argument of a terminal theorem

Fix B, with auxiliary primes \(\mathcal P_B\subset(B^{1000},e^{4B}]\), \(P=\prod_{p\in\mathcal P_B}p\), \(T=\lfloor B^{8/25}\rfloor\). For all large B, \((P,hd)=1\), \(T<B^{1000}\). Every a,b,c below is a squarefree divisor of P. Write \(w(a)\) for the regular coefficient weight, \(\rho_B(k)\) for the regular residue weight (depends only on which auxiliary primes divide k), \(U(c)\) for the outer bump, and \(V(a,c)\) for the inner bump supported on \(Tc<a<2Tc\). Parameters L,τ,C are as in the source, temporarily suppressed. Define
\[
 D_h(n)=\frac1B\sum_{a\mid n,\,c\mid n+h}
  U(c)V(a,c)w(a)w(c)\rho_B(n/a)\rho_B((n+h)/c).
\]
The restrictions \(a,c\mid P\) are understood. This is exactly \(D_1(h^{-1}n\bmod P^2)\), where the right side is evaluated with the original shift-one weights. For example the test \(p\mid(n+h)/c\) is \(pc\mid n+h\) on \(c\mid n+h\); \(pc\mid P^2\), even when \(p\mid c\). The same argument treats the first quotient. Thus both the uniform mean and second moment are unchanged.

Extract a further subsequence on which the averages of the bounded bad array against every fixed residue-class test converge (countably many tests). Normalize residue profiles by modulus, as in the source. The limiting profile has mean β, is compatible under projection, and has energy bounded by 4. Let \(\eta\) be the profinite unit whose p-component is h if \(p\nmid h\) and 1 otherwise. Replacing each profile \(W_q(t)\) by \(W_q(\eta t)\) preserves compatibility, mean and energy. Its correlation with \(D_1\) at \(P^2\) equals the original profile's correlation with \(D_h\). The source's smooth amplified profile lower bound gives \(d_0>0\) independent of the later L,τ,C, so for every fixed \(L\ge1,\tau>0\), all sufficiently large C (depending on these), all sufficiently large B (depending on C), and then all sufficiently large N on the extracted subsequence,
\[
 \left|N^{-1}\sum_{n<N}\overline f_N(n)G_N(n+h)D_h(n)\right|\ge \delta,
 \qquad \delta=d_0|\beta|/2>0 .                                    \tag{3}
\]
No equidistribution of the initial array modulo h is assumed. The profinite automorphism is only used on auxiliary residue weights; it is not asserted to transform integer prime factors.

Put \(n=am\). Multiply (3) by B; the unnormalized inner sum at \((c,m)\) is
\[
 I_h(c,m)=\sum_{a\mid P,\ am<N,\ c\mid am+h} w(a)V(a,c)\rho_B((am+h)/c)G_N(am+h).
\]
The outer weight is \(W(c,m)=U(c)w(c)\rho_B(m)\) and the first label becomes \(\overline f_N(m)\) exactly, since for fixed B only finitely many a occur. Restrict to \(Tcm<N\) (automatic for nonzero inner terms). The source active-volume bound \(\sum W/N\le 2B/T\) is independent of the shift. Cauchy now gives
\[
 \frac1{BTN}\sum_{c,m}W(c,m)|I_h(c,m)|^2\ge\delta^2/2 .             \tag{4}
\]
For \(0<\tau\le\mathrm{samplingTau}\) the diagonal after expanding (4) is negligible in the iterated limits. Indeed \(|G|\le2\), \(0\le V\le1\); use the source cap \(w(a)\rho_B(k)\le Q(B)=o(T)\) in a single copy and reindex the other copy to \(D_h\). The cost is \(\le 4Q(B)T^{-1}\sum D_h/N\). For fixed B the mean converges by periodicity to the mean of \(D_1\), bounded as B grows with the source's fixed L,τ,C. This establishes the same positive off-diagonal lower bound with room.

## 4. Exact graph conjugacy apart from fixed-B endpoints

For nonzero off-diagonal summands the two coefficients \(a\ne b\) satisfy \(c\mid am+h,bm+h\); hence \((m,c)=(a,c)=(b,c)=1\), using \((h,c)=1\). Then \(a-b=jc\), \(0<|j|<T\) and \((j,a)=(j,b)=1\) since every prime in a or b exceeds T. Also \((a,b)=1\), as a shared prime would divide jc. The ordered endpoints are
\[
 v=b(am+h)/c,\qquad v+hj=a(bm+h)/c .
\]
For fixed B, invariance under b,c and a,c gives exactly \(G_N(v)\) and \(G_N(v+hj)\). This step is why a generic arithmetic progression selector is not silently retained.

For each \(r\bmod h\) take the unique \(s_r\in[0,hP^3)\) with \(s_r\equiv r\bmod h\), \(P^3\mid s_r\). It depends on B and r **not** on a,b,c. In the branch \(v\equiv r\bmod h\), write
\[
 v=h x+s_r,\quad
 m=h m_0+\frac{c s_r}{ab},\quad
 x=b(am_0+1)/c,\quad x+j=a(bm_0+1)/c .
\]
Indeed \(cv=abm+bh\) gives \(abm\equiv cs_r\bmod h\) and \(ab\) is a unit modulo h. Thus \(m_0\) is integral; substituting gives
\[
 (am+h)/c=h(am_0+1)/c+s_r/b,\qquad
 (bm+h)/c=h(bm_0+1)/c+s_r/a .
\]
The two divisibility conditions are equivalent to \(c\mid am_0+1,bm_0+1\). All three residue sets (for m and the two quotients) agree with those of the shift-one graph since the translation terms are multiples of P and h is a unit there. Conversely every shift-one off-diagonal pair has exactly this construction in each branch. The original and new ranges differ only for \(O_{B,h}(1)\) values of \(m_0\) per triple: any negative lower endpoints and the change between \(am,bm<N\) and \(am_0,bm_0<M=N/h\) incur fixed additive displacements. For fixed B all weights and the number of triples are finite and independent of N. No bound uniform in B on those displacements is needed.

Let \(\mathcal G_{B,M}(Z)\) be the **original** arithmeticOffDiagonalGraph (including its division by M), and put \(Z_{B,M,r}(x)=G_{hM}(h x+s_r)\). For \(x=0\) use any bounded convention. The off-diagonal part of (4) therefore equals
\[
 \frac1h\sum_{r\bmod h}\frac{\mathcal G_{B,M}(Z_{B,M,r})}{BT}
                  +o_{N\to\infty;\,B,L,\tau,C,h}(1).                 \tag{5}
\]
This uses the genuine shift-one graph at \(x,x+j\), not a heuristic assertion that the lag \(hj\) is distributed like j. The factor \(1/h\) is required by \(N=hM\). The signed average is what is positive; there is no need to choose a single good r for all B.

## 5. The short-mean input survives the affine change of variable

This is the substantive extra check: (5) **cannot** be paired with arithmetic_block_centered_mean_proved as a black box, since its test is stated at the ordinary integers and the new test depends on B. Use its lower-level arithmetic inputs as follows.

For fixed feature index m,b, let \(W_B(x)\) be the source primeSiteWeight from primeCoarseFeature. It depends, at positive x, only on the subset of auxiliary primes dividing x. Thus **exactly** \(W_B(hx+s_r)=W_B(x)\) for \(x\ge1\). Also \(|W_B|\le1/\mathrm{channelMesh}(m)\). At fixed q≥1, \(R=R(B)\to\infty\), arbitrary \(M_*(B)\), and arbitrary positive \(A(B)\), the row argument needs
\[
 \frac1{A(B)M}\sum_{A(B)M\le u<2A(B)M}
 \left|R^{-1}\sum_{i=1}^{R} (Z_{B,M,r}W_B)(u+j+qi)\right|^2
       \longrightarrow 0,\qquad 0\le j\le M_*(B),                  \tag{6}
\]
in the order “every ε, all large B, then all large M”, uniformly in j. Rounding endpoints costs \(o_M(1)\) for fixed B.

Put \(y=h u,\ j'=hj+s_r,\ q'=\operatorname{lcm}(hq,d)\). In the inner sum the arguments after the affine change are exactly the integers \(y+j'<k\le y+j'+hqR\) with \(k\equiv y+j'\bmod hq\). Split into the at most \(q'\) classes mod \(q'\) consistent with this condition. On each, ψ is constant. Each summand after summation over k is the original residueBinAverage (one residue mod \(q'\), length \(hqR\), starting at \(y+j'\)) times hq and the constant ψ. Squaring and summing over residue classes costs only a constant depending on h,q,d. The class itself may vary with u: bound by the sum over all classes. Enlarge the nonnegative outer sum from y multiples of h to all integers in \([A(B)hM,2A(B)hM)\), losing at most the fixed factor h in normalization. Apply all_residues_coarse_shifted_short_proved at scale \(hM\), length \(hqR(B)\), and shift bound \(hM_*(B)+hP^3\), which is permitted since the shift cap is **any function of B**. This proves (6). No use of a shift cap or an auxiliary modulus varying with M occurs. In particular this uses the centered marginal of the bare bin label, not a limit for a shifted double event.

For clarity, the rest of the upper argument is input substitution at the following concrete locations (full names and lines in the source ledger):

1. In CoarseCountingRowsDischarge the only inputs about the sequence are (6) and its coarse-weight sup bound \(2/\mathrm{channelMesh}(m)\). The pointwise smoothing-error comparison and subsequent row estimate are unchanged. CountingForwardEnergyDischarge applies this to each of a fixed finite collection of channels and uses the same bound for the other endpoint.
2. CountingPeriodicEnergyDischarge uses these row estimates, CountingModelMeanDischarge and CountingPrefixMeanDischarge use the row output and \(|Z|\le2\). Their periodic kernels, dyadic scale splitting and endpoint errors are test-independent.
3. FiniteCountingMeanDischarge employs test-independent sampling, fluctuation and ramp errors, the prefix estimate, and \(|Z|\le2\) in the sample comparison. ArithmeticBlockMeanDischarge only restricts to a prefix and bounds the boundary using the same sup bound. Each occurrence after the short-mean input is pointwise at (B,M) or an iterated limit of such estimates, so no step requires Z independent of B. The choice of τ comes from the sampling step, independent of r, ψ and Z.
4. Take \(L=10000\). The uniform arithmetic_block_energy_approximation compares \(\mathcal G/(BT)\) to the block average for **every** 2-bounded test at its own B,M, with error \(\le K(H/T+T/M_{\rm block})+\varepsilon\). Choose integer A large in terms of \(\delta\), \(H=\lfloor T/A\rfloor\), \(M_{\rm block}=AT\), making this error \(<\delta^2/16\) for small ε. Next use the sampling choice of \(0<\tau\le\mathrm{samplingTau}\); fix C above both upper and lower thresholds. Then take B sufficiently large and finally M large on the bad subsequence. The block averages are \(<\delta^2/16\) in absolute value for all finitely many r by steps 1–3. This contradicts (4)–(5), after paying diagonal and boundary errors \(<\delta^2/8\) each. This proves (1) subject to the cited source inputs.

## 6. Consequences and a precise obstruction

* **Single-coordinate AP.** Set \(f_X(n)=1_{d\mid n}\), ψ=1 and let the positive fixed h represent any desired residue modulo d. Then the centered sum of the bin observable on that residue is \(o(X)\), with O(h) endpoint corrections. This is useful even for a nonunit class.
* **Joint law on two-ended gcd classes.** In (1) allow \(f_X\) to test a fixed event of \(b_X(n)\) and any \(\gcd(n,d)\) condition. Upon expanding the center term, the two gcd conditions together are a union of fixed classes of n mod d; the single-coordinate AP conclusion supplies the first marginal there. This yields the product of both marginal masses times the density of the allowed classes. At h=2,d=6 the pair of gcd's actually distinguishes every residue: parity comes from n, and mod 3 either \(3\mid n\), \(3\mid n+2\), or neither. In particular the class \(6k-1,6k+1\) is covered. At a general prime \(p\ge5\) the remaining nonzero classes can coalesce, so this alone does not prove arbitrary *joint* AP restriction.
* **Visibility.** Rational fixed power cutoffs use the common denominator J, and finite combinations are allowed. If passing to arbitrary fixed real thresholds use monotone rational approximants and continuity of the marginal Dickman CDF. In the second bin an integer \(X< n+h\le X+h\) can have an unrecorded prime above X; discard those O(h) endpoints.
* **Not the missing sign.** Genuinely dense bins tolerate errors much larger than \(X/\log^2 X\). In (2), restricting \(u\) to primes destroys the first-label invariance: \(u\mapsto au\) with a fixed odd auxiliary multiplier does not preserve primality. A fixed-resolution bin near the top cannot force the whole integer prime. The conditional law under vanishing residual mass of small factors, the logarithmic rate, and the signed post-recentering composite term are unresolved. This paper reduction must not be reported as a proof of the twin-prime conjecture.
