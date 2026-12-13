# A paid angular exception on actual three-prime products

**Internal paper candidate.** This uses the previously specified
distribution and moment inputs, in particular the geometric estimates
of [pole-lines.md](pole-lines.md). It does not resolve the outside
sum or prove a prime gap of 168. No new prime level on arbitrary
moduli is asserted.

## 1. What is being split

Use the *original* signed sum $\mathcal D_3=\sum_e\mathcal D_{3,e}$
of [section7.md](section7.md) §1 on true squarefree three-prime products
$t\in(X,2X]$. Write $x_i=\log_t p_i$ in increasing order,
$x_1+x_2+x_3=1$, $x_3<.4685$, $D(t)=1-2x_3>.063$, $w_o(t)=2$.
For a product event $V$ let $\mathcal D_3(V)$ restrict the original
sum to $V$. Retain $R=.287,T=.24999$ and the trial used in
[prefix-band.md](prefix-band.md); none of the following prices is a
change of that trial.

Choose **one** integer $j=1,2,3,4$. Put
\[
 a=.400+.0005j,\quad d=1-2a,\quad E=5a-2=a-2d,\quad
 \rho=.1005+.00075j,\quad \theta=.52528+.00009j .
\]
We will pay a small angular exception containing
\[
                 x_3<a,\qquad x_3-x_1\ge d.                                 \tag{1}
\]
Set $y=a-x_3,z=a-x_2$; then $x_1=d+y+z$. In (1) we have
$0<y\le z,\ 2y+z\le E$. Use $N_*=1000$ and $b=E/(3N_*)$.
Our actual event $V_j$ is the outward staircase
\[
 x_1\le d+E,\quad y\le z,\quad
 kb<y\le(k+1)b,\quad z\le E-2kb
                \quad\text{for some }0\le k<N_* .                           \tag{2}
\]
It contains (1) including its sloping boundary. On (2),
$x_1>d,\ x_2\ge a-E=2d,\ x_3\ge a-E/3$. Everything lies in the
**last** three-prime row since $D(t)>d\ge.196$; we price exactly its
high strips. No step is taken on the basis of an area alone.

Here are the bounds. Column two is an upper bound for
$\limsup_w\limsup_X|\mathcal D_3(V_j)|$. In column three, a strict
lower bound by the indicated number for
$\liminf_w\limsup_X\mathcal D_3(V_j^c)$ would suffice for 168, by the
conservative $.00044481$ allowance of prefix-band. Columns four and
five are distribution ceilings for **different restricted families**
on $V_j^c$, defined in §3.

|$a$|staircase cost|outside threshold|$B$|$\theta$|
|---:|---:|---:|---:|---:|
|.4005|.000051807437|−.000393002563|.524289|.52537|
|.4010|.000148202629|−.000296607371|.524414|.52546|
|.4015|.000275383684|−.000169426316|.524539|.52555|
|.4020|.000428863040|−.000015946960|.524664|.52564|

These are alternatives, **not** four independent allowances. In
particular, excluding a more expensive corner strengthens the
distribution parameters outside it, but reduces the remaining
acceptable negative error.

## 2. New subset dichotomy for the three genuine factors

Use the true triple expansion and smooth blocks of
[packet-primes.md](packet-primes.md) §§4–5. Regard the positive
logarithms of the Heath–Brown factors as pieces, grouped in three
classes of total weights $x_i$. Zero weights may be ignored. On the
complement of (2), either some subset has weight in $[a,1-a]$ or
there are three **free smooth** atoms with remaining total
$<(3a-1)/2=\rho-.0005$.

Indeed suppose no such subset exists. Each full class is a subset;
thus $x_3<a$ and $x_3-x_1<d$. For a class $i$ let $M,m$ be the
larger and smaller of the other two weights and $z_i=a-M$.
For an internal split of the class with smaller part $v$ we have
\[
      v+M\le(1+M-m)/2<1-a .
\]
Hence $v+M<a$, so $v<z_i$. Also
$x_i+3M=1+2M-m\ge1+M>1+(1-a)/2>3a$, using $a<3/7$.
Thus $3z_i<x_i$. No single atom can be in $[z_i,x_i-z_i]$;
if all were below $z_i$, the first prefix reaching $z_i$ would be
below $2z_i<x_i-z_i$, impossible. We have in each class an atom
of weight $>x_i-z_i=1-a-m>d$. It is a smooth factor since the
truncated Möbius variables have exponent at most $.10+o(1)$.
The list of the three $m$'s is $x_2,x_1,x_1$, so any two sum to
at most $x_1+x_2\le2/3$. Each corresponding pair of atoms therefore
weighs $>4/3-2a>a$ (as $a<4/9$), hence $>1-a$. Summing the three
pair inequalities proves the claim. These atoms need not be
prime factors of the original products after the expansion.

The staircase was used to avoid imposing a coupled moving cutoff on
the uncompleted blocks. Its indicator on sorted entries is a fixed
Boolean combination of single-entry threshold tests on the three
original products, by counting how many exceed each threshold.
There is no extra comparison boundary at a change of sorting order.
Every affected entry stays above $.063-o(1)$ and the upper cut is
at most $.4685$. The boundary and prime-power arguments of
packet-primes §5 still apply since $.4685+\theta<1$. In a whole
accepted block one can take a representative point satisfying all
angular tests and normalize the piece scales **within** each group
to its representative $x_i$. Each piece changes by $O(1/\log X)$
in exponent; distribution uses the resulting grouping with the
original smooth weights, and the strict slacks absorb this change.
All block decompositions precede the modulus choice.

## 3. Two outside discrepancy statements

On $F(t)=\log t$ times the true triple indicator outside (2),
optionally restricted to any one of the eight old rows, we obtain
packet-primes (1), with one coherent primitive class per prime and
an arbitrary fixed divisor power in the modulus sum, on the union
of the following two families:

* Every selected modulus arising from a label pair with no alarms
  in [max-kernel.md](max-kernel.md) §2, parameters $f=d$,
  $B=.524164+.000125j$. The other trial gates and the companion cap
  are unchanged.
* All squarefree $l\le X^\theta$ for which
  $\prod_{p\mid l,\ p>X^\delta}p\le X^{.2988}$, $\delta=10^{-8}$.

Here is the parameter proof; triple_tube.py
checks the finite inequalities in exact rational arithmetic. Let
$s=\log_X l$. In the bilinear case of §2 the shorter exponent
$\gamma\ge a$ is available. In the first family max-kernel §2 gives
the factorization for $\gamma\le.4685$ and section7 §2 pays the
remaining range. In the three-smooth-factor case use
[three-switch.md](three-switch.md) §§1–3 with the multiplier bound
$X^\rho$ and its required divisor interval
\[
              4s-2+2\rho+.0003\le\beta\le 2-3s-\rho-.0003 .                   \tag{3}
\]
All three smooth atoms lie between .19 and .403 in exponent; the
same sub-half BV argument handles $s<.49999$. Above this point, take
the wheel and selected root primes as a first factor of exponent
$L_1\le.28701$, and only private companion primes in the second,
of exponent $L_2=s-L_1$. The *original* companion has at least
$.038$ through $.013$ and at most $.24999$ altogether. Thus at least
$L_2-.21199$ is available through $.013$ even after erasure and
selection. The shortfall from $L_1$ to the left end of (3) is less
than that value by
$3B-2+.21199+2\rho+.0003<0$. Its right end exceeds $.28701$ and
the width exceeds $.013$. Hence the same greedy private
augmentation as in [central-triplet.md](central-triplet.md) §3
works. This uses no assumption on the typical selected modulus.

In the second family for (3) begin with all factors above $X^\delta$
and extend to exponent $[.314-\delta,.314]$ from below. This fits (3)
through $\theta$ above the sub-half range. For the bilinear case up
to $s=.52528$ we have the inputs of pole-lines §§3–5 (and their
lower-range predecessors). For larger $s$ use the following
retuning of that argument, recording details because the change
in the available shorter exponent matters.

Put $G=4s-2$. For $\gamma\ge.4685$ the balanced test still holds
since $6s-2.5(.4685)+7\delta<2$. Up to $.4685$ cross successively
the same three small-prime prefixes as in
[isolated-vertex.md](isolated-vertex.md) §1:
\[
 u\in[.5-\gamma-2\delta,.5-\gamma-\delta],\quad
 r\in[s-\gamma+\delta,s-\gamma+2\delta],\quad
 g\in[G+9\delta,G+10\delta].
\]
Here the second prefix is cumulative ($v=r-u$), and the third
disjoint. Set $q=s-r,\ l_0=q-g,\ A=2s-1+\gamma-q+2v$.
There is room since $l_0>.2988$. These obey $q+2r<.66$,
$2v\ge 2s-1+2(\gamma-q)+2\delta$ and
\[
 G+10\delta\le\gamma-l_0\le G+12\delta,\quad
 G\le A\le G+10\delta,\qquad A+l_0-\gamma\le-\delta .
\]
For $\gamma\ge.4027$ also
$A+\tfrac32(1-\gamma+A-l_0)-l_0-\gamma\le-5\delta/2$,
giving the direct incidence estimate. For $a\le\gamma\le.4027$
use the notation of pole-lines §§3–5, with $l_0$ for its exponent
$d$ and $w$ now its local numerator parameter. Write
\[
 R_*=6G-.6+66\delta-4(a-.4),\qquad
 b_*=(3G-.2+2(a-.4))/15-3\delta.
\]
The first bound in (7) of [smooth-numerator.md](smooth-numerator.md)
gives the same relative principal cost
$\mathcal R\preceq X^{R_*}/(zf w_2 t)^2$, using
$1-\gamma+3A-3l_0\le R_*$. The completion axis costs save more
than $.093$ since $2A-l_0<-.093$. In the nontrivial range
$\mathcal R t^2>X^{-\delta}$ we have
\[
 X^{.3937}<Q,\quad Qg'\preceq X^{.2+2G+22\delta-2(a-.4)}<X^{.402},
 \quad g'\le w_2<X^{.0043},\qquad
 X^{G+10\delta}w/f\preceq K.
\]
Indeed $2l_0-2A-\delta>.3937$ and
$1-\gamma+A-l_0\le.2+2G+22\delta-2(a-.4)$.
We use $R_*<.00737$ and $b_*-R_*>.00008$. As in pole-lines,
discard $d_\nu>X^{.01}$ and $ce>X^{.020}$ and put the periodic
mask of exponent $<.035$ in the first period.

* For $w/f>X^{.026}$ take **two** differencing periods each crossing
  $.093$. The last modulus has exponent between $.2076$ and $.216$;
  $H_i\gg X^{.034}$ and $\log_X(K^2/q_3)>4b_*$. In the four
  vertices there is an isolated pole unless one of the two line
  displacements vanishes: with nonzero $x,y$ over an odd field the
  list $0,x,y,x+y$ contains a singleton. With $u,u'$ and both
  second components fixed, such a vanishing prescribes the first
  component in one residue for its assigned divisor. Thus the
  analogue of pole-lines (10) costs
  $\preceq q_3/K^2+1/\sqrt{q_3}+1/H_1+1/H_2$. The fourth root and
  both diagonal terms suffice since $.034>4b_*$.
* Otherwise sum $t>X^{.008}$ by the $t^{-2}$ tail, and discard
  $U<X^{.060}$ by the actual numerator count as in pole-lines:
  $A-6\delta>.10111$ and
  $R_*+2(.060+.026+.008-.10111)<0$. Cross the three periods
  $G-2^{i-1}b_*$, $i=1,2,3$. They leave
  $\log_X q_4>.134>16b_*$ and
  $\log_X(K^2/q_4)\ge 3G-.2+2(a-.4)-7b_*-2\delta>8b_*$
  before arbitrarily small retreats. Also $.060>8b_*$ and the
  shift ranges have exponents at least $2^{i-1}b_*+8\delta$.
  Thus pole-lines (7),(10), including the large third-displacement
  fallback, give saving $b_*$.

The strictly positive margins absorb the retreats in those proofs;
the same zero mode and the same coherent summations apply. No
four-dimensional geometric input is needed here. Finally apply
packet-primes §§4–6, with §2 above in place of its subset dichotomy.
To use the union on *individual* selected moduli, subtract the
primitive mean first on all high pairs of each row, and then remove
the covered **centred** terms. Do not remove the mean on an arbitrary
subcollection. These distribution bounds do not cover the entire
outside signed test in §1.

## 4. Pricing (2) with no selected-modulus restriction

Use the alarm envelope of max-kernel §§2–3 with the **old**
$f=.200,\ B=.524164$, not $f=d$ or a claim $D(t)\le.200$.
It is legitimate even when $D(t)>.200$: packet-primes §§3–6
gives the old distribution statement for all true triples and
allows (2) by its finite single-coordinate boundaries. In particular
$1-M$ for the pairwise max-envelope $M$ is supported on old good
pairs and hence costs $O(1/w)+o_w(1)$ in the normalized sum.
The high labels remain disjoint as $.499995-T>T$, and the true
products have no small prime divisors, so removing the primitive
mean on whole pairs is justified as in central-triplet §4.
For the remaining $M$ use the positive moment comparisons of
max-kernel §§3–6 after combining both signed profiles. Only the
two product factors $P,Q$ in the long and short moments change.

For the long square mark the **least** prime of exponent in
$(d,d+E]$ and forget that it was least after taking the positive
square. Use the single-prime choice of the Selberg bound in
[pin37.md](pin37.md) §2 and the tilted comparison of
[shell-debit.md](shell-debit.md) §4. With
\[
      \sigma=(.426-d-E-.00001)/2,\qquad 0<\sigma<d,\quad
               2R+d+E+2\sigma<1
\]
the marked prime is outside the sieve range and all remaining primes
are above it. Thus the product factor is bounded by
$P=E/(d\sigma)$, using $\int_d^{d+E}du/u\le E/d$.
Vanishing endpoint enlargements in changing from $\log_t$ to
$\log_X$ fit the strict slack. This is one positive mark, not
a price paid separately for the thousand strips.

For the short square take the three-variable case of
[section9.md](section9.md) §2. Sorting cancels $1/3!$; omitting one
coordinate and changing to $y,z$ has determinant of absolute value
one. The staircase has area at most
$\sum_{k<N_*}b(E-3kb-b/2)=E^2/6+E^2/(9N_*)$ after dropping
$x_1\le d+E$. As $w_o^2=4$, the required product factor is at most
\[
                   Q=\frac{4(E^2/6+E^2/(9N_*))}
                                {d(a-E)(a-E/3)} .
\]
Insert these two bounds as a single bin, row index 7, alarm parameter
2000 and relative scale 1 in the price routine of
max_kernel.py. Its three upstream moment tables
are hash checked. The script rounds $P$ up at $10^{-12}$, $Q$ up
at $10^{-11}$ and the final price up at $10^{-12}$. This gives
column two of §1. The replay tests rational arithmetic, not the
preceding analytic estimates.
