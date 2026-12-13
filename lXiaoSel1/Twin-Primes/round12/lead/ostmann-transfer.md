# R12 | Three actual Ostmann tools and an energy test at the fixed shift

**Scope.** These are source-level checks and paper deductions. The two local Fourier identities used below also have elementary derivations; we do not need correctness of an entire proof of inverse Goldbach. The main new test is (9), not a claim that its hypothesis is known. No Lean process was launched.

## 1. Identity versus proof obligation

Pin [openai/math@0a7d702ba75db81ba09de7600adeefcd637588c1](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Ostmann). All paths below are relative to lean/OAI/NumberTheory/Ostmann/. The [source-line table](ostmann-uses.tsv) records the full names, files, declaration lines, use lines and source expressions for the two seventeen-edge paths and zero-density branches. These were selected from the [R10 inventory](../../round10/repository/README.md), checked against pin-level text, and inspected individually; the reading script and candidate finder are provided, not Lean elaborators. No external dependency or kernel audit is claimed.

1. **OAI.Ostmann.sum_trigPoly_sq_reducedFrequency_le**, [SharpSieve.lean:70–82](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Ostmann/SharpSieve.lean#L70-L82). For natural \(N,Q\) with \(Q>0\) and arbitrary complex coefficients \(a(n)\) on \(0\le n<N\), with \(e(t)=\exp(2\pi it)\), its content is
\[
 \sum_{1\le r\le Q}\sum_{c\bmod r}^{*}
   \left|\sum_{n<N}a(n)e(cn/r)\right|^2
 \le 32(N+Q^2)\sum_{n<N}|a(n)|^2.                                   \tag{1}
\]
The reduced pair convention is [SharpSieveSpacing.lean:100–101](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Ostmann/SharpSieveSpacing.lean#L100-L101). Lines 78 and 81 actually use sum_trigPoly_sq_le_32 and SharpSieve.ReducedFrequency.mod_one_spacing; line 53 uses sum_trigPoly_sq_le, whose general bound at spacing \(\Delta\) is \(2/\Delta+8\pi N\). Line 108 uses (1), line 120 uses the resulting normalized version, and the path via SiftedWeights.primitive_energy_sum_le, the construction and conclusion reaches **OAI.Ostmann.main**, Result.lean:14–16. All three sieve statements have proof bodies, not a large-sieve axiom. This is a formalization of a classical estimate, not evidence of invention.

2. **OAI.Ostmann.centeredRamanujanKernel**, [Supply/CenteredRamanujanKernel.lean:28–35](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Ostmann/Supply/CenteredRamanujanKernel.lean#L28-L35). For a nonzero natural p and a finite \(S_p\subset\mathbb Z/p\mathbb Z\) containing a,b, the kernel over all nonzero additive frequencies is
\[
 p1_{a=b}-1=(p/|S_p|-1)+p\langle e_a-u_{S_p},e_b-u_{S_p}\rangle,
 \qquad u_{S_p}=|S_p|^{-1}\sum_{x\in S_p}e_x.                       \tag{2}
\]
It uses nonzero_character_difference_sum and centeredPoint_pairing at line 34. **OAI.Ostmann.tensorRamanujan_expansion**, [Characters/TensorRamanujanExpansion.lean:15–35](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Ostmann/Characters/TensorRamanujanExpansion.lean#L15-L35), calls (2) at 27 for any finite collection and selected coordinate subset. The actual source's tensorRamanujan_energy_expansion at 37–46 uses an unweighted finite set. The weighted version below follows directly by multiplying the pair identity by \(\overline{w_x}w_y\), not by pretending the later theorem quantifies over complex weights. The path via subset_reduced_energy_expansion, prime_support_energy_lower, the summand estimates and the discharge wrappers reaches **OAI.Ostmann.inverseGoldbach**, Complete.lean:21–22. The projection and tensor lemmas themselves are finite proof terms.

3. **OAI.Ostmann.publishedComplexZeroDensity**, [ZeroDensity/ComplexDensityProof.lean:28–75](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Ostmann/ZeroDensity/ComplexDensityProof.lean#L28-L75). The uppercase **OAI.Ostmann.PublishedComplexZeroDensity** at ZeroDensity/PublishedComplexZeroDensity.lean:57–63 is merely a predicate on enumerations. The lowercase theorem actually invokes density_near_critical_family and density_all_zero_count at lines 29–30, supplying the predicate with actualCharacterZeros. [Characters/CharacterFaithfulEnumeration.lean:36–48](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Ostmann/Characters/CharacterFaithfulEnumeration.lean#L36-L48) chooses a bijection onto multiplicity copies, with completeness at ZeroDensity/CharacterZeroCopies.lean:55–66. Both Complete.lean:17 and :22 consume the theorem. For \(Q\ge1,\ T\ge2,\ 1/2\le\sigma\le1\) and any finite family of primitive nonprincipal Dirichlet characters of conductor at most Q it gives an absolute-C bound
\[
 \sum_\chi N_\chi(\sigma,T)
 \le C(Q^2T)^{3(1-\sigma)/(2-\sigma)}\log^{13}(QT).                 \tag{3}
\]
This is the Montgomery–Inoue density input, **not GRH**. It does not include conductor one, which is handled separately when needed. In the [R8 energy calculation](../../round08/correlation/zero-window.md) a strip at real part \(\sigma\) costs, up to logs, \(X^{2\sigma+\theta\,3(1-\sigma)/(2-\sigma)}\) when \(Q^2T=X^\theta\). For \(1/2\le\sigma<1\) a power margin below \(X^2\) requires \(\theta<2(2-\sigma)/3\), uniformly up to 1 only for \(\theta<2/3\) with margin proportional to \(1-\sigma\). Even separately assuming a \(7/8\) zero-free line increases that uniform threshold only to \(3/4\), below the R8 external \(5/6\) branch. This tests this particular estimate, not impossibility of all zero-density methods.

## 2. First transfer: an unconditional high-denominator term

For \(X<m\le2X\), put \(L=\log X\), \(H=\mathfrak S X/L^2\), \(\mathfrak S=2\prod_{p>2}(1-(p-1)^{-2})\). Write \(\widehat F(t)=\sum_m F(m)e(mt)\). For coefficients supported on this interval or its shift by 2, use (1) at \(N=2X+3,\ Q=2R,\ a(n)=F(n)e(nu)\) (take integer X,R). For any \(A>8\) and \(\sqrt X/L^{A/4}\le R\le X\), integrate in \(|u|\le1/(R^2L^A)\). Positivity permits enlarging each arc and including all reduced fractions. Thus
\[
 \int_{\cup_{R\le r<2R,c}^{*}\{|t-c/r|\le1/(r^2L^A)\}}
 |\widehat F(t)|^2dt
 \le64(2X+3+4R^2)(R^2L^A)^{-1}\|F\|_2^2.                           \tag{4}
\]
On the circle with dyadic summation the right side costs \(O((L^{-A/2}+L^{1-A})\|F\|_2^2)\). If F and G are the bounded true inputs of [R11 (2)](../../round11/correlation/grh-window.md), Cauchy on this union bounds the shifted integral of \(e(2t)\widehat F(t)\overline{\widehat G(t)}\) by \(o(H)\), without G₀. No signed conclusion for the complement follows.

## 3. Second transfer: a lower bound on the actual joint sequence

Now let a be fixed in \([.175,.265]\), and define \(T_a(m)=1_{P^-(m)>X^a}1_{\mathbb P}(m+2)\) on the interval. For **any** complex \(F\) supported on this set, squarefree d with \(P^+(d)\le X^a\), and real u, one has
\[
 \sum_{c\bmod d}^{*}|\widehat F(c/d+u)|^2
 \ge g(d)|\widehat F(u)|^2,\qquad
 g(d)=\prod_{p\mid d}\frac{\nu(p)}{p-\nu(p)},\quad
 \nu(2)=1,\quad\nu(p)=2\ (p>2).                                   \tag{5}
\]
Indeed, take \(S_p=\{x:p\nmid x(x+2)\}\), so \(|S_p|=p-\nu(p)\). For each pair of indices apply (2) at each prime dividing d. The reduced additive characters factor via CRT into all tuples with nonzero components. The constant tensor is g(d), and every remaining term is a nonnegative multiple of a Gram matrix of tensor vectors. Testing with \(F(m)e(mu)\) proves (5), including complex or negative coefficients. This is a statement about the transform of the **pointwise product**, not the product of the separate transforms in (4).

Set \(Q=\lfloor \sqrt X/L^{A+5}\rfloor\), \(W=L^6/X\). For \(\theta_0=0\) or \(1/3\), denote by \(\mathcal U_a(\theta_0)\) the union of arcs of half-width W about the reduced fractions with \(X^{\theta_0}<d\le Q\), d as in (5). They are disjoint, by \(2WQ^2=o(1)\). Removing d=1 costs only a bounded coefficient. Define
\[
 J_a(t)=t^2-2\int_a^t (t-v)^2\frac{dv}{v}\quad(t\ge a),
 \qquad J_a(0)=0 .
\]
On either denominator band,
\[
 \sum_{\substack{X^{\theta_0}<d\le Q\\P^+(d)\le X^a}}
 \mu^2(d)g(d)
 \ge\frac{L^2}{2\mathfrak S}
          (J_a(1/2)-J_a(\theta_0)+o(1)).                           \tag{6}
\]
For verification, the Dirichlet series of \(\mu^2g\) is \(\zeta(1+s)^2C(s)\) where the local quotient is \((1+g(p)p^{-s})(1-p^{-1-s})^2\). Its coefficients converge absolutely with a small positive power moment. The product at zero is \(1/2\) at 2 times \(\prod_{p>2}(p-1)^2/[p(p-2)]=2/\mathfrak S\), hence \(C(0)=1/\mathfrak S\). By convolution with \(\sum_{k\le y}\tau(k)/k=\tfrac12\log^2y+O(\log(2y))\) the unrestricted sum to y is \(\log^2 y/(2\mathfrak S)+O(\log(2y))\). On the **band itself** use \(1_{P^+(d)\le X^a}\ge1-\#\{p\mid d:p>X^a\}\). Counting its marked multiples requires the unrestricted sum over \(X^{\theta_0}/p<k\le Q/p\), with \(p\nmid k\); dropping this last condition only increases the debit. Using \(g(p)=2/p+O(p^{-2})\), Mertens partial summation gives (6), since the lower endpoint for the logarithmic square is \((\theta_0-\log_Xp)_+\). This does not subtract two lower bounds. When \(a>1/4\) no two such marks fit, and reinserting the negligible common-prime correction yields equality at leading order.

For both \(F=T_a\) and \(F=\lambda T_a\) one has \(\|F\|_2^2=O(H)\) by a two-root upper sieve (it also follows by (1) and (5) at u=0 for unsigned \(T_a\), with (6)). With \(M_F=\sum F(m)\), the unweighted interval Dirichlet kernel of length X has squared mass at most X and mass outside \([-W,W]\) of order \(1/W\). Thus the contribution there to the inner product defining \(M_F\) is \(O(\sqrt{H/W})=o(H)\). Cauchy on the central arc gives
\[
 \int_{-W}^W|\widehat F(u)|^2du\ge\frac{(|M_F|-o(H))_+^2}{X}.
\]
Integrating (5) over the disjoint arcs and using (6) gives
\[
 \frac1H\int_{\mathcal U_a(\theta_0)}|\widehat F(t)|^2dt
 \ge \frac{J_a(1/2)-J_a(\theta_0)}2\left|\frac{M_F}{H}\right|^2-o(1).
                                                                         \tag{7}
\]

## 4. Numerical consequences and exact limit of the transfer

* With \(a=.175,\ F=T_a\), ordinary BV and the dimension-one lower linear sieve at \(s\to(1/2)/a\) from below give \(M_F/H\ge4\log(13/7)+o(1)\). Thus at least **19.27%** of the actual joint sequence's squared Fourier energy lies on \(\mathcal U_a(0)\) and **7.07%** lies on \(\mathcal U_a(1/3)\) asymptotically. Under [the stronger R6 shifted budget](../../round06/lead/handoff.md), \(M_F/H\ge2.88049+o(1)\), these fractions rise to **22.42% and 8.23%**. The sets are nested, not additive. These statements do not assume there are infinitely many twins.
* For \(F=\lambda T_a\), [the R6 parity estimate](../../round06/sieve/r6-parity-axis.md) gives \(M_F+2B\ge(c_a+o(1))H\) where \(B=\#\{X<m\le2X:m,m+2\text{ prime}\}\), \(c_{.258}=.11561,\ c_{.265}=.10525\). If \(B=o(H)\), (7) requires
\[
 \frac1H\int_{\mathcal U_a(1/3)}|\widehat F(t)|^2dt
 \ge \begin{cases}.000732+o(1)&a=.258,\\ .000622+o(1)&a=.265.\end{cases} \tag{8}
\]
  In particular the following **unproved** upper bound would suffice at unbounded X:
\[
 \int_{\mathcal U_{.258}(1/3)}
   |\widehat{\lambda T_{.258}}(t)|^2\,dt\le .000710 H .
                                                                         \tag{9}
\]
Then (7) forces \(B/H>.0008\) eventually on those scales. See the [rational log-series replay](ostmann-band-check.py); the last implication uses \(J_{\!.258}(1/2)-J_{\!.258}(1/3)>.10966094444\) and \((.11561-.0016)^2(.10966094444)/2>.000710\).

**Interpretation.** This is a diagnostic and a sufficient test, not necessarily an easier one. In particular (9) could be much stronger than needed or false even for an input with many twins: squaring loses the direction of the signed mean. The unconditional positive energy for the unsigned test is a warning against treating the rational arcs at large denominators as negligible for every object. It does not contradict a cancellation statement for the product of separate transforms, for an even higher denominator band, or for the original unweighted joint count.
