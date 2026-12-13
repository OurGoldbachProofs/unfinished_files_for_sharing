# From codimensions of the six-cycle to a longer Type III multiplier

**Internal research candidate.** The new geometric input is §1 of
[six-cycle.md](six-cycle.md); it is a proof proposal requiring
independent review, not a black-box published theorem. Other inputs
are [three-switch.md](three-switch.md), and the second companion
**C** pinned in six-cycle, especially (12.9) and §§13–15, combined
PDF pp.115–119. The statement in §4 is about three **smooth**
factors; it does not assert distribution of three arbitrary prime
factors up to the same level, or a prime gap of 168.

## 1. An incomplete operator moment

Write $\preceq$ for the harmless $X^{o(1)}$ factors, allowing also
arbitrarily small fixed power retreats in the Type III application.
All integer lengths and moduli below are at most a fixed power of
$X$. For squarefree $P$ give each prime a fixed unit parameter as
in six-cycle §1; form the matrix $Z_P$ by entrywise CRT products
of the **normalized** $Z$ there. All four variables have the local
unit restrictions. Take row and column intervals of length $\ll M$,
and two parameter intervals of length $\ll R$, where $M,R\ge1$.
Then
\[
 \frac{1}{R^2}\sum_{u,v}\|Z_P(u,v)\|_{\rm op}^6
 \preceq M^6\left(\frac{1}{M^2}+\frac{1}{P}
                   +\frac{P}{R^2}+\frac{P^{3/2}}{R^2M^2}\right).             \tag{1}
\]
The implied factors need not be uniform as a function of an
unbounded number of rows of the cycle; only six are involved.

**Box counting.** At primes with product $a$ impose an algebraic
condition of codimension at least one in six indices, and at
disjoint primes with product $d$ one of codimension at least two.
The sets, over an algebraic closure of each residue field, can
vary, with bounded degree and number of components. The number of
boxes' points satisfying all tests is
\[
          \preceq M^6 (1/d+1/M)(1/(ad)+1/M).                                \tag{2}
\]
Here is a simultaneous projection justification. Take projective
closures and choose a linear projection onto five coordinates for
the first tests and the first four of those coordinates for the
second. At each prime a generic choice gives finite fibres with
bounded cardinality: the projective centre in the hyperplane at
infinity can avoid all points at infinity of the varieties, since
these have dimensions at most four and three, respectively.
The bad choices lie on a hypersurface of bounded degree in the
matrix entries. For instance, in dimension at most four at infinity,
intersect with five generic linear forms, using the Chow form on
each equidimensional component (use its dimension plus one of the
forms), likewise for the four-form condition. Include singular
matrices among the bad choices.

One integer matrix with entries of logarithmic-power size suffices.
With $L=\log X$, drop the primes $\le C L/\log L$ at cost
$X^{o(1)}$ in the right side, by the Chebyshev bound. The number
left is $O(L/\log L)$, uniformly over our moduli, with constant
depending on their fixed power bound. For entries uniform in
$[1,\lceil L^3\rceil]$, the probability of a bad projection at $p$
is $O(1/p+1/L^3)$ by the polynomial zero bound with the maximal
residue mass. Choose $C$ sufficiently large and use a union bound.
The transformed integer box lies in six intervals of length
$O(M L^3)$ and the map is injective; if there are no retained
conditions one may take the identity. Choose the first four
coordinates freely, then the fifth in boundedly many classes per
prime dividing $d$, and the sixth in boundedly many per prime
dividing $ad$ (at the second type discard impossible fifth choices).
CRT gives (2), including the case of boxes shorter than a period.

**Completion.** Majorize the sixth powers by
$\operatorname{tr}((Z_P Z_P^*)^3)$ before opening, which gives (1)
of six-cycle with the six indices. Complete in $u,v$ modulo $P$.
The two frequency variables below are global residues, scaled by
units at the primes; the corresponding local zero tests are unchanged.
Apply the prime estimate in six-cycle §1 as a sum of upper bounds:
* baseline $p$ for any indices;
* extra multiplier $\sqrt p$ on a codimension-one test if one of
  the frequencies is required to vanish, assigning the prime to
  one such axis, including the option where both vanish;
* extra multiplier $\sqrt p$ on a codimension-two test for nonzero
  frequency coordinates;
* extra multiplier $p$ on a codimension-two test with both
  coordinates zero.

Write $a_1,a_2,b,c$ for the disjoint products in the second
(two axes), third and fourth choices; $a=a_1a_2$ and $abc\mid P$.
For each *fixed* frequency pair the box cost is given by (2) with
$d=bc$. No uniform choice of a common exceptional variety for all
frequencies is needed. In the remaining frequency sum impose just
the divisibilities $a_1c,a_2c$. The interval Fourier masses are
$\preceq R+P/(a_i c)$ by C Lemma 9.1. Thus each normalized
contribution divided by $M^6$ is
\[
 \preceq\frac{P}{R^2}
    \frac{\sqrt{a b}\ c}{\min(bc,M)\min(abc,M)}
     \left(\frac{R}{P}+\frac1{a_1c}\right)
     \left(\frac{R}{P}+\frac1{a_2c}\right).                                 \tag{3}
\]
The number of assignments is subpower. For the term quadratic in
$R/P$ use $\sqrt{ab}\,c\le \sqrt{bc}\sqrt{abc}$ and
$\sqrt t/\min(t,M)\le\max(1,\sqrt P/M)$ for $1\le t\le P$.
For either mixed term use $\sqrt{ab}\le\sqrt{abc}$ to get
$\preceq R^{-1}(1+\sqrt P/M)$, bounded by the right side of (1)
after dividing by $M^6$. For the constant term use
$\sqrt{b/a}/c\le\sqrt b$ and both denominator factors at least
$\min(b,M)$, giving the last two terms of (1). This proves (1),
also trivially when $P=1$. There is no enlargement of a signed
cycle by prematurely throwing away restrictions.

## 2. The nonzero Poisson frequencies

Keep the assumptions, exact sums, truncations, and notation through
(3) of three-switch. Write $M=M_0$, $Q\asymp X^s$,
$S=X^\beta$ for the divisor scale of the original $l$ prior to
removing the Fourier divisor $b$. For its remaining squarefree
part $q\asymp Q_0=Q/b$ assign the inherited divisor $v\asymp V$
in $S/O(b)\le V\ll S$. In the completed second moment of
three-switch §3 use $g=(r_1,r_2)$, $r_1=g u,r_2=g u'$,
$w=V$-scale times $g$ (exactly $w=vg$),
$R_0=Q_0/V$, $R=R_0/g$, $C=wuu'$. All local units are as in
that proof. Complete at the exact frequency $c\ne0$. C (12.9)
splits the two private Fourier factors, one depending on $m$ and
one on $n$, from the shared correlation. The vectors incorporating
the private factors have norm product $\preceq M R$. There is no
claim that they are independent of $u,u'$.

Set $e=(c,w), P=w/e$. At primes in $e$ use the Schur multiplier of
C (13.2)–(13.3): matching equal residues of $mu^3,n(u')^3$
is an orthogonal block projection of operator norm at most one as
a multiplier; hence the full local cost is $\preceq e$. At primes
in $P$ the matrix is $\sqrt P Z_P(u,u')$ by C (13.4), with fixed
unit parameters $a_p^\dagger c^{-1}(w/p)^{-2}$ independent of
$u,u'$ by coherence. Extra unit conditions are row and column
projections. Apply (1) by Hölder to the **nonnegative** operator
norms, over the two private factors of size $R$; this permits
enlarging the outer parameter intervals before evaluating their
trace. Their average operator price after putting back the
normalization and local zero factors is
\[
 \preceq e\sqrt P\,M
   \left(M^{-1/3}+P^{-1/6}
         +P^{1/6}R^{-1/3}
         +P^{1/4}R^{-1/3}M^{-1/3}\right).
\]
At fixed $w$ replacing $P$ by $w$ costs powers of $e$ respectively
$1/2,2/3,1/3,1/4$ relative to the display with $e=1$.
All can be summed with the completion envelope
$K_0^{-1}(1+|c|/K_0)^{-3}$ using C (13.6), even when the common
dyadic $K_0$ is below one. This envelope is independent of the
private moduli after taking a fixed dyadic block, with a harmless
constant factor.

For fixed $g$ the remaining costs are $V^2$ for the inherited divisor
and weight, $R^2$ for the private factors and $MR$ for their vectors.
Thus before the four parenthesized factors the bound is
$\preceq M^2 Q_0^3 V^{-1/2}g^{-5/2}$. The extra factors grow
at worst as $g^{7/12}$, so summing over $g$ gives
\[
 \mathcal T_{2,\ne0}\preceq
  M^{5/3} Q_0^3 V^{-1/2}
  +M^2 Q_0^3 V^{-2/3}
  +M^2 Q_0^{8/3}
  +M^{5/3} Q_0^{8/3} V^{1/12}.                                              \tag{4}
\]
This is the replacement for (4) of three-switch. Its (5), the central
term $\preceq H_b(M^2 Q_0+M Q_0 V)$ from the actual integer
inverse-cube equality, is unchanged.

## 3. A divisor interval rather than a nominal smoothness assumption

Suppose each original modulus in the block possesses a divisor with
exponent $\beta_\ell\le\beta\le\beta_h$. Choose one and record the
choice in the modulus coefficients. The number of resulting dyadic
blocks is logarithmic. Use the lower $V$ endpoint for negative powers
in (4), the upper endpoint for positive powers. Inserting $Q_0=Q/b$
and $H_b\asymp HX^{3\epsilon}/B$ as in three-switch, the residual
Fourier-triple weights for (4) are
\[
 \frac{A_b}{B^{1/2}b^\nu},\qquad
 \nu=\frac{13}{4},\,\frac{19}{6},\,\frac{10}{3},\,\frac{10}{3}.
\]
The centre uses $A_b/(B b^{5/2})$. All are summable by the Euler
factor in C (15.2), including arbitrarily high valuations. Dividing
the total error by $X$, setting $M\le X^\rho$ and using $H=Q^3 M/X$
up to scale constants gives the following six upper exponents:
\[
\begin{array}{ll}
 -.5+s+\rho/3-\beta_\ell/4,&
 -.5+s+\rho/2-\beta_\ell/3,\\
 -.5+5s/6+\rho/2,&
 -.5+5s/6+\rho/3+\beta_h/24,\\
 -1+3s/2+\rho,&
 -1+3s/2+\rho/2+\beta_h/2 .
\end{array}                                                                  \tag{5}
\]
Requiring them all uniformly strictly negative suffices. The
nonzero-frequency statement used the coherent residue classes;
averaging over those independent local parameters recovers the
primitive means with the same fixed coefficients. The dualization,
outer cutoff, and auxiliary retreats are as in three-switch §2.

## 4. Consequence on actual mixed moduli and its exact limit

Take $R_{\rm root}=.287$, $T=.24999$, and the section7 trial
with five lower gates. For every selected squarefree mixed modulus
of exponent $s\le.537$ the candidate conclusion is (2) of
three-switch (coherent discrepancies with absolute value inside
the modulus sum, arbitrary fixed logarithmic savings) for
\[
   \alpha*\psi_1*\psi_2*\psi_3,\qquad M\le X^{.1031},
 \quad X^{.004}\le N_i\le X^{.492},\quad MN_1N_2N_3\asymp X,
\]
where $\alpha$ is divisor bounded and the $\psi_i$ are smooth as
in that input. At $s<.49999$ use the same sub-half BV step.
For $.49999\le s\le.536$ the wheel and selected root primes give
$[\beta_\ell,\beta_h]=[s-.24999,.28701]$.
For $.536<s\le.537$ take
\[
                   [\beta_\ell,\beta_h]=[.28560,.28578].
\]
Indeed, start with the wheel and all selected root primes **above**
$X^{.00015}$. This has exponent at most
$.287-.0015+.00001=.28551$. Append available selected primes
through $X^{.00015}$ to cross the lower target. All unused larger
primes are from the companion, weighing at most $.24999-.0015$;
hence the total available before stopping exceeds
$.536-.24849=.28751$. The overshoot is at most .00015.
Only the original whole-label gate was used, without postselection
independence. The wheel at fixed $w$ has exponent below .00001
eventually. The upper bounds in (5) are affine in $s$ within
each range. Their maximum over the displayed endpoints is
$-1/30000$, from the first exponent in the top range. The
auxiliary power retreats can be chosen much smaller. The interval
applies to the original moduli, with the Fourier loss $b$ already
allowed in §3.

This removes the **three-smooth-factor** obstruction of the
packet-primes §4 dichotomy (three free atoms, total remaining
exponent $<.1+o(1)$) through $.537$, using only the selected
moduli in this section. It does not remove the *bilinear*
alternative for shorter exponent $\gamma$ between $.4$ and
$.4685$ at that level. In particular the weight is not being
applied to three prime variables directly. Products in the
classical three-prime layer still have an unpaid contribution.
The script [six_check.py](six_check.py) checks finite identities,
index equalities, and rational constants; it does not check the
geometric estimates or prove the signed inequality.
