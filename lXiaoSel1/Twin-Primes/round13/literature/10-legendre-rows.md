# R13–14 · Archive 10 on genuine integer gap-two rows

**Paper supplement to [§10 of the matrix](anon-matrix-08-12.md) by the repository seat.** This uses only the finite-field layer of the stated archive. It does not transfer the characteristic-three polynomial end theorem to integers. Static proof-term references, no Lean run.

## 1. Complete transform and exact local checks

Pin [OurGoldbachProofs/anon-manuscript, archive 10](https://github.com/OurGoldbachProofs/anon-manuscript/tree/ffde79a89b96c8f37aa0bcf49f5bcbf573722112/intermediate-lemmas/10-char3-top-reciprocity-and-kloosterman-collapse/lean) at ffde79a89b96c8f37aa0bcf49f5bcbf573722112, under intermediate-lemmas/10-char3-top-reciprocity-and-kloosterman-collapse/lean/. At [Kloosterman.lean:51–82](https://github.com/OurGoldbachProofs/anon-manuscript/blob/ffde79a89b96c8f37aa0bcf49f5bcbf573722112/intermediate-lemmas/10-char3-top-reciprocity-and-kloosterman-collapse/lean/Kloosterman.lean#L51-L82), Top3.besselKloosterman (64) uses Top3.fieldOrthogonality (57, applied at 67) and Top3.midpointCount (18, applied at 71). Its assumptions are any finite field of characteristic not two, any nontrivial additive character and any field element a. Product.lean:10–14 Top3.scaledBessel uses it; Top3.productTransform at 42 uses Top3.zeroShift and scaledBessel at 53–54; Top3.productCollapse at 57 uses productTransform at 61. Collapse.lean:22,26 Top3.Coordinates.completeSum uses productCollapse, and Top3.poissonKloosterman at 41 uses completeSum and topReciprocity at 64–65 plus poisson at 55. The last two declarations require polynomial coordinates over \(\mathbb F_3\), not used here.

For odd squarefree \(q>1\), \(e_q(x)=\exp(2\pi i x/q)\), write
\[
 \chi_q^*(m)=\prod_{p\mid q}\left(\frac{m(m+2)}p\right),\qquad
 F_q(h)=\sum_{m\bmod q}\chi_q^*(m)e_q(hm).
\]
Use \(z=m+1,\ d=1\) in each finite field, and \(h_p=h(q/p)^{-1}\bmod p\) by CRT. This gives
\[
 F_q(h)=e_q(-h)\prod_{p\mid q}\left[
  \sum_{t\in\mathbb F_p^\times}e_p\left((h_p/2)(t+t^{-1})\right)
       -p\,1_{p\mid h}\right].                               \tag{1}
\]
In particular \(F_q(0)=\mu(q)\); each local zero-frequency factor is \(-1\), not \(p-1\). The expression \(h_p/2\) cannot be replaced by \(-h_p\) except in characteristic three or at zero. For p=5 the symbol vector for \(m=0,\ldots,4\) is \((0,-1,-1,0,1)\). An independent small finite check compared (1) at all residues for q=3,5,15,35,105.

For a weaker-than-Weil but source-explicit bound take [openai/math at 0a7d702ba75db81ba09de7600adeefcd637588c1, Jacobsthal](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Jacobsthal/Primes/KloostermanPrimeBound.lean#L49-L61), under lean/OAI/NumberTheory/Jacobsthal/. OAI.Erdos970.ErdosKloosterman.sum in Estimates/PairCollisionCount.lean:23–25 has the same unit sum. Its fourth_norm_le in Primes/KloostermanPrimeBound.lean:49, using fourth_norm_identity at 55, requires a primitive additive character and at least one nonzero argument. Here \(e_p\) is primitive and both arguments are nonzero at \(p\nmid h\). The result gives
\[
 |F_q(h)|\le 3^{\omega(q)/4}(q/(q,h))^{3/4}.
\]
Its source use starts in Sieve/KloostermanPrimeExponent.lean:11,14, OAI.Erdos970.ErdosKloosterman.norm_le_three_quarters; the recorded calls through OAI.Erdos970.Erdos970Final.erdos_970_iterated_log at Conclusions/IteratedLogBound.lean:59–60 are steps 2–37 of the fourth_product_eq_norm chain in the R10 ledger. Ordinary completion therefore gives for consecutive integers t in an interval of length M and \((b,q)=1\)
\[
 \sum_t\chi_q^*(a+bt)=\mu(q)M/q+O(3^{\omega(q)/4}q^{3/4}\log(2q)).
\]
Here M is the integer count. The nonzero Fourier coefficients use the inverse of b, and the interval coefficients cost \(O(\log(2q))\) after normalization. No arbitrary extra weight on t is allowed.

## 2. A mixed test on the actual central Möbius residual

Take [R14 AA](../../round14/repository/central-joint-parts.md), including [its moving-cutoff version](../../round14/repository/central-joint-rankin.md). Its total-variation estimate survives inserting \(\chi_q^*(m)\), uniformly for **odd squarefree \(1<q\le X^{.003}\)**. This is not a sum over q or a positivity result. The proof below uses the complete transform and elementary Parseval, not any claim of a lower bound for twisted prime pairs.

The truncation exceptions and hard-profile approximation are unchanged since \(|\chi_q^*|\le1\). For the odd moduli k,l from the AA proof any \((kl,q)>1\) makes the summand zero. Otherwise write \(m=kb\); b is odd and \(kb+2\equiv0\bmod l\). The complete weighted sum on b modulo \(2lq\) at frequency h equals
\[
 (-1)^h e_l(-h\overline{kq})\ F_q(h\overline{2kl}).           \tag{2}
\]
Indeed specify \(m\equiv t\bmod q\), then b is 1 modulo 2, \(-2\bar k\bmod l\), \(t\bar k\bmod q\); CRT gives precisely (2). Direct finite checks of the phase used the q above, \((k,l)=(11,13),(17,19),(13,17)\), and \(h=0,1,3,5,7,15\). For \(l=1\) use the trivial phase. Poisson has \(Y=X/(2klq)\) instead of \(X/(2kl)\). The zero mode is multiplied by \(\mu(q)/q\); in (Z) use \(t_0=lq\le X^3\), and restrict l to units modulo q.

For \(h\ne0\) expand the function \(u\mapsto F_q(h\overline{2u})\) on the unit group into multiplicative characters, then set \(u=kl\). Its coefficient \(\ell^1\) norm is at most q. Indeed for \(p\nmid h\) the local squared average is at most \(p(p-2)/(p-1)\le p\) by finite Parseval, since the symbol vanishes at exactly two residues. For \(p\mid h\) that average is 1 by (1). Thus the squared average is at most q and character Cauchy costs \(\sqrt{q\varphi(q)}\le q\). The phase in (2) is now of Bettin–Chandee type with first variable \(kq\) and second variable l. The coefficients are supported on multiples of q in the first variable, so its Euclidean norm costs \(M_1^{1/2}X^{o(1)}\), **not** \((qM_1)^{1/2}\). The summation over the separated smooth amplitude and h is as in AA, since \(M_1M_2q\ll X^{1.011}\), so \(|h|>X^{.02}\) is negligible, and \(M_1M_2<X^{.99}\) gives \(Y\gg X^{.007}\). The remaining coprimality condition \((kq,l)=1\) is exactly allowed. For each h the multiplier costs q by the preceding paragraph; it is bounded before summation in h.

The two exponents in the moving-cutoff proof thus increase by at most
\((1+7/20+1/4)\cdot .003=.0048\) and \((1+3/8+1/8)\cdot .003=.0045\), respectively. They become \(.9916,.9535\), with room for the fixed epsilon and subpower costs. This proves the asserted test. On both nontrivial labels the result also holds for the prime-subtracted residual because neither argument is prime there. It does not show the sign of the remaining unweighted cells.
