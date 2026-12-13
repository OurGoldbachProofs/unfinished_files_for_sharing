# R13 | An exact zero-twin witness for the truncated log-partition tests

**Scope.** This is a finite-dimensional continuous-model lemma proved
below from scratch, not an integer counterexample. It tests a proposed
*deduction solely from the listed projections*. No syntax or result of
Lean is used here. The parameters mirror the divisor thresholds in
[R11 fixed double rough](../../round11/sieve/fixed-double-rough.md)
and [R12 polygon](../../round12/correlation/pascadi-polygon.md).
There is no claim of novelty, nor any claim that the following measure
has all the properties of real prime factors or all known arithmetic
estimates.

## 1. Objects and result

Fix \(0<\sigma\le 1/500000\). A configuration is an unordered partition
of unit mass into \(k\ge1\) real parts \(u_i\ge\sigma\).
On these configurations let P be the finite positive measure whose
integral on symmetric functions in the k-part component is
\[
 \frac1{k!}\int_{\substack{u_i\ge\sigma,\ \sum u_i=1}}
       F(u_1,\ldots,u_k)\ \frac{du_1\cdots du_{k-1}}{u_1\cdots u_k}.
                                                                    \tag{1}
\]
Here \(u_k=1-\sum_{i<k}u_i\); for \(k=1\) the measure is a unit atom
at \(\mathfrak p=(1)\). These are the standard rough-factor simplex
weights in log coordinates, used here as a *definition*. One may
normalize the measures to probability by their total masses.

A test at level \(\theta\) is
\[
  F_f(U)=\sum_{\substack{I\subseteq\{1,\dots,k\}\\
                     \sum_{i\in I}u_i\le\theta}}
                     f((u_i)_{i\in I}),                             \tag{2}
\]
where f is any bounded symmetric measurable function of the selected
parts, including their number, with the empty selection allowed.
Examples include a signed divisor test \((-1)^{|I|}\) times a function
of the sum, or a mask on individual selected parts. A joint test can
use an arbitrary bounded measurable kernel of the selected parts on
both axes, summing over independently eligible subsets in (2).

**Claim.** There exists a nonnegative finite measure \(\nu\) on pairs
of configurations, with all of the following properties:

* Its two marginals and total mass agree with those of \(P\otimes P\).
* Every joint test with both selected masses \(\le .55\) integrates
  identically under \(\nu\) and \(P\otimes P\), including nonrectangular
  Borel restrictions on their two sums.
* A test selecting the single-prime atom on one axis and an arbitrary
  selection of mass \(\le .499\) on the other also has the same integral,
  in either orientation.
* Nevertheless \(\nu(\{\mathfrak p\}\times\{\mathfrak p\})=0\),
  whereas \((P\otimes P)(\{\mathfrak p\}\times\{\mathfrak p\})=1\).

In the polygon of R12 the long divisors paid by the two-axis estimate
are each \(\le X^{.54975}\), and the one-axis prime terms of the R11
reduction stop at \(X^{.499}\). Even granting exact **product-law**
projections at the log-partition resolution above, positivity of the
twin atom would still not follow from these data alone. This statement
does not assert that the estimates used in the project imply those
exact model projections. In particular local prime identities,
residue-class information, non-logarithmic scales and a test of a
whole unselected complement are not encoded by (2).

## 2. A signed measure from cycles

For \(N\in\{3,12\}\), take a uniform ordered vector of N positive
atom sizes summing to one (Lebesgue density \((N-1)!\) in the first
\(N-1\) coordinates), and independently a uniform permutation of the
N atoms. Merge the atoms of each cycle into one part. Retain only
vectors in the event
\[
           E_{N,\theta}=\{\sigma\le x_i<1-\theta\ \text{for all }i\}.
\]
Do not yet renormalize this event. Weight each outcome by
\(N(-1)^{\#\text{cycles}}\). Write \(D_{N,\theta}\) for the resulting
signed measure and \(z_{N,\theta}=\Pr(E_{N,\theta})\).

The integral of every test (2) of level \(\theta\) against
\(D_{N,\theta}\) is **exactly zero**. Indeed for a fixed retained atom
vector and fixed choice of labeled cycles included in the test, the
remaining atoms have mass at least \(1-\theta\), so there are at least
two of them. Summing over their permutations cancels by composing
with a transposition, since the parity of the number of cycles flips.
This includes the empty selection. Also
\(D_{N,\theta}(\{\mathfrak p\})=-z_{N,\theta}\), since a single
cycle has probability \(1/N\).

Here is the exact density relative to (1). Given parts U, draw
counts \(n_i\) from the multinomial distribution of N trials with
probabilities \(u_i\). The unoccupied case (\(n_i=0\) for any i)
is a failure. Otherwise, in group i split its mass \(u_i\) uniformly
into \(n_i\) positive atom sizes, independently across groups (a
one-atom group is deterministic). Let \(a_{N,\theta}(U)\) be the
probability that all groups were occupied and the resulting atoms
satisfy \(E_{N,\theta}\). Then
\[
            dD_{N,\theta}/dP(U)=(-1)^k a_{N,\theta}(U).            \tag{3}
\]
To verify this, for an ordered list of cycle lengths \(n_1+\cdots+n_k=N\)
the permutation weight before the N multiplier, for symmetric tests,
is \(1/(k!\prod_i n_i)\): arrange the N symbols in a list and divide
by cyclic rotations in each block and the ordering of the cycles.
The conditional density of the k block sizes is
\((N-1)!\prod_i u_i^{n_i-1}/(n_i-1)!\), by simplex volumes;
within-block distributions are uniform. Multiply by N and divide by
(1) to get \(N!\prod_i u_i^{n_i}/n_i!\), the multinomial mass.
This proves (3), including the one-cycle convention.

Two bounds will be used repeatedly.
Removing the lower cutoff from \(a_{N,\theta}\) or \(z_{N,\theta}\)
changes it by at most \(N(N-1)\sigma\). For z this is the union bound
and the uniform simplex marginal. For a, groups with \(n_i=1\)
already satisfy the lower bound. For \(n_i\ge2\) the union bound
is \(n_i(n_i-1)\sigma/u_i\). Averaging by the multinomial second
factorial moment and summing over i gives the same bound. Similarly
the loss caused by the upper cutoff alone is at most
\(N\theta^{N-1}\) for both a and z. For a, group i with
\(u_i\ge1-\theta\) contributes at most
\[
  \mathbb E[n_i(1-(1-\theta)/u_i)^{n_i-1}]
                =N u_i\theta^{N-1},                              \tag{4}
\]
using the binomial marginal, treating \(n_i=0\) as zero and
\(0^0=1\) at the endpoint. Other groups contribute zero. For z
the bound is an equality in the absence of the lower cutoff when
\(\theta=.499\), because two atoms cannot both reach .501.

## 3. A small signed correction to keep the mixed marginal positive

Set \(t=.499,\ s=.55,\ c_3=1/25\), and define
\[
 M=\frac{D_{12,t}-c_3D_{3,t}}{z},\quad
 z=z_{12,t}-c_3 z_{3,t},\qquad
 D=\frac{D_{12,s}}{z'},\quad z'=z_{12,s}.
\]
Write \(m(U),d(U)\) for their densities relative to P. The atom at
\(\mathfrak p\) has density \(-1\) in both measures. By the preceding
bounds and the union lower bound on z',
\[
 .98388< z<.98416,\qquad
 .98301< z'<.98330 .                                             \tag{5}
\]
For the upper bound on \(z'\), inclusion-exclusion to order two gives
\(z'\le1-12s^{11}+\binom{12}{2}(2s-1)^{11}\) by the uniform
simplex shift formula. The bounds for z use
\(1-Nt^{N-1}-N(N-1)\sigma\le z_{N,t}\le1-Nt^{N-1}\).

We prove, away from the single-prime atom,
\[
               |m(U)|\le 1-.0012,\qquad |d(U)-m(U)|\le .034 .    \tag{6}
\]
For the first bound it suffices to show
\(z-a_{12,t}(U)+c_3a_{3,t}(U)\ge .0012\), since
\(a_{12,t}-c_3a_{3,t}\ge-.04\) and \(z<1\).
For \(k\ge3\), the probability of full occupancy of all groups is
no larger than that of three groups after merging to three; the latter
is maximized at equal probabilities. Indeed, balancing two groups
while holding their total fixed increases the chance both occur
conditional on the number of trials in the two groups, by convexity
of \(x^j+(1-x)^j\) for \(j\ge1\). Repeated balancing and continuity
give the uniform maximum. Thus
\(a_{12,t}\le1-3(2/3)^{12}+3(1/3)^{12}<.977\); (5) suffices.

For \(k=2\) write \(U=(u,1-u),\ \sigma\le u\le1/2\). Ignore lower
atom cutoffs temporarily, writing superscript 0 for this. At
\(u<t\), only the larger group can contain an atom of size at least
\(1-t\), and at most one such atom occurs. Formula (4), subtracting
the case where the smaller group is empty, gives
\[
 z^0_{N,t}-a^0_{N,t}(U)
   = F_N(u)=u^N+(1-u)^N-Nu t^{N-1}-N(t-u)^{N-1}.                  \tag{7}
\]
The subtracted empty-group probability times its oversized atom
probability is \(N(t-u)^{N-1}\). At \(u>t\) there is no oversized
atom in either group, so
\(F_N(u)=u^N+(1-u)^N-Nt^{N-1}\). The endpoint \(u=t\) can be
ignored as a null set (the first formula holds with strict upper cut).
The deficit in question is bounded below by
\(F_{12}-c_3F_3-(132+6c_3)\sigma\); indeed only \(z_{12,t}\)
and \(a_{3,t}\) can lose in this lower estimate.

Here are rational checks with slack:

* For \(u\le .30\), \(12(t-u)^{11}\le.01(1-u)^{12}\) since
  \((t-u)/(1-u)\le.5\) and \(1-u\ge .7\).
  Also \(F_3=1-3t^2+u(-3-3t^2+6t)\le .253\).
  The lower bound is at least
  \(.99(.7)^{12}-12(.30)(.5)^{11}-.04(.253)-.000265>.0015\).
* For \(.30\le u<t\), write
  \(G(u)=u^{12}+(1-u)^{12}-12ut^{11}-.04(1-3t^2+u(-3-3t^2+6t))\).
  This is convex. Direct rational substitution gives
  \(G(.4286)>.00158,\ |G'(.4286)|<.000025\).
  The tangent lower bound, subtracting \(12(.2)^{11}+.000265\),
  is \(>.0012\) throughout.
* For \(t<u\le1/2\), \(F_{12}\ge-12(.5)^{11}\) and
  \(F_3\le .251-3t^2<-.49\), again sufficient.

For the second bound of (6), \(0\le a_{12,t}-a_{12,s}\le12s^{11}<.017\)
by (4), and \(a_{3,t}\le.75\) on nonprime configurations by merging to
two groups. On removing the common sign in (3) one has
\[
  \frac{a_{12,s}-a_{12,t}}{z'}+
   a_{12,t}\left(\frac1{z'}-\frac1z\right)+\frac{.04 a_{3,t}}{z}.
\]
The first term is nonpositive with modulus \(<.018\), and the last
two are nonnegative with sum \(<.034\) by (5). This proves (6).


## 4. The coupled measure

Finally put
\[
 \nu=P\otimes P-M\otimes M+(M-D)\otimes(M-D)
    =P\otimes P-M\otimes D-D\otimes M+D\otimes D.                 \tag{8}
\]
On pairs of nonprime configurations the density relative to \(P\otimes P\)
is bounded below by \(1-(1-.0012)^2-.034^2>0\).
If the first configuration is \(\mathfrak p\), the density is
\(1+m(U')\ge0\) on the second component, by (6) and \(m(\mathfrak p)=-1\).
The symmetric case is identical. At the double atom it vanishes.

The total masses of M and D are zero by the empty selection in §2,
so both marginals are as claimed. In the second representation in
(8) every correction has a D factor. Every joint test has projected
mass \(\le .55\) on that factor, hence integrates to zero against the
correction: hold the opposite configuration fixed and use §2, then
apply Fubini. For the mixed single-prime tests use the first
representation instead: \(M-D\) vanishes at the atom and M annihilates
the selection on the other side. This proves all assertions.

**Interpretation.** The construction keeps the *entire family* of projected
kernels (2), not merely one guessed linear combination. It neither
realizes these distributions on actual integer pairs nor prescribes
residues of individual primes. A positive route could therefore use
unprojected complement information, a more powerful mixed level,
or an arithmetic test outside this family. Extending (8) to all
known results on primes and to all mixed levels has not been shown.
