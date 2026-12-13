# Parallel wild poles with nonconstant tangential coefficient

**Paper candidate for checking.** This is a two-dimensional extension of
[isolated-vertex.md](isolated-vertex.md). The new work is a local
Fourier bound (§2), its averaged collision calculation (§4), and
the parameter transfer, not a new prime gap. We claim neither priority
nor verification of the final 168 inequality.

## 1. Precise scope

Use $\Delta_l$, the coherent classes, and either $\Lambda$ or the true
three-prime sequences of [packet-primes.md](packet-primes.md) §1.
The claim here is its estimate (1) for all squarefree $l$ satisfying
\[
 l\le X^\theta,\qquad \prod_{p\mid l,\ p>X^\delta}p\le X^{.2988},\qquad
 .525\le\theta<\theta_2=\frac{457}{870}=.5252873563\ldots,\qquad
 0<\delta\le\min(10^{-7},(\theta_2-\theta)/10).                               \tag{1}
\]
In particular one may take $.52528$ and $10^{-7}$. The variables
$k,k'$ of [smooth-numerator.md](smooth-numerator.md) §4 are now kept
**jointly**. We need no claim of a two-dimensional Fourier bound for
arbitrary trace functions. The two other frequency variables $h,\nu$
are held fixed during the local argument.

Sources and dependencies: joint-incidence §§1–5 and smooth-numerator
§§1–4 (the latter only through (7)), plus the pinned [182 expository
bundle](https://math.ucla.edu/~sharifi/AI/prime_gaps_182_expository_bundle.pdf#page=97)
SHA256 5362E977880AF92A73A79B411A9C66DAF0B93AF4EC0ED6BEC320090386F4B881.
We adapt the second companion §§4,7,8 (combined PDF pp.97–99,
104–108); its four-cycle proposition is **not** our local statement.
The inputs include Laumon's Fourier compatibility, equivalence and
stationary phase as cited in that §4, the purity and intermediate
extension inputs there, [Fu, Proposition 0.8](https://arxiv.org/pdf/math/0702436#page=13)
and [Sawin–Forey–Fresán–Kowalski, Quantitative Sheaf Theory](https://arxiv.org/abs/2101.00635)
as detailed in the companion's §4.3. For simplicity, read all geometric
claims over the algebraic closure, and geometric simple constituents
after extension of the coefficient field. All frequencies for Fourier
bounds are ordinary additive frequencies, without a normalizing scalar.

## 2. Local claim: any one simple pole line suffices

Fix at most eight affine translates, allowing repetitions. At a large
prime $p$, take the product of
\[
        {\rm Kl}_3\!\left(C
           \frac{(x+a)(y+b)}{y-x+b-a};p\right)                              \tag{2}
\]
or their conjugates, one for each translate $(a,b)$, with fixed
$C\in\mathbf F_p^\times$. Extend each factor by zero where its
argument vanishes or is undefined. Suppose one difference $b-a$
occurs exactly once. Then the complete Fourier sum in $x,y$ is
\[
                  O(p)+O(p^{3/2})1_{\mathcal E}                             \tag{3}
\]
for a set of $O(1)$ frequency pairs. The constants are absolute.
The conclusion also holds under any common invertible affine coordinate
change. Every occurrence of an exceptional set below is permitted to
depend on local parameters; its **cardinality** must be uniform.

To prove (3), use the pure weight-zero rank-three Kloosterman sheaf
on the multiplicative group and its dual for complex conjugation.
On the common open $U$ all factors are lisse. Form the tensor
$\mathcal G$ there, and $P={\rm IC}(\mathcal G)=j_{!*}(\mathcal G[2])$.
All simple constituents of $P$ have full support. Their ranks,
the complexity of $P$, of the constituents, and of their plane
Fourier transforms are uniformly bounded: (2) has fixed degree,
and the open set and graphs are described by boundedly many equations
of fixed degree after adjoining inverse variables. Apply the
quantitative operations and support-degree bounds of the cited
companion §4.3, in particular its applications of Theorems 6.8,
6.15, 6.23 and Propositions 6.21, 6.24 and 7.18 of quantitative
sheaf theory. Thus every possible irreducible Fourier-support curve
has degree $<p$ once $p$ is sufficiently large.

Two inertia tests apply to each constituent.

* On a generic ray $(t,zt)$, with $z$ transcendental, every argument
  has a simple pole at $t=\infty$. Fu's formula at infinity, for
  $p>3$, gives only slope $1/3$ there. All slopes of the tensor
  and of its constituents are therefore at most $1/3$, because
  higher ramification groups above that break act trivially.
* For the simple pole line chosen above take coordinates
  $u=x+a$, $v=y-x+b-a$. The corresponding rational argument is
  $C(u^2/v+u)$. On the transversal $u=u_0$ at a generic constant
  $u_0\ne0$ the other factors are lisse at $v=0$: avoid the
  finitely many zeros; no other pole line agrees with this one.
  By [Fu, Prop. 0.8](https://arxiv.org/pdf/math/0702436#page=13),
  after $v=T^3$ the wild characters here have phases
  \[
                  \frac{\pm 3\zeta (C u_0^2)^{1/3}}{T},
                          \qquad\zeta^3=1,                                  \tag{4}
  \]
  with sign determined by duality. Indeed the unit in the cube
  root of $C(u_0^2/T^3+u_0)$ is $1+O(T^3)$ after extracting its
  leading term. Distinct coefficients of $1/T$ give distinct wild
  characters, since a nonzero simple pole cannot be an
  Artin–Schreier coboundary. Every positive-rank constituent
  restricted to the punctured transversal has only characters from
  this list on wild inertia. In particular it has **no** tame part
  there. This assertion may be read on the common smaller dense open
  where the pure constituent decomposition is lisse; only finitely
  many choices of $u_0$ can force a whole transversal into the boundary.

A punctual Fourier constituent is impossible because its inverse is
a linear Artin–Schreier sheaf, lisse at the finite line. For a nonlinear
Fourier-support curve, use the projection argument of the cited
Lemma 7.1. For clarity its first part needs only **absence of slope
one**, not full tameness: writing the irreducible equation as $f=0$
of degree $D<p$, projection to $\xi+z\eta$ is finite of degree $D$.
The Gauss map is nonconstant (a constant tangent direction in degree
$<p$ would force a polynomial in a single linear form), and the Euler
derivative $\xi f_\xi+\eta f_\eta$ does not vanish identically on
this curve. Otherwise it is a scalar times $f$, which forces $f$
homogeneous since $D<p$, hence linear over the algebraic closure.
Thus for generic $z$ there is a smooth critical point in the lisse
locus with nonzero critical value, excluding the finitely many
singular, nonlisse and Euler-vanishing points. Its ramification index
lies in $[2,D]$, prime to $p$. The finite pushforward of the
intermediate extension has a nontrivial tame block at this nonzero
value, coming from the local permutation representation of the
ramified sheets. It survives because it has no inertia invariants
and is a direct summand of the punctured local pushforward. The
one-dimensional Fourier stationary-phase decomposition gives a
nonzero slope-one summand at infinity. Linear Fourier compatibility
with the ray, as in (7.3) of the cited companion, contradicts the
first inertia test. This rules out nonlinear curves.

Finally the inverse of a sheaf supported on any affine line is,
on a dense open, a linear Artin–Schreier twist of a sheaf pulled
back from a linear form; this is (7.4) of that companion. In the
coordinates $u,v$ write its argument as $A u+B v+C_0$, with
$(A,B)\ne(0,0)$. If $A\ne0$ this is lisse at $v=0$ on a generic
constant transversal. If $A=0$ the local wild characters at
$v=0$ are the same for all generic $u_0$, since the additive
twist is lisse there. Both alternatives contradict (4): two
generic $u_0$ with distinct squares give disjoint lists. This
step uses variation **along** a pole, not absence of parallelism.

We have excluded all lower-dimensional Fourier supports. The same
strict-support and weight calculation as in the cited §8.1 applies:
$P$ is pure of weight two, its plane transform of weight four,
and both are sums geometrically of full-support intermediate
extensions. In ordinary degree $-2$ the transform has trace $O(p)$;
in degree $-1$ its trace is $O(p^{3/2})$ on a bounded finite set.
Ordinary degree zero is absent. In fact on the boundary of a
full-support intermediate extension on a smooth surface strict
support forces degree $-1$ to have support of dimension zero;
its size and stalk dimensions are bounded by the cited quantitative
bounds. On the physical side the trace of $P$ agrees with our product
on $U$, and off $U$ the difference has absolute sum
$O(p)+O(\sqrt p)$, by the same calculation with weight two over
the $O(p)$ excluded points. Thus zero extension is allowed in (3).
Finitely many small primes are absorbed into the absolute constant.

## 3. Arithmetic preparation and two-dimensional differencing

Use the proof of isolated-vertex §1 with the upper threshold of the
old test moved to $\gamma=.4013$. At $s\le.525-10\delta$ take
packet-primes directly. In the small extra range put $G=4s-2$.
Now $G\in[.099996,.101150)$, the lower and upper Type III tests
are respectively $<.30245$ and $>.32333$, and
$6s-2.5(.4685)+7\delta<1.981<2$ (the last inequality is what
balanced requires). At $\gamma\ge.4013$ we still have
$G+10\delta\le 2\gamma-.6-G-13\delta$.
For $.4\le\gamma\le.4013$ retain (2) of isolated-vertex, in particular
$d\ge .4-G-12\delta>.2988$, so all three prefixes are available.
All levels and residue restrictions refer to the originally selected
modulus, not one chosen after a Cauchy inequality.

Use the arithmetic notation from smooth-numerator §§3–4, except
write $K=K_0$. Temporarily $b$ denotes a **saving exponent**:
\[
 b=(3G-.2)/15-3\delta\in(.00665,.00690),\quad
 R=6G-.6+66\delta,\quad b-R=23.2(\theta_2-s)-69\delta>100\delta.             \tag{5}
\]
The completion axis error from (6) in that note saves more than
$.096$ against $1/t^2$, since $2A-d\le3G-.4+32\delta$.
As there, the bound before differencing, relative to $N^2z$, is
\[
   \mathcal R\preceq X^R/(zf w_2t)^2
\]
for the principal term of that (6). When $\mathcal R t^2\le
X^{-\delta}$ finish trivially. Otherwise
\[
 X^{.395}\le Q,\qquad Qg'\preceq X^{.2+2G+22\delta}\le X^{.40231},
 \qquad g'\le w_2\le X^{.0036},
 \qquad X^{G+10\delta}w/f\preceq K\preceq X^{.2024}.                          \tag{6}
\]
Indeed the first expression in smooth-numerator (7) gives the lower
bound $2d-2A-\delta$ for the exponent of $Q$, and $f\mid w$.
The savings $\preceq$ can be taken with all fixed power retreats
arbitrarily small compared with $\delta$.

Apply the Cauchy inequality to the signed dyadic blocks of the input
$u$ **before** completing the rows, at logarithmic cost. Hence both
indices $u,u'$ have size $U$ in each square. Fix the completion
frequency $(h,\nu)\ne(0,0)$ and write $d_*=(h,\nu,Q)$.
Discard $\nu=0$ via the axis cost, and $d_\nu=(\nu,Q)>X^{.01}$
via the weighted mass argument of smooth-numerator (6), with saving
$.01$ on its first term. Indeed for a fixed pair of divisors
$d_*\mid d_\nu\mid Q$, $d_\nu\mid\nu$, $d_*\mid h$, the normalized
nonzero-coordinate count weighted by $d_*$ is $\ll1/d_\nu$;
the axes cost $O((L_1+L_2)/Q)$ since $d_*\le d_\nu$.
There are only subpower many choices. Treat every prime dividing
$d_\nu$ trivially at the entrywise cost, after normalizing the whole
matrix by $Qd_*$. For other odd $p\mid Q$, use the main term of
(9) of smooth-numerator with
\[
           x=(k+B')/(w_2u)-h/\nu,\quad
           y=(k'+B')/(w_2u')-h/\nu .
\]
It is exactly (2) without translation and with a nonzero $C$
including the CRT twists. The remaining terms are bounded by
$O(p^{-1/2})$ away from the three lines $x=0,y=0,x=y$ and by
$O(1)$ on them.

As before expand over disjoint correction divisors $c,e$, respectively
for the first and second type. If $ce>X^{.020}$, assign every exceptional
prime of $e$ to a line. For $e_1$ from $y=0$, $e_2=e/e_1$ from the
other two lines, the number of possible $k,k'$ costs
$\preceq(K/e_1+1)(K/e_2+1)$, first choosing $k'$. After multiplication
by $c^{-1/2}$ this gives $\preceq K^2 X^{-.010}$ by (6).
Otherwise fix the prime assignment. Include the factor
\[
       a_*=\operatorname{lcm}((2,Q),d_\nu,c,e)\,g'\le X^{.034}
\]
in the first period. As in isolated-vertex §2, this includes both
coprimality masks and all corrections. Its bounded periodic factor
may be arbitrary. The factorizations into $q_1,q_2,q_3,q_4$ of $Qg'$
below may be chosen **independently** of $u,u'$: they use only the
above divisors and the fixed scales.

Fix $u,u'$. Difference the normalized smooth sum over $k,k'$ by
shifts $q_i(j_i,j_i')$ at step $i$, $1\le j_i,j_i'\le H_i$,
where $H_i=\lfloor K/q_i\rfloor$ for $i=1,2,3$. Cauchy in the
$O(K^2)$-sized support after pulling out the bounded $q_i$-periodic
factor gives a diagonal cost $\preceq H_i^{-2}$ and the average
over nonzero **pairs** of differences $(r_i,s_i)$ in the box
$[-H_i,H_i]^2$. Either component may vanish. Repeating with Cauchy
on previous averages, the normalized two-variable sum is bounded by
\[
       \preceq\sum_{i=1}^3 H_i^{-2/2^i}
               +\left(\operatorname{Avg}_{(r_i,s_i)}|\mathcal C|
                  \right)^{1/8}.                                           \tag{7}
\]
Here $\mathcal C$ is the normalized smoothly weighted sum of the
eight translated factors or their conjugates on $q_4$. The two initial
one-variable weights and their translates give a smooth weight with
the necessary derivative bounds. The normalization of the shift
average can use $\prod_i H_i^2$, up to a constant factor.

For a bad-prime divisor $d_b\mid q_4$ containing all primes without
an isolated pole, we get
\[
    |\mathcal C|\preceq
       \min\!\left(1,\ d_b\,q_4/K^2+\sqrt{d_b/q_4}\right).                    \tag{8}
\]
Indeed the trivial local estimate at each bad prime and (3) at
other primes give a complete bound $\preceq q_4d_b\sqrt{e_0}$
if the finite exceptions are selected on $e_0\mid q_4/d_b$.
For each such assignment at most $O(1)^{\omega(e_0)}$ residues of
the frequency pair modulo $e_0$ are allowed. The unnormalized
Fourier weights of the smooth physical window have absolute mass
$\preceq (K+q_4/e_0)^2$ on these residues by elementary completion,
also for $K>q_4$. Divide by $q_4^2K^2$ and use the two endpoints
$e_0=1,q_4/d_b$ for the respective terms, paying divisor costs.

## 4. The bad-line divisor, with a genuine denominator average

For $p\mid q_4$ the three displacements of a pole line, up to one
common nonzero multiple and a sign, are
\[
            x_i=q_i(u' r_i-u s_i)\pmod p .
\]
These are displacements of the **line**, not of its two separate
coordinates. Since $p$ is odd, the first four values
$0,x_1,x_2,x_1+x_2$ have a simple vertex whenever $x_1x_2\ne0$:
use 0 if $x_1+x_2\ne0$, else $x_1$. As in isolated-vertex §3,
failure to retain that vertex among the eight forces a relation
\[
 x_1=0,\quad\text{or}\quad x_2=0,\quad\text{or}\quad
                     x_3=\lambda x_1+\mu x_2,\quad
                 \lambda,\mu\in\{-1,0,1\}.                                 \tag{9}
\]
Assign a failing prime to one of these relations, with priority to
the first two. Include the assignments in the divisor sum at subpower
cost. We may take $d_b$ to be the product of all primes failing this
specific choice of simple vertex; we need not recover another vertex
when this rule fails.

First consider $w/f\le X^{.027}$. In the trivial bound we may discard
$t>X^{.008}$: summing $X^R/t^2$ there saves a power since $R<.00690$.
We may also discard $U<X^{.056}$. Indeed in (7) of smooth-numerator
the true numerator-pair cost retains the additional factor
$(U w z w_2 t/(H_GV))^2$. Here $H_GV\ge X^{.099}$ up to small
retreats, because the private overlap called $G$ in joint-incidence
§§2–3 is $\ll N/Q_{\rm shared}\le X^{2\delta+o(1)}$ before
transfer. It costs at most its cube from $HV_*$, whose exponent
is at least $4s-2$. Thus the actual upper bound, multiplied by
$t^2$, on this discarded portion is
\[
  \preceq X^{R+2(.056+.027+.008-.099)}=X^{R-.016}.
\]
The factors $z,f,w_2$ have cancelled in this last calculation.

In the remaining case $U\ge X^{.056}$, average (7) over $u,u'$,
charging the cost $\preceq z^2 U^2$ as in (4) of smooth-numerator.
The signed coefficients require no structure: take absolute values
outside the two numerator sums. By Hölder the eighth root may be
put **after** the normalized average over $u,u'$. Treat all unit
conditions as imposed on the original terms; for upper counts of
residue constraints enlarge the remaining box. In particular the
normalization here is $U^2$ and not the cardinality of an unknown
coefficient support.

For a fixed bad-prime assignment, write each congruence (9) as
$u'R_p-u S_p=0$. In type 1 or 2, $(R_p,S_p)=q_i(r_i,s_i)$.
In type 3 it is the corresponding difference of three vectors
with last coefficient $q_3$. Separate primes where both components
are zero modulo $p$: denote their products in the three types by
$c_1,c_2,c_3$ and the product of all other assigned primes by $c_0$.
Thus $d_b=c_0c_1c_2c_3$. In every nonempty case both components are
nonzero in the $c_0$ congruences because $u,u'$ are units.
For fixed shifts and $u$ they impose one residue for $u'$ modulo
$c_0$, giving normalized count $\ll1/c_0+1/U$.

Moreover $c_i\mid(r_i,s_i)$ for $i=1,2$, so $c_i\le H_i$ since
a difference pair cannot be $(0,0)$. Their two vector congruences
together cost $O((c_1c_2)^{-2})$. With these first two differences
fixed, the congruences at $c_3$ determine one residue pair for
$(r_3,s_3)$ modulo $c_3$. Thus when $c_3\le H_3$ and $c_0\le U$
the normalized proportion is
\[
     \ll 1/(c_0 c_1^2 c_2^2 c_3^2) \le 1/d_b.
\]
If either size restriction fails, it is
$\ll H_3^{-2}+U^{-1}$. In particular the fallback for a large forced
divisor in the **third** vector is square-size, not one-dimensional.
Apply (8) in the former range and the trivial bound in the latter:
\[
 \operatorname{Avg}_{u,u'}\operatorname{Avg}_{(r_i,s_i)}|\mathcal C|
     \preceq q_4/K^2+1/\sqrt{q_4}+1/H_3^2+1/U.                               \tag{10}
\]
No independence between primes of an actual integer or independence
of the coefficients was used.

Take the first three periods crossing $G-b,G-2b,G-4b$ successively,
with $a_*$ already placed in the first period. All remaining primes
are at most $X^\delta$, so
\[
 H_i\gg X^{2^{i-1}b+8\delta},\qquad
       X^{.138}\le q_4\preceq X^{.2-G+7b+22\delta}.
\]
Here $3G-7b+3\delta<.257$; the lower bound uses (6).
Consequently $\log_X(K^2/q_4)$ is at least
$3G-.2-7b-2\delta=8b+43\delta$ before the small retreats. Since
$8b<.0552<.056$, (10) and (7) save at least $b$ in the exponent.

## 5. Wide numerators, and putting the blocks back

For $w/f>X^{.027}$ there is no need to demand $U\ge X^{.056}$.
Use **three periods each crossing $.069$**; the first starts with
$a_*$. They leave
\[
       X^{.187}\le q_4\le X^{.19532},\qquad
       K\gg X^{.12699},\quad H_i\gg X^{.0579}.
\]
For fixed $u,u'$, group bad primes directly according to the three
types in (9), with products $d_i$. With all $s_i$ fixed the equations
impose successively one residue for each $r_i$ modulo $d_i$. Hence
the proportion is $\ll 1/d_b$ if all $d_i\le H_i$ and otherwise
$\ll\sum 1/H_i$. This gives the counterpart of (10) with
$\sum 1/H_i$ in place of $1/H_3^2+1/U$. Every term saves more
than $.0552$: in particular $2(.12699)-.19532=.05866$. The
diagonal terms in (7) also suffice.

Thus in either range, for each nonzero frequency and term of the
expansion not discarded earlier, the true cost is
$\preceq Qd_*(z U K)^2 X^{-b}$. Use smooth-numerator (6) and
(7) with (5) above. The trivial-frequency ranges and both types
of discarded corrections save a power as already shown. All the
principal estimates retain $t^{-2}$, except that the long-$t$ tail
was already summed. The zero mode retains the old $1/t$ summation
and strict slack $\delta$; all other sums, retreats in relation to
$\delta$, and restoration of the arithmetic coefficients follow
smooth-numerator §6. This completes the paper argument for (1),
using the explicit geometric inputs in §2.

**Limitations.** We do not have (1) on arbitrary moduli or for an
independent maximum over classes. In the 37-dimensional trial there
are retained pairs whose selected moduli go up to $X^{.537}$; (1)
does not pay that entire residual. The exact finite checks in
[pole_lines.py](pole_lines.py) concern exponent inequalities, vector
collisions and local algebra only, and are not substitutes for the
analytic or sheaf arguments.
