# R46 · Spectral completion on two arbitrarily selected prime pools, one subpower

**Paper extension.** The extra input here is the actual multilinear Kloosterman estimate in [Pascadi v2, Lemma 4.1 and (3.1)](https://arxiv.org/html/2505.00653v2#S4), taken as stated, not re-proved. We use the arrangement of the nonnegative square in the proof of Lemma 4.2 but derive the needed special case directly from **4.1**. No extension of Proposition 4.4 to a nonsmooth or non-Siegel–Walfisz input is assumed. This is independent of the elementary [reciprocal bound](reciprocal.md); the latter remains useful for its explicit power in e.

## 1. Range, zero frequency and the reduced square

Use [R45 micro-dispersion](../../round45/repository/micro-dispersion.md) with \(\log N\asymp L^\alpha,\ L=\log x,\ 0<\alpha<1\) fixed. For each fixed \(0<\eta<1/100\) the same conclusion (1) holds for
\[
       r\le x^{3/8-\eta},\qquad s\le x^{1/4-\eta},\qquad
       d=5/8-2\eta,\qquad e\le x^\gamma,                             \tag{1}
\]
for some sufficiently small **fixed** \(\gamma=\gamma(\eta)>0\). In particular it holds for \(e=x^{o(1)}\). All support conditions on the other moduli and the 1-bounded, independently selected coefficients are unchanged. The limit on e here is existential, not the exponent .09 of reciprocal.

The full proof in micro-dispersion §§1–2 still applies since \(M/(jrs)>x^{.37}\) eventually; keep \(\gamma<.01\). Use the additional raw-square discard \((f,c)>1\), with \(f=(n_1-n_2)/j\ne0,\ c=n_1r_2s_2\) as there. Indeed \(n_1\) cannot divide f since \(n_1\ne n_2\) are primes. Any offending prime \(\ell\) divides \(u_2=r_2s_2\), so \(\ell\ge w\), \(j\ell\mid em n_2-a\), and \(j\ell\mid n_1-n_2\); hence \(j\ell\mid em n_1-a\) too. The same base-tuple Cauchy bound used to discard shared primes between \(u_1,u_2\) gives arbitrary log savings. Restoration at zero frequency costs \(O(L/w)\) in relative terms, by fixing the two distinct primes and summing the dyadic harmonic bound over the prime factors \(\ell\ge w\) of f.

Use R45 (3) and its Poisson truncation with \(H_0=C_0L^6 J R^2 S^2/M\), dropping its first phase. It still costs \(O(L^6/(ex))\) per frequency and \(H_0\le x^{1/4+o(1)}\). If there is a nonzero frequency, then \(S\ge x^{1/8+\eta-o(1)}\) and \(R\ge x^{1/4+\eta-o(1)}\) by (1). We always work in this case. Fix \(j,n_1,n_2\). Smoothly partition the nonzero frequencies into pieces \(\psi(|h|/H)\), \(1\ll H\ll H_0\), taking the two signs separately. A smooth dyadic partition of unity on the positive half-line can be stopped just beyond the truncation at a negligible Gevrey tail. Change signs of a in the oscillation as necessary so that the h and f variables inside the coming Kloosterman phase are positive.

The outside amplitude is \(M/(J R^2 S^2)\). To separate h without losing smoothness, set \(Z=JR^2S^2,\ y=ju_1u_2/Z\asymp1\). Use the exact Fourier representation
\[
       y^{-1}\widehat\Phi(hM/(Zy))
             =\int_\mathbb R\Phi(vy)\,{\rm e}(-vhM/Z)\,dv .
\]
Here v ranges over a fixed compact set. The \(s_1/S\) derivative of \(\Phi(vy)\) is uniformly bounded. As in R45 §3 use the fundamental theorem of calculus in this variable to reduce to uniform cutoffs on \(s_1\); all remaining outer weights are bounded. The mod-e phase in R45 (3) is separated by fixing \(s_1\bmod e\) and \(j r_1 c\bmod e\) among units. This gives at most \(e^2\) choices. Its product with the Fourier twist is \({\rm e}(h\omega)\) where \(\omega\) is a rational with denominator dividing e plus \(O(M/Z)\); signs are harmless. Thus
\[
                T_H(\pm\omega)\le e+H\|e\omega\|
                             \ll e(1+L^6).                          \tag{2}
\]
This is where the small exponent on e will be used.

For one choice of residues and cutoffs write \(\mathcal V\) for the normalized sum over \(r_1,r_2,s_1,s_2,h\) with the outside amplitude removed. Cauchy on \(r_1,r_2,s_2\), followed by \(b=e n_2r_1,\ c=n_1r_2s_2\), gives
\[
             |\mathcal V|^2\ll x^{o(1)}R^2 S\,\mathcal W.             \tag{3}
\]
Here \(B\asymp eNR,\ C\asymp NRS,\ F=|f|\ge1\), and we have enlarged the outer nonnegative square to
\[
 \mathcal W=\sum_{\substack{b,c,f'>0\\(b f',c)=1}}
   P(b/B)P(c/C)P(f'/F)
    \left|\sum_{(s,c)=1}\lambda_s
        \sum_h \psi(h/H){\rm e}(h\omega)
                  {\rm e}\!\left(\frac{ahf'\overline{bs}}c\right)\right|^2.
\]
The function P is a fixed nonnegative smooth majorant on the indicated scaled dyadic ranges, supported in a compact subset of the positive reals. The inner 1-bounded coefficient is supported on \(s\sim S\), contains the residue condition, the original restrictions and cutoff, and is independent of b,c and \(f'\). Indeed \(r_1\) is determined by b, \(r_2,s_2\) have multiplicity \(x^{o(1)}\) absorbed before enlargement, and the only coupling to the inner s is \((s,c)=1\). In particular \((b,c)=1\) follows from the original coprimalities even though \(n_1\) may divide \(r_2s_2\). The additional discard permits \((f',c)=1\) at the original value of \(f'\); the smooth sum over this new variable only enlarges. The phase \(\omega\) no longer depends on any of b,c,\(f'\) in this enlarged sum.

## 2. The spectral input and its cost

Put \(v\equiv b\overline{f'}\bmod c\). In the nonnegative square use the phase \(ah\overline{vs}/c\), sum over all unit v with \(b\equiv vf'\bmod c\), then **drop** \((f',c)=1\) and \((b,c)=1\) subject to this congruence. Expand the square only now. Name the first s variable \(s_2\) and the second \(s_1\), so the resulting difference is \(\ell=h_1s_1-h_2s_2\). The diagonal \(\ell=0\) has \(O(HS x^{o(1)})\) choices and the congruence permits at most \((f',c)\le O(F)=x^{o(1)}\) values of v. It therefore costs
\[
           \ll x^{\gamma+o(1)}R^2 S^2 H.
\]
Relative to \(R^2 S^3\) this is \(\ll x^{\gamma-3\eta+o(1)}\) since \(H/S\ll x^{o(1)}R^2S/x\).

For \(\ell\ne0\) Poisson in b produces the amplitude
\((B/c)\widehat P(k B/c)\) and the Kloosterman sum
\[
                       S(f' k\overline{s_1s_2},a\ell;c).
\]
Indeed the variable in the complete sum may be taken as \(v s_1s_2\) among the units of c. For \(k=0\) the Ramanujan bound \((a\ell,c)\), summed in c at fixed nonzero \(\ell\), gives cost \(\ll x^{\gamma+o(1)}R H^2 S^2\). The ratio is \(\ll x^{\gamma+o(1)}R^3S^3/x^2\le x^{\gamma-1/8+o(1)}\).

Fix a small \(\epsilon>0\) before taking \(\gamma<\epsilon/2\). On the nonzero k range omit \(|k|>x^\epsilon C/B\) at negligible cost by rapid decay. Split signs and use smooth dyadics \(K\ll x^\epsilon C/B\le x^{\epsilon+o(1)} S\). Factoring out \(B/C\), the smooth weight in \((f'/F,|k|/K,c/C)\) is compactly supported at scale one and has uniformly bounded derivatives: in particular all powers of \(kB/c\) multiplying derivatives of \(\widehat P(kB/c)\) are harmless. The two h weights have frequencies \(\omega,-\omega\), which satisfy the hypothesis of Pascadi Lemma 4.1 by (2). The signs of k can be put into a by the simultaneous sign symmetry of the Kloosterman sum; a is still bounded and nonzero. The outer \(s_1,s_2\) coefficients depend on those indices only and the lemma sums the absolute value separately at each such pair. There is no dependence of \(\omega\) on the k or c summation.

Thus for \(\theta=\theta_{\max}\le7/32\) that lemma gives the following upper bound for this portion of \(\mathcal W\), logarithmic costs included in \(x^{o(1)}\):
\[
 x^{O(\epsilon)+o(1)}\frac B C
 \left(1+\frac{C\sqrt F\sqrt{H+S}}{S^2 H}\right)^\theta
 \sqrt{H^2 S^3(H+S)FK}
 \left(\frac{C^2}S(FK+S^2)(H+S)+FKHS\right)^{1/2}.
\]
Here \(F=x^{o(1)}, H\le S,\ B/C\ll x^{\gamma+o(1)}/S\). The two square roots cost at most \(x^{O(\epsilon)+o(1)}H S^{5/2}\) and \(x^{O(\epsilon)+o(1)}R S^2\) respectively. Dividing by \(R^2 S^3\) leaves
\[
     \ll x^{O(\epsilon)+\gamma+o(1)} A(1+A^{-1})^\theta,
       \qquad A=\frac{H\sqrt S}{R}
                    \le x^{o(1)}\frac{R S^{5/2}}x
                    \le x^{-7\eta/2+o(1)} .
\]
By (3) the squared ratio to the target of R45 §3, before restoring the two residue splits, is bounded by \(x^{o(1)}\mathcal W/(R^2 S^3)\), as \(O(N^2)\) choices of \(j,n_1,n_2\) are available. Restoring residues costs at most \(e^4\) in the square. For fixed \(\eta\), take \(\epsilon\) sufficiently small, then \(\gamma>0\) sufficiently small. The diagonal, zero k and spectral exponents all stay strictly negative, finishing (1).

## 3. Application to the number of prime factors

Repeat [strict-micro §§1–3](../../round45/lead/strict-micro.md) with the level \(x^d\) in (1), using the two separate factors \(x^{3/8-\eta},x^{1/4-\eta}\) and the tiny presieve slot. The omission and artificial reinsertion of the small prime band are permitted, \(B\) for the original low-conductor cutoff can again be chosen after the target log saving, and the dimension and positivity checks are unchanged. The resulting normalized selector price is \(k=2/d\to16/5\) as \(\eta\downarrow0\), still with \(k/(R_0-2)+o(1)\) additive error. Prime axes have the relative widths and fixed classes of [one-pool](../../round45/lead/one-pool.md).

Use the conclusion of [low-omega §1](low-omega.md), **replacing** its hypothesis by
\[
                   n\ge K+1,\qquad n>5.26(K-1).                     \tag{4}
\]
Here K denotes the band count of Hughes v1 Thm. 36 in low-omega, *not* the dual frequency scale of §2. Indeed its variance proof with the additional [excess clipping](../../community/batch13/excess-clip.md) gives, if successes are negligible,
\[
 D^2+\frac{K-1}{n}(kD-D^2)\ \ge\
          k C_* D+\frac{k^2}{4}(1/4-C_*)
\]
up to arbitrarily small fixed tolerances. To recall why k is valid in this integrated cost, for fixed outside factors the set of micro primes on which the q-averaged F exceeds k is an allowable single-axis selector. Hence the *average* positive excess is at most \(k/(R_0-2)+o(1)\), while \(F\le4+o(1)\) everywhere. No pointwise replacement of 4 is made. With \(k=16/5,\ D=1\) the right side minus 1 is \(.64 C_*-.36>.418608\) whereas \(2.2/5.26<.41826\). The slope bound uses [the independent certificate](low-omega.md) or [the full analytic curve](../../community/batch13/second-price.md). Take \(\eta\) sufficiently small, then the auxiliary prime exponent strictly smaller than the allowable \(\gamma(\eta)\) and sufficiently close to zero, or omit that prime and set D to 1. Then take the fixed cutoff \(R_0\) large and the score tolerances small as there, finally the asymptotic scale large. This proves the asserted transfer including the versions with and without an extra prime.

This is a smaller factor-count requirement in terms of the unspecified external K, **not** an evaluation of K itself. It does not guarantee the previously obtained .0825 exponent on the number or size of the multipliers at this lower choice of n. The two inputs are still different.
