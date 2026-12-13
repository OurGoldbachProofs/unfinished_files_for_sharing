RIGOROUS_PARTIAL_RESULT

# What the Dedekind ERH proof supplies at one even integer

12 December 2026. Family 384, paper calculations and static source review for batch 05. The original target is a representation by two primes for **every sufficiently large even** $N$. It remains open in this analysis. The deductions below use the specified inputs provisionally. They have no independent proof review, Lean replay, axiom check or formal acceptance here.

**Main finding.** The field-uniform short-interval Chebotarev estimate in the [manuscript appendix](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L11501-L11521) gives a nonabelian refinement of C4. For almost every polynomial in an explicit family of cubics, the high rows forced by a missed $N$ persist in all three factorization classes of the common prime. No assumption that primality is random inside a row is needed. This is a necessary condition. It supplies no contradiction. In C3 the paper's Gaussian method gives a very accurate signed estimate for a different weight, whose insensitivity to the target row can be quantified. A separate example rules out replacing the paper's dilation intervals by a dense integer grid.

## 1. Source boundaries

All source locations are at [openai/math commit 0a7d702ba75db81ba09de7600adeefcd637588c1](https://github.com/openai/math/commit/0a7d702ba75db81ba09de7600adeefcd637588c1). TeX numbers refer to the manuscript with local SHA-256 `5A4A5DFD346DAA14C0D8E154678375E19B133307DECFAC0BAF82D97329F8E307`. Lean paths below are relative to ExtendedRiemannHypothesis. No compiler was run. The relevant source files are present in the pinned checkout.

* TeX 104–122, 11456–11473 states ERH for every number field, and deduces the critical-line assertion for finite-order Hecke zeros and Artin zeros **and poles** in the strip. Artin holomorphy on the line is not asserted. FormalConjectures.lean 124–154, 179–208, 221–245 separates primitive Dirichlet GRH from the Dedekind statement. The former is already a [project input](../../../E-goldbach-tools/public/README.zh.md). The latter allows the nonabelian fields below.
* TeX 11501–11521, 11524–11573, 11581–11639 supplies the quantitative estimate used in §2. The argument sums *absolute* contributions of zeros. The Lean Chebotarev interface 7–31 and Primes/ChebotarevProof.lean 160–211 give a qualitative fixed-field input and an auxiliary split prime. I found no matching uniform short-interval theorem in the inspected ERH files. The estimate in §2 is a manuscript input.
* TeX 1533–1608, 1686–1716, 1874–1984, 2005–2128 gives a **single-prime** criterion. For fixed Galois $F/\mathbb Q$, degree $d$, class $C$, let
  $$
  S_C(X,s;E)=\sum_{\substack{p\ {\rm unramified}\\ sp/X\in E}}
   \frac{p-1}{p^2}\log p\,\frac{\mathbf 1_{\mathrm{Frob}_p\in C}}{|C|}.
  $$
  A zero off the line gives an excess on a whole dilation interval of fixed positive logarithmic length with one common set $E$. Under RH for that field, for $m\asymp X^{1/2-\delta}$, $0<\delta<10^{-3}$, $\xi=\delta/1000$, $E,I\subset[m^{-\xi},m^\xi]$ and $|I|_{\log}=\ell_0>0$ fixed, the upper bound on the **infimum** over $I$ is $|E|_{\log}(1/d+O_{F,\ell_0}(X^{-1/2}m^\xi))$. This follows by smoothing in $s$. The uniformity in the measurable set is valuable. The infimum and the dependence on the field and interval length matter just as much. Section 4 tests the sampling issue directly.

## 2. C4 gains a simultaneous nonabelian refinement

### 2.1 A family with an explicit correlation estimate

Use $L=\log N$ and the notation of [the common-prime argument](../slopes/common-prime.md) §§1–2. In particular $Q=N/K\ge N^a$, $W=\prod_{\ell\le \sqrt{\log L}}\ell=L^{o(1)}$, and $\mathcal Q_b$ consists of the primes $q\nmid N$, $q\equiv b\bmod W$ in $[\sigma Q/(1+\eta),(1-\sigma)Q]$ for the fixed parameters there. Give these $M_b$ primes the uniform probability measure. The letter $W$ has a different use in §3.

Choose $t=\lfloor N^{a/2}\rfloor$ distinct primes $r_i\equiv13\bmod16$ in $[N^{2a/3},2N^{2a/3}]$, available by the prime number theorem in the fixed progression. Put
$$
 u_i=(r_i+27)/4,\qquad f_i(x)=x^3-u_i x-u_i .
$$
For all large $N$ the discriminants are prime to every $q\in\mathcal Q_b$. Denote the factorization types of $f_i\bmod q$ by $C_i(q)$, taking values $111,12,3$ with associated densities
$$
 p_{111}=1/6,\qquad p_{12}=1/2,\qquad p_3=1/3 .
$$
Here $111$ denotes complete splitting and $3$ denotes irreducibility.

**Field check.** Since $u_i\equiv2\bmod4$, Eisenstein at $2$ proves irreducibility. The discriminant is $u_i^2(4u_i-27)=u_i^2r_i$. Its nonsquareness gives Galois group $S_3$ and quadratic subfield $\mathbb Q(\sqrt{r_i})$ in the splitting field $F_i$. A nontrivial common Galois subextension of $F_i,F_j$ would contain their common quadratic field, by the normal subgroups of $S_3$. Thus $F_iF_j$ has group $S_3^2$. Its maximal abelian subextension is $\mathbb Q(\sqrt{r_i},\sqrt{r_j})$. Every nontrivial quadratic subfield there ramifies at $r_i$ or $r_j$, outside $W$, so adjoining $\mathbb Q(\zeta_W)$ gives the full direct product. The same holds for a single $F_i$. While the sign of the permutation is abelian, it does not separate $111$ from $3$.

The joint field $E$ has degree $n\le36\varphi(W)$ and $\log(2|\operatorname{disc} E|)\ll n L$. Indeed a root of $f_i$ and $\sqrt{r_i}$ generate $F_i$. Their two power bases give an integral product basis for an order of discriminant $(u_i^2r_i)^2(4r_i)^3$ by the trace pairing. Taking product bases for the linearly disjoint fields and using the cyclotomic discriminant bound $W^{\varphi(W)}$ gives the claimed upper bound. A field discriminant divides the discriminant of an order. All primes dividing these order discriminants are at most $O(N^{2a/3}+W)$ and are eventually below the range of $q$.

**Uniform counting.** For any of the one-field or two-field conditions, with the congruence $q\equiv b\bmod W$ imposed, take $E/\mathbb Q$ as above. Its class has density $\delta=p_C/\varphi(W)$ or $p_Cp_D/\varphi(W)$. With $H_E=\log(2|\operatorname{disc}E|)$, the TeX corollary gives for a fixed smooth bump $v$ compactly supported in $(0,1)$
$$
 \sum_{\mathrm{class}} v((q-x)/h)\log q
 =\delta h\int v + O_v\big(\delta\sqrt x(H_E+n\log(x/h))\big),\qquad 0<h\le x .
$$
The same formula with no cubic conditions uses just the cyclotomic field.

Here are details to retain the precision on sharp subintervals without changing the smooth test with $N$. Split any subinterval into $O_\sigma(1)$ pieces $[A,A+D]$ with $D\le A$, $A\asymp_\sigma Q$. Pieces shorter than one cost $O(L)$ trivially. Fix a smooth nondecreasing $\phi$ equal to $0$ up to $1/3$, equal to $1$ from $2/3$, with $\phi(x)+\phi(1-x)=1$. Put $\psi(x)=\phi(2x)-\phi(x)$. For $v=(q-A)/D$, the sum
$$
 \sum_{j=0}^{J-1}\{\psi(2^jv)+\psi(2^j(1-v))\}
$$
equals the interval indicator except within $O(1)$ of the endpoints if $1\le D/2^J<2$. This follows by telescoping. Apply the corollary to the two fixed bumps $\psi(x)$ and $\psi(1-x)$ at widths $D/2^j$. The logarithmically weighted count has error $O_\sigma(\delta\sqrt Q\, n L^2+L)$ since there are $O(L)$ levels. Partial summation, omission of the $O(L)$ divisors of $N$ and division by $M_b\asymp_\sigma Q/(\varphi(W)\log Q)$ give
$$
 \Pr(C_i=C)=p_C+O(N^{-a/2+o(1)}),\qquad
 \Pr(C_i=C,C_j=D)=p_Cp_D+O(N^{-a/2+o(1)})\quad(i\ne j).
 \tag{1}
$$
Errors are uniform in the indices and the admissible $b,K$. Each application involves at most two cubic fields, even though the family is large.

### 2.2 Arbitrary sets, then common prime hits

Let $A\subset\mathcal Q_b$ have density $d>0$, fixed across the family. For any $\epsilon>0$ the fraction of indices $i$ for which at least one $C$ violates
$$
 \big|\Pr(A\cap\{C_i=C\})-p_C d\big|\le \epsilon p_C d
 \tag{2}
$$
is at most
$$
 \frac{N^{-a/2+o(1)}}{\epsilon^2 d}.
 \tag{3}
$$
Indeed for fixed $C$ the Gram matrix of $Y_i=\mathbf1_{C_i=C}-p_C$ has diagonal bounded by $1$ and off-diagonal $O(N^{-a/2+o(1)})$ by (1). Its operator norm is at most $1+tN^{-a/2+o(1)}$ by the absolute row sums. Applying the dual norm bound to $\mathbf1_A$ gives $\sum_i|\langle\mathbf1_A,Y_i\rangle|^2\le (1+tN^{-a/2+o(1)})d$. Divide by $t\epsilon^2p_C^2d^2$ and sum over the three classes. This proves (3). The set can depend arbitrarily on $N$ and the row selection. The conclusion is for most indices, with the exceptions allowed to depend on $A$.

Assume now the **full-range miss** and the C4 input. For each $k$ in its selected $\mathcal J$, take $A_k=\{q\in\mathcal Q_b:N-kq\text{ prime}\}$. Its density exceeds $1.3334d_*$, where $d_*=SD_W/L\gg 1/L$ in C4 notation. With $\epsilon=L^{-1}$, (3) and averaging over the rows show that for a $1-o(1)$ fraction of the fields, a $1-o(1)$ fraction of the rows have conditional density $>1.33339d_*$ **in every class at once**, by (1). For example Markov's inequality at the square root of the mean bad fraction suffices.

For any fixed $j\ge2$ use the same argument with $A_{\mathbf k}=\bigcap_{i'=1}^j A_{k_{i'}}$. In [C4 §§5–6](../slopes/common-prime.md) the strict Jensen margin $1.3334^j$ permits any fixed threshold $\tau_1^j$ with $\tau<\tau_1<1.3334$, $\tau=1.3333347$. There is a positive fraction of distinct tuples with $G_j=1+o(1)$ and $d>\tau_1^j d_*^jG_j\gg_j L^{-j}$. For $1-o(1)$ of the fields all but a vanishing fraction of **these same tuples** have
$$
 \frac{\#\{q\in A_{\mathbf k}: C_i(q)=C\}}{\#\{q\in\mathcal Q_b:C_i(q)=C\}}
 >\tau^j d_*^j G_j(\mathbf k)
 \quad\text{for all three }C .
 \tag{4}
$$
One can also restrict to tuples whose individual rows passed the preceding test, losing a vanishing fraction for fixed $j$. Any finite list of fixed orders can be treated simultaneously.

For fixed $0<\gamma<a/2$ let $j=\lfloor\gamma L/\log L\rfloor$. The growing-order Jensen step in C4 §6 gives at least one tuple with $d\ge (T_+d_*-j/|\mathcal J|)^j\ge N^{-\gamma-o(1)}$. Fix it before varying $i$. Then (3) still tends to zero with $\epsilon=L^{-1}$. For almost every field this tuple has at least $N^{a-\gamma-o(1)}$ common primes of **each** type. This last assertion concerns counts, with no claim about $G_j$ at growing order.

**Scope of the gain.** This uses field-uniform nonabelian Chebotarev, beyond simply inserting the project's Dirichlet zero locations in a cyclotomic field. It is a refinement of a necessary condition. In fact (3) works for every dense set of candidate $q$, including artificial edge sets. Hence the refinement alone cannot refute the excess. To exploit (4) one needs an independent estimate on the actual prime outputs $N-k_iq$, for example a proof that for a positive proportion of these fields only $o(|\mathcal J|^j)$ near-unit-local tuples can exceed (4) simultaneously. The elementary identity $N-k_iq\equiv N\bmod q$ supplies no such estimate.

## 3. A signed C3 estimate and its loss at the target

TeX 1915–1955 gives a Gaussian multiplier in logarithmic scale. In the original argument the real parts of zeros give different exponents. The maximizer is chosen for one fixed field, starting from $\beta_*>1/2+10\delta$ at TeX 1876–1882. The gap in TeX 1950–1955 has no stated uniformity in growing fields. In C1 the critical-line frequencies are all real ordinates. The zero differences in $Z_V\overline{Z_W}$ have phases $N^{i(\gamma-\gamma')}$ of modulus one, and differences of the same size can recur for different characters and parities. Even conjugate pairs do not provide a single movable phase for a prescribed $N$.

Here is a direct transfer that does yield a signed estimate, using only the project's Dirichlet GRH. Use the fixed $W=W_B$, kernel $H$ and multiplier $A(z)=\exp(1-(1-2^{-z})^{-1/2})$ from [the dilation filter](../dilation-filter.md) §§1–2. Let $Y$ be Gaussian of mean $L/2$ and variance $L=\log N$. Define
$$
 H_G(u,v)=\mathbb E[e^Y H(e^Yu,e^Yv)],\qquad
 D_G=\frac{\varphi(N)}{N^2}
 \sum_{\substack{m,n\ge1,\ N\mid m+n\\(mn,N)=1}}
 \Lambda(m)\Lambda(n) H_G(m/N,n/N).
$$
The shift of the Gaussian keeps the pole contribution fixed. For every sufficiently large $N$, with some absolute $c>0$,
$$
 D_G=e^{1-\sqrt 2}+O_B\big(\exp(-cL^{1/5})\big).
 \tag{5}
$$
Yet for each fixed $0\le\beta<1/2$ the **total absolute contribution of all rows** $m+n=kN$ with $k\le N^\beta$ is at most
$$
 O_{B,\beta}\left(L^{3/2} N^{-(1/2-\beta)^2/2}\right).
 \tag{6}
$$
Thus even deleting every row through $N^{0.49}$ preserves (5) with its stated precision. In particular the whole target row has absolute contribution $O_B(L^{3/2}N^{-1/8})$.

**Proof of (5).** Write $z=s+t-1$. The double Mellin transform is
$$
 W^*(s)W^*(t)A(z)\exp\big(L(z^2-z)/2\big).
 \tag{7}
$$
Indeed the dilation contributes $\mathbb E[e^{-zY}]$. For $\Re s,\Re t\in[1/2,1.02]$ and $\Re z\ge0$, absolute Mellin integrability follows from the two $W$ integrals, $\sum|p_j|2^{-j\Re z}<\infty$ for the filter coefficients and the finite Gaussian moment. Inversion follows term by term using the rapid vertical decay in [the C1 calculation](../short-spectrum.md) §2 with the modified $B$ in [version 2](../short-spectrum-v2.md) §2.

Put $Y_\chi(s)=-L'/L(s,\chi)$ for the actual characters modulo $N$. Orthogonality and inversion on the two lines $1.02$ express $D_G$ as the sum over $\chi\bmod N$ of the double integral of
$$
 \chi(-1) N^{s+t-2}Y_\chi(s)Y_{\bar\chi}(t)\,W^*(s)W^*(t)
 A(z)\exp\big(L(z^2-z)/2\big)
$$
with measures $ds/(2\pi i),dt/(2\pi i)$. Move both lines to $\sigma=1/2+1/L$. The only poles crossed are the two principal poles at $1$, whose double residue is $A(1)=e^{1-\sqrt2}$ since $W^*(1)=1$. Throughout the moves $\Re z>0$. Horizontal contours vanish by the Mellin decay. The local expansion used in [the two-derivative note](../ratios/small-box.md) §2 and the unit zero count bound give
$$
 |Y_\chi(\sigma+ix)|\ll L(L+\log(3+|x|)).
$$
The extra imprimitive Euler factors cost $O(\sum_{p\mid N}\log p/(\sqrt p-1))=O(L)$, and the principal pole is bounded on this line. The same contour bounds hold at large height in the strip traversed, by the distance from the critical line. Each remaining one-variable residue costs $O_B(N^{-1/2}L^2)$ since the real part of $z$ there is $\sigma\in(0,1)$.

On the double line $z=2/L+i v$, $v=x+y$. The Gaussian has modulus at most $e^{-Lv^2/2}$. By [the dilation filter](../dilation-filter.md) (1), $|A(z)|\le e\exp(-c_0|z|^{-1/2})$. For $|v|\le L^{-2/5}$ use this last bound, and outside use the Gaussian. Their product is $O(\exp(-c_1 L^{1/5}))$ uniformly. The factor $\varphi(N)N^{2\sigma-2}\le e^2$ pays for all the characters. The remaining absolute integral costs $O_B(L^4)$, absorbed by a reduction in $c_1$. This proves (5) without a ratios hypothesis or pair-correlation law.

**Proof of (6).** Invert (7) instead on $\Re s=\Re t=(1+\alpha)/2$, $0<\alpha<1$. Bounding $A$ by $e$ and integrating the Gaussian in $x+y$ gives
$$
 |H_G(u,v)|\ll_{B,\alpha}
 L^{-1/2}(uv)^{-(1+\alpha)/2} N^{-\alpha(1-\alpha)/2}.
$$
Here one Mellin factor can be bounded by its supremum and the other by its vertical integral. On the row $m+n=kN$, let $\theta=(1+\alpha)/2<1$. Splitting at $kN/2$ yields
$$
 \sum_{1\le m<kN}[(m/N)(k-m/N)]^{-\theta}
 \ll_\alpha N k^{-\alpha}.
$$
Use $\Lambda(m)\Lambda(n)\ll L^2$ on the indicated rows and $\varphi(N)\le N$. The sum through $N^\beta$ costs $O_{B,\alpha}(L^{3/2}N^{-(1-\alpha)(\alpha/2-\beta)})$. Choosing $\alpha=1/2+\beta$ gives (6). This last calculation uses no prime distribution input.

The loss is intrinsic to this averaging scale. For fixed $u,v>0$ even the kernel itself satisfies
$$
 \lim_{N\to\infty}\sqrt{2\pi L}\,N^{1/8} H_G(u,v)
 =A(1/2)\int_\mathbb R e^{3y/2}W(e^yu)W(e^yv)\,dy .
$$
Expand the Gaussian density and then shift $y$ by $j\log 2$ in each filter term. Dominated convergence follows from $\sum |p_j|2^{-j/2}<\infty$ and the decay of $W$ at both ends. By contrast the unaveraged C3 target is the lower bound $\mathcal J_N(\Omega_N)\ge-P_N/2$ of [the dilation filter](../dilation-filter.md) §5. Equations (5)–(6) do not bound that integral. Nor do they give $Q_N\ge-1-L^{-0.22}$ from [C1 version 2](../short-spectrum-v2.md) §1.

## 4. Why discrete high slopes cannot replace persistent excess

TeX 1619–1649, 1686–1702 requires a fundamental domain for multiplication by a fixed digit prime $P$ with a very slightly trimmed core. For every dilation in a union of $\asymp\log m$ intervals of logarithmic lengths bounded below by a fixed positive constant, the prime sum on the core exceeds $(\log P)/d+m^{-1+\xi}$. The following construction keeps the fundamental domain and even gives **constant** excess at nearly every grid slope, unconditionally, for the rational field $d=1$.

Take $Q=N/K\ge N^a$, $K\ge N^a$, $X=Q$, and a fixed large prime $P$. Let $m=P^{\lfloor (1/2-\delta)\log Q/\log P\rfloor}$. On the circle of circumference $\log P$ mark the projections of
$$
 \log(kp/N),\qquad K\le k\le 2K,\quad P\nmid k,\quad
 Q\le p\le 2PQ,\quad p\ {\rm prime}.
$$
Merge equal products. Distinct products are distinct modulo powers of $P$ because $p>P$ eventually and $P\nmid k$. Their projected distances are $\gg_P 1/N$: both products lie in $[N,4PN]$ and only a bounded set of powers of $P$ can be relevant. After clearing any bounded denominator the difference of two distinct integers has absolute value at least one. Passing to logs costs $O_P(N)$ in the denominator.

Choose disjoint arcs of radius $2c_P/N$ at all marks for sufficiently small $c_P>0$. Lift each to the specified original log center. Lift the complementary arcs separately into a bounded interval, using a cut at an endpoint. Their lengths and the arc lengths are $\gg_P 1/N$, and in the lifted line any positive gaps are also $\gg_P1/N$ by the same separation. Merge touching pieces and trim each remaining component by $N^{-5}$ at both ends. This gives the required domain and core after exponentiation. There are $O_P(N)$ pieces, the trimmed log mass is $O_P(N^{-4})\le m^{-3}$ eventually, and the bounds by powers of $m$ in the manuscript hold because $m\gg_P N^{a(1/2-\delta)}$. All lifts are within a fixed bounded log range, hence within the allowed scale range for large $N$.

For **every** indicated $k$ and $|\log(sK/k)|\le c_P/N$, every prime of $[Q,2PQ]$ is sampled by the core. Hence
$$
 S_{\{1\}}(Q,s;\mathrm{core})
 \ \ge\ \sum_{Q\le p\le 2PQ}\frac{p-1}{p^2}\log p
 =\log(2P)+o(1).
$$
This uses the prime number theorem and partial summation. The union of the guaranteed neighborhoods has log measure $O_P(K/N)=O_P(1/Q)$. Even the full grid has too little guaranteed measure for the original propagation. This example tests the *replacement of the dilation hypothesis*. It makes no claim that the resulting sampling set encodes an actual missed $N$.

In the proof the loss occurs at TeX 6416–6449, 6451–6478 and 6486–6524. For each active facet a nearby dilation must still work, and the boost from previous disjoint cores of log radius $r_1$ is proportional to $r_1 B_0/d$, where $B_0$ counts the cores. Replacing the first stage with the guaranteed grid neighborhoods would give $O(1/Q)$ total length in place of $\gg\log m$. Increasing the count alone fails. Even the modified depth construction at 6819–6849 explicitly keeps total log length $\asymp\log m$.

## 5. What the internal source interfaces measure

These are the specific internal steps checked in addition to the exposed critical-line statements.

| Source locations | Meaning and test against the fixed-$N$ problem |
|---|---|
| Primes/Target.lean 19–32, Primes/Theorem.lean 93–130, Primes/Gaussian/Proof.lean 107, Primes/Select/Proof.lean 174–199, Primes/Round/Proof.lean 158, Primes/Excess.lean 14–20 | The proof begins with a violation of the critical line. It derives a pole in one Frobenius series, isolates a rate and rounds a nonnegative weight to a common band. A negative signed pair statistic is not a pole of this series. The Gaussian rate calculation was tested separately in §3. |
| Primes/Scale.lean 7–23, 33–81, Activation/High/Seed.lean 57–118, 144–177 | In these files $m=b^J$, $J\ge100000$, $X=m^2b^{100}$, with surplus $b/m$. The positive constant $c$ bounds each log length below and the count below by $c\log m$. The manuscript uses different slack exponents. The grid example in §4 is for the manuscript's freely chosen regularity exponent, and does not purport to meet the Lean file's fixed buffer exponent. |
| TeX 2361–2401, TensorRate/Comparison.lean 19–39, TensorRate/StrictComparison.lean 104 | Local gaps for a nonzero integral tensor sum with nonnegative weights to at most its archimedean height times a parameter. The spectral comparison interface quantifies over all tensor spectral points. For a scalar integer $M\ne0$ the gain from divisibility is exactly $\sum_p v_p(M)\log p=\log\lvert M\rvert$. Substitution of the product of $N-p$ over primes $p<N$ gives equality whether individual factors are prime or composite. A non-scalar gain would need independent local certificates. |
| TeX 3677–3687, 5960–6037, 6172–6226, Pressure/Sector/Defs.lean 70–85, Pressure/Exchange/Law.lean 24–39, Activation/Gain/Statement.lean 29–60, Activation/Gain/Final.lean 116–138 | Pressure measures scored rates of nonzero tensor sectors. The gain at a facet is a nonnegative sum of tagged local weights. A surplus $r>0$ **on each active facet** yields $B\ll(SU+n e^{-r/2})/r$ for the indicated peak, cutoff and height bounds. This is a quantitative geometric inequality. A row count alone supplies none of the required virtual tags or the simultaneous neighborhood condition. |
| TeX 7848–7891, Reflection/Mirror/Spec.lean 24–40, Reflection/Mirror/Main.lean 20 | The gain normalized by $n\log P$ has limiting lower bound $(\sqrt 2-(T+1)/\sqrt{T^2+1})/2$ in the stated geometry. The Lean interface uses an eventual bound with loss $5/T$. The permutation is an **independent full symmetric-group label**. The prescribed map $m\mapsto N-m$ is fixed. At a point already holding a vector, a fixed permutation is a local basis change and creates no corresponding positive gain. |
| TeX 8625–8659, Resonance/Contract.lean 39–53, Resonance/Pulse.lean 29, Comparison/Gain.lean 62–82 | The filtered powers produce low digit circuits and high seeds using a split prime and a geometric aperture. The slopes in $[2,3]$ here are momentum coordinates. The construction needs no exceptional prime sum and supplies no correlation estimate for the integer slopes of C4. |
| TeX 2977–3030, 11427–11454, Activation/Statement.lean 27–36, Activation/Theorem.lean 65–109, Comparison/CriticalLine.lean 22–37 | The manuscript compares $e(T)\le o(1)$ with a lower bound of positive constant times $\sqrt{\log m}$ on the same family. At the exposed Lean interface an eventual finite cap is compared with unbounded gain. The arithmetic bound consumes the full prime-excess premise. Reading it as an upper bound on arbitrary discrete prime rows reverses the implication. |

The test leaves three precise missing estimates. For C1 the signed zero statistic needs an individual lower bound at the moving height. For C3 the original off-band projection must be controlled without suppressing the first row. For C4 a restriction on the actual outputs $N-k_iq$ must break the uniform refinement (4) or another necessary consequence of the assumed miss. The field extension supplies information about the input primes $q$. The output restriction is the remaining arithmetic problem.
