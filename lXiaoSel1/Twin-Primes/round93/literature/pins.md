# R93e · Quadratic distances pinned to a plane curve, including bad lines

**Paper candidate; no priority claim.** The question below has *prescribed*
centres P independent of the point set E. Compare [Hanson–Lund–Roche-Newton,
Thm 2](https://arxiv.org/pdf/1412.1611#page=2) and [Murphy–Petridis–Pham–Rudnev–Stevens,
Thm 1](https://arxiv.org/pdf/2003.00510#page=4) for variants with pins in E.
The split graph case is related to [Zhi, Thm 1.1 and (18)](https://arxiv.org/pdf/2610.03819v1).
We need no rational parametrization. This is a **finite field** application of
the transform, not a bound for the fixed-shift prime error.

## 1. The assertion and the obstruction

Let q be a prime power, Q a binary homogeneous quadratic form over \(\mathbb F_q\)
with nondegenerate polar form \(B(u,v)=Q(u+v)-Q(u)-Q(v)\); in characteristic
two this means a nonzero mixed coefficient. Let \(C=\{f=0\}\subset\mathbb A^2\),
where f is nonzero of degree \(D\ge1\). Only its reduced support matters.
Allow any \(P\subset C(\mathbb F_q)\). Exclude an affine line defined over
\(\mathbb F_q\) contained **algebraically** in C with direction \(v\ne0,\ Q(v)=0\).
For rows \((z,t)\in P\times\mathbb F_q\) and columns \(a\in\mathbb F_q^2\) put
\[
 A_{(z,t),a}=1_{Q(a-z)=t},\quad M=A-q^{-1}\mathbf 1\mathbf 1^* .
\]
On counting norms, with \(D_*=\max(D,2)\),
\[
 \boxed{\ \|M\|^2\le C_D q,\qquad C_D=1+2D+9(1+2D_*)^2.\ }           \tag{1}
\]
If the excluded line is present and P contains the line, its q points against
the same q columns, t=0, give an all-\((1-1/q)\) matrix of norm \(q-1\).
For nonempty P a single centre and the largest fibre give norm at least
\(\sqrt{q-1}\) by the Euclidean row length. Thus the order in q for bounded D
and the exceptional-line test, for all centres, are sharp.

For \(E\subset\mathbb F_q^2\), write \(\nu_z(t)=|\{a\in E:Q(a-z)=t\}|\).
Directly by (1)
\[
 \sum_{z\in P,t}|\nu_z(t)-|E|/q|^2\le C_D q |E|,
 \qquad
 \sum_{z\in P}(q-|Q(E-z)|)\le C_D q^3/|E| \quad(E\ne\varnothing).     \tag{2}
\]
For \(|P|\asymp q,\ |E|/q\to\infty\) and D fixed, all but \(o(|P|)\)
centres see \(q-o(q)\) distances. For odd q, \(Q(X,Y)=XY,\ P=E=\{(x,x)\}\)
gives precisely \((q+1)/2\) distances at every pin, so the lower scale q
cannot simply be replaced by a lower power. Note \(M\mathbf1\ne0\):
one may instead centre at the exact fibre probability times \(|E|\) to
gain a factor \(1-|E|/q^2\) on the right of the variance bound, by applying
M to \(1_E-|E|/q^2\). These two centre conventions must not be mixed.

## 2. Reduction to a kernel on C

Over the algebraic closure write \(Q=l_1 l_2\) for independent linear forms.
Delete all geometric components on which either \(l_i\) is constant;
these are exactly the geometric lines with isotropic direction. The union
is Frobenius-stable and the remaining curve has a defining polynomial over
\(\mathbb F_q\) of degree at most D (normalize individual factors and take
their product). Each deleted line not defined over \(\mathbb F_q\) has at
most one rational point, by uniqueness through two distinct points. Hence
there are at most D additional centres. A single centre has squared norm
at most \(2q\), since the uncentred rows have disjoint supports of size at
most \(2q\), and subtraction here is orthogonal projection off the t-constant.
Stacking costs at most \(2Dq\) in **squared** norm; this also covers empty
remaining C. From now on use all rational points of the remaining curve C,
compress to P at the end, and use f for its equation.

Take the unitary t-Fourier transform with nontrivial additive character
\(\psi\). The zero component is gone and the other entries are
\(q^{-1/2}\psi(-\xi Q(a-z))\). In the row Gram the blocks with equal
nonzero frequencies are \(qI\) by nondegeneracy of B. For \(\xi\ne\eta\),
write \(v=(\eta w-\xi z)/(\eta-\xi)\). The phase is
\[
 -\xi Q(a-z)+\eta Q(a-w)
 =(\eta-\xi)Q(a-v)-\xi\eta Q(z-w)/(\eta-\xi).
\]
For \(c\ne0\), \(\sum_a\psi(cQ(a))=\varepsilon q\), where \(\varepsilon=1\)
in the split case (coordinates giving XY), and \(-1\) otherwise (a nonzero
scalar times the norm from \(\mathbb F_{q^2}\); the conjugate linear factors
give the coordinate change). Equivalently each fibre has cardinality
\(q+\varepsilon(q1_{t=0}-1)\). This proof includes characteristic two.

Change index \(\xi\mapsto\xi^{-1}\). The off-diagonal blocks are a
compression of additive convolution on all q indices with block at s equal to
\(\varepsilon\psi(-Q(z-w)/s)\) if \(s\ne0\), zero otherwise. Fourier
transformation reduces its norm to the maximum norm of
\[
 K_\tau(z,w)=\sum_{s\ne0}\psi(-\tau s-Q(z-w)/s).
\]
The zero block is \(q1_{Q(z-w)=0}-1\); its norm is at most \(3Dq\) by Schur,
since each of the two lines through z meets the curve in at most D points,
and \(|C(\mathbb F_q)|\le Dq\). For \(\tau\ne0\), use \(s'=-\tau s\):
\[
 K_\tau(z,w)=\sum_{s'\ne0}\psi\left(s'+\frac{\tau Q(z-w)}{s'}\right).
\]
This is symmetric and real by negating \(s'\). We show
\(\|K_\tau\|\le 9(1+2D_*)^2q\), proving (1).

## 3. Variation even between two different components

Use the ordinary sheaf \(\mathcal B=R\pi_!\mathcal L_{\psi(s+u/s)}[1]\)
on the whole u-line as in [R93d §1](kl-incidence.md), with \(\pi\) the
projection, \(s\ne0\). Compact fibre cohomology occurs only in degree 1
(the pole at infinity is simple). Its trace is minus the Kloosterman sum
also at zero. On the punctured line it has connected geometric monodromy
\(\mathrm{SL}_2\) and a single tame unipotent Jordan block at zero
([Katz, Thm 7.4.3](https://web.math.princeton.edu/~nmk/Katz-GKM.pdf#page=58),
[Thm 11.1](https://web.math.princeton.edu/~nmk/Katz-GKM.pdf#page=93)).

Fix geometric components \(C_i,C_j\). For all but finitely many
\(w\in C_j\), as a function of \(z\in C_i\),
\[
 R_w(z)=\tau(l_1(z)-l_1(w))(l_2(z)-l_2(w))
\]
has a zero on the smooth locus away from **any prescribed finite set**:
\(l_1(C_i)\), even after the deletions, is cofinite by dominance and
constructibility, and \(l_1\) is nonconstant on \(C_j\). Neither factor is
identically zero. Hence \(R_w\) is nonconstant. The pullback of the generic
Kloosterman sheaf is geometrically irreducible, because the Galois group
of a finite function-field extension has image of finite index in the
base Galois group (inseparable part harmless), so the connected algebraic
monodromy is unchanged. At that zero of order m the tame Jordan operator
becomes \(1+mN\ne1\), also if p divides m as coefficients have characteristic
zero. Thus the pullback cannot match any prescribed constituent unramified
off the finite set. This verifies variation on every component pair and in
both directions; the number of exceptions need not be controlled here.

For clarity, iterate compact transformation with the ordinary kernel
\(R_w^*\mathcal B\) and shift [1] at each step. Start at a point sheaf.
A complex with ordinary cohomology zero above 0 and degree 0 of finite support
keeps both properties: in compact hypercohomology before shifting, degrees
above 1 vanish, and the only possible degree 1 contribution is from
\(H_c^2(C,\mathcal H^{-1}\otimes R_w^*\mathcal B)\). Excise the finite
complement of disjoint smooth lisse opens; it does not affect this top group.
Top coinvariants vanish off finitely many w by the preceding variation applied
to the fixed dual constituents. This works on a reducible singular curve.

For \(N=2k\), \(z_0=z_N\) fixed rational, compact Fubini (including the [1]
in each Kloosterman pushforward) gives vanishing above degree \(2N\) on
\(C^{N-1}\times\mathbf G_m^N\) for the unshifted rank-one phase
\[
 W=\sum_{i=1}^N(s_i+\tau Q(z_{i-1}-z_i)/s_i).
\]
Its alternating trace is \((K_\tau^N)_{z_0,z_0}\). The Weil II weight
bound gives at most \(q^N\) per eigenvalue. This is used on the **whole
path**, not on the strata in the next paragraph.

## 4. Cost of the curve equations

For total compact Betti numbers only, replace the curve conditions by
\[
  W+\sum_{i=1}^{N-1}\lambda_i f(z_i)
  \quad\text{on}\quad \mathbb A^{3(N-1)}\times\mathbf G_m^N.
\]
Integrating the affine \(\lambda_i\)'s first gives exactly the previous
complex up to \([-2(N-1)] (-(N-1))\), by linear Artin–Schreier orthogonality,
proper base change for compact supports and extension from the closed locus.
In particular total Betti number is unchanged.

Split each of the \(2(N-1)\) affine plane coordinates and \(N-1\)
multipliers independently according as zero or nonzero. On a torus of
dimension \(n\le4N-3\) with b plane coordinates and r multipliers retained,
the Newton polytope lies in the intercept polytope R with s intercepts
\(+1,-2\), multiplier intercepts \(+2\) and plane intercepts \(+2D_*\).
Indeed either \(1/s_i\) or a multiplier spends one half of the available
intercept, leaving at least half for the polynomial degree. Twice the
coordinate simplex S using the **negative** s axes and all other positive
axes lies in R. By [Wan–Zhang, Notation 1.3.5 and Thm 1.3.6](https://arxiv.org/pdf/2501.12623v1#page=7),
monotonicity of mixed volumes bounds the total Betti number by
\[
 (1+n/2)n!\operatorname{vol}R=(1+n/2)3^N 2^r(2D_*)^b.
\]
In fact each mixed term with i copies of S has coefficient \(2^{i-1}\)
and costs at most one half of the normalized volume. If the support has
rank \(r'<n\), split its saturated lattice off by a unimodular basis
change. The free torus contributes \(2^{n-r'}\) by Künneth. Project the
support injectively onto \(r'\) original coordinates by setting the other
variables to 1: the resulting full-rank phase is a finite toric isogeny
pullback of the active phase, so its total Betti number is at least that
of the active one (Smith form; inseparable powers induce universal
homeomorphisms, prime-to-p powers have the constant direct summand).
This is [R92f §2](../../round92/literature/rational.md) with both signs of
s allowed. Omitted intercept sums are each at least two and absorb the free
torus cost.

Summing strata by excision gives an upper bound
\((1+2N)3^N[3(1+2D_*)^2]^{N-1}\). Thus \(\|K_\tau\|^N\le
\operatorname{tr}K_\tau^N\) is at most this expression times \(|C(\mathbb F_q)|q^N\).
Take N-th roots through even integers at fixed q, giving the claimed bound.
