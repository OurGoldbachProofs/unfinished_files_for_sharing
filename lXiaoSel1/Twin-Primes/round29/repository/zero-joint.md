# R29 · Both batch 05 gates can fail together at zero twins, even through projection level .734

**Model theorem only.** This is an obstruction to deductions from the stated continuous log-factor projections. It is **not** a counterexample on the integers, a disproof of either [batch 05 question](../../community/batch05/arithmetic-targets.md), or a bound for all possible sieve or non-sieve arguments. [R28](../../round28/repository/zz-floor.md) concerns actual integer lower bounds; the upper examples below are different objects. They must not be subtracted as if measured on the same data.

## 1. Exact projections, a new sign kernel, and the two scores

Use the [R17 §§1–4](../../round17/correlation/two-sided-cycles.md) partition measure \(\mu_\sigma\) at minimum part \(\sigma\), with density \(1/(k!\prod_i u_i)\) in k parts summing to one after eliminating one coordinate, and the one-part prime atom \(P=(1)\) of mass 1. Write \(\lambda(U)=(-1)^{k(U)}\). We preserve exactly, in **both** orientations, the independent integral of every test
\[
 \sum_{S\subseteq U,\ \sum_{s\in S}s\le \theta} \Phi(U_S,V),
\]
with bounded measurable kernel and **all of V visible**, including the empty selection. Parts are selected by index; multiple simultaneous selectors have to respect the union budget. Use \(a=.144,\ b=.272\) and the observables \(C,L,Z=C+L/2,F\) of batch 05 on these partitions; a prime factor exponent is simply a part. Ties have zero measure. Write \(ZZ=[Z,Z]\), \(PF=[P,F]+[F,P]\) for integrals under a given coupling, with no H divisor in the model.

Take \(a\le t<.375,\ 0\le\beta\le1,\ \theta+t<1\). Define
\[
       J_t(U)=\sum_{v\in U,\ a<v\le t}v,\qquad
       h(U)=g_\sigma(U)(1-2\beta J_t(U)),\qquad
       d\nu=(1-h(U)h(V))\,d\mu_\sigma(U)d\mu_\sigma(V).             \tag{1}
\]
Here \(g_\sigma\) is the R17 signed kernel at the enlarged selection level \(\theta+t\), allowed for every sufficiently small \(\sigma\) since the gap to one is fixed. The factor J is bounded by one. It vanishes at P, hence \(|h|\le1,\ h(P)=-1\) and \(\nu\) is positive with \([P,P]=0\) **exactly**. Multiplication of a selection sum by J adds at most one index of mass at most t to each term. The already selected cases keep the same subset; for each enlarged subset one sums over its possible newly distinguished indices, testing the old budget on the others. This gives a bounded kernel on the enlarged selection, not an oracle for any remaining part. Thus h still annihilates all original one-sided tests. Integrating that coordinate first proves both projection identities, in particular both marginals and the total.

Every scored event is supported on parts \(>.01\) up to null sets, by [batch 05 §2](../../community/batch05/arithmetic-targets.md). Ordinary masses there are finite and unchanged for sufficiently small \(\sigma\). By R17's uniform approximation on fixed rough supports,
\[
 ZZ=m_Z^2-s^2+o(1),\quad
 s=\int Z\lambda(1-2\beta J_t)\,d\mu,\qquad
 PF=4\int F(1-\beta J_t)\,d\mu+o(1).                              \tag{2}
\]
Here \(\mu\) means the ordinary partition measure on those rough events, and \(m_Z=\int Z\,d\mu\). Indeed F has exactly four factors and thus positive parity. In contrast to the unmodified sign, (1) can simultaneously defeat the two separate gates.

The following are strict upper bounds for the limiting scores at \(\beta=1\). The last column compares the **joint** score to the unmodified batch 05 debit \(B=3.6099879500324\). It is a deficit the listed model permits, not a measured deficit on prime data.

| t | allowed level (example) | ZZ below | PF below | ZZ+PF/2 below | B minus joint above |
|---:|---:|---:|---:|---:|---:|
| .234 | .765 | 2.817756 | .246181 | 2.940846 | .669142 |
| 1595/6000 | .734 | 2.854790 | .179511 | 2.944545 | .665443 |
| .266 | .733 | 2.855001 | .179171 | 2.944586 | .665402 |
| .272 | .727 | 2.862735 | .166778 | 2.946124 | .663864 |
| .374 | .625 | 2.950973 | .109485 | 3.005715 | .604272 |

In particular even the additional assumption of a zero twin mass, with **all** these level-.734 two-way projections, is insufficient for either the PF target .18 or the ZZ target 3.53. The first row is for the joint price alone, not a certified failure of PF.

## 2. Why the witness contribution to s is nonnegative

For a fixed L witness let r be its last (least) lower prime, let z be the unlabelled remainder mass, and keep the mark q and all its designated lower parts. There are **oddly many** designated labels (three or five), only q possibly contributing to J. In the length-two case \(z\ge1-b-2a=.440\). In the length-four case \(r_1+3.1r_2<t(q)\) in the notation of batch 05 (here \(t(q)\) is its remaining level, not our sign cutoff). Hence \(r_1+r_2+r_3+r_4<t(q)\), giving \(z>1-q-t(q)\ge.375\). In particular \(z>t\).

Let \(M_r=\exp_*(-1_{v\ge r}\,dv/v)\), the additive-convolution exponential, locally a finite series, atom 1 at zero. At positive z its density is the ordinary remainder integral weighted by the parity of its own part count. Multiplying the series by z and canceling one reciprocal shows
\[
      zM_r'(z)=-M_r([0,z-r])\le0
\]
where the prime here denotes the density and the right side is zero for \(z<r\). Indeed the cumulative \(M_r([0,z])\) is Dickman's \(\rho(z/r)\): it starts at 1 through r, then satisfies \(v\rho'(v)=-\rho(v-1)\). Nonnegativity follows from \(v\rho(v)=\int_{v-1}^v\rho(w)\,dw\) for \(v\ge1\) and the first-zero argument. If a remaining part is further weighted by its contribution to J, the resulting signed density at z is
\[
             -\int_{\max(a,r)}^t M'_r(z-v)\,dv\ \ge0                  \tag{3}
\]
with empty interval interpreted as zero. There is no atom at \(z-v=0\) since \(z>t\). Label multiplicities are exactly those of the convolution expansion: picking one remaining part cancels its reciprocal and the corresponding factorial.

The unweighted signed remainder density is nonpositive, with coefficient \(1-2\beta q\,1_{q\le t}\ge0\). Expression (3) has coefficient \(-2\beta\le0\). The odd designated labels reverse **both** signs. Integrating over all label coordinates proves \(\int L\lambda(1-2\beta J_t)\,d\mu\ge0\). This is not an assumption about conditional independence of actual factors on shifted integers.

## 3. Directed bounds on the one-partition integrals

Use the [batch 05 §§3–4 calibration](../../community/batch05/arithmetic-targets.md); in particular \(m(C)<1.72323,\ m(C_{\rm even})<1.38375,\ m(C_{\rm odd})<.33948,\ f=m(F)<.10642\). The bound on \(m(L/2)\) can use \(\omega\le.5644\) in place of .60 for arguments \(\ge3\), giving
\[
             m_Z<Z_*:=1.72323+.24975\cdot.5644/.60.
\]
For this bound integrate \(v\omega(v)=1+\log2+\int_2^{v-1}\omega(w)\,dw\) from 3 through 4. Use the upper log and lower denominator on each interval of length \(1/500\) in \((1+\log(w-1))/w\). The upper affine integral divided by v is largest at a cell endpoint, with maximum below .564383; the comparison then propagates by integration through successive unit intervals.

For the C contribution write \(c_2=m(C1_{k(U)=2})\), and \(j_i=\int C1_{k(U)=i}J_t\,d\mu\), where \(k(U)\) denotes the **total** number of parts here, not the mark count. Direct integration on a selected part yields
\[
 \begin{split}
 c_2&=\log((1-b)/b)+\tfrac12\log\frac{b(1-a)}{a(1-b)},\\
 j_2&=\tfrac12\log\frac{1-a}{1-\min(t,b)}
             +1_{t>b}\log\frac{1-b}{1-t},\\
 2j_3&=\int_a^t \frac{\log((1-u-b)/b)+1_{u>b}\log((1-u-a)/a)}{1-u}\,du .
 \end{split}
\]
For \(u\le b\) the selected part in \(j_3\) is a mark, so both remaining parts exceed b, with half price. For \(u>b\) the other pair may be both above b or one mark and one above b. The sum of their two densities gives the second line inside the integral, since \(1-u>2b\). The selected factor u always cancels its reciprocal. The four-part C mass is less than \(1.38375-c_2\); its signed contribution is at least its negative. No five-part term fits. Combined with §2 this gives
\[
                  s\ge 2c_2-1.38375-.33948-2\beta j_2+2\beta j_3.       \tag{4}
\]

For PF at full scale \(\beta=1\), let \(x,y,z\) be the three mark coordinates, with \(x,y,z\in(a,b]\), \(x+y+z<1-b\). The ordinary density is \(dx\,dy\,dz/(6xyz(1-x-y-z))\). If \(t\ge b\), all three are in J and the complementary factor cancels its own reciprocal exactly when \(1-x-y-z>t\). Thus
\[
 PF\longrightarrow \frac23\int_a^b\int_a^b
       \log\frac{\max(a,\min(b,1-t-x-y))}{a}\frac{dx\,dy}{xy}.
\]
Even dropping the sum restriction gives \(PF\le\frac23\log^3(b/a)+o(1)<.172+o(1)\) at \(t=b\). For \(a\le t<b\), label one of the three marks, integrate its canceled reciprocal, and obtain the limit
\[
        4f-2\int_a^b\int_a^b j(x+y)\frac{dx\,dy}{xy},\qquad
 j(r)=\log\frac{1-r-a}{1-r-\max(a,\min(t,1-b-r))}.
\]
The function j first increases and then decreases to zero, so its minimum on an interval is at an endpoint. The PF limit for general \(\beta\) is affine interpolation with \(4f\).

## 4. Weight search, extent of optimization, and replay

[zero_joint.py](zero_joint.py) uses exact Python integers and rationals. For log ratios up to \(9/2\), the odd series for twice the inverse hyperbolic tangent has power ratio at most \(49/121\). Beginning with integer scale \(10^{14}\) and rounding down through degree 79, each power loses less than two units by contraction, each summand below five including its division, and the tail below one. The upward allowance is 256 units. The \(j_3\) integral uses right log and left denominator at step \(1/6000\) for the lower sum. For PF group rectangles by the sum of their lower integer indices \(i+j\), taking the harmonic bounds \(1/((i+1)(j+1))\) and \(1/(ij)\), rounded outward before summation. Use the decreasing log at the left corner for \(t\ge b\) and the minimum of j at the two extreme corners for \(t<b\). This checks the bounds without Monte Carlo or sampling primes.

The script additionally searches all \(t=i/1000,\ 144\le i\le374\) and **the full continuous interval** \(0\le\beta\le1\) at common level .625. It minimizes the certified upper price, not the unknown optimum over couplings or even the exact integrals. The lower bound for s is positive at \(\beta=0,1\), hence on the segment. The joint upper price equals \(Z_*^2\) minus the square of that affine lower bound plus half the affine PF upper bound. It is concave in \(\beta\), so the minimum is at an endpoint. When also requiring a separate failure of each gate, one must consider the affine PF crossing of .18 from above as a possible limiting endpoint. ZZ is already below 3.53 throughout these segments. The minimum upper price is at .234 with \(\beta=1\) in the unrestricted search and at .266 with \(\beta=1\) in the two-failure search; even the best crossing cost exceeds that latter bound. The extra level-.734 example is outside this thousandth grid.

The example needs no claim that a zero actual twin density forces an additive sign of this form. It shows why a lower bound for PF from small prime–prime mass alone would have to use something beyond these projections. In particular, more precise estimates using other arithmetic features, or a measurement that genuinely sees the unselected remainders on both endpoints, are not excluded.
