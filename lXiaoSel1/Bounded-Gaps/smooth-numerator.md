# Retaining a smooth numerator inside a completed incidence matrix

**Paper candidate for independent checking.** The gain over the
$.525$ threshold in the preceding calculation is a *power*, not a
log factor, but it is small and restricted to a family of moduli.
No proof of a prime gap of 168 or claim of priority is made here.

## 1. Target and change of method

Use $\Delta_l$ and the coherent prime-by-prime unit residues of
[packet-primes.md](packet-primes.md). Fix $\delta=10^{-6}$.
The claim of this note is that for squarefree
\[
         l\le X^{.52503},\qquad
         \prod_{p\mid l,\ p>X^\delta}p\le X^{.2998}                            \tag{1}
\]
the estimate
\[
              \sum_l \tau(l)^F|\Delta_l(f)|\ll_{A,F} X(\log X)^{-A}             \tag{2}
\]
holds for each fixed $A,F>0$, both for $f=\Lambda$ and for the
three-prime choices in packet-primes §1. No maximum over independent
residues at each $l$ is asserted. The individual prime $p$ may have a
different residue from any other prime; a single residue per $p$ must
work throughout the sum.

We use [joint-incidence.md](joint-incidence.md) §§1–5 with its
numbering, including both variable private factors, the colouring,
rational frequency and transfer of log-small primes. In its §6,
instead of taking an operator norm at every Fourier mode, keep the
actual short numerator $k$. Its weight is smooth even after separating
the row variables. Off the zero mode the entries as functions of $k$
are essentially fractional-linear pullbacks of $\mathrm{Kl}_3$, so we
can difference in $k$ on relatively smooth moduli. We still use the
old positive Gram bound on the zero mode.

The local input is the [182 companion, pp.6–8, especially (3.7)–(3.8)](https://math.ucla.edu/~sharifi/AI/prime_gaps_182_expository_bundle.pdf#page=58),
PDF pp.58–60, identically pinned in joint-incidence. For the
differencing use [DHJ Polymath, Theorem 6.15, Proposition 6.9 and
Remark 6.23](https://arxiv.org/pdf/1402.0811#page=78), local
source/polymath8a.pdf SHA256
F4B4556F9451EA0524B974376B9DBE4478FAF3734847897460274F6BAE98B65C.
We assume neither the global distribution theorem of the companion
nor a numerical conclusion about prime gaps.

## 2. The short corner

For $s=\log_X l\le .52499$ use packet-primes with the same $\delta$.
Above .52499 reproduce its scale classification. The large-free
argument still has $.4+.52503<1$, and the three-factor calculation
at $\rho=.1005$ can keep its divisor with exponent in
$[.306-\delta,.306]$: the required lower limit is at most .30142
and the upper at least .32411. For shorter bilinear exponent
$\gamma\ge.4685$ the elementary test of packet-primes §3 still holds
since $6(.52503)-2.5(.4685)+7\delta<1.98$. Thus we only discuss
$\gamma\in[.4,.4685]$ on $.52499<s\le.52503$.

As there put
\[
 u_0=.5-\gamma-2\delta,\quad r_0=s-\gamma+\delta,\quad
 G_0=4s-2+9\delta.
\]
Among the primes $\le X^\delta$ cross $u_0$, then total $r_0$,
then use a disjoint prefix crossing $G_0$. Call the actual first,
first two together and third exponents $u,r,g_0$. Each excess is at
most $\delta$, and
$r_0+G_0+2\delta\le s-.299868<s-.2998$.
The private variable has exponent $r$, its second factor exponent
$v=r-u$, the shared variable exponent $s-r$ and the divisor
$D$ used for incidence exponent $d=s-r-g_0$. In particular **all
primes outside this divisor** are $\le X^\delta$. Following the
transfer in joint-incidence §2, keep a divisor in its original range
containing the entire nonsmooth part. This is possible as the old
one still divides the new shared variable and the transferred
factor is log-smooth. Make this choice canonically on each new shared
variable, so it does not introduce row dependence in the incidence
argument. In the estimates below transfer, dyadic and truncation losses
can be made arbitrarily small compared with $\delta$; see §6 for
the order of choices.

For $\gamma\ge.40030$ the old test suffices:
$G_0+\delta\le2\gamma-.6-(4s-2)-13\delta$.
Now suppose $.400\le\gamma\le.40030$.
Use the notation of joint-incidence §§1–6 and write $\preceq$
for fixed polylogarithms, $X^{o(1)}$, and arbitrarily small fixed
power losses as there. In the *untransferred* exponents
\[
 \begin{split}
 &.299868\le d\le .300330,\qquad
 .099970\le\gamma-d\le .100132,\\
 &\log_X(HV_*)=2s-1+(\gamma-(s-r))+2v\le .100130,\\
 &\log_X(HV_*D/N)\le-\delta.                                                \tag{3}
 \end{split}
\]
Indeed, writing $r=s-\gamma+\Delta$ with
$\delta\le\Delta\le2\delta$, the last left side is
$2s-1+2v-g_0\le-\delta$. The lower bound on $2v$ in
joint-incidence (1) has slack $1-2\gamma-2u\ge2\delta$.
Also $q+2r<.66$ in exponent notation ($q=s-r$), as in
packet-primes §3. Thus **all steps through joint-incidence (8)**
are still available; the last estimate in that argument is what
must change. In particular $K_0=Nw/(Df)$ in that argument dominates
$\Lambda X^\epsilon$ with power slack, by (3).

## 3. The vector actually occurring in the row completion

Retain a block of joint-incidence §6:
\[
  q'=\mathfrak m/g',\qquad
  \mathfrak m\asymp MH_GV/(Dz),\qquad
  \Lambda=H_GV/(wz),\quad
  K_0=Nw/(Df),\quad U\preceq\Lambda/(w_2 t).
\]
Here $t$ denotes the divisor of the row variable from the Möbius
inversion there, not the integer being counted. Superscript $*$ on
$V_*$ refers to the original product of two private scales;
$H_G V\ll H V_*$ before the negligible retreats. The modulus $q'$
is squarefree and $X^\delta$-smooth: the shared part left after
removing $D$ and both private parts are smooth. Its prime factors
are disjoint from $g'$ by squarefreeness of $\mathfrak m$.

As in that proof use Fourier series on the two normalized row
coordinates $E/(D/(wt)),j_0/(D/w)$ to separate
$\Phi(f(j_0 t w_2 u+t E k)/N)$. The extra fact needed now is that
the input vector after separation can be taken in the form
\[
 r(b)=\sum_{\substack{|u|\asymp U\\ (u,q')=1}}
       c_u\sum_k \beta_u(k/K_0)1_{(k+B',g')=1}
                 1_{b=(k+B')/(w_2 u)\bmod q'},\qquad |c_u|\preceq z .          \tag{4}
\]
The $\beta_u$ are compactly supported smooth functions with bounded
derivatives of every fixed order, uniformly in $u$. To see this,
insert a smooth compact cutoff on $k/K_0$ equal to one on the
original support. The rescaled argument has coefficients bounded
by constants since $tw_2 U\ll K_0$. All mixed derivatives on
the three normalized coordinates are therefore bounded. Integrating
by parts in the row coordinates leaves summable Fourier coefficient
bounds also after arbitrary fixed differentiation in $k/K_0$.
Factor off one common summable weight such as
$(1+|m_1|+|m_2|)^{-4}$ and use Minkowski in the row norm.
All other restrictions are input masks on $u$, the displayed
coprimality, or row masks already dropped by positivity. In
particular the arbitrary $c_u$ are **not** coefficients depending
on $k$. No smoothness of the original primes or of those $c_u$ is
required here.

Write $L_1=D/(wt),L_2=D/w$ and $Q=q'$ locally. We must bound
\[
    \sum_{E,j}\Psi(E/L_1,j/L_2)
          \left|\sum_{b\bmod Q}
               1_{(Ej+E^2 b,Q)=1}\,e_Q(A/(Ej+E^2 b))r(b)\right|^2            \tag{5}
\]
for a smooth compact positive majorant, fixed unit $A$ and
$e_q(x)=\exp(2\pi i x/q)$. The desired bound for each block is
$N^2 z$ with a power saving, summable with the previous divisor
costs. The zero frequency in completion of $(E,j)$ is bounded by
\[
       \ll L_1 L_2\|r\|_2^2
       \preceq (D/w)^2 K_0 z^2\Lambda/(w_2t)
       \le N H V_* z D/(w^2 f w_2 t) .
\]
Here use the zero Gram bound of the companion, its Lemma 5.1 and
joint-incidence (9); (3) suffices. Any subpower scale factors in this
and later inequalities are understood via $\preceq$.
It remains to bound the nonzero frequencies of (5).

## 4. Accounting for the nonzero modes

Write $(h,\nu)$ for the integer Fourier variables dual to $(E,j)$.
In the completed Gram matrix $D_Q^{h,\nu}$ of the companion the
local parameters at $p\mid Q$ are multiplied by the unit $(Q/p)^{-1}$
in the characters. In particular vanishing of $h-\nu b'$ is
unchanged. At a nonzero local frequency the entries are $O(p)$
by (3.7)–(3.8); at the common zero use $O(p^2)$. Thus with
$d_*=(h,\nu,Q)$ the crude entry bound is $\preceq Qd_*$. For
$\max(|h|,|\nu|)>0$ the total completion mass with this gcd is
bounded by
\[
 \frac{L_1 L_2}{Q^2}
 \sum_{(h,\nu)\ne(0,0)}d_*\,|\widehat\Psi(hL_1/Q,\nu L_2/Q)|
            \preceq 1+(L_1+L_2)/Q.                                         \tag{6}
\]
Indeed sum over $j_*\mid Q$ with $j_*\mid h,\nu$ at cost $j_*$;
the nonzero pairs at that step cost
$O(1/j_*+(L_1+L_2)/Q)$ after normalization by rapid decay,
including either coordinate axis. Requiring $d_*>Z$ replaces the
first 1 on the right by $1/Z$, since one can count by the exact
gcd and then relax to multiples. All divisor counts here are
subpower.

The term from $L_1+L_2$ in (6) is harmless: even using the
$\ell^1$ bound $O(zUK_0)$ with subpower losses, its contribution
relative to $N^2 z$ is
$\preceq (H V_*)^2/(Dt^2)\le X^{-.0996+o(1)}/t^2$
before small retreats. For the $Q$ term the corresponding ratio is
\[
 \mathcal R=\frac{Q(H_G V)^2}{D^2 z f^2 w_2^2 t^2}
   \ll\frac{M(HV_*)^3}{D^3 z^2 g' f^2 w_2^2 t^2}
   \preceq \frac{X^{.000786}}{z^2 g' f^2 w_2^2 t^2}.                          \tag{7}
\]
Indeed the exponent is at most
$.600+3(.100130)-3(.299868)=.000786$. In particular we may
discard $d_*>X^{.001}$ at a power saving. When
$\mathcal R t^2\le X^{-.0001}$ nothing remains. Otherwise, allowing
tiny retreats,
\[
 \begin{gathered}
   X^{.39935}\le Q\le X^{.40030},\qquad
   f,w_2\le X^{.00045},\qquad g'\le w_2,\\
   X^{.09945}\le K_0\le X^{.2004},\qquad L_1,L_2\le X^{.3004}.               \tag{8}
 \end{gathered}
\]
The lower bound on $Q$ uses the first expression in (7), the upper
uses $Q\ll MH V_*/D$. The $K_0$ bounds use (3) and
$1\le w\le |y|\preceq H V_*$. In this remaining range the second
term of (6) is negligible even relative to $X^{-.001}$.

Fix $(h,\nu)$ with $d_*\le X^{.001}$ and the two outer indices
$u,u'$ in the quadratic form of (4). We will gain $X^{-.001}$,
up to $\preceq$, relative to $Qd_* K_0^2$ in the sum over the two
smooth numerators $k,k'$. Treat 2, if present, trivially, a bounded
factor. For the second column $b'=(k'+B')/(w_2u')$ let $d_1$ be
the product of odd primes of $Q/d_*$ for which $h=\nu b'\bmod p$.
For each such prime $\nu$ is a unit. If $d_1>X^{.001}$ the number
of allowed $k'$ is $\preceq K_0 X^{-.001}$ by counting one
progression per possible divisor $d_1$ and using (8). Use the
entrywise bound on these terms. Otherwise fix $k'$ and regard
$d_1$ as another factor to be treated trivially.

## 5. Korobov-type differencing on the numerator

At every remaining prime $p\mid Q$ we have $h-\nu b'\ne0$. After
dividing by $p$, the local entry as a function of
$b=(k+B')/(w_2u)$ is
\[
     \mathrm{Kl}_3\left(A_p
             \frac{(h-\nu b)(h-\nu b')}{b'-b};p\right)
                   + O(p^{-1/2}) + O(1)1_{\mathcal E_p}(k).                 \tag{9}
\]
Here $A_p$ is a unit, absorbing CRT twists, and $\mathcal E_p$
has bounded size. A reversal or conjugation of both characters
is immaterial. More precisely take for the first term the
middle-extension trace of the indicated pullback, set
$\mathcal E_p$ to include the pole and any zero, use the exact
second term $-S_\nu(b'-b)/p$ away from those exceptional points,
and take the remaining difference at the exceptional points.
The rational sum $S_\nu$ of (3.7) is $O(\sqrt p)$ there by the
ordinary Weil bound (the inverse-square coefficient is nonzero
for $b\ne b'$, and $p$ is odd). The original diagonal is bounded
after division by $p$, since the common zero has been removed.
The fraction in (9) is a genuine projective automorphism:
its derivative numerator in $b$ is $(h-\nu b')^2$, a unit.
Thus the trace is a bounded-conductor geometrically irreducible
rank-three sheaf by Polymath8a Proposition 6.9 and change of
coordinate on the projective line. In particular it has no
polynomial phase component of any degree.

Expand the product of (9), marking by $c$ the product of primes
using the $O(p^{-1/2})$ correction and by $e$ those using the
exceptional-point correction. These are disjoint divisors of $Q$.
If $ce>X^{.002}$, the normalized sum over $k$ in such a term
costs at most
\[
            \preceq c^{-1/2}(K_0/e+1)\preceq K_0 X^{-.001}.
\]
Indeed the exceptional factors allow only $O(1)^{\omega(e)}$
residue classes. There are subpower many assignments in total.
On the remaining terms put
\[
        a_*=\operatorname{lcm}((2,Q),d_*,d_1,c,e)\,g',
        \qquad Q_0=Q/\operatorname{lcm}((2,Q),d_*,d_1,c,e).
\]
Then $(a_*,Q_0)=1$ because $g'$ is coprime to $Q$.
Fix $k\bmod a_*$. This freezes every trivial and correction
factor, as well as $1_{(k+B',g')=1}$. The length on that progression
is $N_0=K_0/a_*$. The bounds just obtained imply, for large $X$,
\[
 X^{.0949}\le N_0\le X^{.2004},\qquad
              X^{.3952}\le Q_0\le X^{.40030}.                               \tag{10}
\]
The remaining trace at each prime is still the pullback by a
projective automorphism, because this change of variable is affine
with unit slope there.

Factor $Q_0=q_1q_2q_3q_4$ by crossing exponents
$.090,.086,.080$ successively using fresh prime factors. All
overshoots are at most $\delta$ by (1), leaving $X^{.1391}\le q_4\le X^{.14430}$.
With three van der Corput steps and completion, Polymath8a
Remark 6.23 with $l=4$, the smooth sum on the progression divided
by $N_0$ is
\[
 \preceq (q_1/N_0)^{1/2}+(q_2/N_0)^{1/4}
       +(q_3/N_0)^{1/8}+(\sqrt{q_4}/N_0)^{1/8}
                  \le X^{-.00170+o(1)} .                                    \tag{11}
\]
Here $N_0<Q_0$ and the four required local phase exclusions follow
from rank and irreducibility. Translation of the smooth weight
after choosing the least nonnegative representative does not
alter its uniform derivative bounds. Summing over $a_*$ residue
classes (not taking the worst term without its shortened length)
recovers the stated saving for the original $k$ sum. Summation
over the remaining $k'$ costs $O(K_0)$; together with the discarded
terms this gives the promised saving of $X^{-.001}$ up to
subpower losses. This use of the incomplete-sum bound would not
work with arbitrary bounded coefficients on $k$.


## 6. Closing the row estimate

For nonzero $(h,\nu)$ with $d_*\le X^{.001}$, multiplying the
bound from §5 by the coefficient masses in (4) costs
$\preceq Qd_*(zUK_0)^2 X^{-.001}$. Sum by (6). Larger gcds give
the same saving on the first term of (6), and either way its second
term suffices even at trivial cost. Thus in the surviving range
we get $\preceq N^2 z X^{-.000214}/t^2$ by (7). In the other
range the corresponding saving is $.0001$, **still with $1/t^2$**;
the split was by $\mathcal R t^2$, and no upper bound on $t$
other than a nonempty support was used. These estimates sum over
$t$; the zero mode of §3 sums by $1/t$ at log cost. The other
summations over $f\mid w$ and the $\mathfrak m$-supported $w_2$
cost $X^{o(1)}$ by joint-incidence §5. Dyadic scales and signs
cost logs. Consequently $\mathcal U_w$ in that section saves
a power against $N^2 z$. Sum with $D/w$ after the row Cauchy
inequality. This gives joint-incidence (6), then its (4), then
the signed discrepancy estimate, with neither the input
coefficients nor the witness selection changed.

All dyadic and transfer arguments have fixed exponent slack:
first fix $\delta=10^{-6}$, then take the fixed power losses of
transfer, Fourier truncation and trace estimates sufficiently
small that their sums, with fixed multipliers, are $<\delta/10$.
The remaining divisor factors are subpower. The log precision and
the order of log parameters are those of packet-primes §2.
There is no need for an estimate uniform as $\delta\to0$.
The classification and cutoff arguments of packet-primes §§4–5
now give (2); the floor errors are still harmless because
$.4685+.52503<1$. As before this proves no estimate on the
residual through $.537$ as a whole.

## 7. Direct differencing check for this particular trace

Here is a separate derivation of the **needed** saving in (11), to
avoid relying on a formal iteration of an isotypic inverse theorem
on tensor products that need not be isotypic. Write $N'=N_0$,
$H_i'=\lfloor N'/q_i\rfloor$ for $i=1,2,3$. At step $i$ shift
by multiples of $q_i$ between 1 and $H_i'$, pull out the bounded
$q_i$-periodic factors, apply Cauchy over the $O(N')$ support and
expand. The diagonal costs $O(1/H_i')$ up to subpower loss, and
the remaining normalized shifted correlations have multiplicity at
most $H_i'$ per difference $0<|h_i'|\le H_i'$. Repeating this on
the remaining factors, with Cauchy on the preceding averages, bounds
the original normalized sum by
\[
 \preceq\sum_{i=1}^3(H_i')^{-1/2^i}
     +\left(\frac{\sum_{h_1',h_2',h_3'} |C(h')|}
     {H_1'H_2'H_3'}\right)^{1/8},
\]
where $C$ is the normalized smooth sum of the eight translated or
conjugate traces modulo $q_4$. The translations are the subset
sums of $q_i h_i'$; all smooth weights have bounded derivatives
on their normalized scales. This argument uses only a bounded
factor on the first period, not a trace assumption on it.

For an odd prime $p\mid q_4$, suppose none of the seven nonempty
subset sums vanishes modulo $p$. The unshifted factor has a
**finite** wild pole: the denominator of (9) vanishes at the finite
point $b=b'$, with nonzero numerator there. All seven other
factors are tame at that point, by Proposition 6.9, because their
poles differ from that one. An additive twist by a linear polynomial
is lisse there. Thus the complete sum, at every additive frequency,
is $O(\sqrt p)$ by the trace bound of Polymath8a §6: an invariant
in the tensor would give a nonzero map from the dual of the
unshifted geometrically irreducible local system to a tame tensor,
an impossibility since a nonzero such map is injective. Equivalently
use the dual argument for coinvariants. Restrict first to the common
lisse open set; the finitely many omitted values are bounded, and
ranks, Swan conductors and number of singularities stay bounded under
this fixed number of products. This argument does not need the other
seven shifts to be distinct from each other.

Let $d_b\mid q_4$ be the product of primes for which a nonempty
subset sum vanishes. Completion, allowing $N'>q_4$ as well, gives
\[
    |C(h')|\preceq \min(1, \sqrt{d_b}
                     (\sqrt{q_4}/N'+1/\sqrt{q_4})).
\]
Assign each prime of $d_b$ to one vanishing subset and group by
its largest index $i$, with product $d_i$. Only $X^{o(1)}$
assignments are possible. For fixed earlier differences, the
condition on $h_i'$ is one residue mod $d_i$, since $(q_i,q_4)=1$.
In particular $d_1\mid h_1'$ and $d_1\le H_1'$. When
$d_i\le H_i'$ for all $i$ the normalized proportion costs
$O(1/d_b)$ by counting in order; otherwise it is at most
$O(1/H_2'+1/H_3')$, using the trivial count in the other slots.
Therefore the average in the last eighth root is
\[
 \preceq \sqrt{q_4}/N'+1/\sqrt{q_4}
                   +1/H_2'+1/H_3'\ll X^{-.00889+o(1)} .
\]
The resulting saving, greater than $.0011$ before small retreats,
suffices in place of $.00170$. No unproved iteration lemma about
irreducibility is needed to use §6. The exact finite checks
[smooth_numerator.py](smooth_numerator.py) verify the parameter
corners and local character algebra, not any trace estimate or (2).
