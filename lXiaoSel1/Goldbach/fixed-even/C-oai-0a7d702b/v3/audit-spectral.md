# C2 independent paper review

12 December 2026. Reviewer nt_scout. Author spectral. The SHA-256 of [the frozen manuscript](spectral/fu-modes-and-central-compression.md) is 3abfe110038b48d92c16a66e33275c2bf22b88ab8a8bb3cdf307defd4161378d, matching audit 06. Line references below use that file. I did not edit it or run Lean.

**Verdict.** The conditional argument for (1)–(12) passes this paper review with the stated global Dirichlet GRH and the cited analytic inputs. The two simultaneous norm assertions hold on the stated number of even integers in every sufficiently large dyadic interval, for each fixed triple of parameters. They allow exceptions at individual even integers. In particular no pointwise all-even Goldbach conclusion, full spectral-projection separation, formal acceptance or priority claim follows. I checked the stated source interfaces and the new argument, with the upstream analytic theorems taken as inputs. I did not independently reconstruct the upstream proofs in full.

## 1. Physical vectors and real polarization, lines 32–76

I checked [Li and Liu, especially Proposition 4.5, Proposition 7.4 and Theorem 7.1](https://hexagonmath.org/pdf/2612.01076v1), 59 pages, SHA-256 0aceed91d457c9050bbe224ecab3a43cd89501f40cddd7f7dfb5dd98633457d3. The Mellin companion is $\sqrt u f(u)$. Applying $1-u\,d/du$ gives $\sqrt u Df(u)$. In Fourier–Laplace density coordinates the representing vector for a real weight is proportional to this last expression at $u=e^{-\tau}/M$ divided by $w_{H,N}(\tau)$. This verifies both support and norm, including the $1/(2\pi)$ factor. Replacing $M=N$ by $2N$ and $f(u)$ by $\sqrt2 f(2u)$ preserves the vector exactly.

[Fu's R manuscript, lines 87–117](https://github.com/RaymondVoldemortFu/li-liu-spectral-hypotheses-lean/blob/56090686f4dcc16147ea74548d52184b2cfa89cb/paper/R/refutation-of-R.tex#L87-L117) gives a quadratic identity and the **sum** of two mixed entries. The reality step in line 67 is essential. Write $JH(s)=\overline{H(\bar s)}$. The boundary measure is invariant under conjugation, and Li–Liu Proposition 4.5 gives $E_N(\bar s,\bar z)=\overline{E_N(s,z)}$. Thus $JT_N=T_NJ$. Real test vectors are fixed by $J$, so their entries are real. Polarizing on the real span and extending complex linearly now gives the claimed entries, including $-B_N/(2N)$ at the two Fu tests. In the scale-$2N$ variables a translate or reflection by $\ell/2$ requires physical coordinates congruent up to sign modulo $N$. The central and outer distances to $N\mathbb Z$ have disjoint ranges. This kills the model as well as the arithmetic terms. On scale $N$ only the reflection at one survives, with the sign in (4).

This verifies both zero blocks in (2). It does not give $T_N$-invariance. The matrix in line 69 has eigenvectors proportional to $(1,1,\pm\sqrt2)$ for its two nonzero eigenvalues, so even exact mixed-block vanishing cannot generally separate full spectral projections.

## 2. Repository inputs, lines 78–136

I inspected [the exact arc statement](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/27e2eee7093776069bc4424a6689aaebe1b8a89c/lean/Conjectures/Goldbach/LiLiuSquareRootExceptionalSet.lean#L140-L154), with logScale defined at line 16, and [the generating function and its conventions](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/27e2eee7093776069bc4424a6689aaebe1b8a89c/lean/Conjectures/Goldbach/GrhGoldbachExceptionDensity.lean#L3114-L3115) at lines 3114–3115, 3207–3208, 4838–4839 and 6037–6044. The input is uniform for $X\ge256$, $q\le\sqrt X$ and $|\beta|\le 2/(q\sqrt X)$, with positive frequencies, the indicated exponential smoothing and denominator $X^{-1}-2\pi i\beta$. The source takes GRH for all characters. The primitive version supplies this in the open strip by the Euler factors of the imprimitive lift. The dyadic argument needs conductors unrelated to any single target $N$.

The chosen $J$ has $4J/X<J^{-2}$ and $3J^2\le 2\sqrt X$, so the common arcs are disjoint and every shifted evaluation there is covered. Off these arcs only $F_0$ needs a pointwise estimate. Dirichlet approximation at height $\lfloor\sqrt X\rfloor$ fits the factor 2. For $q>J$ the model is at most $O(XL/J)$, and for $q\le J$ outside the common arcs it is $O(X/J)$. The product split in (7) consequently costs $O(X^{3/4}L\sqrt{XL})$ in $L^2$ uniformly in $j$.

The complete profile integral is the convolution of two one-sided exponentials, one modulated by $e(jx/X)$. This gives the positive phase in line 121. Bounding the truncated integral and Ramanujan series separately costs at most $O((X/J)(B(N)+C(N)))$ per coefficient. To check the worse average in line 132, on prime powers $(1+vA(p))^2\le (v+1)^2 A(p)^2\le\tau_4(p^v)A(p)^2$. In the expansion of $A^2$ the local first correction times $\tau_4(p)/p$ is $O(p^{-2})$, hence summable. This gives $\sum_{N\le X} C(N)^2\ll XL^3$. The nonunit deletion costs at most $O(L^4)$ per coefficient since at most $O(L)$ prime bases and $O(L)$ exponents occur. Bessel followed by division by $Ne^{-N/X}\asymp X$ proves (6), including $j=0$.

## 3. Fourier tail, Hilbert–Schmidt sum and prefix, lines 138–184

The constant continuation of $K_N$ contributes the boundary value $d_0$ in integration by parts. Its mean equals $(1-h_N/2)d_0$ by reflection. Since $X$ is integral and $m<N<X$, distinct atomic positions give distinct residues mod $X$. The total energy in one frequency period is bounded by
$$
\frac{16}{X}\sum_{m,n<X}\Lambda(m)^2\Lambda(n)^2\ll XL^2 .
$$
The first incomplete period beyond $J$ therefore contributes $O(XL^2/J^2)$ after squaring the factor $1/j$. Later periods contribute $O(L^2/X)$. The continuous part contributes $O(X/J^3)$ and the boundary term $O(X^{1/2}L^3/J)$. Negative indices have equal magnitudes. These estimates and the convergent low-frequency sum with weights $j^{-2}$ give (8), since $h_N\ge1/4$.

For the central completion let $E_u x=f(u)$, $Ax=f'$, $A_Rx=f'(1-\cdot)$, $Bx=H_N f$, $B_Rx=H_N f(1-\cdot)$. The norm controls $H^1_0(I)$ uniformly by the displayed integration by parts at line 155. Thus $A,A_R$ are bounded and $\sup_u\|E_u\|=O(1)$. For any finite orthonormal family $(x_i)$, Bessel gives
$$
\sum_i\|Bx_i\|^2=\int_I |H_N(u)|^2\sum_i |E_u x_i|^2\,du
\le \sup_{u\in I}\|E_u\|^2\,\|H_N\|_2^2 .
$$
The reflected map obeys the same estimate. The central compression is $B_R^*A-A_R^*B$, first on the dense tests and then by continuity. Its Hilbert–Schmidt norm is $O(\|H_N\|_2)$, without a factor for the dimension or the number of moduli. This proves (3).

For (9) the nonnegative fourth-power kernel has degree $2(m-1)\le J$ and integrated tail $O((1+Jd)^{-3})$. Each endpoint costs $O(L^2(1+X/J)/N+S_N/J)$, including atoms exactly on the endpoint. This gives $O(L^2/J)$ uniformly in the prefix. The low-frequency sum costs $O(X^{1/4}L^{5/2})$ in $\ell^2_N$ by (6), which dominates the grid error. For (10) the weighted energy expansion has the extra nonnegative term $\int tvv'|f|^2$. Hardy at the right end applied to $tg$ gives $\|g/(1-t)\|_2\le\|g\|_2+2\|(tg)'\|_2$. This controls both reflected products for complex tests by Cauchy–Schwarz. [Fu's endpoint proof](https://github.com/RaymondVoldemortFu/li-liu-spectral-hypotheses-lean/blob/56090686f4dcc16147ea74548d52184b2cfa89cb/paper/S/hypothesis-S.tex#L283-L300) uses half-open prefixes. Switching to closed prefixes leaves the integrals unchanged and the uniform grid estimate already includes the endpoint convention. The exceptional counts in line 184 follow by Chebyshev.

## 4. Counting the same moduli, lines 186–227

[Yilin Liu, Theorem 1.1](https://hexagonmath.org/pdf/2611.00788v1#page=1) has the dyadic count for the full norm and a small-prime representation conclusion. That theorem alone does not locate the entries in $F$. The manuscript checks this additional requirement via [Fu's row and transfer argument](https://github.com/RaymondVoldemortFu/li-liu-spectral-hypotheses-lean/blob/56090686f4dcc16147ea74548d52184b2cfa89cb/paper/R/refutation-of-R.tex#L120-L191). Fu's particular final scale and extraction of a single center would not by themselves imply a lower count in every dyadic interval.

I checked the row sign. Since $h=m-a$ is odd, the two lower-layer residue counts have equal density modulo $2d$. Their weighted difference is $O(1)$ per subset per $m$. The layer $k$ leaves only the second indicator with coefficient $-(-1)^k=+1$. The selected odd multiple $y$ lies in $[3P-P/32,3P+P/32]$. Consequently the prime interval of length $H/2$ lies inside $[7P/5,8P/5]$ and gives $2H<h\le3H$. The PNT endpoint error is uniformly $o(P)=o_k(H)$ since $k$ is fixed before $X$ grows. The lower layers lose $O_k(s^{k-1}P\log P)=o_k(s^kH)$. This proves (11).

**A second derivation of (12) from the repository arc estimate.** This avoids needing a separate progression input for the changed scale. Take $G(u)=e^u g(u)$, $\widehat G(\xi)=\int G(u)e(-\xi u)\,du$, and for a unit residue $v$ write
$$
A(v)=\sum_{n\equiv v\bmod Q}\Lambda(n)g(n/X)
=\frac1Q\sum_{a=0}^{Q-1}e(-av/Q)\int_{\mathbb R}\widehat G(\xi)F_X(a/Q+\xi/X)\,d\xi .
$$
Absolute convergence follows from exponential damping and smoothness. Reduce $a/Q$ to denominator $q\mid Q$. For $|\xi|\le X^{1/4}$, $Q=X^{o(1)}$ ensures $|\xi|/X\le2/(q\sqrt X)$. Apply (5). The omitted tails for the original function and for the extended main profile are $O_g(X^{1/4})$ by $|\widehat G(\xi)|\ll_g(1+|\xi|)^{-4}$ and the bound $O(X)$ for both functions. The integral of the main profile is
$$
X\int_{\mathbb R}\frac{\widehat G(\xi)}{1-2\pi i\xi}\,d\xi
=X\int_0^\infty e^{-u}G(u)\,du=X\int g .
$$
Since $c_q(v)=\mu(q)$ for unit $v$, its coefficient is
$$
Q^{-1}\sum_{q\mid Q}\frac{\mu(q)c_q(v)}{\varphi(q)}
=Q^{-1}\prod_{p\mid Q}\left(1+\frac1{p-1}\right)=\frac1{\varphi(Q)}.
$$
Thus $A(v)=X\int g/\varphi(Q)+O_g(X^{3/4}L)$ uniformly in unit $v$, and the same holds for the unit average $U$. In particular $U\gg_g X/Q$. Translating by $\pm m$ costs $O_g(P\log X)$ per sign. A contributing prime in the translated support exceeds $m,Q$, so deleting nonunit classes or enforcing $(m,N)=1$ costs at most the proper-power weight $O(\sqrt X\log X)$. After summing over $m$, the error is $O_g(P\log(2P)(X^{3/4}L+\sqrt X\log X+P\log X))=o(X/Q)$. This independently proves the lower bound needed in (12). For the stated $Q$ even $L\ll Q^2$ eventually by the PNT in $(z,2z]$.

**Simultaneous lower bound.** The broad support in $(3X/8,5X/8)$ is inside $[Y,2Y]$ for large $Y$ and $Q$ forces even parity. At most $2X/Q$ centers contribute, so those with $B_N\le cR$ account for at most $2c XR/Q$ in the upper direction. Each remaining summand is $O(P\log X)$. Hence at least $\gg_k XR/(QP\log X)$ centers remain. The fixed normalization of the test on an interval of length $3H$ meets [the public ShiftTest conditions](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/27e2eee7093776069bc4424a6689aaebe1b8a89c/lean/Conjectures/Goldbach/LiLiuHypothesisSRefutation.lean#L11569-L11576). It cancels in the mixed quotient, giving $\sqrt N\|P_F T_NP_F\|\gg_k t^{3k}\sqrt H/P\gg_k t^k$. The strict inequality $k\epsilon/8>D$ absorbs all constants.

The ratio of the lower count to $Y\exp(-(\log Y)^\epsilon)$ tends to infinity because its logarithm is bounded below by $(\log Y)^\epsilon-O_k((\log Y)^{\epsilon/2}+\log\log Y)$. The ratio of the combined exceptions to that same target tends to zero because $1/2+2\rho<1$. Subtraction thus yields the literal coefficient one in (1), simultaneously with (10) at the claimed threshold. No independence assumption enters. Neither $\rho=1/4$ nor a single set working uniformly for unbounded $D$ is asserted.

## 5. Interpretation

By Li–Liu (2.28), a prescribed width $\eta=1/(4\log^jN)$ would imply $N\|T_N\|^2\ll(\log N)^{j+5}$ using the loose $S_N\ll\log^2N$. Hence $2D>j+5$ suffices to contradict that prescription. [The public refute_S](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/27e2eee7093776069bc4424a6689aaebe1b8a89c/lean/Conjectures/Goldbach/LiLiuHypothesisSRefutation.lean#L14408-L14414) takes an eventual width lower bound for one fixed $j$. [Fu's sparse prescriptions](https://github.com/RaymondVoldemortFu/li-liu-spectral-hypotheses-lean/blob/56090686f4dcc16147ea74548d52184b2cfa89cb/paper/S/hypothesis-S.tex#L43-L65) alter the width at selected records. Neither implies failure for $h(N)=\log N$ or for every admissible prescription. The count above gives no distribution theorem for the least records.

The two bounds in (1) are compatible in magnitude since $(\log N)^D/\sqrt N=o(N^{-\rho})$. The implication excluded here is that the large opposite-shift entries force a central Goldbach failure. [Positive rank](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/27e2eee7093776069bc4424a6689aaebe1b8a89c/lean/Conjectures/Goldbach/LiLiuMissPositiveRankSqrtLower.lean#L303-L312) starts with small central mass, and [the signed tail reduction](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/27e2eee7093776069bc4424a6689aaebe1b8a89c/lean/Conjectures/Goldbach/LiLiuMissSignedTailBumpReduction.lean#L582-L593) requires large bump mass. The global norm obstruction supplies neither premise. The remaining issue is a signed bound at a prescribed center or another argument excluding individual exceptions.
