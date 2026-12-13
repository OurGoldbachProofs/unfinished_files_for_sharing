# From the cleaned arithmetic sum to positive spectral norms

**PASS at paper level for the joined interfaces.** The arithmetic calculation starts at the displayed \(E_3(d)\) on its specified clean support. It gives the actual nonzero coefficient required by the positive oldform estimate, with a separate scalar bound for zero. The positive estimate applies once the common-frequency spectral functional has been obtained. The five frozen input hashes matched. Batch manifest · Arithmetic source, Appendix A

## Arithmetic support and coefficient

Put \(M=qdw_1,\ A=n_1w_2\). The clean support makes \(A\) a unit modulo \(M\) and \(n_2M\) a unit modulo \(A\). Reciprocal inversion gives the residual phase \(e(ah/(MA))\). Writing \(n_1-n_2=qdf\) leaves \(e(ahf\,\overline{n_2w_1}/A)\). After separate signs of \(h\), each of five normalized coordinates is differenced at most once. The smooth Poisson argument has size \(O(\log^5x)\) and the residual phase has size \(O(x^\kappa\log^5x)\). Anchored summation costs \(x^{5\kappa+o(1)}\) once and leaves a single signed interval indicator \(\omega_h\) independent of the arithmetic tuple.

Keep both divisor decompositions distinct. At fixed labels, \(f\)-dyad and \(d\), the ordered coprime-pair class of \((n_1r_2s_2,n_2)\) is entirely outer. The rough entries have \(O((\log\log x)^3)\) prime factors on polynomial support. Separating the first product cutoff by its Fourier integral costs \(O(\log x)\). Only \(\lambda'_s=S_1\lambda_{1,s}e(s\xi)/s\) remains inside, with \((s,ac)=1\). The second sequence \(\lambda_{2,s_2}\) stays outside. The integer \(q\) is fixed by \(n_1,n_2,d,f\); summing the congruence counts over \(f\asymp F\ll U/(dQ)\) costs \(O(U^2/d)\). After Cauchy one may enlarge the positive sum on mapping \(b=n_2r_1,\ c=n_1r_2s_2\), paying \(\tau(b)\tau_3(c)\). For \(B\asymp UR_1,\ C\asymp UR_2S_2\) this proves
\[
|W_{\rm bare}|\ll x^{o(1)}
 \frac{U}{Q\sqrt{dR_1R_2}\,S_1\sqrt{S_2}}\sup_\xi W_4(\xi)^{1/2}
\]
per block. The outer \(1/d\) belongs to \(E_2\). [Unequal-dyad Cauchy check](../workers/check-bare-positive-square-07/parent-answer.md)

Both copies **inside this square** use \(\lambda'\) and \(\omega_h\). Swapping their two \(s\) labels gives \(z=s_1s_2,\ y=f(h_1s_1-h_2s_2)\) and coefficient \(\lambda'_{s_2}\overline{\lambda'_{s_1}}\omega_{h_1}\overline{\omega_{h_2}}\). Retain \(1_{(z,a)=1}\) in \(\beta(y,z)\) or its support. Keep \((c,bz)=1\) with the inverse in the kernel. Thus the same \(\beta\) is independent of \(b,c\) and subsequent Poisson frequencies. At \(y=0\), parametrizing equal products by \(s_1=gr,s_2=gt,h_1=jt,h_2=jr\) costs \(O_\epsilon(x^\epsilon HS_1BCF)\) in the scalar expansion. [Phase and diagonal check](../workers/check-phase-reindex-diagonal-08/parent-answer.md)

For every \(\nu\ge1\), on nonzero \(y\) only,
\[
\sum_z\sum_{u\ne0}|\beta(\nu u,z)|^2
 \ll_\epsilon x^\epsilon(1+H/S_1)(HS_1)^2F/\nu .
\]
For coprime \(r,t\asymp T=S_1/g\), a fixed \(rh_1-th_2\) has \(O(1+H/T)\) lifts. Count its nonzero multiples of the required modulus \(M'\) from zero, with \(O(TH/M')\) choices. Choosing \(r,h_1\) then leaves a nonzero product \(th_2\) with divisor-many lifts. Squaring by the fiber maximum, summing \(g\) with the gcd weight, and grouping \(f\) by \((|f|,\nu)\) preserves \(F/\nu\). The fixed-rectangle bound has an explicit counterexample. [Multiplicity proof and counterexample](../workers/check-packet-multiplicity-07/parent-answer.md)

## Positive spectral consumer

Take \(a>0\) after absorbing the physical sign into the signed \(y\)-input. Write \(|y|=\nu n\), with \(\nu\mid a^\infty,\ (n,a)=1\). In ABL Lemma 3.1 insert the ordered pair \((a\nu,n)\) at level \(z\), cusp \(1\). For each old dilation \(d'\mid z/Q_1\),
\[
L_{d'}=z/(d'Q_1),\qquad K=(L_{d'},(a\nu)^\infty)=1
\]
because the actual coefficient has \((a,z)=1\). Every dilation remains. For sign \(\sigma\), the original cusp phase and the lemma's phase multiply to \(e(-\sigma n/z)\). Thus the sliced coefficient is \(1_{(n,a)=1}\beta(\sigma\nu n,z)e(-\sigma n/z)\), with the preceding norm bound also on signed subdyads. ABL primary text, Lemmas 3.1–3.2

Cauchy in the oldbasis expansion costs \(\sum_{g\mid z/Q_1}\sum_{d'\mid g}|\xi_g(d')|^2\ll x^\epsilon\). Bessel on each unit dilation and its divisor-sized block leaves \((a\nu)^{2\theta}\) in the squared norm, \(\theta=7/64\) for Maaß forms and \(0\) for holomorphic forms and the continuous line. The Hecke multiplier may depend on the dilation. The number of \(\nu\le2Y\) supported on primes of \(a\) is \(x^{o(1)}\) uniformly for polynomial \(a,Y\), by Rankin and a fixed small-prime split.

The continuous normalization is explicit in Young. For almost every real \(t\), the singular-cusp Eisenstein basis has Hermitian Gram matrix \(4\pi I\) in (8.1). Lemma 8.3 gives equal norms to the dilates in one block, and §8.5 gives an orthonormal basis from the normalized dilates. In an orthogonal basis use inverse squared norms, as in §8.3. This permits pointwise nonnegative block weights and integration against the positive spectral measure. Possible degeneracy at \(t=0\) has zero measure. [Young, §§8.1–8.5](https://arxiv.org/pdf/1710.03624v2#page=19)

For an exceptional weight \(W_\nu\) depending on the slice, split the original cusp functional by \(\nu\) before Cauchy. Apply the positive norm only to that factor, with block-constant weight. The infinity-cusp functional \(M_f=\sum_{m\in I}e(m\omega)R_{f,\infty}(m)\) keeps the same \(I,\omega\); dividing by \(W_\nu\) requires support where it is positive. The common-frequency Fourier/Bessel separation, final spectral power estimate on the unequal dyads, and reduction from the original \(S_3\) remain open here. No analytic kernel proof or numerical \(G(a)\) improvement follows from this review. [Positive oldform check](../workers/check-positive-oldform-joined-07/parent-answer.md)
