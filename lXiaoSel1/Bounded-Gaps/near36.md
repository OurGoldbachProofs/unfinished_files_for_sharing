# Removing a real mixed strip at degrees 7265–7401

**Conditional on the cited analytic inputs.** This treats a portion
of the actual prime correlation in [strong36 (3)](strong36.md).
It is not a pure-prime distribution statement up to the signal level.
There is still a more distant, and a failed-test, term.

## 1. Which rectangle?

Keep the exact retained profiles and notation of strong36. Separate
from $L$ the strip $Z$ of degrees $7264<j\le7401$ passing the same
tests as piece II (including $T$ and $U(.0355)\le.1737$); call
$Q=L-Z$. On the short side put $S_+$ equal to the portion with
$i>7026$. We use the [pinned H sources](audit168.md). All limits
and inner products have the same normalization as strong36.

* Against I, $Z$ has zero mixed prime term. For $p>A$ the upper
  mass of $Z$ plus the pivot $p$ is at most $.26055$, **less** than
  its size, which exceeds $.26246875$. For smaller $p$ use its own
  prefix. One leg suffices as in strong36 §2. Take order one,
  $B=.51830$, $d=.00030$, since $(6918+7401)h<.51830$. The prime
  test has maximum $<1$ including the dense-divisor loss.
* Against II with $i\le7026$ use the second row of strong36 §2:
  $(7026+7401)h<.52130$ and both upper tails are at most $.1737$.
  Thus the mixed prime term again vanishes.
* On $S_+$ against $Z$ the largest cap sum is $.5298876953125$.
  Put $a=.419664$ and $b_0=24\mathbf1_{E_a}$ on the tested integer.
  Here $E_a$ consists of products of five distinct primes with
  every pair product below $x^a$, with null boundary conventions.
  Use the distribution argument for $\mathbf1_{\mathbb P}-b_0$,
  H40:1814–1837,1846–1872,1903–1915,4030–4051. We obtain
  \[
   \langle S,Z\rangle_{\mathbb P}=(S_+,Z)_{b_0}+o(1).            \tag{1}
  \]

Here are the compatibility details for that last use. It is the
**modulus family argument**, not inclusion in a published grade-
or dimension-specific trial. At $T_0=.529906$ use the same averaging
construction above $.49999$, adding primes of exponent below
$.000010$ before invoking distribution. The physical prefix
through $A=.0355$ on the enlarged product is at least
$3p-.000010+\ell-T_0-o(1)$ at pivots above $.0000104$ and at most
$A$, with $|\ell-T_0|<2\cdot10^{-9}$. Indeed the two prefix bounds
add, and the added primes restore the lost mass. Retain the primes
through $.057$. The inclusive upper mass plus three times the pivot
at the other retained pivots is at most $2(.1737)+3(.057)=.5184$.
Above $.057$ the order-two bound is at most $.5211$ by strong36.
This supplies order three at $.0000104$ on the retained product
and order two at $.000011$ on the full product.

The set-aside part has exponent at most $.3474$. If above $.300$,
split off any one of its primes of exponent in $(.057,.0985]$,
otherwise split off 1. Hence $D'\le.300,E'\le.0985$ and
$D'+E'\le.3646$ in the three windows of H40:1828–1833. These are
the bounds of H40:4042, and the order-two input supplies exactly
the sixth-moment choices of H40:4044–4048. The auxiliary primes
are below the support cutoff $1-2a=.160672$; the same coprimality,
boundary, convolution and nonunit estimates apply. This uses the
stated estimates of H, **not** a new independent proof of all the
incidence and six-label inputs. The limiting harmonic main term
vanishes by disjoint retained profiles.

On $S_+$ squared the $b_0$ form is scalar in geometric units.
Group the two largest primes, of joint exponent in $[.4,a]+o(1)$.
Use H10:99–115 with $\sigma=.10001$ and the order-two or order-three
parameters of strong36 §2, and the ordered-box comparison of
H30:148. The maxima of all the bilinear affine tests are below 1
by the endpoint checks in near36.py. This does **not**
make the same assertion for the square of $Z$.

## 2. A two-tag bound needing only direct counting on the exterior

Using H30:150–154, with its five vertex products checked at this
$a$, the short scalar is at most
\[
 \mu=\frac{(5a-2)^4}{720(1-2a)(a/2)^4}.
\]
Indeed the successive differences of the ordered five exponents
satisfy the simplex inequality with coefficients $(2,4,6,3)$
and bound $5a-2$. The volume has Jacobian $1/5$ and the weight
is 24; log concavity gives the minimum product at a vertex.

For the exterior choose $w=.2325$. For each unordered pair of
different primes with exponents $y\le z$, set $\xi=y+z$.
Any pair on $E_a$ belongs, up to a vanishing boundary, to
\[
 t=1-3a/2\le \xi\le a,\qquad 2z-y\le g=3a-1.
\]
This is H30:1122–1126: the other three primes have total at most
$3a/2$ by their pair bounds and are individually at most $a-z$.
Use a fine fixed cell with upper pair sum $\xi_+$ and put the
ordinary Selberg lift with exponent $w-\xi_+/2$ on the detected
integer, conditional on divisibility by the pair. This exponent
is positive and below $.048<1-2a$, so the lift is 1 on the
signal. The tags are above $.1606>Y$ and exceed the auxiliary
level. Allow a vanishing collar, taking limits in $x$ before
shrinking the cells or collars.

Summing the squares over these tags with factor $24/10$ majorizes
the $b_0$ weight, since there are ten actual pairs there. For each
cell the lifted-square count has exponent at most
\[
  2(7401h)+\xi_++2(w-\xi_+/2)
     =2(7401h+w)=.999837890625<1 .
\]
Consequently the direct count with divisor bounds absorbs its
rounding errors even after normalization. Both tags avoid the
wheel, retained primes and auxiliary divisors; their independent
factor in the main term is $1/(pp')$. Use the ordinary harmonic
pairing and the Selberg lift of H10:71 ff., H30:1133–1137; no
large-modulus completion is needed. Partial summation of the tag
reciprocals and cell refinement give
\[
 (Z,Z)_{b_0}\ \le\ \frac{24}{10}\,m_Z
 \iint_{\rm polygon}\frac{dy\,dz}{yz(w-\xi/2)}+o(1).
\]
The use of a nonnegative majorizing square is essential for the
collar: it is not an assertion that a measure-zero slice on
exterior prime pairs has small discrepancy.

At fixed $\xi$, $y$ ranges from $(2\xi-g)/3$ to $\xi/2$.
The minimum of $yz$ is bounded below by
$p_*=(2t-g)(t+g)/9$, at the left endpoint with $\xi=t$.
Thus by Cauchy in the true positive $b_0$ form,
\[
 |(S_+,Z)_{b_0}|^2\ \le\ K_0\,m_{S_+}m_Z+o(1),\qquad
 K_0=\mu\,\frac{24}{10}\,
 \frac{a-t+2(g-w)\log((2w-t)/(2w-a))}{3p_*}<.000871 .             \tag{2}
\]
This is an explicit scalar substitute on this strip only, not
the optimized weighted projection in H40.


## 3. Exact charges and what remains

Run **py -3 -B near36.py** in this folder; no numerical optimization
is involved. For the logarithm expand in odd powers of the difference
over sum, $z=(a-t)/(4w-a-t)<1/2$, through degree 79 and add the
upper remainder $2z^{81}/(1-z^2)$. The script computes an interval
before rounding any masses, by the same procedure as strong36.
In units $10^{-12}$ the upper endpoint ceilings are

|item|ceiling|
|:--|--:|
|all degrees 7027–7264, ignoring the tests|12921966341|
|all degrees 7265–7401, ignoring the tests|5206081493|
|larger degrees, ignoring the tests|11884174482|
|near failure by flags|97170523|
|near failure by first prefix charge|1509751|
|near failure by other eleven|38270|

The all-near floor is 5206081492. Using unrounded bounds gives
$m_Z\ge.005107362950$, and (1)–(2), with the upper square root
taken by integer arithmetic, give
\[
 \limsup|\langle S,Z\rangle_{\mathbb P}|\le.000242040292 .
\]
Thus the unknown term has been reduced to $Q$ of geometric mass
at most $.012372220936$. It consists of degrees above 7401 and the
failed extra tests in degrees 6919–7401. Keeping the **entire**
square $\|Z+Q\|_{\mathbb P}^2\ge0$, rather than dropping the
unknown $Z,Q$ pairing by itself, a sufficient condition for
$H_1\le162$ is
\[
 \boxed{\ \liminf_w\limsup_x\langle S,Q\rangle_{\mathbb P}
                       >-.010495454618.\ }                         \tag{3}
\]
Here the limiting wheel variable is unrelated to the fixed auxiliary
level parameter of §2. The far and failed-test mixed terms in (3)
are not estimated by the geometric mass bound alone.
