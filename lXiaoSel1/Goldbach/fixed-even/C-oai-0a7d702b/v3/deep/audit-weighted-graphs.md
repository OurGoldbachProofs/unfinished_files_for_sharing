# Independent review of the two integer-label extensions

12 December 2026. Audit 22. I did not write
[weighted-graphs.md](weighted-graphs.md) or the
[affine construction](affine-graphs.md). I reviewed the related
positive sieve in [round2](../round2/audit-tensor.md).
The two prescribed SHA-256 digests match the files on disk.

* weighted-graphs.md — 26c63aaafed9522914094da7bcc87f538a608d7faddb1bf8f1323d36201a03ae
* slopes/joint.md — 07580537cb583865aa6e367a2ba854daba03911683237e6d1f485c24f78544bd

**Verdict.** Equations (2)–(11) pass this paper review with the
stated quantifiers and the indicated [joint](../slopes/joint.md)
inputs. In particular, identical prime rows permit different
model masses. The complete-square cancellation is valid with a
full centered square in at least one factor. For the residual
centered composite test, the obstruction for the unmodified
all-factor extension at threshold $1/9$ is conditional on a
central miss. The positive counterexamples need no miss.
Section 5 gives a separate reviewer calculation for global slope
signs that preserves all entry magnitudes. This addition is not
part of the frozen submission. No Lean execution is claimed.

## 1. Labels, centering and seed law

The model in [Matomäki, Radziwiłł, Shao, Tao and Teräväinen,
(1.1), p. 2](https://arxiv.org/pdf/2411.05770v2#page=2)
has cutoff $\exp((\log X)^{1/10})$ and the normalizing ratio of
the primorial to its totient. Use $X=Q$ separately on each block
and intersect both the model and the prime sequence with the
same squarefree, rough, unit restrictions. Thus $\pi$ is precisely
the prime indicator there, including the removal of higher powers.
No correlation estimate from that paper for a polynomial phase is
assumed for a product with these other weights.

On the positive support $P^-(k)>q$, so $(k,q)=1$. When $q$ is
prime, splitting the divisors of $qk$ into $d$ and $qd$ gives the
label formula, with the same least-factor orientation as joint.
For either extension the comparator still uses **all** valid
slopes. Thus $\sum_k c_{qk}D(k)=0$ for each integer label and the
prime contraction is literally the original $J(Y)$. The supports
of the two extensions on composite labels need not be disjoint.
Their difference is in the formulas for their weights. In
particular $B$ is fixed by the prime data in both calculations.

In a dyadic block the auxiliary prime exceeds every valid slot and
every integer label, since $p_Q>2H/Q=N/Q$ and
$N/Q^2\ge N^{2a}$. Empty slots are zero. The two uniform intercepts
give probability $p_Q^{-2}$ to any ordered slot pair even after the
slope restriction. Thus the factor $p_Q^2$ together with the
off-diagonal mask is correct. For distinct labels the determinant
$q-q'$ of the two evaluation rows is nonzero in the field, giving
pairwise independence **before** restriction. The summands have
magnitude $Q^{-1}N^{o(1)}$ by $B_q\ge H/(qL^2)$, $B\gg H/L$,
$w\ll_a\tau(q)^2$, $A_q/V_q\le\sup_k w_{qk}$ and the divisor bound.
Conditional variance is bounded by the unrestricted second moment
about the same mean divided by the conditioning probability
$(1+o(1))Q^{-1+2\sigma}$. This gives $Q^{-2\sigma+o(1)}$ and
Minkowski across blocks gives (5). This argument does not require
conditional independence across labels. It also does not give
uniformity for arrays selected after the seed is known.

## 2. Total masses and the source of the divergence

**Label extension.** For each subinterval of a block, Bonferroni
at adjacent orders $m,m+1$ with $m\asymp(\log L)^2$ has rounding
cost $Q^{o(1)}$ since $(m+1)\log z_Q=o(\log Q)$.
The relative gap on the scale of $Q$ is bounded by
$(O(\log L))^{m+1}/(m+1)!$, which saves every power of $L$.
Nonsquarefree rough integers cost $\ll Q\sum_{n\ge z_Q}n^{-2}$.
The rough nonunits cost $\ll Q\sum_{\ell\mid N,\ell\ge z_Q}1/\ell$.
Both save every log power. The prime number theorem with arbitrary
log saving, removal of primes dividing $N$, and partial summation
give (7) in absolute units of $Q$, including clipped blocks.

For fixed $k$ before the roughness and unit restrictions on $q$,
the interval of candidate labels is cut out by $qk\in I$, the
block bounds and $q<P^-(k)$. The fixed conditions on $k$ either
allow that interval or discard it. On a nonempty interval the
divisor count of $k$ is bounded in terms of $a$. Monotonicity of
each $\psi(qd)$, the uniform bound on the unsigned divisor sum,
and the two possible endpoint jumps give variation $O_a(1)$ for
its squared profile. Summing over $O(N/Q)$ slopes bounds the
variation and supremum of $A_q$ by $O_a(N/Q)$. This also bounds
those quantities for $B_q$ and $A_q^2/B_q$ because the partial
derivatives of $s^2/(s+t)$ have moduli at most one for $s\ge0,t>0$.
Summation by parts costs $O_a(NL^{-E})$ per block for arbitrary
$E$. Division by $B$ and summation over blocks consume only fixed
log powers. This verifies (8), hence the label mass in (6).

**All-factor extension.** The nonnegative square $W_0(n)$ uses
$\log R_0=\rho L$, different from $\log R$ in the optimized
Selberg square. Its unrestricted sum can be estimated without any
distribution result. Counting multiples of each least common
multiple costs $O(R_0^2)$ in total rounding. Inserting
$(d,e)=\sum_{r\mid d,e}\varphi(r)$ gives exactly the expression
in lines 118–124. For completeness,
\[
 \sum_{m\le y}\frac{\mu(m)}m H_{\lfloor y/m\rfloor}^{\rm harm}
   =\sum_{n\le y}\frac1n\sum_{m\mid n}\mu(m)=1.
\]
Also $\sum_{m\le y}\mu(m)/m=O(1)$ follows by replacing the floor
in $\sum_{m\le y}\mu(m)\lfloor y/m\rfloor=1$.
The harmonic number approximation therefore bounds the unrestricted
log sum by $O(1)$. Convolution with the indicator of integers
supported on primes dividing $r$ deletes precisely those prime
Euler factors of the Möbius series, at reciprocal cost
$r/\varphi(r)$. Thus the main term is
$\ll N(\log R_0)^{-2}\sum_{r\le R_0}1/\varphi(r)\ll_a N/L$.
The first reciprocal totient sum here is $O(\log R_0)$ by the
expansion in line 125.

There are at most $2^{1/a}$ choices of the subset of prime factors
of $n$ exceeding $N^a$ that makes up the squarefree $k$. The label
$q$ is then forced. This works even if the number of prime factors
of $q$ is unbounded. Consequently $\sum A_q^{\rm fact}\ll_a T$,
and $\sum K_q/L^2\ll T$ over all integer labels. Multiplication by
$\sup\xi\ll_a L^{-9/10}$ gives the final bound of (6). This
loss of total mass already distinguishes the two models without
examining any phases.


## 3. Arithmetic distribution and comparator

The nontrivial distribution step is (10), in which the integer
label may itself have several prime factors. It preserves the prime
variable needed by the [product BV proof, §2](../../../C-conditioned-rows.zh.md).
Here are the checks.

1. On the large-divisor tail, $w\ll_a\tau(q)^2$,
   $\tau(q)\le\tau(qk)$ and
   $1_{\tau(q)>L^M}\le\tau(q)/L^M$ give the asserted bound
   using the subset multiplicity just proved. Cauchy separates
   the divisor moments of $n$ and $N-n$. The replacement
   $D(k)\mapsto1$ on the positive support costs a power saving
   since all factors of $k$ exceed $N^a$.
2. The phases dualizing the outer absolute values are fixed for
   each $q$ across the moduli. After the truncation of $\tau(q)$,
   freezing only the prime coordinates of $k$ in each complete
   box leaves a coefficient of $q$ of polynomial log size in both
   extensions. For $w^{\rm fact}$ the divisors of $q$ are still
   evaluated exactly. A product-boundary strip costs its integer
   length times bounded multiplicity. A close pair of coordinates
   costs $\ll_a\sum_{v\gg N^a}(vL^{-F}+1)N/v^2$ even if the first
   is the integer label. With both coordinates fixed the remaining
   large prime coordinates again have bounded multiplicity.
   Applying Cauchy with $U^2\le\tau^8$ pays for the boundary
   after choosing $F$ large. All numbers of boxes remain fixed
   powers of $L$ for fixed $a,F$.
3. One can split off one prime of $k$ since $k\asymp N/q>1$.
   The complementary product includes $q$ and has bounded
   representation multiplicity by the same subset argument.
   Both lengths are $\gg N^a$. Every possible small prime divisor
   of the product is at least $z_{\min}$ from line 159. The
   principal-character discrepancy therefore costs
   $\ll NL^{O(1)}\sum_{\ell\ge z_{\min}}1/(\ell(\ell-1))$,
   saving every log power. There is no need for
   $z_{\min}$ to be a power of $N$ here.
4. Writing $e=tu$ by primitive conductor keeps the two unit
   restrictions modulo $u$ in separate coefficients. For
   $1<t\le L^{D_1}$ Siegel–Walfisz is applied to the free prime
   of $k$ with $O(L)$ possible deletions for divisors of $Nu$.
   For $t\asymp W>L^{D_1}$ the primitive multiplicative large
   sieve costs at most
   \[
    \frac{L^{O(1)}}{W\varphi(u)}
          \sqrt{X_1 X_2 (X_1+W^2)(X_2+W^2)} .
   \]
   Here $W\le N^{1/2-2a}$, so all terms except $N/W$ save a
   power. The remaining log saving is chosen after the mesh.
   The one-modulus discrepancy bound is valid by counting
   products in a single residue class with the same bounded
   multiplicity. Thus Cauchy against $\tau(e)^4$ consumes only
   logarithms. These steps justify (10) for both extensions.
5. The crude row estimate $u(D_L)\ll_a\tau(q)^2 L^{O(1)}$
   follows by counting the $O(K_q/e+1)$ solutions at each
   admissible $e$ and using $R^2\ll K_q$. A common prime of
   $q,e$ would divide $N$ and so gives no solutions.
   For the first norm in (9), the factor $B_q$ of the measure
   cancels the denominator of one error factor. The other
   error factor can be bounded crudely, so $b=2$ in (10)
   is enough.

For $v(D_L)$ the CRT error before normalization is
$O(R^2N^{o(1)})=o_a(K_q L^{-C})$ for every fixed $C$.
Since each prime divisor of $q$ exceeds or equals $z_{\min}$,
dropping $(e,q)=1$ in the main coefficient costs
$O(L^{O(1)}/z_{\min})$. The factor $S$ from $1/V_q$
cancels the $1/S$ in $D_L$. This gives $C_N'$, rather than
an extra factor of $S$ in (9). In the comparison to the
Bernoulli model $g_\ell=1/(\ell-1)$, the outside Euler product
times $\varphi(N)/N$ is $(1+O(1/R))/S$. By the
[folded-square identity, §3](../../../C-complete-whole.zh.md),
$Q_\ell\le Q_U$ for all the primes in the model and
$Q_\ell\ll S\log\ell/L^2$ up to $N^a$. The inside loss
$\sum g_\ell^2 Q_\ell$ is therefore
$O(S/L^2+Q_U N^{-a})$, giving the advertised $O_a(1/L)$
difference of constants.

For $v(X)$ use the ordinary maximal Bombieri–Vinogradov estimate
for primes up to $N$ at moduli $q\le N^{1/2-a}$ in the unit
residue $N\bmod q$. Any forbidden slope for a prime $x_k$
would force $x_k\mid N$ and then $x_k\mid k<x_k$.
The main term $H/(S\varphi(q))$ differs from $K_q/S$ by
relative $O(L/z_{\min})$. The unit-slope error from joint (3)
sums to a power saving. In upgrading to the norm use
$B_q h_q/V_q=A_q/V_q\ll_a\tau(q)^2$, split at $L^M$,
and on the tail sum $K_q L\,\tau(q)^3/L^M$ by the reciprocal
divisor moment. This checks all three estimates of (9).
The inputs are the prime number theorem, elementary divisor and
sieve identities, Siegel–Walfisz, the primitive large sieve and
ordinary maximal BV with the slack just specified. No GRH or
assumption on simultaneous prime values of $k$ and $N-qk$ enters.

## 4. Signed contractions and the exact obstruction

Write $d\nu_\Gamma=\Gamma_q B_q/B$ as a signed measure, dominated
in total variation by $d\nu=d\nu_{\pi+\xi}$. For the tests here,
the dense diagonal error is
$\ll N^{o(1)}\sum_{q\in\mathcal R}K_q/(BB_q)
\le N^{-1/2-a+o(1)}$. The normalized full centered row of $D_0$
is $u(D_0)-v(D_0)$, of norm $O_a(1/L)$ by (9), positivity
and the variation of $\log x$ on $I$. The normalized $cZ$
row is dominated by $u(D_0)+v(D_0)$ when $|Z|\le D_0$.
Cauchy gives the two rates in (2). Bilinearity with
$Y=D_0-X$ gives the last line of (2). This uses at least
one full-square factor in each of the terms discarded.

By contrast the positive square in (3) gives $C_N^2$
times the signed integral of $h^2$, up to arbitrary log
savings for $D_L$. Here $B_q h_q^2=A_q^2/B_q$ exactly.
Use (8) for the label extension. In the factor extension
$\nu_\xi$ has small mass and
$\int(1-h^2)d\nu_\pi\le2\sum_{q\ {\rm prime}}K_q/(BL^2)
=O_a(1/L)$. Replacement of $D_L$ by $D_0$ costs
$O_a(1/L)$. The two positive limits are thus different at
every sufficiently large even $N$ in the specified regime.

The factor-model squared norms of both $u(Y)$ and $v(Y)$ are
$O_a(L^{-9/10})$ by dominance by $D_L$ and (9). On the prime
side $\mathbf E_\pi u(Y)=(8+G)/3+o_*(1)$, giving (4) by
Jensen and the diagonal bound. In (11), $v(X)-h$ has arbitrarily
small log error in norm, and $u(X)$ has bounded norm. This
justifies using $(r_q-h_q)^2$ in the model integral with the
same centering. Its value is still unknown. In particular, the
counterexample in (3) rules out a cancellation principle using
only the common prime data and the degree of the reflected
arguments. It does not rule out a theorem that assumes additional
regularity of the composite-label extension or fixes the model
mass. The unmodified signed inequality on all central misses
remains open.


## 5. Additional reviewer calculation for global signs

One can keep the original $c$ on both axes, preserve every entry
magnitude and obtain an unconditional obstruction to an estimate
uniform in the signs. Define the global slope mask and sign
\[
 M(k)=1_{P^-(k)>N^a},\qquad s(k)=2M(k)-1.
\]
For both extensions $M=1$ on the positive support. The following
claims concern this **modified** test. The symbol $sF$ means
$s(k)F(N-qk)$ and the same sign is used at every label.

**Comparator estimate.** Uniformly over all the integer labels,
\[
 v_q(MD_0)\ll_a S/L.                                             \tag{A}
\]
For a direct proof introduce a second Selberg square $U_1(k)$
of exactly the joint §1 form with radius $R_1=N^{a/2}$ and the
same excluded primes dividing $N$. It equals one on $M=1$.
With $x=N-qk$, expand $U_1(k)U(x)$ over the full valid interval.
The CRT remainder is at most
$R_1^2R^2 N^{o(1)}\le N^{1/2-a+o(1)}$, compared to
$K_q\gg N^{1/2+a}$. Indeed each pair of squarefree divisors
either gives incompatible conditions or fixes one residue modulo
their least common multiple, with the extra unit condition handled
by divisor inversion on $N$. When a divisor of $x$ shares a prime
with $q$ it gives no solution. The main sum is
$K_q\varphi(N)/N$ times the expectation of the two nonnegative
squares in the independent uniform residue model for $k$ outside $N$.

At a prime $\ell\nmid Nq$ let $I,J$ indicate divisibility of
$k,x$ respectively. Their probabilities for the states
$(1,0),(0,1),(0,0),(1,1)$ are
$1/\ell,1/\ell,1-2/\ell,0$. Compared to the product law of two
independent Bernoulli variables of mean $g_\ell=1/(\ell-1)$,
the first three states all have the same ratio
\[
               \frac{(\ell-1)^2}{\ell(\ell-2)}.
\]
These ratios have a bounded product. At $\ell\mid q$ the second
indicator is absent, so the ratio is bounded by the same expression
times $(1-g_\ell)^{-1}$. The product of the extra factors is
$1+O(L/z_{\min})$ by roughness of $q$. One may include dummy
coordinates for either square beyond its radius. Under the
comparison law the two independent expectations are $Q_U$ and
$1/H_N(R_1)$, both $\ll_a S/L$ by
[the elementary Euler estimate (6)](../../../C-complete.zh.md).
Positivity therefore gives
\[
 \sum_{k\in\mathcal K_q} U_1(k) U(x_k)
       \ll_a K_q S/L^2 .
\]
Multiplication by $h_q L/(SV_q)\ll L/K_q$ proves (A).

**Consequences.** For $F=D_0,Y$ write $z_q(sF)$ for the
normalized centered row of the sign-modified entries.
Then
\[
 z_q(sF)=u_q(F)+v_q(F)-2v_q(MF)
        =u_q(F)+v_q(F)+O_a(S/L).
\]
The positive error bound follows by (A). Since $s^2=1$, the
diagonals for $sF$ and $F$ agree exactly. The complete-square
row is $(C_N+C'_N)h+O_{L^2(\nu),a}(S/L)$. Thus
\[
 \begin{aligned}
 {\cal T}^{\rm label}_\Gamma(csD_0,csD_0)&=O_a(S/L),\\
 {\cal T}^{\rm fact}_\Gamma(csD_0,csD_0)&=4C_N^2+O_a(L^{-9/10}).
 \end{aligned}                                                   \tag{B}
\]
Here $S\ll\log L$ and the difference of constants is
$O_a(1/L)$. In particular the first two estimates of (2) cannot
be extended to sign changes of **both** complete-square factors
without another hypothesis.

For the all-factor composite test, (9) bounds the model contribution
as before. The prime contribution changes by
$4\int u(Y)v(Y)\,d\nu_\pi+O_a(S/L)$ by the row identity.
Since $v(Y)=3+o_{L^2,*}(1)$ on the prime side and
$\mathbf E_\pi u(Y)=(8+G)/3+o_*(1)$, this gives
\[
 {\cal T}^{\rm fact}_\Gamma(csY,csY)
      = J(Y)+32+4G+o_*(1)
      \ge 289/9-o_*(1).                                          \tag{C}
\]
The last bound also follows from Jensen on the prime side,
where the signed row mean is $(17+G)/3+o_*(1)$. This extends
the prime-side sign test in [tensor §2](../round2/tensor.md)
to the integer-label discrepancy.

For the label model the same difference depends on a first moment.
Indeed $u(Y)=C_Nh-r+O_{L^2(\nu),a}(1/L)$ and
$v(Y)=(C_N'-1)h+O_{L^2(\nu),a}(1/L)$. Inserting (8) yields
\[
 {\cal T}^{\rm label}_\Gamma(csY,csY)
 -{\cal T}^{\rm label}_\Gamma(cY,cY)
   =-\frac{4(C_N'-1)}{B}\sum_q \Gamma_q A_q r_q + O_a(S/L).
\]
The first-moment sum is not evaluated here. The fixed signs are
chosen before the graph seeds, so (5) also applies to these
comparisons. None of (A)–(C) supplies the missing upper bound
for the original unsigned choice of slope signs $s\equiv1$.
