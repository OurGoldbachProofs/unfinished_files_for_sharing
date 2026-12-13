## Decision

**REVISE, then algebraically acceptable.** Review13’s quantized wall encoding is pointwise on every tagged tuple, not merely squarefree ones: unique factorization separates distinct prime products, while equal-product scores form isolated finite clusters. The paired order/mask permutations and the \(M_1M_2M_3/M\) cancellation in author31 are correct. The genuine defect is author31’s (9): bounding only nonzero masked summands controls the summed coefficient, but not each Fourier-mode convolution. The original common upper-endpoint product premise supplies the needed stronger interface; it bounds every raw tuple, beta factor, and mode, so the repair is exact. I also fix one \(N\)-coprimality convention and state the limited meaning of grouping/refinement independence. No packing, collision estimate, parameter choice, or new analytic theorem is asserted.

## Corrected proof

### 1. Canonical unrestricted coefficient

Use multiplicative convolution
\[
(f*g)(n)=\sum_{ab=n}f(a)g(b).
\]

Let \(S\) be the fixed set of tagged rough slots, with label map \(\ell:S\to\mathcal I\). Put
\[
S_I=\{s\in S:\ell(s)=I\},\qquad m_I=|S_I|,
\]
and let \(\mathcal P_I\) be the disjoint half-open prime alphabet for label \(I\). All its primes are at least \(w\). Let \(\mathcal B_{\rm raw}\) denote the original raw fine box, before imposing the order projector or Boolean mask; repeated prime values are allowed in tagged tuples.

Set
\[
G=\prod_I\mathfrak S(S_I),\qquad
M=|G|=\prod_I m_I!.
\]
For \(\sigma\in G\), let \(\mathsf O_\sigma\) be the corresponding order projector and \(F_\sigma\) the mask permuted by the same \(\sigma\). Thus the paired object is
\[
H_\sigma(\mathbf p)=\mathsf O_\sigma(\mathbf p)F_\sigma(\mathbf p).
\]

Let \(b_\varepsilon\) be the beta coefficient selected from the fixed physical sign before Fourier expansion. Its support consists of squarefree integers whose prime factors are all \(<w\), and
\[
\|b_\varepsilon\|_\infty\le 1.
\]

For a tagged tuple \(\mathbf p=(p_s)_{s\in S}\), write
\[
P(\mathbf p)=\prod_{s\in S}p_s.
\]
Define, for every \(n\ge1\),
\[
C_{\rm tag}^{\varepsilon}(n)
=
\frac1M
\sum_{\sigma\in G}
\sum_{\mathbf p\in\mathcal B_{\rm raw}}
H_\sigma(\mathbf p)
b_\varepsilon\!\left(\frac{n}{P(\mathbf p)}\right),
\tag{1}
\]
where the beta argument is understood to be zero unless it is a positive integer. The sign occurs only through the preselected \(b_\varepsilon\).

Let
\[
\kappa_N(n)=1_{(n,N)=1}.
\]
For definiteness, take (1) to use the pre-\(N\)-gate local factors and define
\[
C^\varepsilon(n)=\kappa_N(n)C_{\rm tag}^\varepsilon(n).
\tag{2}
\]
If the accepted source writes the same gate inside its prime or beta supports, absorb \(\kappa_N\) there and omit the outer symbol. This fixes one convention; it is not an optional second multiplication.

### 2. Exact Fourier identity on all tagged tuples

The required identity is that, for each \(\sigma\), there are a finite mode set \(\mathcal V_\sigma\), scalars \(c_{\sigma,\nu}\), and one-variable functions \(u_{\sigma,\nu,s}\) such that
\[
H_\sigma(\mathbf p)
=
\sum_{\nu\in\mathcal V_\sigma}
c_{\sigma,\nu}
\prod_{s\in S}u_{\sigma,\nu,s}(p_s)
\tag{3}
\]
for every raw tagged tuple, including repeated primes.

Consider a Review13 wall
\[
\sum_{s\in S}k_s\log p_s\ \bowtie\ \lambda\log N,
\qquad
\bowtie\in\{<,\le,=,\ge,>\},
\]
where the \(k_s\) are fixed integers. Review13 gives, on the licensed box, a wall-dependent \(b\) such that distinct values of
\[
R(\mathbf p)=\prod_s p_s^{k_s}
\]
have logarithms separated by at least \(N^{-3b}\). This uses unique factorization of positive integers and does not require the \(p_s\) to be distinct. Repetition merely aggregates exponents in \(R\).

Put
\[
A=N^{3b+2},\qquad
Q_W(\mathbf p)=
\sum_{s\in S}\left\lfloor A k_s\log p_s\right\rfloor .
\]
If two tuples have the same wall product, then their logarithmic sums are equal. Hence their scores both lie within \(r=|S|\) units of the same real number:
\[
|Q_W(\mathbf p)-A\log R(\mathbf p)|<r.
\]
Thus all tuples with the same product form a score cluster of width \(<r\). If two products are distinct, their scaled logarithms differ by at least
\[
A N^{-3b}=N^2,
\]
so their clusters are disjoint and ordered by the corresponding products, with a gap much larger than \(r\).

Consequently:

- a strict or weak wall is cut by choosing an integer boundary in the gap between the last cluster below the threshold and the first cluster above it;
- if the threshold equals an attainable product, the equality wall is the finite set of scores in that product’s cluster;
- if the equality cluster has internal gaps, it is represented as a union of at most \(r+1\) singleton cyclic intervals;
- if the threshold is unattainable, the equality set is empty.

Thus strict, weak, and equality conventions are all exact. The raw box is finite, so these cuts are constants of the wall and box, not functions of an individual tuple.

Choose a polynomial-length cyclic modulus \(L\) larger than the score range. For a union \(\mathcal I\) of cyclic intervals,
\[
1_{\mathcal I}(Q_W)
=
\sum_{\nu\bmod L}\widehat{1_{\mathcal I}}(\nu)
e\!\left(\frac{\nu Q_W}{L}\right),
\]
and additive scoring gives
\[
e\!\left(\frac{\nu Q_W(\mathbf p)}L\right)
=
\prod_{s\in S}
e\!\left(
\frac{\nu}{L}
\left\lfloor A k_s\log p_s\right\rfloor
\right).
\]
This is a slotwise product. Intersections, complements, products, and finite unions preserve the finite sum-of-products form. Ordering comparisons are themselves rational-log walls. Therefore the order projector and its identically permuted mask can be encoded together, proving (3) for every raw tuple.

No step used squarefreeness. Repeated prime values can produce stabilizers or make several transformed tuples identical, but (3) remains a pointwise finite identity.

Review13’s fixed-policy interval estimate gives
\[
\Lambda_N
:=
\sum_{\sigma\in G}\sum_{\nu\in\mathcal V_\sigma}
|c_{\sigma,\nu}|
\ll_{\mathcal F,r}(\log N)^{C_{\rm Four}}.
\tag{4}
\]
The number \(M\) of permutations is fixed with the rank and label multiplicities, so it is absorbed into the fixed constant.

### 3. Exact cancellation of the grouping normalization

Let
\[
S=S_1\sqcup S_2\sqcup S_3
\]
be any admissible three-way grouping, and set
\[
m_{I,j}=|S_I\cap S_j|,\qquad
M_j=\prod_I m_{I,j}!.
\]
For each mode define
\[
U_{\sigma,\nu,j}
=
\underset{s\in S_j}{*}u_{\sigma,\nu,s},
\qquad
\gamma_{\sigma,\nu,j}
=
\frac{U_{\sigma,\nu,j}}{M_j}.
\tag{5}
\]
An empty convolution is \(\delta_1\), and \(0!=1\). Beta is attached only to group three:
\[
\widetilde\gamma_{\sigma,\nu,3}
=
\gamma_{\sigma,\nu,3}*b_\varepsilon.
\tag{6}
\]

Finite-sum expansion and associativity give
\[
\begin{aligned}
&\frac{M_1M_2M_3}{M}
\sum_{\sigma,\nu}c_{\sigma,\nu}
\bigl(
\gamma_{\sigma,\nu,1}
*
\gamma_{\sigma,\nu,2}
*
\widetilde\gamma_{\sigma,\nu,3}
\bigr)(n)
\\
&\quad=
\frac1M
\sum_{\sigma,\nu}c_{\sigma,\nu}
\bigl(
U_{\sigma,\nu,1}
*
U_{\sigma,\nu,2}
*
U_{\sigma,\nu,3}
*
b_\varepsilon
\bigr)(n)
\\
&\quad=
\frac1M
\sum_{\sigma,\nu}c_{\sigma,\nu}
\left(
\underset{s\in S}{*}u_{\sigma,\nu,s}
*
b_\varepsilon
\right)(n)
\\
&\quad=
\frac1M
\sum_{\sigma\in G}
\sum_{\mathbf p\in\mathcal B_{\rm raw}}
H_\sigma(\mathbf p)
b_\varepsilon\!\left(\frac{n}{P(\mathbf p)}\right)
\\
&\quad=C_{\rm tag}^{\varepsilon}(n).
\end{aligned}
\tag{7}
\]
Multiplication by the single \(N\)-gate gives \(C^\varepsilon(n)\). Thus Review13’s scalar is exactly \(\prod_jM_j/M\); there is no extra \(M\), no missing permutation sum, and no additional sign.

For a tuple \(\mathbf p\), let
\[
\nu_{I,q}(\mathbf p)
=
|\{s\in S_I:p_s=q\}|.
\]
Its stabilizer under equal-label slot permutations is
\[
\operatorname{Stab}_G(\mathbf p)
=
\prod_{I,q}\nu_{I,q}(\mathbf p)!,
\]
and its orbit has size
\[
\frac{M}{\prod_{I,q}\nu_{I,q}(\mathbf p)!}.
\]
Neither (1) nor (7) divides by this orbit size. The factors \(M_j\) are formal normalizations of the full tagged convolution, not assertions that repeated-prime assignments form free orbits.

Indeed, if \(U_{\sigma,\nu,j}(n)\ne0\), then for each label \(I\), the prime multiset in the \(I\)-alphabet is determined by \(n\). The number of assignments to the tagged slots is at most
\[
\prod_I\frac{m_{I,j}!}{\prod_q\nu_{I,q}!}
\le M_j.
\]
This remains valid with repeated primes and slot-dependent Fourier factors.

### 4. Scope of grouping independence

The equality in (7) concerns the same original raw fine box, the same fixed mask and sign, and the complete sums over all paired permutations and all Fourier modes. It does not assert invariance under changing the mask or omitting modes.

If a group-dependent dyadic refinement partitions each allowed prime alphabet into disjoint cells, then the local factor is the finite sum of its restrictions to those cells. Distributivity of convolution shows that summing all cross-products of the cells reconstructs exactly (1). Such refinements must form an exact partition of the original representation. An additional group cutoff that omits cells, changes a wall, or changes beta is not covered.

### 5. Global squarefree restriction

The fixed physical coefficient is
\[
C_{\rm phys}^{\varepsilon}(n)
=
\mu^2(n)C^\varepsilon(n).
\tag{8}
\]
Thus the squarefree restriction is global, not imposed separately group by group.

Every beta-support integer is squarefree and has only prime factors \(<w\). Every rough slot prime is \(\ge w\). Therefore, if a nonzero term of \(C^\varepsilon(n)\) is nonsquarefree, the repeated prime must arise among rough slots. Hence
\[
C^\varepsilon(n)-C_{\rm phys}^{\varepsilon}(n)\ne0
\quad\Longrightarrow\quad
p^2\mid n
\ \text{for some }p\ge w.
\tag{9}
\]
The \(N\)-coprimality gate can only delete terms and creates no new repeated prime.

If the supplied order/mask atom is strictly ordered on every pair of slots that can contain the same prime, it already annihilates every repeated rough tuple. Then the difference in (9) is identically zero for that atom. This is consistent with (9) and does not force a nonzero collision contribution. Weak or equality masks may permit repetitions.

### 6. Strong common endpoint-product support

Author31’s hypothesis (9) only assumes the bound for nonzero terms after applying \(H_\sigma\). That proves support of the summed canonical coefficient, but not modewise support: a Fourier expansion of an indicator generally has constant or character terms nonzero on rejected tuples.

The stronger original common upper-endpoint hypothesis is the following:

> For every raw tuple \(\mathbf p\in\mathcal B_{\rm raw}\), every \(m\in\operatorname{supp}b_\varepsilon\), and therefore for every paired Fourier mode \((\sigma,\nu)\),
> \[
> mP(\mathbf p)\le N^{\Theta_{\rm ext}},
> \qquad \Theta_{\rm ext}<1.
> \tag{EP}
> \]
> Review13’s local factors have no support outside the same raw box; dyadic refinements only restrict that support.

Fix \((\sigma,\nu)\) and consider
\[
K_{\sigma,\nu}
=
\gamma_{\sigma,\nu,1}
*
\gamma_{\sigma,\nu,2}
*
(\gamma_{\sigma,\nu,3}*b_\varepsilon).
\tag{10}
\]
If \(K_{\sigma,\nu}(n)\ne0\), then there are \(n_1,n_2,n_3,m\) with
\[
n=n_1n_2n_3m
\]
and tagged assignments in the three groups whose local-factor products contribute to \(U_{\sigma,\nu,j}(n_j)\), together with \(m\in\operatorname{supp}b_\varepsilon\). Concatenating these assignments gives a raw tuple \(\mathbf p\) with
\[
n=mP(\mathbf p).
\]
By (EP),
\[
n\le N^{\Theta_{\rm ext}}.
\]
Therefore
\[
\operatorname{supp}K_{\sigma,\nu}
\subseteq
\{n:n\le N^{\Theta_{\rm ext}}\}
\quad\text{for every }(\sigma,\nu).
\tag{11}
\]
This is independent of cancellation among Fourier modes. The outer \(N\)-gate only shrinks support. Summing (11) also gives
\[
\operatorname{supp}C^\varepsilon
\subseteq
\{n:n\le N^{\Theta_{\rm ext}}\}.
\tag{12}
\]
No endpoint bound is inferred from the physical squarefree norm; (EP) remains an external packing premise.

### 7. Fixed divisor and logarithmic majorants on all integers

For fixed \(n\), every rough prime in a nonzero term of (1) divides \(n\). There are at most \(\tau(n)^r\) ordered choices of the \(r\) slot primes, while the sum has exactly \(M\) permutation terms. Since \(H_\sigma\) is \(0/1\), \(\|b_\varepsilon\|_\infty\le1\), and \(\kappa_N\le1\),
\[
|C^\varepsilon(n)|
\le \tau(n)^r
\qquad(n\ge1).
\tag{13}
\]
This includes repeated primes and unit/empty-slot cases.

There is also a bound directly from the fixed-policy Fourier representation. Each local Fourier factor has modulus at most one. The assignment count above gives
\[
|\gamma_{\sigma,\nu,j}(n)|\le1.
\tag{14}
\]
Moreover, \(\gamma_{\sigma,\nu,3}\) is supported on numbers all of whose prime factors are \(\ge w\), while \(b_\varepsilon\) is supported on numbers all of whose prime factors are \(<w\). Unique factorization gives at most one rough/small factorization of a fixed \(n\), so
\[
|\gamma_{\sigma,\nu,3}*b_\varepsilon(n)|\le1.
\tag{15}
\]
For each label,
\[
\prod_jm_{I,j}!\le m_I!,
\]
hence
\[
\frac{M_1M_2M_3}{M}\le1.
\tag{16}
\]
The number of ordered three-factor decompositions of \(n\) is at most \(\tau(n)^3\). Combining (4), (14)–(16), and (7),
\[
|C^\varepsilon(n)|
\le
\Lambda_N\tau(n)^3
\ll_{\mathcal F,r}
(\log N)^{C_{\rm Four}}\tau(n)^3.
\tag{17}
\]
This is a logarithmic absolute Fourier estimate, not an \(N^{o(1)}\) substitute. All rank, factorial, and mask constants are fixed and independent of \(N\); they need not be numerically small.

## Self-audit

1. **All-tuple wall identity:** Yes. Equal products have equal logarithmic sums and lie in a bounded floor-score cluster. Distinct products remain separated by unique factorization, even with repeated prime values. Strict/weak cuts use the inter-cluster gaps; equality uses the finite score cluster itself, possibly as singleton intervals. The order projector and identically permuted mask remain paired.

2. **Coefficient and normalization:** Equation (7) retains the complete \(\sigma,\nu\) sum and gives exactly Review13’s \(M_1M_2M_3/M\) scalar. Beta enters once, only in group three, with the preselected sign. No extra \(M\), normalization, or sign occurs. Empty groups are \(\delta_1\). Stabilizers are recorded but never treated as free orbits.

3. **Physical restriction:** The physical coefficient is the global \(\mu^2\) restriction. Beta is squarefree and small-prime supported, so any nonsquarefree excess is caused by a repeated rough prime. A strict mask may make this difference identically zero; no nonzero collision is forced.

4. **Grouping scope:** Independence holds for the same raw box, mask, sign, full permutation sum, and all Fourier modes. Dyadic refinements are allowed only when they form an exact partition of that representation. Arbitrary additional group cutoffs are not claimed to preserve the coefficient.

5. **Modewise support:** Author31’s passing-summand hypothesis was insufficient for each Fourier convolution. The repaired (EP) applies to every raw tuple and beta support value, so every full modewise grouped convolution has the endpoint support without relying on cancellation. Packing remains external.

6. **Majorants:** Both \(\tau(n)^r\) and \((\log N)^{C_{\rm Four}}\tau(n)^3\) hold on all positive integers. The Fourier scalar norm is logarithmic under Review13’s fixed policy. No global HB, collision sum, common parameter choice, or numerical exponent is proved.
