# R12 | Why importing the 007 norm after fixing the two rough endpoints loses the target

**Status:** independent paper argument; no Lean execution. This note gives two
different obstructions to a specific transfer, not a theorem excluding
other methods for the twin-prime problem. In particular it does **not**
apply to all presieves. All 007 source locations and paths are pinned in §6.

## 1. The operation under test

Use [R11 moving marks §§2–5](../../round11/red/marked-fibers.md), with
\(L=\log X,\ U=L^{1/A},\ A\ge1000,\ W=e^{400},\
J=\lfloor\log U/(1200W)\rfloor,\ K=e^{4J},\ \eta=e^{-J}\).
Let \(\mathcal Q\) be the odd padding-prime pool (primes not \(1\bmod5\)
up to \(e^U\)), let \(q\) be squarefree on that pool, and let \(d\) be a
product of one prime in each disjoint center band, disjoint from
\(\mathcal Q\), also at most \(e^U\) **per prime**. Write \(r=dq\).
The d in this note is the **dilation center**, not the long determinant
divisor. The unnormalized true coefficient in the full-divisibility
expansion is \(u(q)=4^{\omega(q)}\). The dilated edge is
\[
                v=rm,\qquad v'=r(m+2),\qquad X<m\le2X.          \tag{1}
\]
The actual centered coefficient before vertex normalization at (1) is
\(u(q)\prod_{p\mid d}(1-1/p)=(1-o(1))u(q)\), uniformly because
\(\sum_{p\mid d}1/p\le J e^{-U^{.995}}\).

The operation we test is to **first** insist
\(P^-(m(m+2))>z=X^\sigma\), with \(\sigma=1/500000\) or any fixed
positive \(\sigma\), **then** pay centered terms by the uniform 007
operator norm and all other errors by nonnegative majorants. This
roughness is exactly the one in [R11 fixed double rough (1)](../../round11/sieve/fixed-double-rough.md)
when \(\sigma=1/500000\). It implies that neither endpoint of the
original pair has a prime factor \(\le e^U\). Any coefficients on that
family, including the actual recentered Möbius signs and log weights,
are allowed in the following tests. Nothing here rules out rearranging
or summing the arithmetic coefficients first.

## 2. A positive-weight obstruction already at the padding cut

Write \(w(v)=5^{\#\{p\in\mathcal Q:p\mid v\}}\). The literal cutoff at
the source requires
\[
 \rho(v)=w(v)^{-1}\sum_{b\in\mathcal D,\,b\mid v,\,b\ {\rm in\ bin}}
                    u(b)\ \le K/U .
\]
The chosen q itself is in the numerator. If m has no \(\mathcal Q\)-prime
factor, then \(w(v)=5^{\omega(q)}\); the same holds at the destination
if \(m+2\) has no such factor. Thus **one** such endpoint suffices:
\[
             (4/5)^{\omega(q)}\le K/U,\qquad
             \omega(q)\ge 4.4\log U.                              \tag{2}
\]
Indeed \(\log K\le(\log U)/(300W)\) and
\(4.4\log(5/4)<1-1/(300W)\).

Take the harmonic law \(u(q)/q\) normalized by
\(S=\prod_{p\in\mathcal Q}(1+4/p)\) before degree and size cuts.
Its independent prime probabilities are \(4/(p+4)\), **not** the
\(5/(p+4)\) of the ambient tilted vertex law. By the reciprocal estimate
in §6,
\[
 \mathbb E(4/3)^{\omega(q)}
  =\prod_{p\in\mathcal Q}(1+4/(3(p+4)))\ll U.
\]
As \(4.4\log(4/3)>1.25\), (2) costs a proportion
\(O(U^{1-4.4\log(4/3)})=O(U^{-1/4})\). The same bound holds after
excluding any fixed-for-the-run set of primes from the q pool, since the
remaining independent probabilities on other primes are unchanged.
The standard cuts \(\omega(q)\le100\log U,\log q\le98U\) retain at
least half the original or thinned mass by the first-moment argument in
R11 §3; \(\log d\le2U\), so these pairs are all binned. Conditioning
on the canonical size/degree restrictions costs at most a constant.
The bin normalization \(e^{-j\eta}\) differs from \(1/r\) by a factor
in \([1,e^\eta)\), again harmless. This assertion concerns dilation
mass before truncation by a prefix boundary; every m in a fixed compact
subinterval of \((X,2X)\) is inside the \(Y=2X\) dilated prefix for
all labels once X is large.

**Conclusion:** among the physical full-divisibility labels over any such
rough pair, at least \(1-O(U^{-1/4})\) of the positive coefficient mass
is already absent from the retained graph. The source's small
*ambient* total deletion bound is consistent with this, since no
relative estimate on this sparse conditioning was claimed there.

## 3. Changing the positive law does not cure the normalization

More generally fix d and allow **arbitrary** nonnegative coefficients
\(a(b)\) on squarefree products from \(\mathcal Q\), not necessarily
multiplicative, with \(H_a=\sum_b a(b)/b>0\). Use the natural vertex
normalization
\[
 w_a(v)=\sum_{b\mid \mathrm{rad}_{\mathcal Q}(v)} a(b).
\]
This includes the literal 007 denominator. Let a retained q have
\(a(q)>0\) and require \(a(q)\le \tau w_a(dqm)\), as follows from
the same nonnegative density gate with threshold \(\tau\). For m
coprime to the pool, \(\mathrm{rad}_{\mathcal Q}(dqm)=q\). Therefore
\[
 \sum_{q\ {\rm retained}}\frac{a(q)}q
 \le\tau\sum_{q}\frac1q\sum_{b\mid q}a(b)
 =\tau\sum_b\frac{a(b)}b\prod_{\substack{p\in\mathcal Q\\p\nmid b}}
                  (1+1/p)
 \ll\tau U^{3/4} H_a.                                              \tag{3}
\]
No conditioning on a random choice of d was used. The same inequality
applies for arbitrary nonnegative mixtures over d and either endpoint.
In the canonical case \(\tau=K/U\), the ratio is
\(O(U^{-1/4+1/(300W)})\). A nonvanishing fraction relative to \(H_a\)
thus requires at least \(\tau\gg U^{-3/4}\), or \(K\gg U^{1/4}\) if
the threshold is parameterized as \(K/U\). This is only necessary.
Deliberately allocating nearly all of \(H_a\) to unused labels can change
the fraction *among the chosen labels*, but then one must separately pay
the small ratio of chosen mass to normalization. The denominator and
nonnegative numerator condition in (3) are essential. If one changes the
pool to all small primes, its harmonic exponent in (3) becomes one,
so this argument alone no longer precludes a constant fraction. We
make no spectral theorem claim for any changed law or changed cut.


## 4. Matching obstruction independent of that density cutoff

Write \(s(v)=\prod_{p\le e^U}p^{\nu_p(v)}\). Both endpoints of (1)
have \(s(v)=s(v')=r\), so the label is unique at either vertex.
A vertex would have two distinct true neighbors only if, after division
by r, three integers \(a,a+2,a+4\) were all \(z\)-rough. One is
divisible by 3, impossible for large X. Thus (1) over all labels is a
**matching**: no two distinct edges share a vertex. Parallel copies of
the same label, if any, are first combined. For directed source and
destination copies of the vertex set the argument already works without
the condition at 3. The original \(d,q\) factorization of r is unique
by disjointness of the pools.

In particular a Hermitian matching matrix M with arbitrary signed or
complex edge entries is unitarily diagonally conjugate to its entrywise
absolute value: independently choose phases at the two vertices of each
edge. Its norm is the largest edge modulus (zero for the empty graph).
Let A even be a larger matrix with any additional centered terms whose
entries on the true edges are preserved. For any vectors x,y one has
\[
 \sum_{(v,v')\ {\rm true}}|A_{vv'}x_v y_{v'}|
 \le \max_{v,v'}|A_{vv'}|
     \big(\sum_{\rm true}|x_v|^2\sum_{\rm true}|y_{v'}|^2\big)^{1/2}
 \le \|A\|_{\rm op}\|x\|_2\|y\|_2 .                              \tag{4}
\]
For a Hermitian quadratic test count both orientations, using
\(2|x_v x_{v'}|\le|x_v|^2+|x_{v'}|^2\) instead. The same conclusion
holds block by block, and after summing nonnegative overlapping-block
coefficients. The canonical coefficients at true entries are unchanged
up to \((1-o(1))\) after centering; the vertex normalizations cancel
against the test vectors. Hence **even without the padding deletion**
the operator-norm-times-two-norms upper bound alone costs at least the
absolute mass of the true entries appearing in each test, not a small
fraction of it. Outside edges cannot reverse (4). If the other pieces,
including deleted edges, are also paid by positive domination, no saving
below that absolute mass follows by this route. This statement is about
that proof operation, not about an arbitrary decomposition with signed
cross-cancellation or a more directional estimate for specified vectors.

A common attempt to isolate the true edges explicitly also runs into
this obstruction. Give v and \(v'\) the same independent random sign
indexed by the value of their respective small parts, and average the
product over the signs. This retains exactly \(s(v)=s(v')=s\). Restrict
both parts to the same log-bin as r. Then \(s\mid(v'-v)=2r\) and
\(2r/s\in[2e^{-\eta},2e^\eta]\subset(1,3)\) eventually, so \(s=r\).
Under the rough restriction on the quotient this is precisely the
matching, and its signed norm cannot detect cancellation.

### An explicit arbitrary-core counterexample

For an arbitrary bounded core \(J_0\) define
\(F(v)=\lambda(s(v))J_0(v/s(v))\).
Then \(F(rv)=\lambda(r)F(v)\) for every r supported on primes
\(\le e^U\), even if r shares factors with v. Choose for \(J_0\) the
indicator of \(X<a\le2X+2,\ P^-(a)>z\), with
\(\sigma=1/500000\). On odd \(v\in(X,2X+2]\), any nontrivial s is
at least 3, so the core forces \(s=1\); hence \(F(v)=1_{P^-(v)>z}\)
there. Consequently
\[
        \sum_{X<m\le2X,\ m\ {\rm odd}}F(m)F(m+2)
             \asymp_\sigma X/L^2.                                 \tag{5}
\]
For the lower and upper bounds apply the bandwise \(U_0-E_0,U_0\)
polynomials of R11 fixed double rough §2 with local densities \(2/p\)
at odd primes, parity fixed. CRT gives a main term
\((1+O(\Delta))XV_2(z)/2\) with relative error at most that section's
\(\Delta<1/2\) in the sieve model, plus an endpoint error
\(O(\sum_{a\le R}2^{\omega(a)})=O(R\log R)\), \(R=X^{.0005}\).
The same upper polynomial with density \(1/p\) gives
\(O_\sigma(X/L)\) such single rough cores (the proof of the relative
gap uses only \(0\le g(p)\le2/p\)).
For all Z this implies
\[
 \sum_{v\le Z}|F(v)|\le\sum_{a:J_0(a)=1}\lfloor Z/a\rfloor
               \ll_\sigma Z/L.
\]
Thus the mean over \(1\le j\le Z\) of the absolute short exponential
sum of F on \((j,j+H]\), divided by H, is \(O_\sigma(1/L)\) for
integers \(1\le H\le Z\), uniformly in the frequency, just by counting
multiplicities. In particular F has both the dilation identity and a
better *absolute* short-average bound than the \(U^{-.8}\) used in
R11 §4. F need not be multiplicative, and we do not apply a
multiplicative theorem to it. These two properties alone cannot imply
uniform \(o(X/L^2)\) for unrestricted cores.

## 5. The loss can be on the X scale for the actual signed determinant

Consider the literal subfamily of R11 fixed double rough (1) with
\(B=p,\ Q=p'\) primes in \((X^{.19},X^{.20}]\). Use \(m=pa,\ n=p'b\)
here to avoid reusing the dilation symbol d. The long constraints
\(a,b>X^{.499},\ ab>X^{1.02}\) are automatic. Take any nonnegative
smooth V as there. In a fixed subinterval where \(V\ge c_0>0\),
length \(c_1X\), each \(p\ne p'\) specifies one odd class modulo \(2pp'\).
The same lower sieve as in (5) applies, since no presieving prime divides
\(pp'\). Its main contribution is at least
\((1-\Delta)c_1 X V_2(z)/(2pp')\), with error
\(O(R\log R)\) uniformly, negligible since \(pp'\le X^{.4}\).
By Mertens \(\sum_{p\ {\rm in\ band}}1/p\to\log(.20/.19)>0\);
the removed diagonal has reciprocal weight \(o(1)\). There are
therefore \(\gg_\sigma X/L^2\) triples \((m,p,p')\). At each m there
are only \(O(1)\) possible marks in this band. The number of m with
a prime square \(t^2\mid m\) or \(t^2\mid n\) and \(t>z\) is
\(O(X\sum_{t>z}t^{-2})=O(X/z)\) by counting the multiples up to 3X.
Discarding those leaves both integers squarefree and still
\(\gg_\sigma X/L^2\) triples.

On these triples \(\mu(a)\mu(b)=\mu(m)\mu(n)\), so *at each m*
the signs are independent of \(p,p'\). Hence even after adding the
allowed marks at each m, the absolute mass with weights
\(V(m/X)\log p\log p'\) is \(\gg_{\sigma,V} X\). This gives an
actual X-scale witness for (4), not an arbitrary graph example. Moreover
if one further specifies \((\Omega(a)\bmod2,\Omega(b)\bmod2)\), the
Möbius product has a fixed sign on every nonzero summand. At least one
of the four signed subsums has modulus \(\gg_{\sigma,V} X\) for each
large X, and some fixed quadrant does so on an unbounded subsequence.
Thus a uniform \(o(X)\) bound for **all** such parity masks is false.
No assertion that the *sum across quadrants* is small or large follows.

The obstruction is triggered by hard roughness at the small dilation
primes, not by the mere presence of a marked large p. In particular it
does not contradict R11 (2) or the unconstrained largest-mark extension.
A proof preserving cancellations between classes before projection,
allowing a residual common small part rather than isolating it, or
establishing a vector-specific bilinear bound need not obey this
particular bottleneck.


## 6. Pinned 007 audit for this obstruction

Pin [openai/math 0a7d702ba75db81ba09de7600adeefcd637588c1](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/TwoPoint).
Below B and W abbreviate respectively
lean/OAI/NumberTheory/TwoPoint/Bounds and lean/OAI/NumberTheory/TwoPoint/Walks;
all files have suffix .lean. The original source parameter L is our U.
The new argument uses these literal definitions, not a speculative
interpretation of the public statement:

* [B/IntegerEdges:12–13,27–52](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/TwoPoint/Bounds/IntegerEdges.lean#L12-L52):
OAI.TwoPointCorrelations.centeredTuple, OAI.TwoPointCorrelations.paddingDensity,
OAI.TwoPointCorrelations.integerEdgeKeep, OAI.TwoPointCorrelations.directedIntegerEdge,
and OAI.TwoPointCorrelations.integerEdgeMatrix. For arbitrary finite
padding divisors, coefficients u, bin predicate, vertex factor g, extra
predicate, and positive parameters U,K in the application, the density
divides the selected divisor sum by \(g^2\), and both endpoints must
pass the cutoff. Increasing edges have coefficient
\(U u(q)\,\mathrm{center}(v)/(g(v)g(v'))\).
* [B/ActualPaddingWeights:15–25,44–46,92–99](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/TwoPoint/Bounds/ActualPaddingWeights.lean#L15-L99):
OAI.TwoPointCorrelations.actualPaddingDegree, OAI.TwoPointCorrelations.actualPaddingWeight,
OAI.TwoPointCorrelations.actualPaddingVertex, OAI.TwoPointCorrelations.actualPaddingCoefficient,
and OAI.TwoPointCorrelations.actualPaddingBin give the literal parameters
for all finite prime pools and integer sites. The unconditional source
lemmas OAI.TwoPointCorrelations.actualPaddingVertex_sq and
OAI.TwoPointCorrelations.actualPaddingWeight_eq_divisor_sum prove the
square and divisor-sum identities (the second assumes a prime pool).
Equation (3) is a **paper** generalization, not a claim that 007's
spectral theorem has a free weight parameter.
* [B/PaddingDegreeTail:50–60](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/TwoPoint/Bounds/PaddingDegreeTail.lean#L50-L60):
OAI.TwoPointCorrelations.ModFiveThetaInput.padding_reciprocal_mass,
proved from the explicit ModFiveThetaInput by band_error at line 53.
For each fixed finite exclusion set E there is \(C\ge0\) such that
for every \(U\ge1\), \(\sum_{p\in\mathcal Q}1/p\le(3/4)\log U+C\).
This is what is used in §§2–3, at \(E=\{2\}\).

The following source-proof chain tracks the reciprocal estimate **up**
to the actual deletion proof. Each row states a proved declaration
followed by the proof-body line at which that declaration calls the
**preceding** row. Throughout, M and C abbreviate
OAI.TwoPointCorrelations.ModFiveThetaInput and
OAI.TwoPointCorrelations.BravermanDepth22Input respectively.
The C declarations in this chain also take M as a hypothesis.

| Declaration | file:declaration / call |
|---|---|
| M.padding_reciprocal_mass | B/PaddingDegreeTail:50 / base |
| M.eventually_padding_mean | B/PaddingDegreeTail:73 / 76 |
| M.eventually_padding_degree_tail | B/PaddingDegreeTail:85 / 91 |
| M.eventually_padding_residue_degree_tail | B/PaddingDegreeTail:115 / 125 |
| M.eventually_actual_padding_degree_tail | B/ActualPaddingResidues:91 / 104 |
| M.eventually_actual_family_padding_degree_tail | B/ActualPaddingMarginal:94 / 103 |
| M.eventually_actual_padding_keep_loss | B/ActualPaddingCuts:133 / 151 |
| M.eventually_positive_padding_cut_cost | B/PaddingCutCost:59 / 73 |
| M.eventually_model_tuple_padding_deletion | B/VariablePaddingDeletion:70 / 87 |
| C.eventually_shifted_padding_deletion_uniform | B/ShiftedPaddingBound:13 / 39 |
| C.eventually_canonical_shifted_source_deletion_uniform | W/CanonicalShiftedDeletion:34 / 53 |
| OAI.TwoPointCorrelations.quantitative_fixed_scale | B/QuantitativeFixedScale:16 / 27 |

In particular the positive keep-loss term at B/ActualPaddingCuts:133–151
tests integerEdgeKeep with literal actualPaddingVertex and
actualPaddingCoefficient. It bounds an average in the ambient residue law
by \(C/K+U^{-100}\) for fixed E, all large U, all legal family data,
sites, bins, \(0<\eta\le1,K>0\), and arbitrary subsets of squarefree
padding divisors. This is not a conditional statement after fixing the
original m to be rough. For the remaining chain up to
OAI.OrdinaryTwoPointCorrelations.liouville_log_saving, the four
discharged root inputs, the quantitative parameters and operator test,
see [R10 source audit §§1–2](../../round10/red/lean007-spectral.md)
and its [proof-use table](../../round10/red/lean007-spectral-paths.tsv).
This supplements that static audit; no new axiom, dependency replay,
or independent Lean verification is claimed.
