# Internal finite-frequency estimates at fixed even targets

12 December 2026, erh. Batch 58, all six bound input hashes matched. A local source and paper examination at openai/math commit 0a7d702ba75db81ba09de7600adeefcd637588c1. The source paths below are relative to math/lean/OAI/NumberTheory. I compared 26 selected LF-normalized files byte-for-byte by Git blob identity with the pinned tree using only local objects. A source proof, a paper application and an independently checked executable import are separate. I ran no Lean, axiom audit or import test. This work is separate from the community drafts.

The main output is [the frozen variance proof](fourth-spectrum-slopes.md), SHA-256 c389bc7109886a23153331d7def2d2fb4993531e9d6b60eed8d8f40eed615831. It uses two ingredients absent from a single completed Plancherel bound. First, the slope interval gives a different completion cost at different frequency ratios. Second, additive quadruples of the actual positive rows obey eight residue exclusions. Together these give a total signed C4 sampling variance \(O_a(S/(WL^2))\) in place of \(O_a(1/W)\). The corresponding arithmetic **mean** at a fixed even target has not been upper-bounded.

## 1. Complete Gauss and Plancherel estimates

**Applicable identities.** In DirichletL/Mellin/LogProfiles.lean:173–214 and 222–253 the finite commutative ring \(R\) with decidable equality uses multiplicative characters on its units. The nonidentity argument multiplies the character set by one separating character. The cardinality is \(|R^\times|\), so the unnormalized multiplicative spectrum has squared sum \(|R^\times|\sum_{u\in R^\times}|a_u|^2\). Nonunits are outside this formula. For a prime field a row on nonzero slots has all its energy on that domain. Restricting to nonprincipal characters removes just \(|\sum a_u|^2\) from the unnormalized complete sum. It does not give an upper bound on the deleted mean.

At lines 257–269 and 284–370 the ring is replaced by a finite field \(F\), a **nontrivial** multiplicative character \(\chi\) and primitive additive character \(\psi\). The proof uses the Gauss product with its conjugate for squared magnitude \(|F|\), handles the zero multiplier separately at 297–307 and expands \(\chi(n)G(\chi^{-1},\psi)\) at 309–316. For arbitrary coefficients on a finite multiset of field values \(n_i\), write \(T(u)=\sum_i a_i\psi(n_i u)\). The Cauchy step at 348–370 pays \(\sum|\chi^{-1}(u)|^2\le |F|\) and cancels exactly the \(|F|\) on the left, giving
\[
 |\sum_i a_i\chi(n_i)|^2\le\sum_u|T(u)|^2
 =|F|\sum_z|\sum_{i:n_i=z}a_i|^2.                                    \tag{1}
\]
For distinct labels in a C4 dyad the last expression is \(p\sum_q|a_q|^2\). Direct Cauchy costs only \(\#\{q\}\sum_q|a_q|^2\), with \(\#\{q\}\ll_a Q/L<p\). Therefore (1) alone supplies no gain. Keeping the nonzero subset \(U\) in the expansion costs at most
\[
 \sqrt{|U|/p}\,\|T\|_{\ell^2(U)}
 +\sqrt{(p-1-|U|)/p}\,\|T\|_{\ell^2(\mathbb F_p^\times\setminus U)}
\]
in modulus. A bound only on the first term leaves a real gap. For example take \(n_i=i\) on all of \(\mathbb F_p\) and \(a_i=e_p(-hi)\) with \(h\ne0\) outside \(U\). The restricted energy vanishes while the character sum has magnitude \(\sqrt p\). The principal character cannot be inserted in the nontrivial Gauss expansion to recover a prime count.

**Additive normalization.** ShortEgyptian/FiniteFourier.lean:12–41 gives the additive formula on every nonzero modulus by expanding the kernel and summing each character. Lines 43–78 give the squared bilinear bound \(p\|\alpha\|_2^2\|\beta\|_2^2\) for phase \(e_p(cxy)\) with \(c\) a unit. Lines 79–107 assume nonnegative probability weights and atom caps for the probability version. In the dyad a uniform slope \(A<m\) and uniform labels among \(J\) distinct residues therefore give a single nonzero phase bound \(\sqrt{p/(mJ)}\), useful when \(mJ>p\). For \(J\asymp Q/L,\ m\asymp pD/Q\) this is \(O(\sqrt{L/D})\). This is a test on one separated mode. A prime-value table on the graph depends on both variables and cannot be put in either separated coefficient without proof.

JointDickman/Probability/ResidueFourierParseval.lean:16–44,69–74 embeds a function on \((\mathbb Z/q)^\times\) in all additive frequencies. Its normalized squared mass is \(q/\varphi(q)\) times the mean squared unit value. ResidueFourierProjection.lean:28–48 contracts the unit mean and subtracts its Ramanujan-sum transform. For \(q=p\) and nonzero \(h\) the **unnormalized** unit-mean contribution is \(-\sum_{u\ne0}v_u/(p-1)\), by summing a character over all but zero. Zero padding and constant projection on all \(p\) residues are different operations. In the C4 proof all slots, including zero with entry zero, are used in the transform, so its constant coefficient is exactly the mean in (2) of the frozen proof.

## 2. Quadratic phases and the missing mixed term

DirichletL/Cusp/MatrixPhases.lean:118–147 uses nontrivial multiplicative and primitive additive characters for the normalized Gauss norm. At 285–313, in odd characteristic with nontrivial additive character, counting square roots in each fiber gives the square-phase identity, since their count is \(1+\chi_2(y)\). DirichletL/GaussSum/SquarePhaseFactorization.lean:403–418 uses this identity on a product of odd finite fields, an explicit ring equivalence and a primitive additive character on the product ring. DirichletL/RowCompletion/CompletedEnergy.lean:563–587 specializes to maximal principal ideals of the Eisenstein ring with residue characteristic different from two and then to pairwise coprime ideals. These specializations do not assert cancellation on an incomplete set of integer prime labels. A separate similarly named result, Ostmann/Quadratic/QuadraticUniformGauss.lean:12–25, requires quadratic-sieve bounds and cost conditions on every dyadic sublength. Its summand at QuadraticGaussBilinear.lean:21–26 involves odd squarefree \(s,t\) with \((s,t)=1,\ d\mid st\) and Jacobi symbols in a third variable. This is a different kernel.

For C4 let \(L=\log N,\ S=\mathfrak S(N)\), and use \(Q,p,D,m,A,C,b,d\) from the [frozen proof §1](fourth-spectrum-slopes.md). On one common wrap interval the graph phases modulo \(p\) are \(v=N-Aq^2-bq,\ v'=N-Cq^2-dq\). For modes \(h,g\), the phase of \(hv+gv'\) has constant \((h+g)N\), quadratic coefficient \(-hA-gC\) and linear coefficient \(-hb-gd\). Completing the square gives complete unweighted sums of magnitude \(\sqrt p\) when the quadratic coefficient is nonzero, zero for a nonconstant linear phase, and \(p\) for the constant phase. If \(Ad-Cb\ne0\), only \((0,0)\) is constant. For a nonzero quadratic coefficient, incomplete unweighted **integer** intervals cost \(O(\sqrt p\log p)\) by completion and the geometric sum. For a linear phase completion at the cancelling frequency costs the full interval length in the worst case. For example \(e_p(q)\) is nearly constant on \([Q,2Q)\) since \(Q=o(p)\). Thus the square-root bound for incomplete intervals here refers only to the nonzero quadratic coefficient.

Even on the longer [short-list](../deep/short-list.md) arcs, the threshold to beat length \(Q/(DL^9)\) by quadratic completion requires \(Q^{3/2}\gg N^{1/2}D L^{10}\), and a saving requires a growing ratio. For \(Q=o(N^{1/3})\) one has \(Q=o(\sqrt p)\). With invertible coefficient matrix choose a mode producing \((q-q_0)^2\) up to a constant. Its oscillation on a dyad is \(O(Q^2/p)=o(1)\), even on any subset of prime labels. In the opposite range \(Q\gg N^{1/3}\) with a power margin, completion can save for the raw integer quadratic. The required arithmetic product still includes a prime label, the two original squared weights, the slot and arc masks, and two prime/model tests. Arbitrary bounded coefficients can undo any prescribed phase by conjugation.

The mixed signs are fixed. Write \(Z(F,F')\) as in [the frozen proof](fourth-spectrum-slopes.md). Up to the separately bounded proper powers the signed combination is
\(Z(P,P)-Z(P,M)-Z(M,P)+Z(M,M)\).
On misses the [first moment calculation](../deep/positive-graph.md) gives \(4/3+o_*(1)\) for each mixed expectation and \(1+o_*(1)\) for the last. The net correction is \(-5/3+o_*(1)\). The positive threshold \(16/9\) therefore gives \(1/9\) for the net statistic. The mixed fluctuations can be reduced to \(O_a(\sqrt S/(L\sqrt W))\) in RMS by the frozen proof. Omitting the mixed expectations changes the arithmetic by order one.

## 3. The useful fourth-energy source

TwoPoint/Bounds/RoughFourier.lean:101–133 applies the squared norm relation to the square of a finite Fourier polynomial. The result is the weighted collision identity on four **integer** frequencies with complex coefficients. Lines 136–178 specialize to \(h z\) with \(h>0\), reciprocal weights, and \(z\ge D\). TwoPoint/Bounds/WeightedRoughFourier.lean:46–78 permits coefficients of modulus at most one divided by \(z\) on \(D\le z<2D\), provided interval and cube avoidance probabilities are supplied. Neither circle integral automatically equals the sum over the \(p\) Fourier samples. There are two exact ways to handle the extra congruences:

* Lift the representatives to \([0,p)\) and use \(k_4=k_1+k_2-k_3+\kappa p,\ \kappa\in\{-1,0,1\}\) as in [the frozen §2](fourth-spectrum-slopes.md).
* For a positive envelope \(u_k\) on these representatives define \(b(t)=\sum_{i+j=t}u_i u_j\). Every shifted energy \(\sum_t b(t)b(t+\kappa p)\) is at most \(\sum_t b(t)^2\) by Cauchy. This is the weighted extension of TwoPoint/Fourier/MinorArcShiftedFiber.lean:47–91. Thus at most three times the unshifted integer upper energy suffices. TwoPoint/Fourier/MinorArcPrimeFourth.lean:24–30 and MinorArcEnergyKernel.lean:28–58 instead take an absolute geometric upper kernel over a range of multipliers with coefficients of modulus at most one. Its definition at MinorArcGeometric.lean:31–37 is the interval length at a trivial character and otherwise the minimum of that length and \(2/|e(\alpha)-1|\). At \(\alpha=1/p\) with a full frequency interval of size \(p\), this upper kernel summed over \([-2p,2p]\) costs \(O(p\log p)\). Exact orthogonality avoids this log loss.

TwoPoint/Bounds/SievePrimeEnergy.lean:41–55 gives \(\ll x^3/\log^4 x\) for any set of odd primes bounded by \(2x\) at sufficiently large \(x\), from an upper pair sieve and singular mean. Using just the prime slots of a common-cofactor row of length \(p\) gives at best \(O(L^4/S^4)\) after normalization by the fourth power of \(L^2/S\). The reflected prime condition has to enter the sieve as well. In C4 the slots need not themselves be prime. The following more general source handles the extra tests.

### Direct application of the finite cube theorem

TwoPoint/Bounds/RoughSieveCounts.lean:70–127 sends additive quadruples to three coordinates by injection. The special test in RoughSieveProbability.lean:15–19 and 73–112 removes zero roots in the three coordinates and their sum-difference. Its input has prime reciprocal mass between \(.99\log L-C\) and \(1.25\log L\), and \(2r+1\ge220\log L\). FourFormLocal.lean:86–98 records \(4/D-6/D^2\le g_D\le4/D\) for that local test. A useful stronger interface occurs **inside** this argument:

* SieveModel.lean:171–188 compares the actual finite law to the independent local model by Bonferroni at even order \(2r\). It requires intersection errors for every subset through that order.
* SieveIntersections.lean:48–90 supplies those errors for arbitrary predicates on residue cubes with pairwise coprime positive moduli \(s_i\), integral nonnegative offsets and a common side length \(p>0\). Its proof uses the cube CRT and uniform sampling discrepancy \(3\prod_{i\in J}s_i/p\).
* FiniteRoughSieve.lean:36–60 combines them. With \(s_i\le Y\), \(J\) the finite index set and \(g_i\) the local probability of the bad event, the actual probability of avoiding every event is at most
\[
 \prod_{i\in J}(1-g_i)+e_{2r+1}((g_i)_{i\in J})
       +\frac{3(2r+1)}p(|J|Y+1)^{2r}.                                  \tag{2}
\]
Here \(e_j\) is the elementary symmetric polynomial. The predicates may depend on the target, the mark, the carry and the local modulus. Equation (2) makes no primality assumption on a coordinate.

For a direct transfer choose \(B=\log L,\ z=p^{1/(2000B)},\ Y=z,\ r=\lceil100B\rceil\), and all primes \(17<\ell<z\). Use zero cube offsets and put any carry inside the predicate. Let \(K_i\) be the four forms above. Remove \(K_i=0\bmod\ell\) and \(N-qK_i=0\bmod\ell\), the second throughout for \(P\), only at \(\ell<y=e^{L^{1/10}}\) for \(M\). Eventually \(y<z<q\). Distinct-coordinate pairs have rank two, and within a coordinate the two roots coincide at \(\ell\mid N\). Thus \(g_\ell=(4+4\,1_{\ell<z_1,\ell\nmid N})/\ell+O(\ell^{-2})\), \(z_1=z\) or \(y\) respectively. The product in (2) is \(\ll S^4/((\log z)^4(\log z_1)^4)\). Moreover \(\sum g_\ell\le9B\) eventually. Therefore
\[
 e_{2r+1}\le(9eB/(2r+1))^{2r+1}\ll L^{-200},\qquad
 \frac{3(2r+1)}p(z^2+1)^{2r}=p^{-1+.2+o(1)} .
\]
No independent-coordinate heuristic is needed. Since \(\log z\asymp_a L/B\), (2) gives \(\sum_h|\widehat f_P(h)|^4\ll_a B^8,\ \sum_h|\widehat f_M(h)|^4\ll_a B^4\) for the normalized C4 rows \(f_F=pF_{qk}/B_q\). The positive row means and second bounds are as in [positive-graph §2–3](../deep/positive-graph.md), independently of (2). If one keeps the worst \(B^8\) fourth bound for both rows, (7) in the frozen proof becomes \(O_a(B^8R+TT'/R)\). Take \(R=\sqrt{TT'}/B^4\). This already gives the total C4 signed variance \(O_a(B^4 S/(WL^2))\). This is an application of the actual general theorem with a new predicate.

With \(z\) a fixed power of \(p\), the last term of (2) would grow when \(r\asymp\log L\). In the frozen paper the rank-two count is paired with a Selberg square of radius \(p^{.05}\) in place of this Bonferroni truncation. That additional argument removes the factor \(B^4\). It is supplied in the local paper and does not follow just by changing the parameter in (2).

## 4. Restricted slopes, projections and off-diagonal signs

A fixed dyad has slopes \(0\le A,C<m\) and independent uniform intercepts. After expanding each bivariate table in the two intercepts, orthogonality leaves
\[
 \sum_{(h,g)\ne(0,0)}
 \mathbb E_{A,C}\left|\sum_q c_q(h,g)e_p(q(hA+gC))\right|^2.           \tag{3}
\]
This is the variance. In ShortEgyptian/FourierDiscrepancy.lean:36–55 and 90–120 the product of two character-sum magnitudes is treated by the complete second moments. Its convolution lower bound uses a probability measure and the hypothesis \(A+B\subset I\) on sets, separating the zero frequency. Neither a signed row nor its centered Fourier coefficients form that probability measure. ShortEgyptian/FiniteFourier.lean:123–149 uses distinct-shift correlations already bounded by \(C\) to get \(|\sum a|^2\le |G|\sum|a|^2/|H|+|G|C\) on a finite additive group. For the affine mixed product a nonzero difference involves the two distinct quadratics at each of two labels. The shift correlation hypothesis is additional arithmetic information. TwoPoint/Halasz/HalaszFrequencyRows.lean:166–174 turns an assumed nonnegative mass bound \(A/T\) on each real interval of length \(1/T\) into a quadratic-decay kernel bound \(16A\). A slope distribution with a large atom cannot be assigned the uniform interval budget without a separate count.

That count in [the frozen proof §§3–4](fourth-spectrum-slopes.md) bounds the peak probability of \(hA+gC\) by its shortest integer kernel vector for \(hg\ne0\). At a relation of length \(l\) in the maximum norm, the completion factor is \(O(1+p/m^2+p/(ml))\). On that ratio \(g/h\) the sum of the two squared spectra is controlled in product by the two fourth moments. More precisely, \(\sum_{h\ne0}|\widehat f(h)|^2|\widehat f'(\rho h)|^2\le(\sum|\widehat f|^4\sum|\widehat f'|^4)^{1/2}\). At most \(8l\) integer vectors have length \(l\). Separate the two axes and pay for the exact subtraction of \(1_{k=j}f(k)f'(j)\) by Parseval. Full completion only occurs after the fiber bound. A single-mode claim of uniform improvement is false, since \(h=-g\ne0\) gives an atom at zero of mass \(1/m\).

JointDickman/Counting/OffDiagonalEnergy.lean:18–37 is the general identity
\[
 |\sum f_i|^2=\sum |f_i|^2+\sum_{i\ne j}\Re(\overline f_i f_j).
\]
Lines 40–62 specialize to a first form on auxiliary-prime subsets. The lower bound at 65–83 assumes the Ford upper-sieve and prime reciprocal inputs, the small sampling parameter condition, a bounded sequence \(|J_N(n)|\le2\), a strictly increasing subsequence and an eventual positive lower energy \(e\) in the displayed iterated limits. It invokes an existing negligible diagonal to leave \(e/2\) on the off-diagonal. JointDickman/Amplification/ArithmeticOffDiagonalGraph.lean:54–63 additionally uses centered moving bin labels with \(J>0\), positive shifts and \(T\le\) the auxiliary cutoff. These conditions do not estimate an upper tail of the prime-supported off-diagonal. The general identity applies directly in a row with entries \(a_{rk}\), giving \(F_r^2-\sum_k a_{rk}^2\) for the ordered distinct product. The sign can go either way on signed entries, as \((1,1)\) and \((1,-1)\) show. For a Jordan row of width \(X_r\ge x^{d_0}\), the cost of deleting the diagonal relative to the square of the width in primes is at most \(O_{d_0}(L^3/(S^2 X_r))\) by pointwise weights. On the shortest rows the same estimate would be useless.

For the common-cofactor sample in [the frozen §5](fourth-spectrum-slopes.md) the normalization also absorbs prime factors of the fixed cofactor \(r\) at which \(N-rk\) loses a sieve root. In a dyad \(X_r\asymp U\), \(p\asymp U\), distinct rows may coincide modulo \(p\) with multiplicity \(O(x/U^2)\). The energy estimate uses this full loss. At fixed \(s,d_0,\nu\) the total variance for \(Q_s((d_0,\nu])/\Pi\) is \(O_{s,d_0,\nu}(1/W)\) using \(m=\lceil L^2 W/S\rceil\), compared to \(L^4W/S^2\) allowed slopes at the same guarantee from a plain second moment. The estimate concerns sampling error around the true ordered pair and gives no bound on its excess above the independent benchmark.

## 5. A direct consumer for the staged Jordan square

This is a separate application on the exact composite support of [jordan-staged.md](../round2/jordan-staged.md). It uses only the elementary shape of \(G\). The implication from a miss to the proposed positive constants there retains its own review obligations.

Let \(N=2x,\ L=\log x,\ \Pi=x/(2L),\ I=(x/2,x]\), \(a_n=\theta(N-n)/S\). For either prescribed pair \(K=8,9\) keep the exact kernels of that paper:
\[
 H_i(n)=\sum_{d\mid n}\mu(d)(1-t(d)/U_i)_+^{m_i},\quad t(d)=\log d/L,\quad
 G(n)=(d_\alpha(n)-1)H_0(n)^2+
       \sum_{i=1}^J\sum_{\ell\mid n,\ t(\ell)\in[\ell_i,r_i)}H_i(n)^2,
\]
where \(\ell\) in the inner sum is prime, \(d_\alpha\) counts distinct primes below \(x^\alpha\), \(\alpha=1/6,\ b=.45,\ e=.4999,\ U_0=(e-\alpha)/2,\ U_i=(e-r_i)/2\), and the bins partition \([\alpha,b)\). All exponents \(m_i\) are the **fixed** choices there. On the squarefree \(3\le\omega(n)\le K\) layers write \(\mathcal C\) for the indices in \(I\). There \(0\le G(n)\ll_K1\) with the prescribed kernels. Indeed when \(d_\alpha=0\) all squares are 1, so \(G=d_b-1\ge0\). Otherwise every coefficient of a square is nonnegative.

Fix \(0<\eta<1/(2K)\). If the least prime \(q\) of \(n\in\mathcal C\) is \(<x^\eta\), pair \(d\mid n/q\) with \(qd\) in each \(H_i\). The cutoff is Lipschitz with constant \(m_i/U_i\), giving \(G(n)\ll_K t(q)^2\). For a fixed \(k=\omega(n)\), count the largest prime last, of exponent \(\ge1/(2k)\) eventually. The prime upper bound on it and harmonic summation of the other \(k-2\) factors, each at least \(q\), give
\[
 \frac1\Pi\sum_{n\in\mathcal C,\ P^-(n)<x^\eta}G(n)
 \ll_K\sum_{k=3}^K\sum_{q<x^\eta}
    \frac{t(q)^2}{q}(1+\log(1/t(q)))^{k-2}
 \ll_K\eta^{3/2}.                                                       \tag{4}
\]
The last step uses \(t^{1/2}(1+\log(1/t))^{k-2}\ll_K1\) on \((0,1]\) and \(\sum_{q<x^\eta}\log q/q\ll\eta L\) for a nonempty sum. The lost **signed deficit** is bounded above by (4) by positivity, requiring no estimate on the true tiny-prime mass.

Write \(B_{\rm int}=\Pi^{-1}\sum_{n\in\mathcal C}G(n)\). For \(x^\eta\le q\le x^{1/3}\) prime and \(q\nmid N\), take all labels in each dyad \([Q,2Q)\), with a prime \(2x/Q<p<4x/Q\). Set
\[
 f_q(k)=L\,1_{qk\in\mathcal C,\ P^-(qk)=q}G(qk)a_{qk},\qquad
 \mu_q=p/(L\Pi).
\]
Use zero off valid positive slots. Here \(q\mid N\) would give zero true entries since \(N-qk\ge x>q\), and \(q\le x^{1/3}\) is forced by \(k\ge q^2\). Draw a **single** affine slot \([Aq+b]_p\) per label, independently between blocks with uniform intercept and uniform \(0\le A<m=\lceil pL^2W/(SQ)\rceil\), \(1\le W\le L^4\). Then for \(Y=\sum_q\mu_q f_q([Aq+b]_p)\),
\[
 \mathbb E Y=\Pi^{-1}\sum_{n\in\mathcal C,\ P^-(n)\ge x^\eta}G(n)a_n,
 \qquad \operatorname{Var}Y\ll_{K,\eta}1/W,\qquad
 T_K\le B_{\rm int}-\mathbb EY+O_K(\eta^{3/2}).                         \tag{5}
\]
Indeed \(k\) is rough up to \(q\) and \(N-qk\) prime on support, so the eight-plane cube calculation of the frozen §2 applies with \(z=p^{\min(.001,\eta/2)}\). The sup bound \(O_K(L^2/S)\) and the zeroth-frequency bound imply the same second-moment bound as there. Only the frequency axis occurs in (3), costing \(p/m\), with no ratio improvement. The labels are distinct modulo \(p\), their number is \(O_\eta(Q/L)\), and \(\mu_q\ll1/Q\). Thus each dyad contributes \(O_{K,\eta}(1/(WL))\), proving (5). A one-dimensional upper sieve for the two roots would give the same second moment here.

If the separate miss implication \(\liminf T_K>\kappa\) is available with \(\kappa=.1606\) or \(.095\) respectively, fix \(\epsilon>0\), then \(\eta\) small enough for the error in (5) to be below \(\epsilon/2\). On such misses at \(W=L^4\) one gets
\[
 \Pr\{Y\ge B_{\rm int}-\kappa+\epsilon\}\ll_{K,\eta,\epsilon}L^{-4}.
\]
This time a **high** sample of actual prime mass is wanted. An independently proved lower probability \(L^{-3}\) at every sufficiently large candidate would contradict arbitrarily large misses. No such lower probability follows here. In particular one cannot use the variance bound to substitute the independent model for the arithmetic mean. Formula (5) is a diagnosis of the remaining estimate and requires no switch of the staged weights to the earlier \(J_s\) product.

## 6. Reproducible checks and limits

The following local integer check ran with assertions enabled, exit 0, and printed 3196, 213, 78. It checks the projected fiber estimate for all ratios and intervals on ten small prime fields, the plane-count bounds with three carries and all second residues for three primes, and the exact inequality (9) of the frozen proof on 78 finite experiments including repeated labels. For an integer table \(K\), the total normalized squared spectrum on the punctured frequency line \((h,th)\) equals
\[
 p^{-4}\left(p\sum_z\left(\sum_{k+tj=z}K(k,j)\right)^2-(\sum K)^2\right)
\]
by orthogonality. Vertical lines use \(j=z\). This allows exact checking without floating-point roots of unity. At full slopes and distinct labels the variance inequality becomes equality. A repeated-label multiplicity cannot in general be omitted. For two copies of the same residue and table \(1_{k=0,j=1}\) the contribution has variance \(4p^{-2}(1-p^{-2})\), twice the sum of the individual variances even at full slope range.

```python
from itertools import product
from collections import Counter
from fractions import Fraction as F
from math import isqrt
fibres=planes=tests=0
def maxfib(p,m,t):
    return max(Counter((a+t*c)%p for a,c in product(range(m),repeat=2)).values())
for p in (3,5,7,11,13,17,19,23,29,31):
    for t in range(1,p):
        ell=min(max(min((v*t)%p,(-v*t)%p),v) for v in range(1,p//2+1))
        for m in range(1,p+1):
            n=maxfib(p,m,t)
            if m<=ell: assert n==1
            else: assert n*p*ell <= (p+4*m*ell)*(ell+m)
            fibres+=1
for l in (19,23,29):
    for shift in (-31,0,31):
        for n in range(l):
            m=4 if n==0 else 8
            bad=sum(any(t%l in (0,n) for t in (a,b,c,a+b-c+shift))
                    for a,b,c in product(range(l),repeat=3))
            assert m*l*l-m*(m-1)//2*l<=bad<=m*l*l
            planes+=1
for p in (3,5,7,11):
    I=range(p)
    for i in range(3):
        labels=[0,1,2,p+1] if i==1 else [0,1,2]
        mult=max(Counter(q%p for q in labels).values())
        rows=[]
        for q in labels:
            K={(k,j): (k!=j)*(((q+k*k+2)%7)-3)*(((2*q+j*j)%9)-4)
               for k,j in product(I,repeat=2)}
            if i==2: K={(k,j):int(k==q and j!=k) for k,j in K}
            rows.append(K)
        E=F(sum(sum(K.values()) for K in rows),p**2)
        energy=[]
        for t in range(p+1):
            mass=0
            for K in rows:
                z=[0]*p
                for (k,j),v in K.items(): z[j if t==p else (k+t*j)%p]+=v
                mass+=p*sum(a*a for a in z)-sum(z)**2
            energy.append(F(mass,p**4))
        for m in range(1,p+1):
            vals=[sum(K[(q*a+b)%p,(q*c+d)%p] for q,K in zip(labels,rows))
                  for a,c,b,d in product(range(m),range(m),I,I)]
            assert F(sum(vals),len(vals))==E
            var=F(sum(t*t for t in vals),len(vals))-E**2
            D=[F(p*maxfib(p,m,t),m*m) for t in I]+[F(p,m)]
            bound=mult*sum(u*v for u,v in zip(energy,D))
            assert 0<=var<=bound
            if m==p and mult==1: assert var==bound
            tests+=1
print(fibres,planes,tests)
```

The source review is limited to the displayed arguments and their nearby dependencies. No complete transitive proof closure, toolchain compatibility, validation of the twelve headline claims, newest external revisions or search outside this checkout is asserted. In particular I did not check the full TwoPoint manuscript, the Eisenstein trace realization beyond the cited bridge, the auxiliary-prime diagonal theorem with all of its external inputs, or the arithmetic lower probability of the selected samples. No open signed arithmetic bound has been promoted to a proved estimate.

### Pinned source register

For each selected path I used the tree blob of the stated commit and compared it to SHA-1 of the Git blob header followed by the LF-normalized local bytes. The first line gives the commit and number of checked files. The following lines give paths relative to the directory stated at the start, followed by blob identifiers.

```text
0a7d702ba75db81ba09de7600adeefcd637588c1 26
DirichletL/Cusp/MatrixPhases.lean 2809777b2ca74d934bdef1b0628712e253b2bf90
DirichletL/GaussSum/SquarePhaseFactorization.lean 5a62ad07fdbbd95453c4f241085f72e9a846f655
DirichletL/Mellin/LogProfiles.lean 4ca0df6768674c87654fe3637be3851c8c6d12cc
DirichletL/RowCompletion/CompletedEnergy.lean d4a04b6d075e9a2b010f6c5b7c1e0a7edc918e76
JointDickman/Amplification/ArithmeticOffDiagonalGraph.lean 075ccfd8d69a412dcbe533180e0487559118d51c
JointDickman/Counting/OffDiagonalEnergy.lean 71bb04d625cd3797d2c2d9947e76de5fd94e319b
JointDickman/Probability/ResidueFourierParseval.lean a1bb494ed77b2aead006d512350fc3c3ece245cc
JointDickman/Probability/ResidueFourierProjection.lean 6b1e6c1301158b2517016530b069c0d580f7e534
Ostmann/Quadratic/QuadraticGaussBilinear.lean b8f54735d79482e67c952655ab2670a4f44c998b
Ostmann/Quadratic/QuadraticUniformGauss.lean 41ff957b20d197e8437658759f37ed650912e3da
ShortEgyptian/FiniteFourier.lean 2afc61e543c4e7299d03325a953da12d49bd5344
ShortEgyptian/FourierDiscrepancy.lean 4cff722fc2209290273f505e12f5cad9a4e9f24c
TwoPoint/Bounds/FiniteRoughSieve.lean 829edc45aee5fece01cdfddc980ec403fc64b871
TwoPoint/Bounds/FourFormLocal.lean 009372b4594331c21fb7a8d53fc058d101a889ee
TwoPoint/Bounds/RoughFourier.lean 323afe6570f23e8bd8bdfcfdc0c242eaddc0100c
TwoPoint/Bounds/RoughSieveCounts.lean b001ad8162e009ef24819d9867b40029fa8c2c3e
TwoPoint/Bounds/RoughSieveProbability.lean 1b60c9d059986cb607e0a1e267b9498bc587fa18
TwoPoint/Bounds/SieveIntersections.lean 44424c5bf8f08a8612fd76524ad5351309a1c887
TwoPoint/Bounds/SieveModel.lean 70eb3326e5c804645fd8dd35243c6f4e816a4a48
TwoPoint/Bounds/SievePrimeEnergy.lean 072b79ed3a487112e6cf78e2198298d604f1429a
TwoPoint/Bounds/WeightedRoughFourier.lean 21371e273f6958215f39f250d4b53f991c4692f5
TwoPoint/Fourier/MinorArcEnergyKernel.lean b2cf417e2c72e706a648db3e30ca574bccef0ed3
TwoPoint/Fourier/MinorArcGeometric.lean 7b4ceb2998e0a20ae7425d5f2ef4fa5d73b77da2
TwoPoint/Fourier/MinorArcPrimeFourth.lean ab641f7c19849c11f38696370986f0c49ee01884
TwoPoint/Fourier/MinorArcShiftedFiber.lean 831569dd8de1c2fd41c69427f6022568db75ea82
TwoPoint/Halasz/HalaszFrequencyRows.lean 9bf47c4c51cebfbb22aae70a589617d3a39c0321
```
