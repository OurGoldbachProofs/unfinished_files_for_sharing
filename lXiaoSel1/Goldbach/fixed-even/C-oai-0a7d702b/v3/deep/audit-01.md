# Independent paper review of the affine sampling transfer

12 December 2026. I wrote the C3 and 04–06 transfer notes and
reviewed round2/tensor.md. I did not write [01.md](01.md) or
[the arithmetic tensor note](../round2/tensor.md). The checked SHA-256
digests for audit 18 are

* 01.md — e8a3b83246208580dfac8cc5c0e0837d8bd4fb2103617b20ac72aedfd3cc76a3
* slopes/joint.md — 07580537cb583865aa6e367a2ba854daba03911683237e6d1f485c24f78544bd
* Arithmetic-tensor-geometry, main.tex — 3845b2b415a617e2590060eb41541b374651c90b74cea29297ff10ec996c5054

**Verdict.** The forward representation is valid with the stated
iterated limits and the inputs of [joint §§1–4](../slopes/joint.md).
The proof of 01 (3) directly covers the positive prime row $r$ at
fixed $a$ on a central miss. Its implied constant depends on $a$.
Section 3 below gives a separate, uniform lower bound for the
actual signed composite row on **every sufficiently large even
integer**, using the marked estimate in [tensor §§3–4](../round2/tensor.md)
as checked [here](../round2/audit-tensor.md). This also gives
a sampling cost for the full-subgroup projection on a positive
mass of signed rows. Neither lower bound is a necessity theorem
for deterministic samples or for the final scalar alone.
This is paper reasoning and static source comparison. No Lean
execution or global tensor price theorem is used.

## 1. Marginals, normalization and unthinned profile

Use exactly the notation of 01. There are $P(P-1)$ affine maps,
one for each choice of distinct images of two fixed distinct
inputs. Thus inclusion probabilities are $D/P$ and
$D(D-1)/(P(P-1))$. Expanding the square gives 01 (1), including
the factor $(1-1/D)/(1-1/P)$ on the off-diagonal expectation.
For the norm of the error and the diagonal mass, each expectation
is bounded by $(P/D)\sum f_k^2$ per row. Since $P<4K_q$, the sum
of all eight averaged nonnegative errors has expectation at most
$8\sum_f\mathcal E(f)/D$. A single family of maps works
simultaneously by averaging. Reusing the same map across rows
causes no change to this calculation. Conditional tests of norm
at most one are then covered by the deterministic Cauchy bound.
There are $O(L)$ exponents of padded lengths, each needing at most
$O(L)$ bits for the two field elements in a prescribed basis.

For $d$ admissible, the map from $(r,e)$, $r$ in the support
of $H_{Nd}(R/d)$ and $e\mid d$, to $re$ is injective since
$(r,d)=1$. Summing gives the multiplier
$\prod_{\ell\mid d}(1+1/(\ell-2))=D(d)$, proving
$|\lambda_d|\le1$. Consequently $U^2\le16^\omega\le\tau_{16}$.
Each $x_k$ in the full table occurs at most $1/a$ times since
$q>N^a$ divides $N-x_k$. The elementary divisor mean bound
$\sum_{n\le N}\tau_{16}(n)\le N(1+\log N)^{15}$ follows by
summing over the last factor after the first fifteen.
Writing either vector as $b_{qk} F(x_k)/B_q$ with $b_{qk}=w_{qk}$
or $A_q/V_q$, we get
\[
 \mathcal E(f)\ll_a\frac{L^2}{S^2B}\sum_q\frac{K_q}{B_q}
                  \sum_k U(x_k)^2\ll_a L^{20}.
\]
This uses $B\asymp H/L$ and the regularizer $K_q/B_q\le L^2$.
Hence the $L^{30}$ choice gives the claimed $O_a(L^{-5})$ norm
loss. If $g=f^u(Y)-f^v(Y)$, the sampled signed diagonal is bounded
by twice the sum of the two sampled diagonals. Its original
counterpart is power-saving by joint (10). The difference of
the squared row norms is at most the norm error times the sum
of the norms. These observations justify passing to $J(Y)$.

## 2. Omission of small factors

All supported $x=N-qk$ in the unit slope interval are coprime to
$N$, even for the unrestricted comparator. For $\ell\le N^a$,
$\ell\nmid N$, folding replaces $\lambda_d$ at $x/\ell$ by
$1_{\ell\nmid d}(\lambda_d+\lambda_{\ell d})$, valid also at
multiples of $\ell^2$. From [the folded square, §3](../../../C-complete-whole.zh.md),
\[
 Q_\ell=Q^2
  \sum_{\substack{R/\ell<r\le R\\(r,N\ell)=1\\ r\ {\rm squarefree}}}
      \prod_{p\mid r}(p-2)^{-1}
 \ll S\log\ell/L^2 .
\]
The constant stays bounded for small $a$ since
$R/\ell\ge N^{1/4-2a}/L^{B_0}$ exceeds a fixed power of $N$.
Summing with $g_\ell=1/(\ell-1)$ gives
$O(aS/L+S/L^2)$ by the prime harmonic estimate with log weights.

For the $u$ row the union bound is applied **to the nonnegative
square**. After folding, a divisor condition is $\ell d\mid x$
with $(d,\ell)=1$ and $\ell d\le N^aR^2\le N^{1/2-a}$.
Thus $1/\varphi(\ell d)=g_\ell/\varphi(d)$ and the combined
coefficient has at most fixed divisor-power growth. The
weighted discrepancy follows by Cauchy from tensor (6) with
$\eta=a$, using the per-modulus bound $O_a(N/\varphi(d'))$
for $d'=\ell d$ and the divisor moments. Since
$\sum w_{qk}\le\sum A_q\le B$, normalization by $L/(SB)$ costs
$O(a)+o_a(1)$ in first moment.

For the $v$ row the analogous CRT rounding error before application
of the factor at most $L/(SV_q)$ is
$N^aR^2N^{o(1)}=N^{1/2-a+o(1)}$, with
$K_q\gg N^{1/2+a}$. In the residue model, primes other than $q$
outside $N$ have success probability $1/p$ versus the reference
$1/(p-1)$. The larger likelihood ratio is
$1+1/(p(p-2))$, whose product is bounded. At $q\le R$ the
indicator is forced absent at bounded cost, and $q>N^a$ avoids
the mark. This comparison acts on a nonnegative marked square.
The remaining factor
$(L/(SV_q))K_q\varphi(N)/N\ll L/S$ gives the same first-moment
bound uniformly in $q$. If $e$ denotes a lost row, then
$0\le e\le C_N h+|d|$ with $\|d\|_2=o_a(1)$ by joint (9).
The original norms are bounded, so
$\|e\|_2^2\le C_N\mathbf E e+\|e\|_2\|d\|_2$ proves the
$O(\sqrt a)+o_a(1)$ assertion without a uniform pointwise
bound for the $u$ row.

On the retained table $F^\circ\ll_a L/S$. In the energy for $u$,
bound one copy of $wF^\circ$ by $O_a(L/S)$ and the other by
$wD_0$. The sum in 01 (2) is bounded by
$C_N\sum_q K_q h_q+o_a(H)$ by joint (7), since its error is
multiplied by at most $L^3/S$. For $v$ use
$K_q h_q/V_q\ll S$ and $\mathbf E v(D_0)=O(1)$.
The resulting bounds $\mathcal E_u\ll_a L^2/S$ and
$\mathcal E_v\ll_a L$ give the slot count and error in 01 §1b.
No change of denominators, $h$ or $\mu$ during deletion is allowed.


## 3. Reverse cost for the actual signed row

The original reverse calculation in 01 §1c uses
$m_q\ll_a S K_q/L^2$ on the positive prime support by the two-root
upper sieve, hence $P_q\sum(f^u(X))^2\ge(P_q/m_q)r_q^2$ for
nonempty rows. Since $S\ll\log L$, subtracting $r_q^2$ still
leaves $\gg_a(L^2/S)r_q^2$. Jensen and joint (4) give 01 (3).
This calculation alone would leave open the dependence on $a$
and the possible cancellation in $z(Y)$.

Here is a direct strengthening. In each of the following two
choices set
\[
 g_{qk}=f^u_{qk}(F)-f^v_{qk}(F),\qquad
 s_q=\sum_k g_{qk},\qquad F=Y\ \text{or}\ Y^\circ .
\]
Use the same sampled slots for both pieces, as in 01. There is an
absolute $c>0$ for all sufficiently small fixed $a$ and sufficiently
large even $N$ depending on $a$, with **no miss premise**, such that
\[
 \boxed{\quad
 \mathbb E_{\rm aff}\|\widehat s-s\|_2^2
           \ \ge\ c\,\frac{L^2}{SD}
 \qquad (2\le D\le\tfrac12\min_q P_q).\quad}                  \tag{A}
\]
For the cut sampler the same inequality holds with the original
uncut $z(Y)$ as target, since the mean given by sampling is exactly
the cut $s$ and the squared bias adds.

**Proof.** Let $\mathcal Q$ consist of the allowed prime labels
$N^{1/3}<q\le N^{12/25}$. On this interval, the support of $w$
requires prime $k$ since a composite $k$ with all factors at
least $q$ would give $qk\ge q^3>N$. Conversely every prime
$k\in\mathcal K_q$ is larger than $q$ for large $N$, and the two
prime factors both exceed $N^\rho$, so $w=1$ there. The prime
number theorem on $[K_q/2,3K_q/2]$, omitting primes dividing $N$,
and partial summation give
\[
 \frac{\sum_{q\in\mathcal Q} A_q}{H/L}
 = \int_{1/3}^{12/25}\frac{dt}{t(1-t)}+o(1)
 = \log(24/13)+o(1).
\]
Indeed $D(k)=1+o(1)$ uniformly, $\log K_q=(1-t)L+O(1)$ and
the missing labels dividing $N$ have negligible harmonic sum.
Consequently
$\mathbf E[1_{\mathcal Q}h]=(\log(24/13)+o(1))/(3+o_*(1))>.19$.

Use tensor (5) with the unrestricted $w$ and $b_q=1_{\mathcal Q}$.
Its proof counts only squarefree $x$ with
$\log P^-(x)/\log x\in(.135,.15)$, omitting the two bad sets.
Let $E_q$ consist of these retained cells with $w\ne0$ for
$q\in\mathcal Q$, and the empty set otherwise. Then
\[
 \sum_q\mu_q\sum_{k\in E_q} f^u_{qk}(Y)
 \ge .0064(.214\cdot.19-.032)-o_*(1)
 = .000055424-o_*(1).
\]
All such cells survive the small-factor deletion, since
$P^-(x)\ge(N/4)^{.135}>N^{.13}$. Here $U(x)\ll1$ with absolute
constant by the fixed bound on the number of prime factors.
The two-root upper sieve for $k,N-qk$ with a fixed cutoff such
as $N^{.01}$ yields
$|E_q|\ll S K_q/L^2$ uniformly, because $K_q\ge N^{.52}/2$,
$q>N^{1/3}$ and the two roots coincide only at primes dividing
$N$ below the cutoff. Each $v$ entry on $E_q$ is $\ll L/K_q$.
Thus its total on these cells is $\ll S/L=o(1)$ per row and
\[
 \mathbf E_\mu \sum_{k\in E_q}g_{qk}\ge c_0>0
\]
for both choices of $F$, uniformly in the iterated limit.

Apply weighted Cauchy to the last inequality to obtain
\[
 c_0^2\le
 \left(\mathbf E_\mu |E_q|/P_q\right)
 \left(\mathbf E_\mu P_q\sum_k g_{qk}^2\right)
 \ll \frac S{L^2}\mathbf E_\mu P_q\sum_k g_{qk}^2 .
\]
The bounded $\mathbf E_\mu s_q^2$ subtracts only $O(1)$ in
the affine variance formula. For $D\le\min P_q/2$, its prefactor
is at least $1/(2D)$ and each inner variance is nonnegative.
This proves (A). In particular a fixed multiple of $L^2/S$
cannot make the random signed row error vanish even in the
iterated limit. The diagonal and the error of row sums are
separate in the final off-diagonal statistic. Their cancellation
in expectation prevents reading (A) as a lower bound for the
error of that statistic.

## 4. Rounding, price hypotheses, routing and averaging

I checked the referenced lines of the pinned
TeX
and Lean tensor sources
statically.

* TeX 3405–3451 uses the two-point affine marginals and a shear
  for the low-coordinate Fourier error. The current application
  needs just the two-point law. TeX 2935–2962 has additional modular
  flat hypotheses. Diagonal/DSLLogic 480–499 concerns changes of
  domain, while Robust/NoisyPrice 51–64 selects samples with possible
  repetitions. Neither excerpt is a proof of the specific sampler.
* TeX 1344–1364 requires modular dominance for the wire alternatives.
  In 2776–2856 the grouped $Z+G$ is bounded before separating the
  divisible terms. The two inequalities on $c_L,c_H$ in 01 match
  the scalar window and the path mass. Robust/Table 97–116 and
  152–200 requires archimedean bounds after summing columns.
  Tropical/Simulation 175–226 and Tropical/Object 221–224,
  460–464 distinguish scalar rounding from a bounded pure kernel.
  The latter result also requires $k\ge1$ and the indicated
  finiteness hypotheses. The scalar use in 01 is valid. With
  $D=\lceil(L^2/S)\log L\rceil$, each scaled term is bounded by
  $O_a(L^3/(SD))=O_a(L/\log L)$. Rounding to
  $p=\lceil4\log_2 L\rceil$ fractional bits costs at most
  $D2^{-p}$ in a row sum and $\sqrt D\,2^{-p}$ in the slot
  norm. This proves the claimed bit budget per normalized entry,
  excluding denominators, weights and the task of finding a good seed.
* TeX 2141–2167, 2198–2207 and 2226–2285 relies on unique
  completions, hence Gram ratio one in the ideal sweep, then
  independent signed permutations and separate control of
  denominators. Robust/AmplifierSpec 61–118, Robust/Spec 22–44
  and Robust/Final 414–424 require separation on the ideal
  support. The map from all ordered distinct slope pairs to $q$
  alone identifies $m_q(m_q-1)$ confusable inputs. On a miss
  some $r_q\ge1$, so $m_q\gg_a S K_q/L^3$ by the regularizer.
  Separation of all pairs then needs at least
  $2\log_2 K_q-6\log_2 L-O_a(1)$ extra bits. The reverse map
  sending one label to all pairs has the stated larger Gram ratio.
  Neither observation bounds arbitrary encodings.
* TeX 2393–2411 and Robust/Twirl 84–87, 158–233 justify
  projection and preservation of squared norm. The diagonal
  projection annihilates off-diagonal support. In characteristic
  two even a pair of transposed distinct entries occupies the
  same coset of the diagonal. For the full group the cosine
  upper bounds follow from support size and Cauchy. For
  $\gamma>0$, an individual normalized sample on power $n$
  has squared norm $\gamma^{-2n}$ times the target norm squared.
  Subtracting the squared mean and averaging $M$ independent
  copies gives exactly $(\gamma^{-2n}-1)/M$ in relative mean square.
  Rescaling presupposes the projection coefficient.
* TeX 6558–6580, 6791–6836 pays for the square-difference
  exponent through a circuit with auxiliary, payload, order
  and correction-rank hypotheses. Dual/Multiplicity 54–96,
  149–189 extracts a Laurent coefficient in a fixed subspace.
  For $0<t<1$ the off-diagonal row sum of the kernel in 01 is
  at most $2\sum_{j\ge1}t^{j^2}\le2t/(1-t)$.
  This proves the stated quadratic error and full rank for
  $t<1/3$ in that range. Exact equality has rank $m$, so any
  linear reconstruction needs total rank at least $m$.
  A rank constraint alone cannot replace a fixed linear subspace.

### Additional signed projection check

For a positive $\mu$-mass of actual rows in §3, the marked sum
$\sum_{k\in E_q}g_{qk}$ is at least $c_0/2$ and
$u_q(Y)+v_q(Y)\le C$ for a sufficiently large absolute $C$.
Indeed the latter positive quantity dominates the absolute marked
sum and has bounded second moment. Its first moment above $C$
is $O(1/C)$. On the remaining rows below the marked threshold
the contribution is at most $c_0/2$. This proves the assertion
and works for both choices of $F$ since the marked sums coincide.
On these rows $\sum_k g_{qk}^2\gg L^2/(S K_q)$ by Cauchy.
Also $\max_k |g_{qk}|\le N^{o(1)}/K_q$ by the divisor bound and
the regularizer, at fixed $a$. Thus removing the diagonal from
$g_q\otimes g_q$ preserves its Frobenius norm up to $1+o_a(1)$,
because $\sum_k g_{qk}^4=o_a((\sum_k g_{qk}^2)^2)$.
Its absolute contraction is at most $C^2$.
The resulting cosine against all ones on the padded square is
therefore $O(S/L^2)$ even for these signed off-diagonal rows.
If the cosine is zero the full-group projection itself is zero.
Otherwise the same independent-copy cost from 01 §4 applies.

No estimate here controls the sign of the required arithmetic
contraction or excludes a binary Goldbach exception.
