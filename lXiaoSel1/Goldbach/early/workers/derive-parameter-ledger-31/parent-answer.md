## Abstract

Fix the supplied raw-24 exponent \(19/48\), one rational raw allowance, immutable coarse data, and one small rational \(\zeta\). A deterministic \(J(\omega)\) removes the eta–\(J\) feedback. The packing result is invoked only as a quantified contract: its small-\(\ell_\beta\) threshold must be uniform along the chosen \(J(\omega)\) family, while mesh, \(q_0\), and \(\alpha\) losses may have later finite thresholds. We then choose moments, \(\kappa,\tau,\kappa_0\), logarithmic cutoffs, and \(N\) in that order. Physical support stays below \(599/1000\); extension support is separately allocated below \(1199/2000\). Under the contract and reviewed analytic inputs, this gives every fixed accuracy, and every finite accuracy family, for all sufficiently large even \(N\), without changing the coefficient across charts.

## Dependency and inequality proof

### 1. Fixed physical coefficient, allowance, and coarse data

Use the supplied physical raw-24 exponent
\[
\rho_{24}=\frac{19}{48}
\]
on every analytic chart and at every later \(N\). It is not replaced by a chart-dependent approximation.

Choose one rational \(u_{\rm phys}>0\) inside the positive admissible interval supplied by the source construction. Split it once as
\[
u_{\rm src}=u_{\rm mesh}=u_{\rm comp}=\frac{u_{\rm phys}}4,
\]
leaving \(u_{\rm phys}/4\) unused. These budgets will respectively absorb source tails, finite mesh error, and the remaining compiler/local analytic errors.

Fix the finite coarse tuple, including rational buffers \(e,\chi>0\), and denote its finite positive source margins by \(\mathcal M\). All coarse histories are now immutable. Later fine intervals only refine them. The source supplies a cutoff \(\omega_{\rm src}>0\) such that these data and their positive reserves remain fixed for every \(0<\omega<\omega_{\rm src}\).

### 2. Choice of \(\zeta,\sigma\), and the packing contract

Let \(R_{\mathcal C}\) be the minimum of \(e,\chi\), the margins in \(\mathcal M\), and any other positive coarse reserve. Choose rational \(\zeta>0\) so small that
\[
\zeta<
\min\left\{
R_{\mathcal C},\frac1{10},\zeta_{\rm pack},
\frac{1-\Theta_{\rm loc}}{20},
\frac{1-\frac32\Theta_{\rm loc}}{40}
\right\},
\qquad
\Theta_{\rm loc}=\frac{1199}{2000}.
\]
Here \(\zeta_{\rm pack}>0\) is the small-\(\zeta\) threshold in the requested packing contract. Set
\[
\sigma=\frac{\zeta}{2000}.
\]
Then \(0<\sigma<1/100\), and
\[
20\zeta+\Theta_{\rm loc}<1,
\qquad
40\zeta+\frac32\Theta_{\rm loc}<1.
\]
Thus the no-medium branch is parameter-admissible.

For the conditional packing input, use the deterministic rule
\[
J(\omega)=\left\lfloor\frac{\Theta}{\omega}\right\rfloor+3,
\qquad
\Theta=\frac{299}{500}.
\]
For every \(\omega>0\),
\[
J(\omega)>\frac{\Theta}{\omega}+2.
\]

The requested packing contract must have the following quantification.

1. For fixed \(\zeta\), coarse data, and policy, there are
   \[
   \ell_0,\delta_q,\delta_\alpha,m_{\rm pack}>0
   \]
   such that the small-\(\ell_\beta\) threshold is valid uniformly along the family \(J(\omega)\) generated above. It may depend on \(\zeta,\nu_0\), the policy, and the fixed coarse data, but not on later logarithmic accuracy choices or \(N\).

2. For each resulting \(\omega,J\), and after the later finite policy/moment choices, it supplies a positive fine-mesh threshold \(\tau_{\rm pack}\), possibly depending on those fixed choices.

3. Whenever
   \[
   0<\ell_\beta<\ell_0,\quad
   |q_0-1|<\delta_q,\quad
   |\alpha-1|<\delta_\alpha,
   \]
   and all fine-mesh losses are below their delivered thresholds, every admissible complete-medium \(U\) satisfies the four strict local inequalities with margin at least \(m_{\rm pack}\), where
   \[
   m_{\rm pack}\ge c_{\rm pack}\zeta
   \]
   for a fixed positive \(c_{\rm pack}\). The no-medium branch is requested with the same fixed constants.

4. The contract also supplies a positive post-inflation tolerance, or equivalently states that final prescribed inflations whose total is below \(m_{\rm pack}/2\) preserve the four inequalities.

The three supplied beta costs
\[
2q_0\ell_\beta,\qquad
2q_0\ell_\beta,\qquad
(2+2g)q_0\ell_\beta,
\qquad g=\frac7{32},
\]
are passed to this contract unchanged. No packing inequality or all-\(U\) assertion is proved here.

### 3. Choose the actual \(\eta,\omega,J\)

The source tails tend to zero as \(\omega\downarrow0\). Moreover, using
\[
\omega=\nu_0\eta^2,
\]
the small-prime assembly error satisfies
\[
O\!\left(e^{-c/\eta}\omega^{-2}\right)
=
O\!\left(e^{-c/\eta}\eta^{-4}\right)
\longrightarrow0
\qquad(\eta\downarrow0).
\]
Therefore choose one positive actual \(\eta\) sufficiently small that:

- \(\nu_0\eta<\ell_0\);
- \(\nu_0\eta^2<\min\{\omega_{\rm src},a_*/4\}\);
- the combined small-third, fallback, and small-prime source losses are below \(u_{\rm src}\);
- \(\nu_0\eta<1/4000\);
- \(\nu_0\eta<m_{\rm pack}/8\);
- every other finite source or prescribed-inflation upper bound is met.

Set
\[
\ell_\beta=\nu_0\eta,\qquad
\omega=\nu_0\eta^2,
\]
and then set
\[
J=J(\omega).
\]
Thus the actual order is genuinely
\[
\eta\longrightarrow\omega\longrightarrow J,
\]
and \(J>\Theta/\omega+2\). The coarse tuple remains unchanged because \(\omega<\omega_{\rm src}\).

### 4. Fix policy exponents, moments, \(\kappa\), and \(\alpha\)

Fix the policy. After \(J\) is known, enumerate the finite fixed scalar, dyadic, policy, and HB divisor exponents depending only on that policy and \(J\). Let \(d_*\) be their maximum. Choose an integer
\[
r_0>\max\{J,d_*\},
\]
and define
\[
K_{\rm mom}=2^{2r_0}.
\]
This fixes all required polynomial/divisor moments before \(\kappa\) is chosen.

Choose rational \(\kappa>0\) satisfying
\[
\kappa\le\frac{\sigma}{100},
\qquad
\kappa\le\frac1{2K_{\rm mom}},
\qquad
\kappa<\min\{\delta_q,\delta_\alpha\}.
\]
This is possible because all right-hand sides are positive. Fix, globally,
\[
\alpha=1+\kappa.
\]
Thus \(\alpha=1+O(\kappa)\) with constant \(1\), on every chart.

### 5. Choose \(\tau\), extension inflation, and \(\kappa_0\)

For the fixed policy, actual \(\omega\), and \(J\), let
\[
C=C(\text{policy},\omega,J)<\infty
\]
be the supplied mesh constant. Choose rational \(\tau>0\) so small that
\[
\tau<\tau_{\rm pack},
\]
\[
C\tau<\frac{u_{\rm mesh}}2,
\]
\[
(J+2)\tau<\frac1{4000},
\qquad
(J+2)\tau<\frac{m_{\rm pack}}8,
\]
and every finite prescribed low-rank inflation bound is satisfied. No numerical bound on \(C\) is needed; finiteness suffices.

The physical support exponent is therefore bounded by
\[
\Theta+\ell_\beta+(J+2)\tau
<
\frac{299}{500}+\frac1{4000}+\frac1{4000}
=
\frac{1197}{2000}
<
\frac{1198}{2000}
=
\frac{599}{1000}.
\]
Hence the physical support remains strictly below \(N^{0.599}\).

Invoke the extension construction at nominal support \(599/1000\). Its arbitrarily small extra box-support inflation is explicitly allocated as a positive rational \(\varepsilon_{\rm box}\), chosen below
\[
\min\left\{
\frac1{4000},
\frac{m_{\rm pack}}8,
\varepsilon_{\rm ext}
\right\},
\]
where \(\varepsilon_{\rm ext}>0\) is the extension input’s available small-inflation range. Define the actual extension support by
\[
\Theta_{\rm ext}
=
\frac{599}{1000}+\varepsilon_{\rm box}.
\]
Then
\[
\frac{599}{1000}\le\Theta_{\rm ext}
<
\frac{599}{1000}+\frac1{2000}
=
\frac{1199}{2000}
=
\Theta_{\rm loc}.
\]
This bound is supplied by the separately allocated extension-box inflation, not inferred from the physical norm.

Include \(\ell_\beta\), \((J+2)\tau\), \(\varepsilon_{\rm box}\), and every other prescribed compiler support inflation in the total \(\delta_{\rm lr}\). The preceding choices can be made so that
\[
\delta_{\rm lr}<\frac1{1000}.
\]
Now choose rational \(\kappa_0>0\) below every positive number in
\[
\left\{
\omega,\,
\frac{\kappa}{4(1+\kappa)},\,
\frac{\Theta_{\rm loc}-\Theta_{\rm ext}}{\Theta_{\rm loc}},\,
\frac1{1000},\,
\frac{\delta_q}{4}
\right\}.
\]
Then
\[
\kappa_0<\omega,
\qquad
\kappa_0<\frac{\kappa}{4(1+\kappa)},
\]
and
\[
\frac{\Theta_{\rm ext}}{1-\kappa_0}<\Theta_{\rm loc}.
\]

The low-rank inequality follows from
\[
1-2\rho_{24}
=
1-\frac{38}{48}
=
\frac5{24}.
\]
Indeed,
\[
2\delta_{\rm lr}+\kappa_0
<
\frac3{1000}
<
\frac5{24},
\]
so
\[
2\left(\frac{19}{48}+\delta_{\rm lr}\right)
<
1-\kappa_0.
\]

### 6. Requested logarithmic accuracy

Fix a requested \(A\), or a finite family of requested exponents and take their maximum. The reviewed input is used in the following precise sense: the polynomial/divisor moment order is bounded by the already fixed \(d_*(\text{policy},J)\), while changes in \(A\), Fourier cutoffs, and arbitrary-log accuracy affect only powers of logarithms.

Choose
\[
H=(\log N)^L
\]
only after all fixed scalar, dyadic, support, and divisor losses have been fixed. The original weight’s fixed polylog mixed Euler-derivative bounds and the rough-SW input allow every fixed polylog frequency exponent, so \(L\) may be chosen sufficiently large to dominate the finite logarithmic losses and the requested Fourier-tail exponent. Choose all local arbitrary-log accuracy exponents afterward.

No \(N^{o(1)}\) estimate is used for a Fourier tail: the tail is made smaller than the required logarithmic power solely by increasing the fixed exponent \(L\). This does not alter \(r_0,K_{\rm mom},\kappa\), or \(\kappa_0\).

Choose the local logarithmic accuracy large enough both to obtain the requested \(O_A(N/\log^A N)\) bound and to place the remaining compiler error below \(u_{\rm comp}\).

### 7. Final scale and threshold choices

The original product-scale assumptions are
\[
cN^{1-\kappa_0}\le x\le CN,
\qquad
c_0x\le N\le x^{1+\kappa}.
\]
For sufficiently large \(N\), \(x>1\), and
\[
q_0=\frac{\log N}{\log x}\le1+\kappa=\alpha.
\]
Thus \(\alpha\ge q_0\). From \(x\le CN\) and \(c_0x\le N\),
\[
q_0=1-O\!\left(\frac1{\log x}\right)
\]
on the lower side. Hence
\[
q_0-1\le\kappa
\]
when \(q_0\ge1\), while the possible negative deviation is handled only by the final \(N\)-threshold. This supplies the required \(q_0\)-smallness to the packing contract. The relation \(x\ge cN^{1-\kappa_0}\) also ensures \(x\to\infty\) with \(N\).

Because \(\Theta_{\rm ext}<1\), the reviewed collision error, in its \(N\)-normalized scale, has
\[
\frac{(N+N^{\Theta_{\rm ext}})N^{-\omega}}{N}
=
N^{-\omega}
+
N^{-(1-\Theta_{\rm ext}+\omega)}.
\]
Both exponents are strictly negative. Thus a fixed power is saved, and any stated \(N^{o(1)}\) multiplier can be absorbed by half of either fixed power. This use of \(N^{o(1)}\) is confined to the collision estimate, not Fourier tails.

Finally choose an even-integer threshold \(N_0\) large enough that simultaneously:

- the mesh \(o_N(1)\) term is below \(u_{\rm mesh}/2\);
- the negative \(q_0-1\) deviation is below the packing tolerance;
- all local logarithmic, divisor, and compiler errors are below their assigned budgets;
- all fixed dyadic factors in the supplied exponent estimates are absorbed;
- the collision \(o(1)\) term is below its budget;
- \(f(x)\le z\) can be chosen in the stated range, since
  \[
  \frac1{(\log\log x)^3}
  \le
  \frac2{(\log\log x)^3}
  \]
  for sufficiently large \(x\);
- every reviewed theorem’s finite threshold is met.

For every even \(N\ge N_0\), the source, mesh, packing, support, and local analytic estimates therefore apply with the same physical coefficient \(\rho_{24}=19/48\), the same \(\alpha\), and the same extension constants.

The dependency order is
\[
u_{\rm phys},\mathcal C,\zeta,\sigma
\;\to\;
\eta,\omega,J
\;\to\;
r_0,K_{\rm mom},\kappa,\alpha
\;\to\;
\tau,\varepsilon_{\rm box},\Theta_{\rm ext},\kappa_0
\;\to\;
L,\text{log accuracies}
\;\to\;
N.
\]
No later choice changes an earlier one.

## Self-audit

1. **Packing remains conditional.** No all-\(U\) packing statement or four-inequality proof is inferred. The required contract explicitly quantifies uniformly along the deterministic \(J(\omega)\) family.

2. **Exact missing packing uniformity.** If the delivered contract is only pointwise in \(J\), with threshold \(\ell_0(J)\), the present eta-first order is not justified. A sufficient replacement is the existence of a finite \(J\) satisfying
   \[
   \ell_0(J)>
   \sqrt{\frac{\nu_0\Theta}{J-2}},
   \]
   because \(J>\Theta/\omega+2\) is equivalent to
   \(\ell_\beta>\sqrt{\nu_0\Theta/(J-2)}\). No such rate is supplied in the prompt.

3. **Moment uniformity.** The single-\(r_0\) construction requires
   \[
   \sup_{A,L}d_{\rm div}(A,L;\text{policy},J)<\infty,
   \]
   or equivalently that polynomial/divisor moment exponents depend only on the fixed policy and \(J\). If this is not part of the reviewed input, fix \(A\) first and include its finite moment exponent in \(r_0(A)\) before choosing \(\kappa(A)\); the result is then per fixed \(A\), not uniform over unbounded \(A\).

4. **Collision normalization.** The displayed collision expression saves a fixed power relative to \(N\). If it was reviewed as an absolute, rather than \(N\)-normalized, error, an additional fixed negative power is missing and must be supplied.

5. **Accuracy families.** One finite \(L,N_0\) works for a fixed \(A\) or finite family. An unbounded family requires separate logarithmic exponents and thresholds for its members.

6. **Coefficient and support.** The coefficient \(19/48\) is never changed. Physical support and extension support are treated separately, with positive rational gaps and an explicit box-support inflation.
