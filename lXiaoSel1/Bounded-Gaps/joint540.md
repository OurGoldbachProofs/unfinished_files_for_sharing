# Strong mixed entries to .5399: joint private frequencies and a counted auxiliary divisor

**Internal paper argument relying on the listed analytic inputs.** The
statement is for test functions of rough integers on a special family
of moduli. It is not prime distribution up to .5399 and not a prime
gap bound. In particular it does not replace the signed test in
[star36 §6](star36.md) without an additional quantitative comparison.

Use the [pinned 168 TeX](audit168.md), denoted H, and the cited
inputs of [joint-incidence](joint-incidence.md),
[balanced](balanced.md), [packet-primes §2](packet-primes.md) and
[three-switch §2](three-switch.md). The global theorem of the
182 companion and the angular hypothesis H10:382 are **not** used
in this parameter range. The lever is to split off parts of **both**
private moduli, obtaining a direct Type II estimate past the overlap
limit for the original two ranges. To exploit it on an actual mixed
term, limit the number of large primes in the auxiliary Selberg
divisor, not just its total size or largest prime.

## 1. Statement

All exponents are to base $x$. Use
\[
 \begin{array}{c|cccccc}
 &T&a&\ell=1-2a&b&I&\eta\\\hline
 &.5399&.45985&.08030&.0802&.38975&.150
 \end{array}
\]
and put $\delta=.000011$. Call a retained label **strong** if its
fragments obey the tests of [strong36](strong36.md) piece II,
namely maximum $.0985$, combined mass above $.0355$ at most $.1737$,
and $2F(p)\ge3p-.000010$ for $.000010<p\le.0355$.
These are restrictions on the original retained labels.

Use squarefree moduli which are the wheel times any union of
selected primes of a pair of strong labels whose total exponents
sum to at most $T$. The wheel is fixed before taking $x$ large.
Residues are primitive and coherent at each prime; a fixed divisor
power weight is allowed on the modulus sum.

Write $R_b(n)=1_{P^-(n)>x^b}$ with $R_b(1)=1$ and take $f$ bounded
piecewise affine supported in $[b,a]$, fixed independently of $x$.
The two tests are
\[
 D_f(n)=\mu^2(n)R_b(n)\left(1-\sum_{d\mid n} f(\log_x d)\right),
 \qquad
 \chi_f(n)=D_f(n)1_{\text{no split with both exponents}\ \ge a}.
\]
The split uses the genuine prime labels of $n$. Both tests take
value 1 at a prime of size $x$. There are at most 12 labels on
the support, but **no positivity condition** on either test.

Take any fixed $0<y\le .344$. In the Selberg construction of
H40:5676–5699 use the divisor-closed set
\[
 \mathcal D_y=\{d\le x^y:\mu^2(d)=1,\ (d,W)=1,\quad
                 P^+(d)\le x^\eta,\quad \omega_{>x^b}(d)\le2\}.
\]
Use $P^+(1)=1$ and count distinct prime divisors above the indicated
threshold. Set $G_y=\sum_{\mathcal D_y}1/\phi(d)$ and
\[
 L_y(n)=\sum_{d\mid n}\lambda_d,\qquad
 \lambda_d=\frac{\mu(d)d}{G_y}\sum_{d\mid t,\ t\in\mathcal D_y}1/\phi(t).
\]
One can also omit $L_y$ entirely. For $U=D_f L_y$ or $\chi_f L_y$
the assertion is
\[
 \sum_{q}\tau(q)^C\left|\sum_{n\asymp x,\ n\equiv a_q(q)} U(n)
   -\frac1{\varphi(q)}\sum_{n\asymp x,\ (n,q)=1} U(n)\right|
                           \ll_{C,A} x(\log x)^{-A} .              \tag{1}
\]
Here $n\asymp x$ denotes $[x,2x)$, or any fixed subinterval,
and $C,A$ are arbitrary fixed positive constants.
In particular for disjoint retained restrictions in this family
the mixed test entry vanishes in the normalized limit by coherent
pairing (nest36 §2). On the grade036 grid the maximum sum of
integer degrees allowed by $T$ is **14942**. This says nothing about
the other entries or failed fragment tests.

## 2. Factor supply and Type II

Apply the color argument of H40:372–389 to **the whole test** before
expansion at modulus exponents in $[.49999,T+o(1)]$. Its only
dependence on the numerical endpoints there is the choice of added
primes: take the ceiling of the missing exponent midpoint divided
by $.000009$, at most 4500, in the intervals prescribed there.
For missing amount at most $10^{-9}$ add nothing. Otherwise the
prime exponents are between $10^{-10}$ and $.000010$, below $b$.
The test is coprime to the added primes. Thus averaging coherent
unit classes restores the original primitive mean exactly, and
the coloring leaves injective enlarged moduli with positive fixed
harmonic mass. Write $s$ for the enlarged exponent, $|s-T|<2\cdot10^{-9}$.

The enlarged product has order two at gap $\delta$, and its part
$P$ through $.057$ has order three at gap $.0000104$.
Indeed below $.0355$ the prefix at pivots above $.0000104$ is at
least $3p-.000010+s-T-o(1)$ by adding both tests, since missing
and overlapping labels cost at most the two original sizes minus
the original modulus exponent plus $o(1)$. All added primes are
below these pivots. Above $.0355$ the upper mass plus three times
the pivot through $.057$ is at most $.3474+3(.057)=.5184$;
the corresponding full order-two bound is at most $.5211$ by
strong36 §2. Use H10:44–49. The set-aside part has mass at most
$.3474$ with prime sizes in $(.057,.0985]$.

We need bilinear discrepancy for shorter exponent
$a-10^{-9}\le\gamma\le1/2$, with fixed divisor bounds and
Siegel–Walfisz including auxiliary coprimality on the shorter
factor. Below the sub-half cutoff use bilinear BV. In the
enlarged range the following are the actual witnesses.

* For $\gamma\le.498$ set $h=2T-1=.0798$. Choose three disjoint
  groups, with exponent within $\delta$ **below** the respective
  targets
  \[
      v=h/2+.000064,\qquad u=.5-\gamma-.000024,\qquad
      c=2h+.000197 .                                               \tag{2}
  \]
  The targets are for the private witness, its private complement,
  and the part of the shared modulus outside the selected divisor.
  If the set-aside mass exceeds $.298$, assign any one of its
  primes to the third group, leaving less than $.2904$.
  Otherwise assign none. All remaining set-aside primes are
  reserved for the selected divisor. Use the order-three property
  of $P$ first at $v$ leaving an order-two complement, then at
  $u$ leaving an order-one complement, then at $c$ less the
  already assigned prime size. All targets are positive; even
  after the three exact targets the part of $P$ reserved for
  the selected divisor exceeds $.2997-.298>0$. Thus every choice
  is within the required interval. This construction uses no
  factorization of the coefficients of the family.
* In the notation of joint-incidence §1, lower-case variables
  in this paragraph denote exponents. With the **achieved**
  $v,u,c$ put $r=u+v$, $q=s-r$, $D=q-c$, $V=2v$,
  $H=q+2r-(1-\gamma)$, $m=1-\gamma+H+V-D$.
  The nine slacks
  \[
   \gamma-q,\ s-\gamma,\ .55-s,\ .64-q-2r,\ H,\
   V-H-\gamma+q,\ \gamma-H-V-D,\
   \gamma-H-V-m/2,\ \gamma-H-V-3m/2+D
  \]
  are all above $.000017$; the last is above $.000237$.
  These are exactly (1) there. The script checks 32 vertices
  with independent one-sided errors and enlarged $\gamma$ range
  through $.498000001$.
* For $\gamma\ge .498$ take a private divisor at target
  $T-\gamma+.00015$ with the same one-sided error $\delta$.
  Full order one suffices. Write $q=s-r$ for the shared exponent.
  In balanced §1 the five slacks
  \[
   \min(\gamma,1-\gamma)-q,\ s-\gamma,\ .55-s,\
   q+2r+\gamma-1,\ 2-2.5s-3.5r-\gamma
  \]
  are above $.00013$. The check includes $10^{-9}$ endpoint padding.

As in packet-primes §2, truncate large divisor values **only**
after paying the sub-half step with the original sequence, and
transfer the truncated shared-modulus discrepancy back to it by
the same divisor-moment error. The ranges there require only
the modulus exponent below $.55$ and at the coincidence step
$QR^2\le x^{.64}$ for the joint calculation. Apply that argument
with the present fixed slack. This uses the two local operator
estimates in joint-incidence §6, not the narrower global routing
restriction of the cited companion. All cutoffs on the tested
sequences are fixed before choosing modulus divisors.

A single smooth factor of exponent at least $I$ is handled by H10:162
through $1/2$, since $.25+7\omega+2\delta<I$ for
$\omega=(T-.5)/2+5\cdot10^{-8}$. Through $.54$ the complement is at
least $.46>a$ so use the bilinear estimate when it has auxiliary
SW. Above $.54$ direct counting suffices since $.54>T$.

## 3. Opening actual auxiliary divisors

On a squarefree $b$-rough argument, every contributing divisor $e$
of $L_y$ has $j=0,1,2$ prime factors with exponents in $(b,\eta]$.
Its coefficient is
\[
       (-1)^j\,G^{(2-j)}_{y-\log_x e}/G_y+O(x^{-b}),               \tag{3}
\]
where the numerator uses the same definition with count cutoff $2-j$
and is zero at negative lengths. To see this, insert $t=ed$ in the
definition. The condition $(d,e)=1$ costs at most
$G_y\sum_{p\mid e}1/(p-1)$ upon removal, and
$e/\phi(e)=1+O(x^{-b})$. Retain the exact monotone ratio in (3);
**not** $G_{y-\log_x e}/G_y$ independent of $j$.
There are boundedly many labels in the test. Divisor powers and
$x^{-b}$ times the progression upper bound $2x/q+1$ give a power
saving on average including the main terms.

Sum over $j$ ordered labels with factor $1/j!$ as in H40:5768.
Since $\eta<2b$, on their intervals they are exactly $R_b$.
Decide which tags belong to the chosen divisor in the correction
$f$ and use one additional rough variable for its remaining part,
one for the remaining quotient. The constant term omits the first
of these. There are thus at most **four** rough factors, of which
at most **two** are untagged. Use partial summation on the divisor
argument and on the $e$ product for the ratio (3). To extend to
non-squarefree arguments bound the difference by a fixed divisor
power on multiples of $p^2$ for $p>x^b$; the two ranges of
H40:5776–5779 with $.54$ in place of $.534$ cost
\[
  x^{o(1)}(x^{1-b}+x^{.54+.32}+x^{.68}+x^{.54+.36}).
\]

Expand each $R_b$ by the convolution exponential H40:1882–1896,
blocking at $.04$. Discarded higher powers have cost
$x^{o(1)}(x^{1-b/2}+x^{.54+b})$ by those lines: a first power
above $x^b$ lies below $x^{2b}$ and has exponent at least two as
a power of its prime base. Closed blocks are at most $.08$,
separate prime-power labels at most $b$. There are at most 25
of these and at most four terminal products of combined exponent
below $.16$. The auxiliary SW argument with the first prime
above $\exp(\sqrt{\log x})$ gives an exponential saving also at
this blocking threshold, with the Rankin exponent there replaced
by $-.03\sqrt{\log x}$. Any group of size at least $a-o(1)$
has a closed block, separate large label, or free factor of
exponent $\ge.07$, since $a-.16>4(.07)$. This supplies SW,
also for the indicated intermediate complement in §2. On a
sub-half modulus at least one of those blocks or a polynomially
long smooth factor is present. Unless direct counting applies,
one chosen piece is below $.54+o(1)$ and the complement has
polynomial length; if the chosen piece exceeds $1/2$ the other
side has SW by the preceding argument. Use the classical bilinear
bound.

All product cutoffs in the expansion are at fixed positive
exponents at most $a$ (or trivial or at the full length), including
the partial summations, since a nonempty tag product has exponent
at least $b$. Boundary blocks of relative width $\xi$ at exponent
$p$ cost
\[
 O((x\xi+x^{1-p}+x^{T+p+o(1)}+x^{T+o(1)})(\log x)^{O(1)})
\]
before the fixed divisor powers, by fixing the cut divisor first.
Here $T+a=.99975<1$; use progression divisor moments and Cauchy as
in H40:5791–5795 with arbitrarily large log precision. Internal
block constraints are imposed on coefficients as in H40:1888.
In the interval or dyadic subdivisions of the free factors use
smooth cutoffs with polylogarithmic derivative losses, as in that
reduction. Finally, to treat $\chi_f$ rather than $D_f$, remove
the eligible part separately on the **original** true prime
labels. Partition by the first qualifying subset in a fixed
label order. On boxes the two sides have exponents at least
$a-o(1)$ and prime-interval auxiliary SW; all label weights use
only subset cutoffs or bounded variation with the same boundary
estimates. This uses at most 12 labels, still fixed. Coincidences
are paid by the squarefree error. In particular an assignment of
a split does not select different prime coefficients separately
for each modulus.

## 4. Why there is no fifth large factor

Consider an expanded box after the direct, one-smooth and
bilinear cases have been removed. Normalize exponents to sum
to one, with errors $O(1/\log x)$ as in H40:1896–1900. Since no
subset is in $[a,1-a]$, a sum below $a$ remains below $a$ on
adjoining unused factors each of exponent at most $\ell$.
Only smooth unrestricted factors can be larger than $\ell$,
since $.08<b<\ell$. Call these large. There are at most four,
one per original slot; omitting the count limit on the Selberg
divisor would not ensure this. Each large factor is below $I<a$,
so at least three are required by adjoining the remaining small
ones to a singleton.

* With four large factors there are two tagged ones of exponent
  at most $\eta+o(1)$. Exactly one pair in each complementary
  choice has exponent above $1-a$, by the small addition rule.
  The three such edges form a star or a triangle. In a star
  each leaf is above $1-a-I=.1504>\eta$, and the center above
  $1-3a/2>\eta$. In a triangle each vertex is below $a-\ell$ by
  the low edge to the isolated fourth vertex, and hence above
  $2\ell>\eta$ by a high edge. Two tagged factors cannot fit.
* With three, at least one is tagged. If $t$ is the residual
  exponent, each large factor plus $t$ is below $a$, so
  every opposite pair exceeds $1-a$ and each large factor
  exceeds $\ell+t$. Consequently $t<\eta-\ell+o(1)<.06971$.
  This is a **three smooth factor**, not a three-prime,
  application. Use [three-switch §2](three-switch.md), with
  residual exponent bound $\rho=.06971$ and a divisor of
  exponent $\beta\in[.305-\delta,.305]$ supplied by order one.
  Indeed
  \[
   4s-2+2\rho+.0003<.299321<.305-\delta,\qquad
         2-3s-\rho-.0003>.310289>.305 .
  \]
  All three smooth exponents lie between $.004$ and $.492$.
  The inequalities used in that proof after Poisson are its
  divisor interval (1) and the positive Fourier lengths
  $Q/N_i$, not the bound $.537$ for its particular old sieve
  support. In particular the nonzero and central exponents are
  strictly negative by that same interval. Alternatively the
  sixth moment exponents H40:1846–1872 at target $.275$ pass even
  through $t=.07771$ (128 terms below $-.00671$, central below
  $-.01379$). The alternative is not needed here.

This proves (1) with the stated inputs. If a tested label can
equal a retained prime (since $b<.0985$), do not assume that it
cannot. For the principal term excluding integers with a shared
prime costs at most $x^{1-b+o(1)}$ before division by $\phi(q)$
at each modulus; the fixed divisor-power sum against $1/\phi(q)$
is polylogarithmic. The coherent primitive kernel argument of
[nest36 §2](nest36.md) then applies, giving the asserted mixed
zero on disjoint retained profiles.

## 5. Ordinary price of the counted divisor

Use $B_x=(\phi(W)/W)\log x$. For $y\ge\eta$ one has
\[
 \liminf_x G_y/B_x\ge
 y-\{y\log(y/\eta)-y+\eta\}-
             \frac{(y-3b)_+}{6}\log^3(\eta/b).                    \tag{4}
\]
For $y\le\eta$ use $y$ instead (here $\eta<3b$).
Starting with unrestricted harmonic mass $y$, mark each omitted
prime above $\eta$ and integrate the residual upper mass:
$\int_\eta^y(y-u)\,du/u$. For the remaining omissions mark three
distinct primes in $(b,\eta]$, divide by $3!$, and upper bound
residual mass by $(y-3b)_+$. This is a union bound, valid even
with multiple marks, by Mertens and uniform subdivision as in
H40:5686–5689. The divisor-closed set supplies the same exact
diagonal factor $1/G_y$ as H40:5693–5699 and the same divisor
bounds, on arithmetic families for which the ordinary completion
is separately available. Formula (1) itself does **not** require
ordinary completion or a large price-square Gram.

Run **py -3 -B joint540.py** for the factor slacks, both
three-smooth exponent checks and the six lower bounds in (4).
For $y=.214,.240,.270,.295,.320,.344$ the floors are, respectively,
$.201957085721,.217199128981,.230094916006,.238254306291,
.244292509234,.248247961569$. The log upper bound uses 50 odd
series terms with geometric remainder. This is a cost for a
choice of lift, not the score of the root. For example, if
$i+j$ is 14942 and both labels pass, the identity relates the
prime entry to a signed composite entry with weights $\chi_f L_y$.
There is no assertion that this composite term is negligible.
