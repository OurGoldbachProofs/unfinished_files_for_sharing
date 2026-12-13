## Abstract

We define the masked all-integer extension as the normalized tagged-slot tuple sum, carrying the preselected signed beta factor and the single \(N\)-coprimality factor, but no squarefree indicator. Review13’s quantized-wall Fourier construction is pointwise for every admissible tuple, including repeated primes, and is covariant under the paired slot permutations. It therefore supplies the required one-variable slot factorization. Arithmetic convolution then factors for every three-way partition; \(M_1M_2M_3/M\) exactly cancels the three local factorial averages. The physical coefficient is the global squarefree restriction, and its difference is supported on integers divisible by \(p^2\) for some \(p\ge w\). Under the stated endpoint-product premise, the extension has the claimed support and divisor/logarithmic majorant. Endpoint coverage remains external.

## Proof

### 1. Canonical masked all-integer coefficient

Let \(S\) be the fixed set of tagged rough slots, with label map \(\ell:S\to\mathcal I\). Put
\[
S_I=\{s\in S:\ell(s)=I\},\qquad m_I=|S_I|,
\]
and let \(\mathcal P_I\) be the disjoint half-open prime alphabet for label \(I\). Thus every slot \(s\) has alphabet \(\mathcal P_{\ell(s)}\), with primes \(p\ge w\).

Let
\[
G=\prod_I\mathfrak S(S_I),\qquad M=|G|=\prod_I m_I!.
\]
For \(\sigma\in G\), write \(\mathsf O_\sigma\) and \(F_\sigma\) for the Review13 order projector and its identically permuted mask. Let \(b_\varepsilon\) be the beta coefficient selected from the physical sign before expansion. It is supported on the disjoint small-prime construction and satisfies \(\|b_\varepsilon\|_\infty\le1\).

For a tagged tuple \(\mathbf p=(p_s)_{s\in S}\), put
\[
P(\mathbf p)=\prod_{s\in S}p_s.
\]
Define the raw tagged extension on every integer by
\[
C_{\rm tag}^{\varepsilon}(n)
=
\frac1M\sum_{\sigma\in G}
\sum_{\substack{p_s\in\mathcal P_{\ell(s)}\\s\in S}}
\mathsf O_\sigma(\mathbf p)F_\sigma(\mathbf p)
b_\varepsilon\!\left(\frac{n}{P(\mathbf p)}\right),
\tag{1}
\]
where \(b_\varepsilon(x)=0\) unless \(x\) is a positive integer. This is a fixed tagged-tuple sum, not an invocation of the unmasked \(T_{\mathcal J}/M\) formula.

Let \(\chi_N(n)=1_{(n,N)=1}\), and define
\[
\widetilde C^{\varepsilon}(n)=\chi_N(n)C_{\rm tag}^{\varepsilon}(n).
\tag{2}
\]
If the source’s slot indicators already include the \(N\)-coprimality restriction, \(\chi_N\) is instead omitted here; in either convention it is imposed exactly once. The sign is already carried by \(b_\varepsilon\), so no additional sign is inserted.

### 2. Exact all-tuple Fourier identity

The identity needed is the following: for every order permutation \(\sigma\), there must be a finite mode set \(\mathcal V_\sigma\), scalars \(c_{\sigma,\nu}\), and one-variable functions \(u_{\sigma,\nu,s}\) such that
\[
\mathsf O_\sigma(\mathbf p)F_\sigma(\mathbf p)
=
\sum_{\nu\in\mathcal V_\sigma}
c_{\sigma,\nu}
\prod_{s\in S}u_{\sigma,\nu,s}(p_s)
\tag{FI}
\]
for **every** admissible tagged tuple \(\mathbf p\), including tuples with repeated prime values.

Review13 supplies (FI). Indeed, for a wall
\[
\sum_s k_s\log p_s\lessgtr \lambda\log N,
\]
its integer score has the additive form
\[
S_W(\mathbf p)
=
\sum_{s\in S}
\left\lfloor N^{3b+2}k_s\log p_s\right\rfloor ,
\]
up to the fixed threshold convention. Equal log-products lie in ordered score clusters separated from all distinct log-products. The strict, weak, and equality walls therefore become unions of intervals in a polynomial-length cyclic group. For a cyclic interval or union \(\mathcal I_W\),
\[
1_{\mathcal I_W}(S_W(\mathbf p))
=
\sum_{\nu}\widehat{1_{\mathcal I_W}}(\nu)
e\!\left(\frac{\nu S_W(\mathbf p)}L\right),
\]
and the additive score makes the character factor as
\[
e\!\left(\frac{\nu S_W(\mathbf p)}L\right)
=
\prod_{s\in S}
e\!\left(
\frac{\nu}{L}
\left\lfloor N^{3b+2}k_s\log p_s\right\rfloor
\right).
\]
Products, complements, intersections, and unions of finitely many walls preserve this slot-factorized form. Ordering comparisons are themselves rational-log walls, including equality conventions. Permuting the tags permutes the corresponding local factors. Nothing in this construction assumes that the \(p_s\) are distinct. Hence (FI) holds on repeated-prime tuples as well.

The interval Fourier coefficients are finite, and Review13 supplies the fixed-policy bound
\[
\sum_{\sigma,\nu}|c_{\sigma,\nu}|
\ll (\log N)^{C_{\rm Four}}
\]
after the relevant scalar normalization. This is the exact all-tuple contract required; an identity asserted only after squarefree restriction would not suffice.

### 3. Independence of the three-way grouping

Let
\[
S=S_1\sqcup S_2\sqcup S_3
\]
be any admissible grouping, possibly depending on \(U\), and put
\[
m_{I,j}=|S_I\cap S_j|,
\qquad
M_j=\prod_I m_{I,j}!.
\]
For each \((\sigma,\nu)\), define the raw tagged convolution
\[
U_{\sigma,\nu,j}
=
\underset{s\in S_j}{*}u_{\sigma,\nu,s}.
\tag{3}
\]
Equivalently,
\[
U_{\sigma,\nu,j}(n)
=
\sum_{\substack{p_s\in\mathcal P_{\ell(s)}\\s\in S_j\\
\prod_{s\in S_j}p_s=n}}
\prod_{s\in S_j}u_{\sigma,\nu,s}(p_s).
\]
The Review13 group average is
\[
\gamma_{\sigma,\nu,j}
=
\frac{U_{\sigma,\nu,j}}{M_j}.
\tag{4}
\]
Because the label alphabets are disjoint, a product \(n\) determines the prime multiset in each label. There are at most \(m_{I,j}!\) tagged assignments in label \(I\), hence at most \(M_j\) assignments in total. Since every Fourier local factor has modulus at most one, this also verifies the stated one-boundedness.

Convolve beta only with group three:
\[
\widehat\gamma_{\sigma,\nu,3}
=
\gamma_{\sigma,\nu,3}*b_\varepsilon.
\tag{5}
\]
Then finite-sum expansion and associativity of convolution give
\[
\begin{aligned}
&\frac{M_1M_2M_3}{M}
\sum_{\sigma,\nu}c_{\sigma,\nu}
\left(
\gamma_{\sigma,\nu,1}
*
\gamma_{\sigma,\nu,2}
*
\widehat\gamma_{\sigma,\nu,3}
\right)(n)
\\
&\quad=
\frac1M
\sum_{\sigma,\nu}c_{\sigma,\nu}
\left(
U_{\sigma,\nu,1}
*
U_{\sigma,\nu,2}
*
U_{\sigma,\nu,3}
*
b_\varepsilon
\right)(n)
\\
&\quad=
\frac1M
\sum_{\sigma,\nu}c_{\sigma,\nu}
\left(
\underset{s\in S}{*}u_{\sigma,\nu,s}
*b_\varepsilon
\right)(n)
\\
&\quad=C_{\rm tag}^{\varepsilon}(n),
\end{aligned}
\tag{6}
\]
where the last equality is (FI) substituted into (1). Multiplication by \(\chi_N\) gives \(\widetilde C^\varepsilon\). Thus every admissible grouping gives the same all-integer coefficient.

No mask has been replaced by \(1\), and the factors \(M_j\) are introduced only in (4), then cancelled by the prescribed scalar in (6). An empty rough group has empty convolution \(\delta_1\) and factorial \(0!=1\). If group three is empty, its rough factor is \(\delta_1\), and the prescribed beta convolution gives \(\delta_1*b_\varepsilon=b_\varepsilon\).

### 4. Stabilizers and repeated-prime factorials

For a tagged tuple, the equal-label stabilizer is
\[
\operatorname{Stab}_G(\mathbf p)
=
\prod_I\prod_p \nu_{I,p}(\mathbf p)!,
\]
where \(\nu_{I,p}(\mathbf p)\) counts occurrences of \(p\) among slots of label \(I\). Its orbit has size
\[
\frac{M}{\prod_{I,p}\nu_{I,p}(\mathbf p)!}.
\]
The squarefree argument used free orbits; (1) and (6) do not. Every tagged assignment and every permuted projector/mask term remains in the finite sum. Repeated values merely create stabilizers and can make several transformed tuples identical. If local Fourier factors are slot-dependent, their values need not coincide on such an orbit, so no orbit reduction is legitimate.

As a check, in the unmasked case all slots of label \(I\) carry the same prime indicator. Unique factorization gives
\[
T_{\mathcal J}(n)
=
\prod_I\frac{m_I!}{\prod_p\nu_p(n)!}
=
\frac{M}{\prod_p\nu_p(n)!},
\]
when the label multiplicities are admissible, and hence
\[
T_{\mathcal J}(n)/M=\frac1{\prod_p\nu_p(n)!}.
\]
For a nontrivial ordered mask, the slot factors need not be symmetric, so the canonical extension is the tagged sum (1), not necessarily this unmasked factorial value on repetitions.

### 5. Physical squarefree restriction and rough-square support

The physical coefficient is
\[
C_{\rm phys}^{\varepsilon}(n)
=
\mu^2(n)\widetilde C^{\varepsilon}(n).
\tag{7}
\]
Thus it is the restriction by the **global** squarefree indicator. The physical sign was fixed once through \(b_\varepsilon\), and the \(N\)-coprimality factor was imposed once in (2).

The beta construction uses disjoint small primes \(p<w\), so its nonzero arguments have no repeated small prime. Every rough slot uses \(p\ge w\), and the rough and small supports are disjoint. Consequently, if a nonzero term of \(\widetilde C^\varepsilon(n)\) is not squarefree, its repeated prime must occur among rough slots. Therefore
\[
\widetilde C^\varepsilon(n)-C_{\rm phys}^{\varepsilon}(n)\ne0
\quad\Longrightarrow\quad
p^2\mid n\ \text{for some }p\ge w.
\tag{8}
\]
The factor \(\chi_N\) removes terms sharing a prime with \(N\), so \(N\)-coprimality creates no additional difference. Since a prime belongs to only one label alphabet, rough repetitions can occur only among slots of that label; they may nevertheless occur in different groups. Hence groupwise squarefreeness would miss precisely these cross-group repetitions.

### 6. Conditional endpoint support and pointwise majorant

Assume the external endpoint hypothesis
\[
m\prod_{s\in S}p_s\le N^{\Theta_{\rm ext}}
\tag{9}
\]
for every actual nonzero summand in (1), with \(m\in\operatorname{supp}b_\varepsilon\), every passing order projector/mask, and fixed \(\Theta_{\rm ext}<1\). Then (1)–(2) immediately imply
\[
\operatorname{supp}\widetilde C^\varepsilon
\subseteq
\{n\le N^{\Theta_{\rm ext}}\}.
\tag{10}
\]

For fixed \(n\), every rough prime \(p_s\) in a nonzero summand divides \(n\). There are at most \(\tau(n)^r\) ordered choices of the \(r\) slots, and at most \(M\) permutation terms. Since the projectors and masks are \(0/1\), \(\|b_\varepsilon\|_\infty\le1\), and the permutation sum is divided by \(M\),
\[
|\widetilde C^\varepsilon(n)|
\ll_r \tau(n)^r.
\tag{11}
\]
This is already a fixed divisor majorant. Equivalently, using the grouped representation, the given absolute Fourier scalar norm and one-bounded factors give
\[
|\widetilde C^\varepsilon(n)|
\ll
(\log N)^{C_{\rm Four}}\tau(n)^3,
\tag{12}
\]
up to fixed policy constants. Both are of the required fixed divisor/logarithmic form.

## Self-audit

- The exact required identity is (FI), and it is pointwise on all tagged tuples; Review13’s additive-score/cyclic-interval argument does not use squarefreeness.
- The grouped proof uses only finite Fourier expansion and convolution associativity. It retains the full permutation sum and the transformed masks.
- The normalization is exactly \(U_j/M_j\) followed by \(M_1M_2M_3/M\); there is no second normalization or replacement of the mask by \(1\).
- Repeated-prime stabilizers are not assumed free. The unmasked factorial formula is used only as a check, not as the masked proof.
- Beta is selected before expansion, enters only through group three, and its small-prime support is disjoint from all rough slots. Empty rough groups are \(\delta_1\).
- The squarefree restriction is global, and (8) uses disjoint beta support, rough/small separation, and the single \(N\)-coprimality factor.
- Support (10) is conditional on (9); it is not inferred from the physical squarefree norm. No packing, endpoint coverage, collision summation, parameter optimization, or analytic estimate is claimed.
