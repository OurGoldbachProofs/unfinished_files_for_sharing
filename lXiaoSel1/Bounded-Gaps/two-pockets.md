# From the joint-incidence estimate to every selected mixed modulus

**Paper reduction, not a 168 theorem.** No prime estimate at changing
moduli is assumed. We use [joint-incidence.md](joint-incidence.md)
§1 with its coherent classes, not just the special exponents in
its numerical example. We prove the missing factorization in a
subrange. There are two applications to [section9.md](section9.md):

* **Unchanged trial**: the near-half short exponent can be lowered
  from .48915 to **.482**, i.e. forbidden width .036 instead of .0217.
* **One extra condition on the companion only**: require
  \[
      \sum_{p\mid d_\mathrm{comp},\ p>X^{.036}}\log_Xp\le .187 .               \tag{1}
  \]
  Now the near-half short exponent can be lowered to **.4685**,
  i.e. forbidden width .063. The cost of changing the companion
  must be debited separately; no old score for a different trial
  may be used without that debit.

Here $d_\mathrm{comp}$ is the **whole** 36-coordinate companion
label product before any CRT expansion. In both claims we retain
the four previous gates on *both* the root and companion. We
need no extra condition on the ordinary root, no extra root energy
penalty, and no claim that (1) is hereditary under adding a coordinate.

## 1. Target

Take any actually selected mixed squarefree modulus $l$ (including
the wheel), $s=\log_Xl\le .537$. Fix the wheel then take $X$ large
so $\log_X W\le .000001$. Let $\alpha$ be the shorter convolution
exponent, initially $\alpha\le.48915$, and assume
$\alpha\ge.482$ or $\alpha\ge.4685$ as above. We will pay every
such modulus for the product sequences in strip37.md, including
all admissible color choices. As before, all arithmetic sequences
are fixed **before** selecting factors of the modulus. Strict
slack absorbs dyadic endpoints and vanishing changes from
$\log_X$ vs $\log_t$. For $ .48915\le\alpha\le.5$ the result
is already in pin37.md, which still applies to subsets of its moduli.

At $s\le .527$ use strip37.md §3 with the gates of pin37:
$6s-2.5\alpha+3.5(.000035+d)<2$ in all three initial tiers,
where $d=.013,.002,.0006$ change at $.518,.528$. The same proof
works at $s\le .5293$ if $\alpha\ge.4715$. The small-modulus and
intermediate details are unchanged: $\alpha\ge.4685$ still gives
$6(.5001)-2.5\alpha+3.5(.013035)<1.91$ and
$.537-.071+.000035<\alpha$. This uses the proof of that estimate,
not an assertion that the illustrative range starting at .475
had a lower numerical endpoint. Use ordinary bilinear BV through
$X^{.49999}$.

## 2. Two small private pockets simultaneously

Hereafter $s>.527$ and if $s\le.5293$ we have $\alpha<.4715$.
Write $s_0=.537$. The selected nonwheel primes through exponent
$.013,.002,.0006,.00015$ have total exponent at least
\[
                 s-s_0+(.071,.032,.011,.003)                                 \tag{2}
\]
respectively. Indeed their complementary primes divide the product
of the two labels with both preselection gates, even when a prime
occurs in both and is selected at most once. The erased coordinate
and unselected constant terms can only tighten that upper bound.
This also holds after (1).

Set $h_0=2s-1$, let
\[
 d_*=\begin{cases}
 .002 &s<.5316,\\
 .0006& .5316\le s<.5354,\\
 .00015&s\ge.5354,
 \end{cases}\qquad
 t_0=s-\alpha+.000010,\quad
 u_0=.5-\alpha-d_*-.000050,\quad v_0=t_0-u_0 .
\]
We can choose disjoint products of primes through .013 with
exponents $u,v$ satisfying
\[
              u_0\le u\le u_0+d_*,\qquad
              t_0\le u+v\le t_0+d_* .                                         \tag{3}
\]
It is the *total* in the second test, not two independent
roundings with added errors.

To prove (3), descend the tiers through the one with maximum $d_*$.
Start with targets $u_0,v_0$ whose sum fits the first tier by (2).
For every tier before the last, use the primes strictly above
the next cutoff in decreasing order. Take the longest prefix
fitting the first remaining target, then from what remains the
longest prefix fitting the second remaining target. If no prime
at this tier is left, the total available at later tiers suffices
by subtraction. Otherwise each target has residual less than the
current cutoff. Discard leftover primes **only for this step**.
For $s\ge.5316$ the next mass bounds in (2) suffice:
$\ .0266>2(.013)$, $.0056>2(.002)$, and if $s\ge.5354$ then
$.0014>2(.0006)$. This proves the induction at those scales.

For $.527<s<.5316$ we need only descend once, from .013 to .002.
If a leftover exists, a target $z\ge.026$ received at least
two primes, and its residual is $<z/3$: each of the first two
primes is at least the next rejected one, which is strictly
larger than the residual. Here $v_0=s-.5+.002060>.026$.
For $s\le.5293$ also $u_0>.026$ so the total residual is
$<t_0/3\le (s-.4685+.000010)/3<s-.505$. For $s>.5293$ it
is $<.013+v_0/3<s-.505$. Both are covered by (2).

At the last tier cross the first remaining target, then if
necessary continue with the other pocket until total $t_0$
has been reached. This is possible by the induction. If the
first crossing already reaches the total, the total excess is
still at most $d_*$. This proves (3).

## 3. The third group is the large part of one label, not tiny primes

Reserve the selected root primes of exponent $>.013$ (including
any overlap with the companion), and the wheel. Their total
exponent is at most $.287-.0355+.000001=.251501$.
The two pockets did not touch them.
Let $c=.013$ in the first case, $c=.036$ in the second. Put all
other selected primes of exponent $>c$ into the third group:
their total is at most $P=.24999-.0355=.21449$ in the first
case, $P=.187$ by (1) in the second. This only uses the fact that
each such prime is from the companion, since all large root
primes were reserved. Set
\[
    g_0=2h_0+4d_*+.000140,\qquad
    g_0\le g\le\max(P,g_0+c).                                                \tag{4}
\]
If initially short, augment the third group by unused nonreserved
primes up to the first crossing of $g_0$. They have exponent at
most $c$. The available total including the initial group is at
least $\alpha-.000010-d_*-.251501>g_0$ in every tier.
Thus the third exponent $g$ satisfies (4), without taking any
prime already used in the two private pockets.

## 4. Check against the full operator inequalities

Use the exponents
\[
   r=u+v,\quad q=s-r,\quad z=q-g,\quad H=q+2r-(1-\alpha),
   \quad T=1-\alpha+H+2v-z.
\]
In the notation of joint-incidence.md the scales $Q,R,D,W_*,V_*,H,T_*$
have exponents $q,r,z,v,2v,H,T$; the divisor of size $D$ is the
remaining part after all three groups and the divisor of size $W_*$
is the second pocket. The exponents must satisfy
\[
 \begin{gathered}
 q<\alpha<s<.55,\qquad q+2r<.64,\quad H>0,\quad
 2v>H+(\alpha-q),\\
 H+2v+\max(z,T/2,3T/2-z)<\alpha.                                             \tag{5}
 \end{gathered}
\]
For example the private-volume slack is $1-2\alpha-2u$,
so (3) guarantees at least .000100. Also
$H+2v+z-\alpha=2s-1+2v-g<0$ by (4).
All inequalities are affine after splitting the maximum. Write
$u=u_0+e$, $r=t_0+e'$, with $0\le e,e'\le d_*$. Check the two
tier endpoints in $s$, the two endpoints in $\alpha$, $e,e'\in\{0,d_*\}$
and $g=g_0,g_0+c,P$. In each claim $P\ge g_0$ throughout;
thus the corner tests suffice even if the upper endpoint in (4)
changes branch. The margin in every strict comparison is at
least .000010. Script **py -3 -B two_pockets.py** checks the
rational inequalities, plus deterministic sample extractions.

All factorizations are on selected moduli, not integer-dependent
choices. For a given dyadic convolution block and class assignment
fix one admissible factorization per modulus. Multiple witnesses
in label expansions need not agree. The grouping and selection
of $d\mid q$ once per common dyadic block in joint-incidence.md
are unchanged since only the sizes in (5) are needed. Thus this
is a uniform application of the operative proposition (1) there.
It does not appeal to extrapolation of the illustrative parameters.

## 5. Returning to the odd representative

In strip37.md §§2–4 remove from the fixed-prime-product bins every
product with a divisor of exponent in $[\alpha_*,1-\alpha_*]$,
where $\alpha_*=.482$ or $.4685$ respectively. The arithmetic
bins give SW with coprimality on the shorter side. The coherent
36-color representation of trial37.md and the primitive-centre
correction after deleting small primes are exactly as in those
notes. Hence the remaining odd terms have
\[
     D(t)>1-2\alpha_*,\qquad P^-(t)>t^{1-2\alpha_*}
\]
by the same least-prime toggle. In the unchanged trial one may
therefore discard the first four rows (including their endpoints)
of section9.md **on the appropriate row's own product**; the
original whole product has negligible centered discrepancy on
the deleted products, as do the two low-radius products, and
the high product has negligible primitive centre by disjointness.
The first four rows use $P^-$ or $D(t)$ as specified there.
Higher rows retain their other conditions; within them the
additional divisor prohibition may also be imposed provided
the same deletion is used on the *entire* relevant expression.
All earlier upper bounds using larger domains remain valid for
the nonnegative squares. No assertion about an arbitrary subset
of a signed prime sum is used.

For the modified companion in (1), every companion occurrence,
including in mixed terms, companion squares, physical cuts and
their centers, must be changed consistently. Then the first nine
rows through .059 can be dropped, and the .059--.065 row
shortened from the left. A debit for (1) in the prime score is
still necessary; there is no shortcut by simply dropping
discrepancy terms paired with failed labels. Neither reduction
is a signed estimate on the remaining layers.
