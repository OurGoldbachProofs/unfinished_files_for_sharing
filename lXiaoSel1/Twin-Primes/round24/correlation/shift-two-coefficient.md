# R24a · A coefficient substitution for shifted products at gap two

**Paper derivation for independent review.** The source estimate [Hughes v1, Theorem 28, §8](https://arxiv.org/html/2612.15815v1#S8) does **not** have the statement below. We extract its proof with a different final major-arc input. This is not a replay of its upstream operator or a formalization. The centered long-axis checks are based on [OpenAI PP, §2, lines 8–21 and 185–197](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Prime-Predecessors-with-an-Even-Number-of-Prime-Factors-September-17-2026/build/sections/02-long-prime.tex#L8-L21), pinned local text, as in [R7](../../round07/repository/type-ii-audit.md). The R7 shift-one criterion itself is **not** used as a shift-two black box.

## 1. The extraction

Let \(L=\log X\), \(c=2\), \(0<\vartheta<1/2\), \(0<\kappa<\min(\vartheta,(1-2\vartheta)/3)\),
\(Z_*=\exp(L^{1-\kappa})\). Use the bands, starts, product \(a\in A_{\mathcal T}\), prime-factorized \(\xi(a)\), and one-bounded arbitrary \(\gamma(h)\) of Hughes [§2](https://arxiv.org/html/2612.15815v1#S2) and Theorem 28. For either fixed sign \(\nu=\pm2\), require \(M_1M_2\asymp X,\ M_1,M_2\ge X^{1/6}\). Take
\[
 |\alpha_v|\le 1,\qquad |\beta_p|\le L^C
\]
supported on \(Z_*\)-rough integers in the respective dyads (p is an integer index). Suppose for every fixed \(A,B>0\), on every subinterval I of the first dyad,
\[
 \max_{\substack{\chi\bmod d,\ d\le L^B\\|\tau|\le X^{7/5}}}
   \left|\sum_{v\in I}\alpha_v\chi(v)v^{i\tau}\right|
 \ll_{A,B} M_1 L^{-A}.                                                    \tag{1}
\]
A fixed multiplicative constant in the coefficient bound can be removed by normalization. For any fixed \(D_*>0\), there are the fixed number of bands K and start constant of the proof of Hughes Theorem 28 such that
\[
 \left|\sum_h\gamma(h)\sum_{a\in A_{\mathcal T}}\xi(a)
        \sum_{vp-\nu=ah}\alpha_v\beta_p\right|
       \ll X L^{-D_*}.                                                    \tag{2}
\]
Use the source shift \(-\nu\). All \(K\) chosen bands must really occur; (2) gives no unmarked estimate.

Here are the precise substitutions, with line locators referring to the arXiv v1 HTML extraction, and equation numbers for the original.
* The Cauchy square through (8.1), lines 810–825, uses the endpoint divisor bound and the two coefficient suprema. In the determinant kernel, the endpoints are given explicitly by the coefficient \(\alpha_{P_1/\prod G}\overline{\beta}_{P_2}\) times a phase (lines 854–860, (8.3)–(8.4)). Primitivity for nonzero determinant uses roughness of the **second** axis, and the zero determinant loss is estimated absolutely (861–863). The good-state test and the operator moment do not use \(\alpha\); Cauchy/Hölder and the removal of endpoint projections in (8.10)–(8.12), 909–932, use only the displayed norms, absolute collision bounds and harmonic-list weights. Thus the raw minus major term continues to satisfy the same square bound. No positivity assumption on the first axis is introduced.
* In the major calculation (933–964), both axes are now units for every arc denominator \(q\ll_\nu L^{A_0}\). Consequently \(s_0=s'_0=1\) in the source notation. The reduction to six characters and the product mean square (8.14) use the same divisor bound on the coefficient at a product; the tails restrict the two long frequencies to \(\le 2(M_1M_2)L^{A_0+1}\), within (1). The damping polynomial from a single chosen prime group and the arbitrary second-axis estimate of Lemma 34 are unchanged. On the small polynomial region use (8.14) as before. On the complementary exceptional intervals, replace **only the last step** of (8.15), lines 960–963 (the decomposition of \(v\) into a smooth part and a Möbius rough part and application of Lemma 30), by \(|M_\alpha^{(1)}(t)|\ll L^{-A'}\) from (1). The same holds for the conjugate coefficient at the reflected frequency. This is at least as strong as the old bound \(L^{1-A'}/s_0\) with \(s_0=1\); Lemma 34 still furnishes the required second-axis integral on precisely those intervals. The frequency u from the Mellin transform of the band cutoff shifts the **band polynomial**, not \(M_\alpha\). The condition need not hold up to the paper's convenient \(X^2\), only up to the retained rectangle. The choices in lines 932 and 964 then close without a new dependence on band positions. This proves (2) from the cited argument.

## 2. Two explicit centered first axes

Write \(a_0=.265,\ b_0=.37,\ t=\log_X v,\ V=\prod_{\ell\le Z_*}(1-1/\ell)\). Use \(X^{.48}\le M_1\le X^{.76}\). Put
\[
 \begin{split}
 J_2(v)&=1_{\mathbb P}(v),\quad d_2(t)=1/t,\\
 J_3(v)&=\frac12\sum_{\substack{qr=v,\ q,r\ {\rm prime}\\q,r>X^{a_0}}}
                   \left(\frac13+\frac16 1_{\max(q,r)>X^{b_0}}\right),\\
 d_3(t)&=\frac12\int_{a_0}^{t-a_0}
             \left(\frac13+\frac16 1_{\max(u,t-u)>b_0}\right)
                          \frac{du}{u(t-u)}\qquad(t>2a_0),
 \end{split}
\]
and set \(d_3=0\) otherwise. For either index k put
\[
 U_k(v)=\frac{d_k(\log_X v)}{L V}\,1_{P^-(v)>Z_*}.
\]
The amplitudes \(d_k\) are bounded and piecewise Lipschitz, including at the onset of the two-prime range. For large X, both \(J_k\) and \(U_k\) are one-bounded and \(Z_*\)-rough. We claim \(J_k-U_k\) satisfies (1) **through \(|\tau|\le X^2\)**, on the specified dyads.

For small \(|\tau|\le L^{B_1}\), with \(B_1\) any fixed number, first consider \(\tau=0\). On primes use Siegel–Walfisz on each interval. On the ordered two-prime term use the same result successively, fixing the other prime or real variable; the threshold on the maximum is a difference of rectangles and the product interval leaves an interval. Prime ranges are \(\gg X^{a_0}\); summing dyads and prime reciprocals uses at most log powers. If the character is nonprincipal the main term vanishes; if principal the density is \(d_k(t)/L\), to arbitrary inverse-log accuracy relative to \(M_1\). In the two-prime case the change of variables \(q=X^u,\ v=qr\) gives the displayed integral. For \(U_k\) expand the rough indicator through a Bonferroni depth \(J=\lceil C_1\log L\rceil\) with \(C_1\) sufficiently large for any desired log precision. The absolute remainder over the dyad is bounded by
\[
     O\big(M_1(\log\log Z_*+O(1))^{J+1}/(J+1)!+Z_*^{J+1}\big).
\]
Here \(Z_*^{J+1}=X^{o(1)}\). Each surviving divisor gives either zero on a nonunit character argument or a complete-period sum with endpoint cost \(O(d)\); for the principal character all rough numbers already are units. The untwisted principal density is V before multiplication by the displayed profile. These checks survive small \(\tau\) by partial summation at a cost \(O(1+L^{B_1})\), choosing the precisions after \(B_1\).

For \(|\tau|\ge L^{B_1}\), choose \(B_1\) sufficiently large, with \(A,B\) fixed first. On a long prime axis use the PP long-prime estimate cited above with exponents .20 and .90, replacing the reciprocal weight by partial summation. If there is another prime, fix it, use the estimate on the remaining dyads and sum with the harmless harmonic cost. On the rough axis repeat the same Bonferroni expansion. For each surviving divisor \(e\le Z_*^J\), the remaining length scale \(N=M_1/e\) exceeds \(X^{.47}\) eventually. Up to \(|\tau|\le\exp(L/(\log L)^2)\), a residue progression has bound \(O(N/(d|\tau|)+1+|\tau|)\) by comparison to the integral. Above this point apply the logarithmic-phase-on-progressions estimate, PP lines 185–197. The sum of reciprocal divisors is \(O(\log Z_*)\); their number times the elementary endpoint error after summing residues is \(X^{o(1)}\). Partial summation of the profile costs only a bounded factor. This proves the claim, with \(Z_*\) **larger** than the cutoff of R7, because the surviving divisor bound is still \(X^{o(1)}\).

Finally \(X<vp-\nu\le2X\) can be imposed by Perron at half-integers with real part \(1/L\) and height \(X^{3/2}\). For \(vp\asymp X\) the pointwise error is \(O(X^{-1/2})\); sum it absolutely using the divisor bound for both factorizations. The Mellin cost is \(O(L)\). The \(v^{-1/L-i\tau'}\) factor preserves (1) by partial summation and \(|\tau'|+X^{7/5}<X^2\); the p factor only needs its supremum. Thus the gap-two product cutoff may be imposed without requiring a uniform interval treatment of both variables simultaneously. The sum over the \(O(L^2)\) possible dyad pairs is harmless by choosing \(D_*\) first. This completes the coefficient substitution, not the evaluation of \(U_k\).
