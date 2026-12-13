# Direct Heath–Brown route: coherent primes on a partly smooth family

**Paper candidate.** This is a prime-distribution result for a restricted
family of moduli, not for unrestricted moduli, and **not a bound of
168**. No assertion of priority or independent acceptance. In particular
the limiting exponent $21/40$ itself is known on sufficiently smooth
moduli (Stadlmann). The purpose of this note is the exact factorization
and coefficient interface for our own sieve. It gives a second proof of
the good part of [central-triplet.md](central-triplet.md), with no
finite-rank condition needed there for distribution of true triples.

## 1. Statement

Let $L=\log X$, $0<\delta\le 10^{-4}$ fixed. For each prime choose an
arbitrary unit residue $a_p$, allowed to depend on $X$, and extend by
CRT to squarefree moduli $l$. Write
\[
 \Delta_l(F)=\sum_{\substack{X<t\le2X\\t\equiv a_l\bmod l}}F(t)
 -\frac1{\varphi(l)}\sum_{\substack{X<t\le2X\\(t,l)=1}}F(t).
\]
Consider the family
\[
 \mathcal P_\delta(X)=\{ l\text{ squarefree}:\
      l\le X^{.525-10\delta},\ \
      \prod_{p\mid l,\ p>X^\delta}p\le X^{.300}\}.
\]
There is **no** upper bound of $X^\delta$ on the largest factor
of the exceptional part. In particular an individual prime of exponent
.299 may be present. For fixed $A,F_0>0$ we obtain
\[
 \sum_{l\in\mathcal P_\delta(X)}\tau(l)^{F_0} |\Delta_l(F)|
                  \ll_{A,F_0,\delta} X L^{-A}.                              \tag{1}
\]
The two choices proved here are:
* $F=\Lambda$;
* $F=(\log t)1_{\mathcal T}$ where $\mathcal T$ denotes squarefree
  products of three primes each $<t^{.4685}$. One may also impose any
  one of the eight section7 §1 three-prime rows.

The same assertion (1) holds on the family $\mathcal G(X)$ of **all
individual selected moduli arising from any good pair** in
central-triplet §1, using $B=.524164$. This family does not need to
be a subset of $\mathcal P_\delta$. Union or intersection is harmless.
In all assertions the absolute value is **inside** the modulus sum,
but the residues have to be coherent. There is no independent maximum
over the units of each modulus.

Inputs, with proofs or source locations:
[Polymath8a §§2–3](https://arxiv.org/pdf/1402.0811#page=16),
especially Definition 2.5, Theorem 2.9, Lemmas 3.3–3.4; the two
local matrix bounds identified in [joint-incidence.md](joint-incidence.md)
§6 with the pinned [182 companion](https://math.ucla.edu/~sharifi/AI/prime_gaps_182_expository_bundle.pdf#page=57);
[balanced.md](balanced.md) §§1–5 and the intermediate range in
[gated37.md](gated37.md) §4; [three-switch.md](three-switch.md)
§§2–3. For related factor conditions compare
[Stadlmann, *Bounded gaps between primes*, §3](https://arxiv.org/pdf/2608.31126#page=13),
especially Lemmas 4–7, and
[her smooth-modulus theorem](https://doi.org/10.1016/j.aim.2025.110190).
Our argument below uses the local analytic estimates stated above,
not the global distribution or prime-gap conclusions of those works.

## 2. A coefficient point in the dispersion applications

We use bilinear inputs on fixed-length convolutions, bounded by
$L^C\tau(n)^C$, not just $L^C$. Here is why that extension works on
the present ranges. The initial full bilinear estimate at sub-half
moduli (including any $q$-only estimate after the smooth transfer)
uses the **untruncated** SW sequence and Polymath8a Theorem 2.9.
At the other stages truncate $u_m,v_n$ to $\tau(m),\tau(n)\le L^D$
for $D$ sufficiently large depending on the desired final precision.
At each product $t=mn\asymp X$ the absolute cost of the discarded
terms is
\[
                  \ll L^{C'-D}\tau(t)^{C'}
\]
with $C'$ independent of $D$, by $\tau(m)\le\tau(t)$, similarly for
$n$, and the divisor count. For any fixed $C''$ and $l\le X^{.55}$
\[
 \sum_{t\asymp X,\ t\equiv a_l(l)} \tau(t)^{C''}
                         \ll (X/l)L^{O_{C''}(1)} .
\]
For example greedily pack the prime factors $\le X^{.4}$ into
boundedly many products of size $\le X^{.4}$, consecutive ones having
product $>X^{.4}$, and bound by a fixed power of the largest divisor
count of such a product. Larger prime factors have bounded multiplicity.
Sum over the resulting divisors using $(a_l,l)=1$, then use
$X^{.4}l<X$ and the ordinary harmonic divisor bound. The primitive
mean satisfies the analogous estimate with the factor $l/\varphi(l)$
absorbed. Summing the truncation cost with any fixed external divisor
powers is therefore harmless.

Apply the signed dispersion proofs to the truncated coefficients.
Their $q$-only discrepancy, weighted by $\sum_{r\asymp R}1/r\ll1$
at fixed dyadic scales, is bounded by the untruncated one plus exactly
the same truncation error. No assertion of SW **after** truncation
is made. If using divisor weights, one may split them off by Cauchy
against the trivial upper bound on the original discrepancy as in
balanced §2, before choosing $D$. In the remaining argument the new
log-power loss depends on $D$, so choose the log-small transfer
parameter $B_{\rm tr}$ of balanced §2 **after** $D$. This is not
circular: the number of dyadic blocks after the transfer is bounded
by a fixed log power independently of $B_{\rm tr}$, the truncated
$q$-error is multiplied by no $D$-dependent loss, and the
untruncated $q$-only estimate holds with arbitrary log precision.
All products of factors at scales comparable within fixed constants
are allowed: one can use smooth majorants on those fixed dilates,
as in the quoted arguments.

## 3. Factor witnesses

For $\mathcal G(X)$ the inputs needed are exactly the two already
checked in central-triplet §3. These assert bilinear distribution
for shorter exponent $\gamma\in[.400,.500]$, and smooth Type III for
multiplier exponent $\le.1005$ and three free scales between
$X^{.004}$ and $X^{.492}$. A modulus with multiple label witnesses
is assigned one of them before applying these estimates. Neither the
phase argument nor the choice of the arithmetic sequence may depend
on which residue or modulus is best.

We verify the same two inputs for $\mathcal P_\delta$. Put
$s=\log_X l$. Through $s\le.500-\delta/4$ use the sub-half input
(Theorem 2.9) for bilinear products, and also for the three smooth
variables by taking one of them against the rest. Above that level
the primes of exponent at most $\delta$ dividing $l$ have mass
at least $s-.300$.

For Type III remove a prefix of these small primes reaching exponent
$s-.306$. This leaves a divisor of exponent
$\beta\in[.306-\delta,.306]$. The lower and upper ends required by
three-switch (1) at $\rho=.1005$ are at most .3013 and at least
.3242 respectively, so this suffices. In its (6) all three savings
are strict; for $s$ slightly below .49999 in this case one still has
$s>.499975-.000001>.492$ and the proof works unchanged: each
$H_i$ grows by a fixed power and (5) of central-triplet still holds.
This uses no small-label selection against an arithmetic summand.

For $\gamma\in[.4685,.5]$ take a private divisor by crossing the
positive target $s-\gamma+\delta$ with a prefix of small primes.
Its exponent $r$ lies in $[s-\gamma+\delta,s-\gamma+2\delta]$.
Then the shared exponent $q=s-r\le\gamma-\delta$, the Poisson
length exponent is $s+r-1+\gamma>\delta/2$, and
\[
          2.5s+3.5r+\gamma\le 6s-2.5\gamma+7\delta<1.980.
\]
Use balanced §§1–5. For $s\le.5001$, $s\ge\gamma+c$ need not
hold, but the intermediate variant applies: the period of the
completed sum is at least one original modulus, so completion
loses at most $1+O(X^{\delta/4+o(1)})$ relative to the
off-diagonal completion bound. The last display is then $<1.84$,
and the diagonal estimate is unchanged.

For $\gamma\in[.400,.4685]$ use the four-group incidence proof.
Put
\[
      u_0=.5-\gamma-2\delta,\qquad r_0=s-\gamma+\delta,\qquad
      G=4s-2+9\delta.
\]
All are positive, and $r_0-u_0=s-.5+3\delta>\delta$.
From the small primes take a first prefix crossing $u_0$, then
continue to cross the **total** $r_0$, and lastly take a disjoint
prefix reaching $G$. The total cost is at most
$r_0+G+2\delta\le s-.300-28\delta$. Denote the actual first
prefix exponent by $u$, the total of the first two by $r$, the
third by $g$, and put $v=r-u,q=s-r,z=q-g$. Now
\[
 q\le\gamma-\delta,\quad q+2r<.66,\quad
 H=2s-1+\gamma-q>\delta/2,\quad
 2v-H-(\gamma-q)=1-2\gamma-2u\ge2\delta .
\]
We have $G\le g\le G+\delta$ and
$G+\delta\le 2\gamma-.6-(4s-2)-13\delta$
by $s\le .525-10\delta$. In particular $z>0$.
With $T_*=1-\gamma+H+2v-z$ the two endpoint constraints of
max-kernel §2, applied with $d=\epsilon=\delta$ and actual $g$,
give
\[
 H+2v+z-\gamma\le-\delta,\qquad
 H+2v+\tfrac32T_*-z-\gamma\le-5\delta/2 .
\]
The middle one (with $T_*/2$) follows by interpolation. Thus
joint-incidence (1) applies, with its $.64$ replaced by $.66$:
only its diagonal used that bound, and $.66+.25<1$ suffices
as in max-kernel §2. Dyadic regrouping and the log-small transfer
preserve strictly positive margins by reducing the slack.

## 4. From witnesses to the actual primes

Use the exact finite Heath–Brown identity of Polymath8a Lemma 3.3
with $k=10$, on each occurrence of $\Lambda$:
\[
 \Lambda(n)=\sum_{j=1}^{10}(-1)^{j-1}\binom{10}{j}
       (\mu_{\le (2X)^{1/10}}^{*j} * {\bf1}^{*(j-1)} *\log)(n),
       \qquad n\le2X .
\]
Use positive smooth multiplicative partitions of relative width
$O(L^{-D_1})$ on all variables, including the truncated Möbius
variables before their exact upper restriction. There are only
$L^{O_{D_1}(1)}$ nonempty blocks. We use **whole** blocks, with no
product cutoff on each after the negligible boundary replacements
below. The factor at scale 1 can be kept separately. The SW and
smoothness properties used here are precisely Polymath8a Lemma 3.4:
a convolution grouping of positive-power scale is SW with coprimality
insertions, and a variable of exponent $\ge.20-o(1)$ must be a
smooth variable since $1/10<.20$. In this use $k$ is fixed, and
one can take the auxiliary $2\sigma$ of that lemma strictly between
$.10$ and $.20$. For the log factor at scale 1 just keep its actual
weight, without dividing by $\log 1$.

Normalize the logarithms of the factor scales by their sum so the
exponents add to 1. Relative to $\log X$ they change by $O(1/L)$.
There are only the following possibilities.

* Some subset has sum in $[.4,.6]$: apply §3 bilinear distribution
  to this group and its complement, shorter first as SW side.
* Some exponent is $>.6$: sum on this free, smooth variable with
  all the others fixed. The discrepancy in a single primitive
  class is $O(L^{O(1)})$ by partial summation from floors,
  and the same holds after primitive averaging. The total is
  $O(X^{.400+.525+o(1)})$ for the log-power number of blocks.
* Otherwise all exponents are $<.4$. Call those at least $.2$
  large. There are at most three: if there were at least four,
  the smallest two large ones would sum to an element of $[.4,.5]$.
  Starting at any one large exponent, append **all** the remaining
  small ones successively. At each stage the total stays $<.4$:
  every step has size $<.2$ and no subset hits $[.4,.6]$.
  With no large exponents start at zero for the same contradiction.
  With one or two large ones the final sum together with at most
  one further exponent would be $<.8$, also impossible. Thus
  there are exactly three large free variables. Each of their
  three pair sums exceeds $.6$, so the remaining variables together
  have total exponent $<.1$. Group those variables into the
  multiplier in the smooth Type III input of §3.

All comparisons at a normalized equality allow $O(1/L)$ changes
because of the analytic slack; the classification itself is made
before this change. The cutoff $X<t\le2X$ on the full product
costs $O(L^{-D_1+O(1)}X)$ after summing over moduli, by the same
short divisor proof in §2 on strips of relative size $O(L^{-D_1})$.
Crucially the divisor exponent in the boundary cost does **not**
depend on $D_1$: sum the positive smooth partitions at each product
before bounding. Choose $D_1$ to pay that cost, then demand enough
precision from each block to overcome the number of blocks. This
proves (1) for $\Lambda$. The only role of an SW sequence at a
fixed scale is on complete blocks, not on an arbitrary truncation.

## 5. True three-prime sequences, not just the von Mangoldt function

On $n_1n_2n_3=t$, impose the required exponent tests on
$\log_t n_i$: maximum $<.4685$ and, in a row, the corresponding
bounds on $1-2\max\log_t n_i$. Each $n_i$ then exceeds $t^{.063}$
except on harmless boundary enlargements. Use weight
\[
       \frac{\log t}{6}\prod_{i=1}^3\frac{\Lambda(n_i)}{\log n_i}.
\]
Removing a repeated prime or a proper prime power costs a power
saving after summation over $l$. For detail, either exceptional case
forces $p^2\mid t$ for some $X^{.02}\le p\ll X^{.4685}$ or
$p^a\mid t,\ a\ge2,\ p^a\ge X^{.063}$ with $p<X^{.02}$.
The weighted multiplicity of factorizations is $X^{o(1)}$. For
each modulus the first count is
$\ll X^{1-.02}/l+O(X^{.4685})$ by progression floors on $t/p^2$;
the second is $\ll X^{1-.063+.02+o(1)}/l+O(X^{.02+o(1)})$ by
the same estimate on $t/p^a$. The primitive averages are no larger
up to log powers. Both floor sums are admissible since
$.4685+.525<1$. The remaining six orders reproduce exactly the
specified $F$.

To justify the row boundaries after applying §4 separately to the
three factors, a crossing block forces some $n_i$ with
$|\log n_i-c\log t|\ll L^{-D_1}$, for an actual positive boundary
$c\le.4685$ of the maximum. When the last upper bound .500 on
$1-2\max\log_t n_i$ is automatic, omit it. Fix $n_i$; the remaining
$t/n_i$ then ranges over an interval of length
$O(X L^{-D_1}/n_i)$ in a primitive class modulo $l$. The total
divisor-weighted cost can be seen by Cauchy: the unweighted count
of these factor pairs at fixed $l$ is
\[
                \ll (X/l) L^{1-D_1}+X^{.4685},
\]
and the second moment with all fixed divisor powers on $t$ and no
row restriction is $\ll(X/l)L^{O(1)}$ by §2, including the number
of choices for the divisor $n_i$. The primitive mean is handled
in the same way. Thus these boundary errors cost arbitrarily many
logs in (1). On the other blocks replace the factor
$(\log t)/(6\prod\log n_i)$ by its value at the scales: the
variation is $O(L^{-D_1})$ there and the total absolute majorant
again has a fixed log-power cost before selecting $D_1$.
This leaves whole Heath–Brown blocks, at most 60 variables; the
same classification applies. No hypothesis on equidistribution
of a chosen subset of primes was used.

## 6. What this changes for the 37-shift trial

The centred triple discrepancy on **any subcollection** of the
selected moduli in $\mathcal G\cup\mathcal P_\delta$ now costs
arbitrarily many logs, by the coefficient bound and coherent
colour averaging of three-switch §4. The mask may be any uniformly
bounded function of the label pair for which the selected moduli
are all covered. Unlike in the earlier $Z_c$ proof, no small-prime
deletion by taking physical vector squares is needed. At the
uncentred level all those selected terms of a label pair should
be kept together to discard the mean: the disjoint retained
high strips and $P^-(t)>X^{.063}$ for true triples give exactly
the same $O(1/w)+o_w(1)$ estimate as central-triplet §4 by the
local absolute expansion. Thus (2) of that note now holds for
the sharp good-pair indicator itself.

Alternatively one may keep a **centred** residual summed only over
individual moduli outside the proved families. In that version,
first subtract the primitive mean on *all* common high pairs,
then discard the covered centred discrepancies. One cannot discard
the mean again just on failing moduli. The coefficient signs,
normalization and prior sufficient threshold remain unchanged.
In particular any selected modulus beyond $X^{.525}$ is still
outside the extra tests in this note. Quantitative control of the
remaining signed sum is missing.

[packet_primes.py](packet_primes.py) checks finite parameter corners
and the scale classification on small integer partitions. It is not
an independent proof of the analytic inputs.
