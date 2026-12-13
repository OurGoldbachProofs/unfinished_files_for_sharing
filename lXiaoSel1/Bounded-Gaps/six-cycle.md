# A six-cycle bound for the shared Kloosterman matrix

**Paper candidate for critical review.** This is a proposed new
analytic input to a restricted divisor argument. It is not a bound
for a fixed prime difference, a deduction of 168, or a priority claim.
The arithmetic application is in [six-switch.md](six-switch.md).

## 1. Conventions and statement

Use the [182 expository bundle](https://math.ucla.edu/~sharifi/AI/prime_gaps_182_expository_bundle.pdf#page=95),
combined PDF pp.90–122, second companion, denoted **C**. Local copy
source/prime_gaps_182_expository_bundle.pdf, SHA256
5362E977880AF92A73A79B411A9C66DAF0B93AF4EC0ED6BEC320090386F4B881.
We use C §§2,4–8 for the conventions, core family, geometric
estimates, radial inertia and Fourier support criteria, **not** a
six-cycle assertion from C. In particular the finite exceptional
set in a four-cycle bound is not assumed empty, even at frequency
zero. Further local inputs:
[Fu, arXiv:math/0702436, Theorem 0.1(i)](https://arxiv.org/pdf/math/0702436#page=5),
[Prop. 0.8](https://arxiv.org/pdf/math/0702436#page=13);
Laumon, Deligne, and quantitative sheaf theory with the references
and hypotheses in C §4, including §§4.2–4.3 (PDF pp.98–99).

Let $k$ be a finite extension of $\mathbb F_p$, $q=|k|$, additive
character $\psi$ induced from a fixed nontrivial character of
$\mathbb F_p$. Put
\[
 k_i(x)=q^{-(i-1)/2}
  \sum_{x_1\cdots x_i=x}\psi(x_1+\cdots+x_i)\quad(x\ne0),\qquad
 K(A,B)=q^{-1/2}\sum_{t\ne0} k_3(At)\overline{k_3(Bt)}\psi(t).
\]
This is the **normalized** version of C (2.3) at frequency 1.
Its entries are bounded by an absolute constant by C (5.6) and
its extension-field statement. Fix $\alpha\ne0$ and define
\[
   Z_{m n}(u,v)=K\big(\alpha v/(m u^2),\alpha u/(n v^2)\big)
\]
on units, otherwise zero. Let $m_i,n_i$ for $i=1,2,3$ be six unit
parameters with $m_4=m_1$. Set
\[
 W(u,v)=\prod_{i=1}^3 Z_{m_i n_i}(u,v)
                  \overline{Z_{m_{i+1} n_i}(u,v)},\qquad
 \widehat W(h,l)=\sum_{u,v} W(u,v)\psi(hu+lv).                               \tag{1}
\]
**Proposed prime estimate.** For fixed $h,l$ and $\alpha$ over
$\mathbb F_p$, outside bounded-degree algebraic subsets of the six
parameters with the indicated codimensions:
* the baseline bound is $O(p)$;
* a bound $O(p^{3/2})$ is allowed on a set of codimension at least
  one if $hl=0$, at least two if $hl\ne0$;
* a bound $O(p^2)$ is allowed only for $(h,l)=(0,0)$ and then
  on a set of codimension at least two.

All degrees, numbers of pieces and constants here are absolute,
and the sets can depend on $\alpha,h,l,p$. These are fibrewise
codimensions in the **indices**. They are not exceptional-set
cardinalities in the Fourier plane. Small primes may be treated at
the trivial bound with an enlarged absolute constant. Below, varieties
and inertia calculations are over an algebraic closure unless stated
otherwise.

## 2. The vertical phase has a second term

For fixed $A\ne0$ the trace $K(A,B)$, as $B$ varies, agrees up to
sign and $O(q^{-1/2})$ on a bounded-complexity dense open with
a pure weight-zero rank-six sheaf. On $B=T^6$ at infinity its
wild characters have precisely the phases
\[
             2\epsilon T^3+3cT,\qquad
           \epsilon=\pm1,\quad c^3=-\epsilon A .                            \tag{2}
\]
For a fixed nonzero scaling of $B$ use any sixth root of the scale.
We give the calculation because the leading $T^3$ alone would not
separate the row parameters.

First the elementary identity is
\[
       \sqrt q\,K(A,B)+q^{-2}=
          \sum_{t\ne0,1} k_2(Bt)\, k_2\big(At/(1-t)\big).                   \tag{3}
\]
Open the conjugated rank-three sum, with the two free variables
negated, and put $z$ equal to their product. The remaining additive
frequency is $1-B/z$. C (2.6) gives the term
$\sqrt q\, k_2(Az/(B-z))$ when $z\ne B$, together with the constant
$-1/q$ at *every* $z$. The two free variables with product $z$
sum to $\sqrt q\,k_2(z)$ and summing their phase without restriction
on the nonzero product gives 1. Use $z=Bt$.

Take the weight-zero rank-two Kloosterman sheaf pulled back by
$t\mapsto At/(1-t)$ and middle-extend on the line, denoting the
ordinary sheaf by $\mathcal T$. Use the convention with trace
$-k_2$ on all extensions. Take the middle extension of its normalized
Fourier transform, invert its variable on $\mathbb G_m$, middle-extend
again at zero and take the normalized Fourier transform once more.
On lisse loci use the ordinary sheaves, with the perverse shifts
understood. Each Fourier step on trace functions is
$-q^{-1/2}\sum_t F(t)\psi(ty)$. On the first transform the linear
phase from 1 and its wild correction described next prevent a
punctual transform. After inversion there is again a finite wild
singularity, which also excludes a punctual second transform. Both
transforms are simple middle extensions since the initial pullback
is by a fractional linear map and Fourier preserves simplicity.
In the first transform all finite nonzero frequencies are lisse:
at infinity $\mathcal T$ is lisse, so no nonzero finite Fourier
singularity is supplied by stationary phase. The trace of the last
transform equals $-K(A,B)+O(q^{-1/2})$ at nonzero lisse points.
Indeed, omitting $t=0$ and the inverted variable $u=0$, the two
phases are $t/u+Bu$, giving (3). The extra term at $t=0$ has
$\sum_{u\ne0}\psi(Bu)=-1$, and the $u=0$ term is bounded after
normalization by purity and the bounded rank. The value at $t=1$
is zero by the all-wild local representation there. These bounds
hold uniformly over every finite extension.

For the first transform the rank-two local representation at
$t=1$ on $t-1=z^2$ has phase $2\sqrt{-A}/z$ up to regular terms,
by Fu Prop. 0.8. Tame Kummer and unramified factors are irrelevant
on wild inertia. The local Fourier formula with $r=2,s=1$ gives
a rank-three part at $y=\infty$ with phases
$y+3c_0 y^{1/3}$, $c_0^3=-A$: indeed
$y=\sqrt{-A}/z^3$ in the derivative coordinate, and translation
by 1 adds $y$. Equivalently the three branches are a tame cubic
pushforward of this phase times a rank-one tame factor. After
inversion put $u=z^3$, so this phase at zero is
$\alpha_0(z)=z^{-3}+3c_0z^{-1}$. By Fu with $r=3,s=3$ the next
derivative and transformed phase are
\[
          B=z^{-6}+c_0 z^{-4},\qquad
          \beta(z)=2z^{-3}+4c_0z^{-1}.
\]
At $B=T^6$ we have for $\eta^6=1$
$z=\eta T^{-1}(1+c_0\eta^2T^{-2}/6+O(T^{-4}))$.
The polar part of $\beta$ is $2\eta^{-3}T^3+3c_0\eta^{-1}T$,
giving the six characters (2). These local contributions survive
the middle extensions: on both occasions the incoming block at
a finite point is totally wild, with no inertia invariants.
The tame branch factors in the local formula can be represented
by Kummer sheaves on the indicated punctured coordinate; both
covers are tame and $p>3$.

For completeness, there is no other character to add. At any
nonzero lisse point over a finite extension, the final sheaf is pure
of weight zero. By (3) and the previous trace comparison its trace
differs by $O(q^{-1/2})$ from that of **untwisted** cohomology
in C §5 divided by $\sqrt q$, namely
$-K(A,B)-q^{-1/2}(1+q^{-1}+q^{-2})$. This uses exactly the
extension-field sign in C §5.2, not the signed prime-field formula.
The latter cohomology has six unit-modulus eigenvalues after
normalization. Take all powers of Frobenius at the chosen point:
the difference of the power sums of the two lists tends to zero.
By averaging the squared modulus (group identical eigenvalues
first) the lists agree with multiplicities. This proves rank six,
and exhausts the rank by (2). Bounded complexity throughout follows
from the fixed rational maps and Fourier operations, as in C §4.3.

## 3. A complete average over the six parameters

The following estimate holds over **every** extension $k$, with
arbitrary fixed frequencies:
\[
      \sum_{\mathbf m,\mathbf n\in(k^\times)^3}
                   |\widehat W(h,l)|^2 \ll q^{6+5/2}.                        \tag{4}
\]
The exponent $5/2$ rather than $2$ will suffice. Expand the square,
fixing two unit pairs $(u,v),(u',v')$, and change the two independent
index variables by inversion and scaling so that the two arguments of
the first matrix are $x,y$. The entrywise product with the conjugated
second matrix is now
\[
 B_{xy}=K(x,y)\overline{K(cx,dy)},\qquad
 c=\frac{v'/v}{(u'/u)^2},\qquad d=\frac{u'/u}{(v'/v)^2}.
\]
The six-index sum of the corresponding product is
$\operatorname{tr}((BB^*)^3)$, without normalization. The external
Fourier twist has absolute value one.

Suppose $c^2d\ne1$. At $y=T^6$ choose $\zeta^6=d$. By (2) any
wild character of the sheaf of $B_{xy}$ has coefficient of $3T$
of the form
\[
     x^{1/3}(\lambda-\zeta\mu),\qquad
          \lambda^3=-\epsilon,\quad \mu^3=-c\epsilon',\quad
                            \epsilon,\epsilon'\in\{1,-1\}.
\]
This list omits zero since otherwise $c^2d=1$. For fixed $x$ only
boundedly many $x'$ can have an overlapping list. Thus except on
$O(q)$ row pairs the tensor for the row correlation has no trivial
wild-inertia character at infinity, hence no geometric constant
quotient. The $T^3$ term cannot undo a nonzero $T$ coefficient,
as the polar degree is less than $p$. The complete row inner
product is $O(\sqrt q)$ by the curve trace formula, vanishing of
$H_c^2$ and Deligne's weight bound. The $O(1)$ missing points
and the uniform $O(q^{-1/2})$ entry corrections of §2 cost at most
this much. Consequently
$\operatorname{tr}((BB^*)^2)\ll q^3$ and
$\operatorname{tr}((BB^*)^3)\ll q^{9/2}$ by positivity of the
eigenvalues. If $d^2c\ne1$ use the same argument on the transpose:
$K(x,y)=K(-y,-x)$ by $k_3(-a)=\overline{k_3(a)}$.
If both fail then $(u'/u)^3=(v'/v)^3=1$, so at most $O(q^2)$
outer pairs require the trivial $O(q^6)$ trace bound. Summing,
$q^4 q^{9/2}+q^2 q^6\ll q^{6+5/2}$, proving (4).

## 4. Why this average removes the *generic* origin exception

For fixed $p,\alpha$ take $(h,l)=(0,0)$. On a dense open in the
six-parameter torus, with complement of uniformly bounded degree,
the function (1) over all extensions is an alternating sum of traces
of lisse mixed sheaves of integral weights and bounded total rank.
Indeed use the actual rank-three sums, their conjugates by negating
the character, the normalized correlation sum, tensor products,
and compactly supported projections. Rank-three sums with the
normalization of C have the same sign over every extension. Tate
half twists here just select the positive square root of $p$.
The compact-support trace formula realizes all these sums with
their fixed alternating signs. The bounded-complexity operations,
ordinary cohomology and lisse-open bounds in C §4.3 apply in
fixed dimensions; ordinary base change for compact supports is
enough. One can work over an $\mathbb F_p$-defined lisse locus,
removing the union of the bounded-degree nonlisse loci.

Here is the weight argument in detail. On this open semisimplify
each lisse sheaf and group its signed trace by weight. Suppose
the highest weight present is $b\ge3$, and normalize just this part
to weight zero. Every other part is uniformly $O(q^{(b-1)/2})$.
By (4), the mean square of the normalized top trace tends to zero
as $q=p^e$ tends to infinity, since $5/2-b<0$. This is impossible
unless that virtual trace vanishes identically. To see it, write
the semisimple virtual top sheaf geometrically as a finite signed sum
of inequivalent geometric simple constituents with multiplicity
spaces $E_\nu^+-E_\nu^-$; Frobenius permutes the constituents.
For the $e$th power, the trace formula on its tensor with its
dual, divided by $q^6$, gives
\[
 \sum_{\nu:\mathrm{Fr}^e\nu=\nu}
  \left|\operatorname{tr}(\mathrm{Fr}^e|E_\nu^+)-
         \operatorname{tr}(\mathrm{Fr}^e|E_\nu^-)\right|^2
                   +O_p(q^{-1/2}).                                          \tag{5}
\]
For clarity, the top cohomology is the geometric coinvariant
space of the endomorphism sheaf, with its Tate twist; by geometric
semisimplicity this is the direct sum of the corresponding Hom
spaces on multiplicities. On each Frobenius orbit choose a lift of
the stabilizing power on the geometric simple factor. The
multiplicity eigenvalues for that power have equal absolute value:
evaluate at any closed point after a further field extension, where
the pure weight-zero tensor has eigenvalues of absolute value one.
Rescale the chosen lift so that all those multiplicity eigenvalues
have modulus one. This gives exactly the squared moduli in (5);
the lower cohomology contributes the indicated error by purity.
No descent of every geometric simple to the prime field was assumed.

For each orbit of length $r$ and all $e$ divisible by $r$ the relevant
nonnegative summand tends to zero. The same power-sum argument
as in §2 gives equality of the two multiplicity spectra for the
stabilizing power. On a fixed geometric constituent every Frobenius
trace at a point of extension degree $e$ then cancels, and constituents
not fixed by $\mathrm{Fr}^e$ contribute zero by permutation. Thus
the full top trace vanishes on the open, including at prime-field
points. Descend in weight until $b\le2$. This proves the uniform
$O(p)$ estimate at the origin outside a bounded-degree set of
codimension at least one, by bounded ranks. No quantitative rate
in $p$ was used in (5): its limiting argument is at each fixed $p$.

## 5. Other frequencies and the second codimension

Call the six edges the pairs $(m_i,n_i),(m_{i+1},n_i)$ and write
their ratios $m/n$. Outside a closed set $Z$ of codimension two
or larger at most one unordered pair of edges has equal ratios.
Indeed the character lattice vectors of the six ratios are
$\mathbf e_i-\mathbf f_j$. Among their 15 pairwise differences
no two are proportional up to sign. A repeat involving a shared
row or column would produce a rectangle, which the six-cycle does
not contain, and the four nonzero coordinates in a non-adjacent
difference specify its two ordered edges. Two distinct equalities
therefore cut a subtorus or a union of translates of codimension
two. The degrees are bounded.

Off $Z$ apply C §§5–8 to the product in (1), using six entries.
Here are the changes needed. Expand each normalized entry into the
weight-zero core plus the constant correction of size $O(p^{-1/2})$.
Two or more constants cost $O(p)$ by the trivial bound. With
zero or one constant there are at least five distinct *positions*
and some ratio is unique among the chosen positions. In C (6.6)
at least its chosen cubic branch cannot be shared by another
edge. After grouping terms, this coefficient survives; other
groups that vanish may simply be omitted. The squareclasses of
the distinct linear factors are independent. Thus no tame
character occurs at radial zero on the generic direction and
the exact same nonreciprocal-square test C Lemma 7.2 excludes
a line-supported Fourier constituent: two surviving branch groups
give a nonrational square and a single one gives a cubic zero.
Radial infinity is still tame by C §6.3. C Lemma 7.1 excludes
nonlinear Fourier curves; linear Artin–Schreier constituents are
excluded at radial zero. The full-support strict-support, weight
and boundary calculation of C §8 yields $O(p)$ except at a bounded
number of Fourier pairs where $O(p^{3/2})$ holds, for the
normalized core product. This finite-exception bound holds also
for the original product, the one-constant terms costing at most
$O(p)$ everywhere.

On $Z$, C §6.3 still excludes **nonconstant** linear twists for
every core subproduct by radial tameness. Thus only the origin
can have a punctual Fourier constituent. At nonzero frequencies
the bound is $O(p^{3/2})$ even with curve-supported constituents,
by the weight estimate of C §8. At the origin use $O(p^2)$ on $Z$.
All lisse loci here may be taken on the parameter torus of the
two Fourier variables before transformation: each individual
argument pair is a dominant finite torus map. Exceptional supports
and all ranks have uniformly bounded complexity.

To make the off-$Z$ finite-exception statement simultaneous in
the indices, one can use the following pointwise construction.
Normalize every entry, so the product is bounded weight zero.
Use the actual constructible family of (1), with $h,l$ also
parameters, and take its $H_c^3$ on the two-variable torus.
More explicitly each normalized correlation can be represented
up to sign by a single ordinary sheaf of weights $\le0$, namely
the half-twisted $R^1_!$ of the $k_3$ product times $\psi(t)$:
$H_c^0,H_c^2$ vanish by affineness and the dominating slope-one
twist at infinity. Take the sixfold tensor, using the corresponding
negative-character family for conjugation. Its normalized Fourier
sum is the alternating cohomology trace. Off $Z$, $H_c^4$ can only
have weights $\le2$ by the preceding radial test on the six- and
five-core terms. In detail, on a common dense open the ordinary
rank-nine sheaves are extensions with rank-six core and lower
weights $\le-1$ (the missing origin invariants of C §5.1);
the terms with at most one such lower factor have no constant
quotient even after the additive twist. Boundary curves do not
affect $H_c^4$.

The possible Fourier pairs supporting weight three in $H_c^3$
are uniformly finite in each off-$Z$ fibre. Indeed the lower terms
of the filtration have weight at most $-1$ and contribute weights
at most two there. For the core on a dense open replace its extension
by zero by its full-support intermediate extension. Boundary curves
with ordinary weight $\le0$ contribute at most two in ordinary
$H_c^2$, and the possible additional ordinary degree-one stalks
of the intermediate extension are punctual, of weight at most one
(shifts here place the lisse sheaf in degree zero). Thus the
weight-three part in question is controlled by degree $-1$ of the
plane Fourier perverse transform, which is supported at finitely
many points by strict support as above.

Use a bounded-degree constructible stratification of the joint
index and frequency space where $H_c^3$ is lisse, by the
quantitative bounds of C §4.3. On each connected smooth stratum
the occurrence of a weight-three constituent is constant, by
the weight filtration of a mixed lisse sheaf (split into geometric
components after a finite base extension if necessary). Its locus
therefore has bounded degree and dimension at most six over the
off-$Z$ index space. The scaling action
\[
   (u,v)\mapsto (r u,s v),\qquad
   m_i\mapsto(s/r^2)m_i,\qquad n_i\mapsto(r/s^2)n_i,\qquad
   (h,l)\mapsto(h/r,l/s)
\]
preserves this locus: the argument pairs and Fourier phase are
unchanged by the indicated substitution, over any extension. This
works for the actual compactly supported cohomology, not just its
numerical trace. Consequently over any fixed frequency with both
coordinates nonzero the fibre has dimension at most $6-2=4$; with
one nonzero it has dimension at most $6-1=5$. The closure of each
such constructible fibre has uniformly bounded degree. Combining
with §4 for the origin and the bounds on $Z$ proves §1.
