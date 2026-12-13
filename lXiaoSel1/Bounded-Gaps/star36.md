# A small-star counterterm and a seven-prime minorant at .53296

**Internal research candidate, conditional on the named bilinear,
three-smooth and pairing inputs.** The conclusions concern a signed
arithmetic signal and one enlarged short norm. No claim of prime
distribution at .53296, or of a new prime-gap bound.

For prior inputs use the raw [H sources](audit168.md) and
[cross36](cross36.md), [near36](near36.md),
[nest36](nest36.md). The problem is that a fourth large unrestricted
factor can survive the convolution expansion. Killing it with an
extra three-prime correction can undo the pointwise order on the
five-prime set. We pair the three-prime change with a four-prime
change **away** from the configuration that forced it.

## 1. Parameters and partitions

Use physical exponents in base $x$, with total $1+O(1/\log x)$
and tested integer at least $x$. Use the following constants:
\[
\begin{array}{ll}
 T_0=.53296,\quad a=.432,\quad b=.1359,&
 \ell=1-2a=.136,\quad I=.36545,\quad d=.257,\\
 L=.2025,\quad \nu=1-3a/2=.352,& H_*=.3924,\quad h_*=.0001.
\end{array}
\]
A list of exponents is eligible if it splits into two groups each
of sum at least $a$. Coarsening an **ineligible** list preserves
ineligibility. Work with labeled positions; a partition $\pi$ gives
the block sums $y_\pi$. All singletons initially exceed $b$, and
on ineligible lists all block sums also exceed $b$.

On three entries define the indicator $A$ as the disjoint union of

* $A_0$: all entries at least $d$;
* $A_*$: one entry $X$ in $[L,a-L]$, one $Y$ in $[\nu,H_*]$,
  one $Z$ in $[2L,a)$, with
  \[
    Z\ge2\max(L,1-a-h_*\lceil Y/h_*\rceil).
  \]

The latter roles are unique by their disjoint intervals. The fixed
step is deliberate: all boundaries now concern **individual subset
sums**, not a moving comparison between two products. At four
entries let $J(y)$ count mergers of one pair that give $A_*$ and in
which the **merged pair is the middle role $Y$**. Let $K(y)$ count
all one-pair mergers giving $A$.

On ineligible lists of length up to four take coefficients
\[
 C_1=1,\quad C_2=-1,\quad C_3=2-2A,\qquad
 C_4=-6+2K-2J.                                                     \tag{1}
\]
Put $C$ equal to zero on eligible lists. On a squarefree product
of primes above $x^b$ with ineligible exponent list $y$, define
\[
 \chi_3(y)=\sum_{\pi:\,|\pi|\le4} C(y_\pi).
                                                                    \tag{2}
\]
Set it to zero on the rest. In particular the repeated-prime
convention is the same as before. The name $\chi_3$ refers to the
third **signal**, not to a limit of three factors.

## 2. Exact pointwise calculation, including six and seven

For lists of sizes 1 through 4 the values in (2) are respectively
$1,0,-2A,-2J$. Indeed every three-block coarsening of four is a
single merger, so the $2K$ term cancels its entire extra charge.
For a list of $n\ge5$ let $\sigma$ run over three-block partitions
with $A(y_\sigma)=1$, and set
\[
 r_\sigma=\sum_{B\in\sigma}(2^{|B|-1}-1).
\]
This counts refinements into four blocks. Let $j_\sigma$ count the
ones in which $Y$ is the block refined, if $A_*=1$, zero otherwise.
Each such refinement gives a pair counted in $J$ and conversely.
Thus (2) equals
\[
 1-S(n,2)+2S(n,3)-6S(n,4)
     +2\sum_\sigma(r_\sigma-1-j_\sigma),                           \tag{3}
\]
where $S(n,j)$ denotes a Stirling number of the second kind.
The base values for $5,6,7$ are $-24,-240,-1560$. Eight primes
are impossible since $8b>1$.

Order the exponents $x_1\ge\cdots\ge x_n$ temporarily. Call a
subset winning if its complement sums to less than $a$, so its own
sum exceeds $1-a$. Work off the null boundaries. All singletons
for $n\ge5$ are below $a$ by the complementary four. We need the
following exhaustive cases.

* Five, no winning pair. All pairs sum to less than $a$.
  Then $x_1\le(4a-1)/3+o(1)<d$ by adding the four involving it.
  So $A_0$ is impossible. In $A_*$ the smallest block must be a
  singleton ($2b>d$); the other two cannot be singletons as
  $\nu>d$. For sizes $(1,2,2)$ we have $r_\sigma=2$ and
  $j_\sigma=1$, hence **no net change** from $-24$. This is
  where the middle-block counterterm is needed.
* Five, just the pair $(1,2)$ winning. Then $x_1>(1-a)/2$,
  $x_1<a-b$ from $x_1+x_3<a$, and $x_2>1-2a+b>d$.
  Also $x_3<(3a-1)/2<L$. No star is possible, because every
  singleton is either below $L$ or above $d$, and every block of
  size at least two exceeds $d$. For $A_0$ every singleton must
  be one of the two large entries. There is one partition of sizes
  $(3,1,1)$ contributing $r_\sigma-1=2$, and six of sizes $(2,2,1)$
  contributing 1 each. Thus the score is $-8$.
* Five, at least two winning pairs. Then $x_1+x_3>1-a$.
  From the two wins and $x_4+x_5>2b$ we have
  $x_1>1-2a+2b>.4077$, whence $x_1+x_5>a$ and all four pairs
  containing 1 win. No disjoint pair can win. Thus
  $x_2+x_3+x_4<a$ and $x_2<a-2b<L$. The same singleton rule
  leaves three partitions of type $(2,2,1)$, score $-18$.
* Six. All pairs lose by the complementary four. Also
  $x_2+x_3+x_4<a$: otherwise this triple wins and
  $x_1+x_2+x_3+x_4>4(1-a)/3$, impossible since
  $4(1-a)/3+2b>1$. Hence $x_1>1-5a/3-o(1)>d$ by bounding
  the mean of the other five, and $x_2<a-2b<L$. Again no star
  occurs. Ten partitions of type $(3,2,1)$ contribute 3 each;
  fifteen of type $(2,2,2)$ contribute 2 each. The score is $-120$.
* Seven. Every triple loses by the complementary four. Every
  singleton is below $a-2b<L$. Only the 105 partitions of type
  $(3,2,2)$ occur, each contributing 4. The score is $-720$.

Consequently **$\chi_3\le\chi_2\le\chi_1\le1_{\mathbb P}$** for
the first two signals of nest36. Indeed the prior five-prime
exception with cutoff $.42575$ is contained in the no-winning-pair
case, since deleting two pairs leaves exponent above $.1485>b$.
In the earlier exceptional triple the minimum is at least $.274>d$
and every singleton is below $.42575$ (its complement exceeds the
threshold), so it belongs to $A_0$ here. Everywhere else on
composites the new signal is nonpositive.

## 3. Why the new coefficient vanishes on the four-factor obstruction

Let $R(m)=1_{P^-(m)>x^b}$, with $R(1)=1$. Use (2) in its convolution
form on the rough squarefree support, subtracting the eligible part
after expansion as in cross36 §2:
\[
 \sum_{j=1}^4\frac1{j!}
  \sum_{\substack{\prod_i m_i=m\\m_i>1}}
       C_j((\log_x m_i)_i)\prod_i R(m_i).
\]
One may impose $m_i>x^b$ before opening. On an eligible **fine**
list the displayed value need not vanish; remove it by assigning
one eligible split of the genuine labeled primes and using the
bilinear comparison. There are at most seven such labels. This
is a bounded step weight in subset sums, with a fixed enumeration
of subsets and labels.

Use the same rough expansion as cross36 with small blocking at
$.06$. Thus large prime-power labels are at most $b$, closed
blocks at most $.12$, and the four possible final small pieces
total at most $.24$. Any group of exponent at least $a-o(1)$
has an auxiliary Siegel–Walfisz block or an unrestricted factor
of exponent at least $.04$ (after the same fine subdivisions).
Use bilinear estimates on any eligible division, and the one-smooth
or long-factor estimates on an unrestricted factor of exponent
$\ge I$. On a remaining box call each expanded factor of exponent
above $\ell$ large. Such factors must be unrestricted and occupy
distinct original slots. Use normalized scale exponents of sum one
as in H40:1896–1900. All comparisons of slot sums at fixed cutoffs
may discard boundary boxes; the remaining inequalities have the
same slack under the $o(1)$ scale changes. A sum below $a$ remains
below $a$ upon adjoining any remaining small factors: the first
crossing would reach $[a,1-a]$. There are at least three large
factors, since any one plus all small factors is below $a$.
Write $t$ for their complementary mass.

**Four large factors.** Among complementary pairs exactly one edge
has sum above $1-a$. In fact a low edge stays low after adjoining
all the small factors. The three high edges form a star or triangle.

* In a star let the center have exponent $m_0$. Adding the three
  low leaf-pair bounds (each pair plus $t$ is below $a$) gives
  $m_0>\nu+t/2$. The original center slot $Y$ therefore lies
  between $\nu$ and $I+2(I-\nu)<H_*$. Each leaf slot exceeds
  $\max(1-a-I,1-a-Y)\ge\max(L,1-a-Y)$ and is below $a-L$
  by its low pair with another leaf. Merging any two leaves gives
  $A_*$ with merged role $Z$; hence $K=3,J=0$. Merging into
  the center does not qualify since that pair exceeds $1-a$
  and the remaining leaves are below $d$. Thus $C_4=0$.
* In a triangle a vertex is below $a-\ell$ by the low pair with
  the fourth factor; hence it exceeds $2\ell>d$ by a high edge.
  The fourth slot is below $a-2\ell<L$ by any of its low pairs
  including all small mass. Exactly the mergers into a vertex
  qualify for $A_0$, giving $K=3,J=0$ again.

**Three large factors.** Each is above $\ell+t$ since the other
two each satisfy $m_i+t<a$. Also $t<(3a-1)/2<L$. When
$t\ge.12101$ the three large slots exceed $d$. At $j=3$ this
gives $C_3=0$; at $j=4$ the fourth slot is below $L$ and exactly
the three mergers involving it qualify, so $C_4=0$. All remaining
three-smooth estimates therefore need $t\le.12101$ only.


## 4. Arithmetic domains and the restrictions on the new statement

Take two of the strong retained arrays of strong36, with $T$
there and $U(.0355)\le.1737$, and cap sum at most $T_0$.
The distribution assertion used below is that their $\chi_3$
entry equals its scalar geometric main term up to $o(1)$.
Here is the specialization of the inputs.

1. Average back **on the rough signal** before opening the
   convolutions, as in H40:5716–5720. We have
   $T_0-.49999<.033$ and the same number bound of 4000 small
   auxiliary primes. As in near36, through $.057$ the retained
   product has order three at gap $.0000104$ and the whole
   enlarged modulus has order two at gap $\delta=.000011$.
   The upper pivot bounds are $.5184,.5211$; set-aside size is
   at most $.3474$, splittable into $D'\le.300,E'\le.0985$.
   Set $\omega=(T_0-.5)/2+5\cdot10^{-8}$ and take enlarged
   exponent $|q-T_0|\le2\cdot10^{-9}$.
2. On $a-10^{-9}\le\gamma\le.466$ the incidence test of
   H10:453–458, H40:3655–3666 applies. The maximum of
   $12\omega+6\delta,16\omega+7\delta,.3+8\omega+3.2\delta$
   is below $a-10^{-9}-.0001$; $2\gamma+4\omega+2\delta<.999$.
   The first target exceeds $.084$, $q-\gamma>.066$ and
   $U>.001,V>.3001$ for the other two divisor windows, with
   $4q-2>E'$. Use the same fixed interior retreats.
3. Above $.466$ use H40:2142–2156 with the weaker gap
   $.000061$, inner target $T_0-.49980$ and lower end $.466$.
   Here $Q,RQ^2,H_*$ in that source are bounded on exponent
   scales by $.068,.601,.066$ respectively (its $H_*$ differs
   from our angular bound). The doubled first exponent is
   below $-.0017$, the second below $-.333$ and the last below
   $-.0002$ for a split, or at most $-.00001$ for the whole
   factor. This uses the ambient $.09,.64,.084$ requirements
   of those lines, not a claim of the tighter $.600$ bound in
   H40:5729. The one-smooth threshold
   $.25+7\omega+2\delta<I$ permits the earlier long-factor
   treatment up to $.54$, then direct counting; see H40:5731.
4. Take the original three-smooth sixth moment H40:1846–1872,
   choosing $s\in[.26493-\delta,.26493]$. The singly dense
   complement is longer than the required residual length to
   the power $6/7$. At $q=T_0\pm2\cdot10^{-9}$, the two endpoints
   of $s$, and $t=0,.12101$, all 128 moving powers of cross36 §3
   are below $-.000164$ and both central powers below $-.0075$.
   This does not use the further selected-divisor upgrade.
5. The number of labels in the fine eligible correction is now
   at most seven, still fixed. As in cross36 §3 use prime interval
   Siegel–Walfisz with auxiliary coprimality on either group of the
   chosen split. All extra thresholds, including the step in §1,
   are on products with exponents $v\le a$, so the boundary-box
   cost before the fixed divisor losses is
   $O(x\eta+x^{1-v}+x^{v+T_0}+x^{T_0})$ at relative width $\eta$.
   We have $v+T_0<1$. This is a **relative-width** estimate:
   one need not discard a strip of width $O(1/\log x)$ in exponent.
   Indeed when selecting bilinear boxes of expanded factors, use
   the normalized interval $[a-10^{-10},1-a+10^{-10}]$.
   The remaining boxes have fixed slack at all subset comparisons
   in §3, including $Y>\nu$ and the inequality of each leaf
   against $1-a-Y$. Thus the actual slot comparisons there follow
   from the scale inequalities for all sufficiently large $x$.
   The step in the lower bound on $Z$ only weakens that test.
   The power-label, repeated-prime and nonunit arguments are those
   of H40:1882–1896,1911,5803 with the new $b,T_0$; in particular
   $b+T_0,.32+T_0,.36+T_0<1$.
6. For the diagonal, not only for disjoint supports, use the
   coherent primitive main-term calculation in nest36 §2. Thus
   the scalar is $1-\mu_3$, where $\mu_3$ is the positive composite
   cost in the ordered-prime measure. The remaining use of the
   distribution inputs is limited to these indicated families.

## 5. Composite charge

All volumes below are in the ordered simplex coordinates of
cross36 §4, before the reciprocal product of the exponents.

* The three-large charge is at most
  $2((1-3d)^2-3(1-a-2d)^2)/(12d(1-d-a)a)$ as in cross36.
* For the star, first omit the upward rounding of $Y$ in the
  lower bound on $Z$. At fixed $Y$ put
  $M=\max(L,1-a-Y)$. Since $Z<a$, the available $X$ lie between
  $M$ and $1-Y-2M$. Enlarging the $Y$ range to
  $[\nu,1-3L]$, the width $1-Y-3M$ increases linearly from zero
  to $a-2L$ at $B=1-a-L$, then decreases linearly to zero.
  Its area is $3(a-2L)^2/4$. The product is at least
  \[
     p_*=\min(\nu a^2/2,\ BLa,\ B(a-L)2L,\ (1-3L)2L^2)
  \]
  by log concavity on the two triangles. Rounding adds width
  at most $2h_*$ over $[\nu,H_*]$, where the cruder product
  $L\nu(2L)$ suffices. Multiply the combined integral by 2.
* For each contribution to $J$, split the middle label $Y$ into
  two unordered parts above $b$. This multiplies its density
  by at most
  \[
   \frac{Y}{2}\int_b^{Y-b}\frac{dv}{v(Y-v)}
       =\log((Y-b)/b)\le\log((H_*-b)/b).
  \]
  Each admissible merger of four labels is counted with exactly
  that multiplicity; the roles on the triple are distinct.
  Enlarging to all such splits gives an upper bound.
* Five without a winning pair uses the same charge
  $24(5a/2-1)^4/(1080\ell(a/2)^4)$ as in nest36. In the single
  winning-pair case the largest label lies in
  $((1-a)/2,a-b)$, and the three smallest in
  $(b,(3a-1)/2)$, all four widths
  $u=(3a-1)/2-b$. The volume is at most $u^4/3!$ with
  product at least $(1-2a+b)^2 b^3$. In the four-win case use
  the four small labels in $(b,a-2b)$, giving volume
  $(a-3b)^4/4!$ and product at least $(1-2a+2b)b^4$.
* At six use volume $(a-3b)^5/5!$, product at least
  $(1-5a/3)b^5$; at seven use the whole translated ordered
  simplex with volume $(1-7b)^6/(6!7!)$ and product at least
  $b^7$. In each case multiply by the absolute score from §2.

Run **py -3 -B star36.py**. The eight individual upper ceilings
in units $10^{-12}$ are
\[
 210903290302,\ 34759508032,\ 22079564276,\ 3074634679,\
 154029333,\ 1880014979,\ 652793849,\ 3091769 .
\]
Thus $\mu_3<.273507$. The script checks the geometry inequalities
and powers, enumerates the nonstar refinement counts of §2 and
uses an odd-series upper bound for the logarithm. These arithmetic
checks do not themselves establish the upstream estimates.


## 6. Nested application to the same 36-coordinate root

Take the **original** strong36 short array and add degrees
7265–7375 passing piece II's tests. Call this $S''$; the rest
of the exact marginal is $L''$. In increasing order put
\[
 U:\ i\le7052,\qquad V_1:\ 7053\ldots7290,\qquad
 V_2:\ 7291\ldots7331,\qquad V_3:\ 7332\ldots7375 .
\]
$U$ has geometric self term and zero cross against everything in
$S''-U$ by the same two short tests as in nest36 since
$(6918+7375)h<.51830$ and $(7052+7375)h<.52130$.
All three higher groups satisfy the prefix and upper-tail tests.
Use the first signal on $V_1$ against $V_1,V_2,V_3$, the second
on $V_2$ against $V_2,V_3$, and the third on $V_3$ against itself.
The respective maximum index sums are $14665,14706,14750$.
The last of these gives $.532958984375$. Applying the pointwise
order first to the entire upper sum, then to $V_2+V_3$, then to
$V_3$, and using the vanishing mixed main terms gives
\[
  \|S''\|_{\mathbb P}^2\ge
   m_{S''}-\mu_1m_{V_1}-\mu_2m_{V_2}-\mu_3m_{V_3}+o(1).
\]
No mixed term is removed by applying a one-sided estimate
directly to a product of possibly different signs.

Run **py -3 -B starface36.py** after the strong36 checks. In units
of $10^{-12}$ the three pre-test masses have ceilings
$12278829957,1616968633,1607858466$. The new pre-test mass has
floor $4313992957$ and the flag and prefix charges have ceilings
$76949315,1238731,31443$. Combining the unrounded endpoints,
the geometric addition to the strong36 short part is at least
$.004235773469$ and the total signal charge at most $.000674777436$.
Hence
\[
 \liminf\|S''\|_{\mathbb P}^2\ge1.025035985853,\qquad
 m_{L''}\le.013243810417 .
\]
The second number does not control the true prime norm of $L''$.
A sufficient condition for $H_1\le162$ is now
\[
 \boxed{\ \liminf_{w_0}\limsup_x
   \langle S'',L''\rangle_{\mathbb P}>-.012517992926.\ }            \tag{4}
\]
This remains open. This is an alternative split of the same
root, not an additive credit on top of near36 or nest36.
