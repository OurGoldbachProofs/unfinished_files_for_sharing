# R13 | 00 at gap two: moving composite tags, one free residual and a growing order

**Paper transfer, not a Lean run.** The main new deduction is in §§2–5;
its static source audit is in §6. Not the full fixed-power presieve and
not a twin-prime proof. We keep genuine Möbius signs, with the option
of modifying one residual. Constants are extremely small, qualitative
existence constants.

## 1. Exact scale and statement

Write \(L=\log X,\ H=\log L\). From 00 take the joint theorem's constants
\(A\ge1000,\lambda>0\), and set
\[
 a=\min(1/A,1/5120),\qquad c=a\min(\lambda,1),\qquad
 b=c/10^4,\quad \delta=c/10^5,\quad T=\exp(L^\delta).
\]
One can decrease c to the minimum with any earlier R11 exponent before
defining b and \(\delta\). No equality of independently existential
constants in the two sources is assumed. Fix \(2\le y\le T\), allowed
to vary with X, and \(X\le Y\le2X\). In all sums below use
\[
 m=Bd\in(X,Y],\quad n=m+2=Qe,\quad P^-(mn)>y.
\]
The roughness is imposed on **both original integers**; it implies odd
m and \((B,Q)=1\). Write \(P^-(1)=\infty\). Let \(\alpha,\beta,g\) be
arbitrary one-bounded complex multiplicative functions (value one at
one) which may vary with X. For the moment require only
\[
 \sum_{p\le3X}|\alpha(p)|/p,\quad
 \sum_{p\le3X}|\beta(p)|/p\ \le b H+O(1).                        \tag{1}
\]
For example one may take arbitrary weights at **all** primes
\(p>\exp(L^{1-b/3})\) and \(p\le T\), zero elsewhere at primes.
Values at higher powers need not be completely multiplicative and are
not constrained by (1).

**Large region.** Let \(\mathcal D\) denote \(B,Q>1,\ d,e>X^{.499},\
de>X^{1.02}\), the long region of [R11](../../round11/sieve/fixed-double-rough.md)
before imposing its much larger fixed-power rough cutoff. For each
\(u,v\in\{0,1\}\),
\[
 \left|\sum_{\mathcal D}
 \alpha(B)\beta(Q)\mu(d)g(e)
       (\log B/L)^u(\log Q/L)^v\right|
       \ll X L^{-c/4}.                                           \tag{2}
\]
An indicator with \(B,Q\ge1\) instead is also allowed. Replacing
1.02 by 1.04875 leaves the proof unchanged. Taking \(g=\mu\) gives the
actual signs. The bound survives multiplication of the right residual
by \(e^{it\Omega(e)}\), \(e^{is\omega(e)}\), a Dirichlet character,
or any one-bounded multiplicative factor. Here \(\Omega\) counts prime
factors with multiplicity and \(\omega\) without. The left residual,
not the right one, supplies the distance bound.

**Unrestricted prime supports at growing order.** Without (1), one may
insert in (2) any additional joint weight of modulus at most one on
\((\Omega(B),\Omega(Q),\Omega(e))\) supported on
\[
 \Omega(B)+\Omega(Q)\le
       \left\lfloor\frac{c\,H}{20\log(1/b)}\right\rfloor .         \tag{3}
\]
Then the right side is \(O(X L^{-c/6})\). The same holds if any of the
three displayed counts is replaced by its distinct-factor version.
With (1), only the outermost two counts are restricted in (3) for this
particular formulation; (2) itself has no order restriction and §5
below gives unrestricted right-axis count selectors. These operations
retain the two true large-prime mark tests and permit certain growing
orders of **composite** marks. They are not an assertion for an
arbitrary nonmultiplicative array of weights on B and Q.

**Small rectangle.** With or without (1), replace the large region by
\(B,Q\le T\) (which lies in its long zone, apart from possible units).
Then
\[
 \left|\sum_{B,Q\le T}\alpha(B)\beta(Q)
          \mu(d)g(e)\log B\log Q\right|\ll X L^{-c/8}.               \tag{4}
\]
Here neither logarithm is normalized. If \(y=T\) this particular
sum is empty after discarding the zero-log terms. Taking \(y\le
\exp(L^{\delta/2})\) is a nondegenerate moving-cutoff example.

All bounds are uniform in Y, hence allow a fixed smooth weight \(V(m/X)\)
by partial summation. Even after division by the rough reference scale
\(X/(\log y)^2\), all three bounds give a log saving, with *normalized*
large-region weights as in (2). Dropping the L denominators in (2)
costs \(L^{u+v}\). In particular those large tags with the physical two
logarithms have not been paid. The size of the whole dyadic rough
support is \(\asymp X/(\log y)^2\) by [R11 §2](../../round11/sieve/fixed-double-rough.md),
applied at this smaller y, not necessarily the size after all tag cuts.

## 2. 00 input, checked at the actual parameters

At a prefix endpoint \(Z\in[X,2X]\), the 00 theorem (§6) bounds
\(Z^{-1}\left|\sum_{m\le Z,\ m\equiv1\ (2)} f(m)g_0(m+2)\right|\)
by a constant times
\[
       \exp(-\lambda M_*(f;Z)/40)+(\log Z)^{-\lambda/A}             \tag{5}
\]
for arbitrary one-bounded multiplicative f and \(g_0\), provided
\(2\le \min((\log Z)^{1/A},\exp(M_*/40))^{1/100}\).
There is no moving-modulus cost in this unnormalized form.
\(M_*\) is the infimum of the **squared** pretentious distances on
primes \(\le Z/2\) to \(\chi(p)p^{it}\) with
\(1\le q\le(\log(2Z^2))^{1/125}\) and \(|t|\le Z^2\).
The 00 high-frequency input at phase \(1/2\), w=0, gives
\(M_*(\mu;Z)\ge(\log\log Z)/64\) eventually. Apply this only to
the unmodified Möbius function. Directly from the distance sum,
\[
 M_*(f;Z)\ge M_*(\mu;Z)-\sum_{p\le Z/2}|f(p)+1|/p.                \tag{6}
\]
Indeed every twist has modulus at most one at each prime, including
primes of its conductor. The perturbation is uniform before the
infimum. If the loss in (6) is \(\le(4b+\delta)H+O(1)\), then
\(M_*\ge(\log\log Z)/128\) eventually. Hence the scale is at least
\((\log Z)^a\), enough for the fixed shift 2, and (5) is \(O(L^{-c})\).
All constants of the input precede the functions, so both prefix
applications may use the same X-dependent functions, not functions
defined anew from Z. We do not apply the special rough-μ theorem to a
modified left function.

## 3. A local holomorphic contraction

For arbitrary real \(\tau,\tau'\), twist the two functions on the
tags to \(\alpha_\tau(B)=\alpha(B)B^{i\tau}\) and
\(\beta_{\tau'}(Q)=\beta(Q)Q^{i\tau'}\). On the left let
\(F=\mu*\alpha_\tau\); on the right let \(G=g*\beta_{\tau'}\),
where * is Dirichlet convolution. At powers \(p^k,\ k\ge1\),
\(|F(p^k)|,|G(p^k)|\le k+1\), and at primes these are bounded by
\(1+r\), with \(r=|\alpha(p)|\) and \(r=|\beta(p)|\) on the two sides
respectively.

Define \(F_\zeta,G_\zeta\) multiplicatively, using the **same**
complex parameter \(\zeta\), value one at one, zero on all powers of
primes \(\le y\), and otherwise the local factor just defined times
\[
 \begin{cases}
 ((1-r)+2r\zeta)/(1+r),&k=1,\\
 \zeta^{\lceil\log_2(k+1)\rceil},&k\ge2.
 \end{cases}                                                       \tag{7}
\]
At \(\zeta=1\) the target convolutions on rough support are recovered.
On \(|\zeta|\le1/2\) both sides are one-bounded. On the left, for
\(p>y\), writing \(D=((1-r)+2r\zeta)/(1+r)\), we have
\[
 |F_\zeta(p)+1|\le |1-D|+r|D|\le4r.
\]
On \(p\le y\) the cost is 1. Thus (6) has at most the stated loss by
(1) and Mertens. The polynomial
\[
  P(\zeta)= X^{-1}\sum_{X<m\le Y,\ m\ {\rm odd}}
                         F_\zeta(m)G_\zeta(m+2)
\]
has modulus \(O(L^{-c})\) throughout the inner disk; the product in
the 00 progression sum has **no conjugation**.

On \(|\zeta|\le2\), the prime bound is \(1+3r\), whose square is
at most \(1+15r\); at exponent \(k\ge2\) the square is
at most \(4(k+1)^4\). Dominate the square by the divisor sum of the
nonnegative multiplicative majorant with prime value \(15r\), value
\(4(k+1)^4\) at higher powers and value one at 1. The sum up to 3X is
at most
\[
 3X\prod_{p\le3X}\left(1+\frac{15r_p}{p}
           +\sum_{k\ge2}\frac{4(k+1)^4}{p^k}\right)
 \ll X L^{15b}.
\]
This step also pays every repeated prime, including possible small
powers outside the prime support of (1). Cauchy on the product yields
\(\max_{|\zeta|=2}|P(\zeta)|\ll L^{15b}\).
Three circles at radii \(1/2,1,2\) now gives, uniformly in \(\tau,\tau'\),
\[
 \Big|\sum_{\rm rough}\alpha(B)\beta(Q)\mu(d)g(e)
                        B^{i\tau}Q^{i\tau'}\Big|
   \ll X L^{-c/2+15b/2}.                                        \tag{8}
\]
Here the sum is over *all* divisor tags, before any long inequalities.
The growth of the number of marked primes causes no interpolation loss.


## 4. Restoring all the long inequalities and the two short cutoffs

Put \(x_B=\log B/L,\ x_Q=\log Q/L,\ \rho=L^{-c/3}\).
The three upper cutoffs in (2), stated for \(x_B,x_Q,x_B+x_Q\),
differ from \(.501,.501,.98\) respectively by \(O(1/L)\) uniformly
on our interval, with the last number replaced by .95125 in the
variant. Replace each upper cutoff by a smooth transition of width
\(\rho\) around the indicated constant, compactly supported below
by a fixed cutoff equal to one on the full required nonnegative range.
The normalized logs can be included as linear factors in the two
single-variable cutoffs. Each Fourier transform has \(L^1\) norm
\(O(1+\log(1/\rho))\) by the bounds from zero, one and two integrations
by parts, the last derivative having \(L^1\) cost \(O(1/\rho)\).
An argument \(x_B+x_Q\) gives the same frequency on the two tags;
the total twist is still covered by (8). Thus the smoothed cost is
\(O(X L^{-c/2+15b/2}(1+\log L)^3)\).

Here is a boundary bound that does not require prime, squarefree or
bounded-order tags. Put \(A_0(B)=|\alpha(B)|, B_0(Q)=|\beta(Q)|\).
By Euler products, \(\sum_{B\le3X} A_0(B)/B\ll L^b\), and similarly
for \(B_0\). For every fixed \(t>0\),
\[
 \sum_{\substack{B,Q\le3X\\|x_B-t|\le 2\rho}}
     \frac{A_0(B)B_0(Q)}{BQ}\ll_t(\rho+1/L)L^{2b}.                \tag{9}
\]
Indeed insert \(1\le2\log B/(tL)\), split \(\log B\) over the
**exact** prime-power divisors \(p^k\Vert B\), and write \(B=p^kB'\).
Multiplicativity gives \(A_0(B)\le A_0(B')\). For fixed \(B'\) the
sum of \(\log p/p\) in the allowed p interval is \(O(1+\rho L)\)
by dyadic blocks and Chebyshev. The total contribution of \(k\ge2\)
is \(O(1)\) because \(\sum_p\sum_{k\ge2}k\log p/p^k<\infty\).
Drop the coprimality restriction after this upper bound. This proves
(9). For the joint boundary \(|x_B+x_Q-t|\le2\rho\) insert
\(2(\log B+\log Q)/(tL)\), and use the very same argument fixing
the other tag as well. The symmetric single boundary is identical.

Whenever the smoothed and original products differ, at least one
boundary applies and \(BQ\le X^{.98+2\rho}<X^{.99}\) for large X.
Thus the count of m for fixed B,Q is zero if incompatible with odd
m and gap 2; else it is at most \(X/(BQ)+1\ll X/(BQ)\) by CRT.
The weights remaining in the comparison are bounded by a constant
times \(A_0(B)B_0(Q)\). Hence the transition error is
\(O(X L^{-c/3+2b})\), proving (2). The restriction \(B,Q>1\)
is obtained by subtracting the unit cases using the multiplicative
function supported at one in either coordinate. No singular step at
zero is required.

For (4) replace \(\alpha,\beta\) by their restrictions to tags
supported on primes \(\le T\), which preserves multiplicativity and
implies (1). Use (8) with the two normalized log coordinates
\(\log B/\log T,\log Q/\log T\), two smooth cutoffs at 1 of width
\(\rho\), and multiply by \((\log T)^2\). The smoothed cost is
\(O(X L^{-c/2+15b/2+2\delta}(1+\log L)^2)\). On either transition
one may discard all coefficients and roughness in absolute value:
the harmonic mass in \(T<B\le T^{1+\rho}\) is
\(O(\rho\log T+1/T)\). Choose the transition from 1 to \(1+\rho\)
so the left endpoint is exact. The complementary coordinate contributes
\(O(1+\log T)\). Since \(BQ\le T^{2+2\rho}<X^{.99}\), the same CRT
bound proves a total error \(O(X L^{-c/3+4\delta}+XL^{3\delta}/T)\).
This proves (4) including the logarithms.

## 5. Growing orders and which parity remains essential

Now impose no condition on \(\alpha,\beta\). Replace them in (2) by
\(w^{\Omega(B)}\alpha(B),v'^{\,\Omega(Q)}\beta(Q)\) with
\(|w|=|v'|=b\). Condition (1) holds by Mertens. The same proof works
for \(\omega\) in place of either count since the weights remain
multiplicative. Cauchy coefficient extraction at orders i,j costs
\(b^{-i-j}\), at most \(L^{c/20}\) under (3). There are \(O((1+H)^2)\)
such orders. For the count of e use \(g(e)\exp(it\Omega(e))\) and
Fourier extraction on the unit circle; each order costs one. No
pretentious bound for this new g was used. The same works for \(\omega\).

To sum arbitrary e-count masks, it suffices to keep orders up to
\(100H\). Indeed for \(R=6/5\) the remainder is bounded by a constant
times
\[
 R^{-100H}\sum_{X<m\le 2X}\tau(m)\tau(n)R^{\Omega(n)}
  \ll X L^{(4+4R^2)/2-100\log R}\ll XL^{-10}.
\]
Here \(\tau\) counts divisors. Use Cauchy and the Euler products
bounding \(\sum_{k\le3X}\tau(k)^2 R^{2\Omega(k)}\ll X L^{4R^2}\)
and the same at R=1: the local value at p is \(4R^2\) and the
higher-power reciprocal sum is \(O(p^{-2})\) since \(R^2<2\).
The tail estimate counts all tags, regardless of the selection.
Thus the bound after summing all three indices is
\(O(XL^{-c/4+c/20}(1+H)^3+XL^{-10})=O(X L^{-c/6})\).
It also proves that in (2) alone any bounded function of the single
count of e may be included at cost \(O(1+H)\) and an \(O(XL^{-10})\)
error. Coefficients for \(\Omega(e)\bmod2\) cost just a constant.

It is essential not to change both residuals arbitrarily. For example
let \(y=2\), \(B,Q\) prime in \((X^{.19},X^{.20}]\), retained by the
order-one extraction above, and use the sign selector
\((-1)^{\Omega(d)+\Omega(e)}\) against \(\mu(d)\mu(e)\).
The resulting summands are \(\mu^2(d)\mu^2(e)\). They sum to
\(\gg X\) on the full dyadic interval. To see this, for each distinct
B,Q sieve out primes \(3\le p\le M\) from \(m(m+2)\), M fixed, by
CRT in the odd class modulo \(2BQ\). This leaves at least
\((1+o(1))V_2(M)X/(2BQ)\) uniformly. Summing the reciprocal marks
gives \(\gg X/(\log M)^2\) with an absolute positive constant for the
fixed band. At any m there are \(O(1)\) ordered tags; removing a
prime square \(p^2\mid m(m+2)\) with \(p>M\) costs \(O(X/M)\)
by the count of multiples and oddness. Choose M sufficiently large
first. These terms satisfy all long cuts and prove the claim. Thus
the unweighted conclusion cannot hold after two unrestricted residual
parity projections, even in that elementary special case.

Neither (2) nor (4) fixes the obstacle identified in
[R12 rough matching](../../round12/red/rough-matching.md): if
\(y=X^\sigma\) with fixed \(\sigma>0\), the factor
\((\log y)^2\) in the relative normalization grows like \(L^2\).
The absolute power saving in (5) does not cover that cost. Likewise
one cannot replace (3) by unrestricted orders on *all* prime supports
using this argument, or charge the missing two large logarithms to a
bounded tag.


## 6. 00 source ledger: what really uses 007

Pin [OurGoldbachProofs/anon-manuscript ffde79a89b96c8f37aa0bcf49f5bcbf573722112](https://github.com/OurGoldbachProofs/anon-manuscript/tree/ffde79a89b96c8f37aa0bcf49f5bcbf573722112/00-all-scales-eps-elliott/lean).
Paths here are relative to **00-all-scales-eps-elliott/lean/**.
Write A/ for AllScalesEPSElliott/, S/ for A/Stage2Elliott/, C/ for
A/Community/, and V/ for Vendor/GoldbachProofs/Conjectures/Erdos/.
Append .lean to every mentioned path. In identifiers, AE denotes
AllScalesEPSElliott; it is not part of an actual declaration name.

**Main input and definitions.**
[AllScalesEPSElliott.unconditional_binary_elliott_joint](https://github.com/OurGoldbachProofs/anon-manuscript/blob/ffde79a89b96c8f37aa0bcf49f5bcbf573722112/00-all-scales-eps-elliott/lean/AllScalesEPSElliott/UnconditionalMain.lean#L25-L36)
is an explicit source theorem, with no open literature-input arguments.
The first conjunct has, in order, \(\exists A\ge1000,\lambda>0,C>0\),
then all real \(Z\ge3\), all AE.ElliottMultiplicative functions f and
\(g_0\), positive integers h,l and integer b with \(h\le
(\mathrm{elliottScaleL})^{1/100}\); its conclusion is (5) with arbitrary
h,l,b. The second conjunct normalizes by l when
\(l\le(\mathrm{elliottScaleL})^{\lambda/4}\), losing half the exponent;
we do not need it. AE.ElliottMultiplicative (S/MainTheorem:24–38)
allows the zero function as well as ordinary one-bounded multiplicative
functions on positive inputs. AE.elliottProgressionSum
(S/CaseOneProgression:12–13) is precisely the complex product in
§2 on positive integers up to the floor of Z with a residue indicator,
not a conjugate pair. AE.elliottMStar and AE.elliottScaleL
(S/ElliottScale:12–18), AE.squaredDistance (A/Defs:31–32) and
AE.elliottError (S/MainTheorem:55–56) give exactly the definitions above.

**Distance input.**
[AllScalesEPSElliott.elliott_high_frequency_distance](https://github.com/OurGoldbachProofs/anon-manuscript/blob/ffde79a89b96c8f37aa0bcf49f5bcbf573722112/00-all-scales-eps-elliott/lean/AllScalesEPSElliott/Stage2Elliott/ElliottScale.lean#L113-L124),
proved from the three stated inputs via AE.three_regime_phase_distance
(A/HighFrequency/ThreeRegimePhaseDistance:117, called at
S/ElliottScale:119). For all sufficiently large Z, then all w,
phase t and functions with prime values of norm at most one equal to
\(\exp(2\pi it)\) above w, if \(w\le\log\log Z\) and
\((\log\log Z)^{-1/4}\le |t|\le1/2\), the lower bound is
\(\max(t^2\log\log Z,\sqrt{\log\log Z})/16\). The three inputs
are supplied by AE.proved_mertens_input (C/MertensBridge:22),
AE.Community.proved_coleman_vk_input and
AE.Community.proved_classical_pnt_prime_sum_input
(C/AllDischargedInputs:39–40,35–36 respectively). The same
specialization to minus one occurs at S/RoughNumberElliott:225,245–267
inside AE.superpolynomial_rough_liouville_mobius_vs_arbitrary_multiplicative
(line 172). Here the distance proof is an **additional** input to the
paper specialization, not claimed to occur inside the generic Elliott
root.

**Genuine proof-body chain.** Each arrow below is a source use, not just
an import. Declarations in this list have explicit proof terms; the
intermediates take the displayed graph or analytic hypotheses. This
static inspection does not certify all underlying proofs.

1. A/UnconditionalMain:33–36 applies AE.Community.harvest_binary_elliott_joint
(C/HarvestAssembly:35) with AE.AntBridge.communityModFiveThetaStmt_proved
(C/AntBridge/ModFiveThetaBridge:125), AE.Community.proved_mrt_short_exp_stmt
and AE.Community.proved_oai007_wordwise_trace. C/HarvestAssembly:45–48
applies AE.uniform_quantitative_binary_elliott_joint (S/MainTheorem:59)
with the three converted inputs. S/MainTheorem:68 uses
AE.stage2_unnormalized_rate (line 14), whose lines 18–19 apply
AE.small_defect_elliott_estimate (S/SmallDefectRate:16) and the
large-defect completion. The estimate is **not** restricted to small
amplitude defect in the final joint theorem.
2. S/SmallDefectRate:25–26,37,48–56 combines
AE.Stage2Graph.Data.directed_graph_correlation (S/SpectralCorrelation:15)
and AE.Stage2Graph.Data.moving_centering_transfer
(S/MovingCenteringAndDivision:34). The former uses input.estimate
at line 21, then the word bound, site bound and deletion envelope
at lines 32–44. Here some A,W are chosen before all sufficiently
large internal scales R, then all admissible data with
\(J=\lfloor\log R/(2400W)\rfloor\) and arbitrary deterministic
unit-bounded complex edge phases and unit-bounded end tests. Its
bin-summed bound is \(C S V R^{-1/(2400W)}\). This differs from the
fixed-pool parameters of the direct R11 paper transfer. The invocation
uses the particular phase AE.Stage2Graph.Data.graphPhase, **not** our
being free to encode arbitrary weights on every original integer.
3. C/HarvestAssembly:48 uses AE.Community.oai007Input_of_wordwiseTrace
(C/Oai007CutAndSiteBridge:31–34). It applies
AE.Community.oai007Input_of_community (C/HarvestGlue:206–221,261,329)
to the trace input and two proved wrappers
AE.Community.proved_oai007_deleted_envelope and
AE.Community.proved_oai007_truncated_site_weight
(C/Oai007CutAndSiteBridge:25–26,21–22). These call
Conjectures.Erdos.EpsOai007DeletedEnvelope
(C/GoldbachProofs/EpsOai007DeletedEnvelope:362,431–435)
and Conjectures.Erdos.EpsOai007TruncatedSiteWeight
(V/EpsOai007TruncatedSiteWeight:195,230,233). The trace wrapper
AE.Community.proved_oai007_wordwise_trace (C/Oai007FullBridge:21–22)
calls Conjectures.Erdos.EpsOai007WordwiseTrace
(V/EpsOai007WordwiseTrace:47,136,250), which uses
EpsOai007Trace.Graph.eventually_bound
(V/EpsOai007WordwiseTrace/TraceBound:234–238). For sufficiently
large fixed A and \(W\ge10\) this gives the unphased moment
\(\le [K(4 e^{150}\sqrt W)^J]^{2\lfloor R\rfloor}\) uniformly
on all bins and admissible graphs at large R. These are local and
vendored proofs of graph ingredients in this repository. Their names
do **not** imply a call to the public fixed-affine 007 theorem.
4. The short-exponential branch really does have a name-preserving
007 port: AE.Community.proved_mrt_short_exp_stmt (C/MrtFullBridge:20–21)
calls Conjectures.Erdos.EpsMrtShortExponential
(V/EpsMrtShortExponential:492,507), whose proof applies
BridgeCheck.bridge_from_mrt (same file:314) to
OAI.TwoPointCorrelations.mrtShortExponentialInput
(V/EpsMrtShortExponential/P056:589–590). The identifier and two-line
theorem body at the last link coincide with
[openai/math 0a7d702ba75db81ba09de7600adeefcd637588c1, ShortIntervals/MRTInputsTheorem:12–13](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/TwoPoint/ShortIntervals/MRTInputsTheorem.lean#L12-L13).
This is a **vendored declaration**, not a runtime import from GitHub and
not a check that every dependency agrees between the two trees.

**Which rough theorem is insufficient.** AE.unconditional_superpolynomial_rough_liouville_mobius
(A/UnconditionalMain:105–118) quantifies the cutoff after some positive
exponent and gives a genuine factor \((\log y)^2\) on the left only,
but fixes the first function to Liouville or Möbius. In contrast
AE.unconditional_superpolynomial_rough_binary_elliott
(A/UnconditionalMain:80–91) permits both functions, but also puts
\((\log y)^2\) on the **right**, so the normalization cancels.
The literal AE.roughIndicator, AE.roughRestrict and
AE.roughElliottProgressionSum are S/RoughNumberElliott:24–38.
Our application of the joint theorem pays the scale by (6), not by
dropping that factor from a displayed conclusion. There is no claim
that the new interpolation argument, coefficient extraction or
determinant-domain transfer is in the source, or that its whole
transitive proof closure has been independently audited.
