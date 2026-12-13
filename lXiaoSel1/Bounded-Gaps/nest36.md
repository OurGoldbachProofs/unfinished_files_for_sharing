# Nested minorants: a real prime-norm lower bound through degree 7353

**Conditional on the listed analytic inputs. Not a proof of a
new prime gap.** We bound an enlarged part of the actual prime
norm. The mixed term with the new remainder is not eliminated.
The benefit is a pointwise order of signals, not an assumption
of a diagonal prime Gram outside [strong36](strong36.md).

## 1. Profile decomposition

Keep the 36-tuple, root and ordinary normalization of
[grade036](grade036.md), and the entire short part $S$ of strong36.
Add the roots of degree $7265\ldots7353$ passing the extra tests of
piece II. Call the enlarged short part $S'$ and the remaining
exact marginal $L'$. Decompose $S'=U+V+W$ in increasing order:

|restrictions|degrees|
|:--|:--|
|$U$|through 7074|
|$V$|7075 through 7312|
|$W$|7313 through 7353|

These letters denote retained arrays after the tests, summed on the
original shifted integers in the prime form. Write $m_J$ for the
normalized geometric mass of an array $J$. In particular they are
not the prime norms by definition. The wheel is unrelated to the
symbol $W$ for the last band.

For the old portions, the prime pairing of $U$ against itself and
the higher disjoint restrictions is geometric by strong36. For new
portions against $U$, use the order-one and order-two tests of
[near36 §1](near36.md): $(6918+7353)h<.51830$ and
$(7074+7353)h<.52130$, where $h=.296/8192$. Thus
\[
    \|S'\|_{\mathbb P}^2=m_U+\|V+W\|_{\mathbb P}^2+o(1).          \tag{1}
\]

## 2. Two pointwise-ordered signals

Write $E_a$ for the five-prime event of near36, and set
\[
 a=.419664,\quad b=.42575,\quad d=.274.
\]
Write $D_{b,d}$ for a product of three distinct primes with minimum
exponent at least $d$ and **no** split into two products of
exponent at least $b$ each. Use the same base $x$ throughout, with
the tested integer at least $x$. Define
\[
 \chi_1=1_{\mathbb P}-24\,1_{E_a},\qquad
 \chi_2=1_{\mathbb P}-24\,1_{E_b}-2\,1_{D_{b,d}}.
\]
These satisfy $1_{\mathbb P}\ge\chi_1\ge\chi_2$ pointwise. In
particular no sign claim for the original coefficients in
[cross36](cross36.md) is needed. Here the second signal uses
$c=\kappa=0$ in that paper's §1. Its fifth coefficient is still
nonzero: it is now $-24$. The five-prime ineligible event with
the rough cutoff $.148$ is exactly $E_b$, since by removing two
pairs each prime has exponent greater than $1-2b=.1485$, and
a complementary triple has exponent at least $3(.148)>b$.
For three primes in $D_{b,d}$ the rough cutoff is automatic.
A choice of cut on the negligible endpoint surfaces can be
made consistently for both signals.

The required comparisons are
\[
 (V,V)_{\chi_1}=(1-\mu_1)m_V+o(1),\qquad
 (V,W)_{\chi_1}=o(1),\qquad
 (W,W)_{\chi_2}=(1-\mu_2)m_W+o(1).                               \tag{2}
\]
There is **no** comparison of $(W,W)_{\chi_1}$ in (2).

Here are the inputs and checks.

* For $\chi_1$ the cap sum is at most $(7312+7353)h<.529906$.
  Use exactly the H40:1814–1915,4030–4051 family argument of near36 §1.
  Both legs have $T$ and $U(.0355)\le.1737$.
* For $\chi_2$ we only need $2(7353h)<.5314$. Both legs have the same
  tests. In the enlargement to $.5314$ they support order three on
  primes through $.057$ and order two on the whole, with the
  set-aside exponents $D'\le.300$, $E'\le.0985$, $D'+E'\le.3474$,
  exactly as in near36. The proof of cross36 §§2–3 and its 128
  inequalities apply: on the five-prime profile all three-block
  coarsenings retain a singleton $<d$, so $-24+24=0$ in the
  inverse coefficient. At three slots with minimum $\ge d$ the
  inverse coefficient is $-2+2=0$. The four-slot constraint is
  geometric and does not use the old nonzero $c,\kappa$. All
  coefficient and boundary estimates there are insensitive to
  these changes of bounded step constants. The proof uses neither
  cross36 §4's old price nor §5's sub-half short-square condition.
* We use the **distribution** inputs in those notes with the
  sampled pairing of the [pinned H](audit168.md), not the inference
  that disjoint restrictions give a mixed zero to infer a diagonal
  formula. Explicitly, after summing the absolute discrepancies
  in a coherent assignment, a bounded multiplier supported on
  numbers with primes above $x^{.148}$ has its primitive main term
  given by its total count divided by $\varphi(q)$, up to exclusion
  of $O(x^{1-.148+o(1)})$ integers per modulus before that division.
  This costs a power after summing the fixed divisor bounds with
  the reciprocal totient. Thus its main term differs from that for
  the primes only by the ratio of total counts.
* For clarity the underlying prime **main-term** kernel itself
  requires no distribution assumption. At a prime $p$ above the
  wheel, a slot in a harmonic root inserts the local random factor
  $1-p1_{u=a_i}$ with weight $1/(p-1)$, for $u$ uniform on units;
  see H10:23–30. The $a_i$ are the nonzero distinct shift differences
  there. Single marks have mean $-1/(p-1)$ before weighting. For
  two marks the unweighted means are $p-1/(p-1)$ on the same
  slot, and $1-2p/(p-1)$ on distinct slots. After weighting, the
  local difference from the harmonic diagonal $1/(p-1)$ on a
  shared slot and zero on mismatched marks has total absolute size
  $O_{36}(p^{-2})$. Telescoping as in H10:33–37,67–68 costs
  $O(\sum_{p>w_0}p^{-2})$ in normalized limits: the product of
  independent absolute sums is $O(B_R^{35})$ by Mertens,
  $B_R=\varphi(\mathrm{wheel})\log R/\mathrm{wheel}$, $R=x^{.296}$.
  Keep the original harmonic normalizations on both legs. In
  particular the kernel computation still works when the product
  of the caps exceeds the classical distribution range in exponent.
  It is the signal discrepancy, not the prime discrepancy in that
  range, that is supplied by the previous bullets.

By the ordered-prime measures of H30:150–154 and cross36 §4,
\[
 \begin{aligned}
 \mu_1&\le \frac{(5a-2)^4}{720(1-2a)(a/2)^4},\\
 \mu_2&\le
 \frac{2((1-3d)^2-3(1-b-2d)^2)}{12d(1-d-b)b}
       +\frac{24(5b/2-1)^4}{1080(1-2b)(b/2)^4}.
 \end{aligned}                                                    \tag{3}
\]
Only the **first** powers of the two correction weights enter
this cost. The signals have no one-prime correction. The fixed
tuple and wheel satisfy the same conditions for these calculations
as in strong36.

## 3. Why the second charge lands only on the top band

By pointwise order,
\[
 \begin{aligned}
 \|V+W\|_{\mathbb P}^2
 &\ge (V+W,V+W)_{\chi_1}\\
 &\ge (V,V)_{\chi_1}+2(V,W)_{\chi_1}+(W,W)_{\chi_2}.
 \end{aligned}
\]
The second inequality only drops the nonnegative term
$(W,W)_{\chi_1-\chi_2}$. Neither signed form needs to be
positive semidefinite. Combining (1)–(3),
\[
 \|S'\|_{\mathbb P}^2
 \ \ge\ m_{S'}-\mu_1 m_V-\mu_2 m_W+o(1).                         \tag{4}
\]
This nesting can continue with further successively smaller
minorants, provided the current cross entries with **all** later
bands are controlled by the current signal. Simply assigning a
different minorant to each pair is not justified.


## 4. Bounds and open condition

Run **py -3 -B nest36.py**, after the strong36 checks. The
integer CDF, flag charge and two prefix charges are just those of
strong36 over different degree intervals. In units $10^{-12}$:

|term|floor|ceiling|
|:--|--:|--:|
|degrees of $V$, before tests|11768437948|11768437949|
|degrees of $W$, before tests|1554279296|1554279297|
|all newly added degrees, before tests|3525910293|3525910294|
|flag charge there|60477194|60477195|
|first prefix charge there|1003597|1003598|
|other prefix charges there|25505|25506|

The two ceilings in (3) are $.000416685035$ and $.142180001621$.
Use the unrounded internal endpoints for combining the terms.
The geometric addition is at least $.003464403996$ and the price
in (4) is at most $.000225891165$. Hence
\[
 \liminf\|S'\|_{\mathbb P}^2\ge 1.024713502651,\qquad
 m_{L'}\le .014015179890.
\]
A sufficient test for $H_1\le162$ is
\[
 \boxed{\ \liminf_{w_0}\limsup_x\langle S',L'\rangle_{\mathbb P}
                        >-.012356751325.\ }                       \tag{5}
\]
The estimate in near36 used a **different** split. It must not be
added again. The last bound on $m_{L'}$ is geometric, not a bound on
the true prime norm or a proof of (5). In particular this work
does not assert a new prime gap record.
