# R78c | Arithmetic tensor geometry test, pass 1: the same +2 entry is not a new lane

**Scope.** Take the actual dyad \(X<n\le2X\), \(L=\log X,\ H=\mathfrak S_2X/L^2\), one fixed difference \(+2\). Set \(Y=1_{P^->X^a},\ f=Y i^{\Omega}\); the main case is [R77's test](../../round77/lead/fifth.md) \(a=.2,\ I_X=-\Im\sum f(n)f(n+2)/H\). No conjugation in this scalar. We use real component channels for its two cross terms. No randomization or movement of either arithmetic endpoint is assumed in this test.

**Source map.** OpenAI, Arithmetic tensor geometry, commit 0a7d702ba75db81ba09de7600adeefcd637588c1, [actual TeX lines 3405–3462](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L3405-L3462), especially label modular:eq:compress-shear and character orthogonality at lines 3446–3450. This is the paragraph visible around 3163–3211 in the indexed raw text view; physical source line 3163 instead lies in the six-point substitution. The target in the paper is a load statistic while preserving the tensor ([3464–3500](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L3464-L3500)). The arithmetic transfer and obstruction below are separate calculations, not assertions attributed to that paper.

## 1. One shear family, two different contractions

Index the odd t in the dyad by \((v,g,l)\), where v labels disjoint blocks, \(g\in\mathbb F_2^b,\ l\in\mathbb F_2^c\); pad by zeros if necessary. Put the two values at \(t\) and \(t+2\) on the **same** triple. Write A and B for arbitrary real channels on those positions. The common permutation \((g,l)\mapsto(ag+b_0,l+Mg)\), with a nonzero high-field multiplier, preserves \(\sum AB\) exactly, as well as both Euclidean norms. The following stronger issue survives averaging over the entire family.

First freeze the high permutation and absorb it into the arrays. Put \(t_0=2^b,\ s=2^c,\ \bar A_{vg}=s^{-1}\sum_l A_{vgl}\), and similarly for B. Fold by **summing** over the high indices to get \(A^M_{vl}=\sum_g A_{v,g,l+Mg}\). If M ranges over all binary linear maps uniformly, then
\[
 \mathbb E_M\langle A^M,B^M\rangle
 =\langle A,B\rangle+
 s\sum_v\sum_{g\ne h}\bar A_{vg}\bar B_{vh}.                            \tag{1}
\]
For \(g\ne h\), \(M(g+h)\) is uniform and independent of a uniform l, so the two translated low coordinates are independent uniform. For equal high indices they coincide identically. A shear list with nontrivial character bias at most \(\epsilon\) changes (1) by at most \((t_0-1)\epsilon\|A\|_2\|B\|_2\), by the cited Fourier identity and Cauchy over the distinct pairs. The bound also holds for any common distribution of high permutations if the low averages and correction are taken conditionally.

In particular after removing row means, the *exact full-list* expected folded Gram matrix equals the original, including its diagonal. Applied to several columns at once the stacked, normalized map \(A\mapsto (A^M/\sqrt{\#M})_M\) is an isometry on this centered subspace. Its operator norm there is exactly 1, not \(t_0^{-1/2}\). Dividing the folded sums by another \(\sqrt{t_0}\) requires multiplying the reconstructed scalar by \(t_0\). Discarding means without adding the correction changes the target. Thus an application of Cauchy after this averaging pays the original diagonal in full. This does not preclude bounding the *signed* folded cross terms using other information.

## 2. Single and joint moduli, before and after fixing the arithmetic support

For odd prime p, on the units the matrix \(1_{rs=-2\bmod p}\) is a permutation; subtract \(1/(p-1)\) entrywise and its norm is still 1 on the mean-zero subspace. For a squarefree odd d the corresponding independent CRT permutations still have full norm, also on pure tensors with a nonconstant coordinate. **The actual finite interval and the rough conditions are not that model.**

For a more stringent test write \(c_q(n)=\sum_{a\bmod q}^*e(an/q)\) for the Ramanujan sum, \(K_q(n)=\mu(q)c_q(n)\), q odd squarefree, including 1. The local factor of \(K_q\) is \(1-p1_{p\mid n}\). With no gates, the same interval Gram is
\[
 \sum_{X<n\le2X,\ n\ {\rm odd}}K_q(n)K_r(n+2)
 =\tfrac X2\,1_{q=r}\mu(q)+O(\sigma_1(q)\sigma_1(r)).                  \tag{2}
\]
Each prime in just one modulus gives zero over a period; at a common odd prime the mean is \(-1\) because the two forbidden classes differ. For the interval error expand over \(d\mid q,e\mid r\); the classes \(n=0\bmod d,\ n=-2\bmod e\) are incompatible unless \((d,e)=1\), and otherwise form one odd progression of step \(2de\). The exact floor errors are the first source of genuine cross-modulus coupling. On a product box \(n=uv\) with restricted u,v the same conditions instead require classes of v depending simultaneously on u, d and e. One may not use a uniform permutation for each box.

Now take all odd squarefree \(q\le D=X^\sigma,\ 0<\sigma\le a\), and \(w_q=1/\sqrt{\varphi(q)}\). On any double-rough hit \(K_q(n)=K_q(n+2)=1\) for **every** such q. Consequently for every weight A supported on those hits, with \(C_A=\sum A(n)\), the normalized matrix is exactly
\[
   \left(w_q w_r\sum_n A(n)K_q(n)K_r(n+2)\right)_{q,r}
                         =C_A w w^\mathsf T .                           \tag{3}
\]
In particular take the genuine signed \(A(n)=-\Im(f(n)f(n+2))\). Put \(G_D=\sum w_q^2,\ B_D=\sum w_q^4\) in this range. Then \(G_D\sim\frac12\log D,\ B_D=O(1)\), by the elementary Euler calculation in [pass 2](../../round79/correlation/atg-residual.md). The full norm is \(|C_A|G_D\); after removing **all equal-modulus** entries it is between \(|C_A|(G_D-B_D/G_D)\) and \(|C_A|G_D\), by the w Rayleigh test and absolute domination. The signed scalar recovered by w-contraction divided by \(G_D^2\) changes by exactly \(C_A B_D/G_D^2\) on deleting that diagonal. These identities include \(C_A=0\); no assumption that the unknown C is large has been made. When it is nonzero virtually all of the original signal is **off** that diagonal. No estimate based just on the equal-modulus diagonal, or a shared reordering, pays it.

The distinction from [R77c §3](../../round77/correlation/lww-diagonal.md) is important. In the empty-label Lü–Wang–Wu square the semiprime subrow has a *unique* ordered factorization, so removing the factorization diagonal removes the signal on that row. Here the lifted modulus matrix has the opposite property. Neither operation is a legitimate deletion of a known main term. The way to expose a computable main term is to expand an endpoint *before* imposing the second gate, retaining the compensator; this is done in pass 2.

## 3. Exact finite check

Run **py -3 -B round78/correlation/shear_check.py** with NumPy. At \(X=2^{20},D=16=X^{.2}\), all \(524288\) odd positions are used. There are 18247 positive and 7496 negative contributions, difference 10751. For \(q,r=3,5,15\), the unnormalized K matrices before and after the signed weight are
\[
 \begin{pmatrix}-524287&-3&-12\\9&-524282&4\\3&-8&524278\end{pmatrix},
 \qquad
 10751\begin{pmatrix}1&1&1\\1&1&1\\1&1&1\end{pmatrix}.
\]
Using all seven moduli including 1, \(G_D=89/40\), and the off-diagonal w-weight fraction is \(51520/71289\). For each block of 32 positions take 4 high indices and 8 low indices and enumerate all 64 shears. In the signed contraction (1), the folded total over all M is \(3798784=688064+3110720\); the first term is \(64\cdot10751\). After subtracting each low-row mean, the code checks (1) with zero correction for **all 36 entries** of the Gram on real, imaginary, and \(120\sum K_q/\varphi(q)\) channels at both endpoints. Integer arithmetic suffices. This is a finite check, not asymptotic evidence for the missing sign estimate.
