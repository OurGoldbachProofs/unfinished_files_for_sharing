# A partition correction for the incomplete prime Gram

**Internal analytic candidate, not a new prime-gap theorem.** We give
a replacement short test, its arithmetic scope, and a rational upper
bound for its cost. The dependencies on the two preprints below are
explicit; their proofs have not been independently re-established here.
In particular the test does not apply to the entire sum (2) of
[grade036.md](grade036.md).

Write H for [Song–Yue 168 v1](https://hexagonmath.org/src/2612.01611v1)
as pinned in [audit168.md](audit168.md), with line numbers in the
raw TeX. H40:5706–5857 builds rough tests by **one divisor correction**,
then deletes products with an eligible subset. Here we correct by the
entire partition lattice through four parts. We require a smaller
prime support on the exterior auxiliary lift. Our three-smooth-factor
input uses the **original** sixth moment, H40:1846–1872 and
[Song–Yue 176 v1](https://arxiv.org/src/2612.03693v1) 80:1551–1608,
not the further gain of [cell14666.md](cell14666.md).

## 1. The score and its support

Use physical exponents in base $x$, on the detected integer $m\asymp x$,
and the parameters
\[
 Q=.5314,\quad a=.42575,\quad b=.148,\quad \ell=1-2a=.1485,\quad
 d=.274,\quad I_0=.3601,\quad c=.335,\quad \kappa=.535.
\]
Here $Q$ is an exponent, $d$ an angular cutoff, not a divisor. Give
a nonzero score only to squarefree $m$ all of whose prime exponents
are above $b$, with **no** split into two products both of exponent
at least $a$. On this set define $\chi$ according to the number of primes:
\[
\begin{array}{c|ccccc}
 r&1&2&3&4&5\\\hline
 F_r&1&c\,1_{\min\ge d}&(3c-2)1_{\min\ge d}
     &\kappa&10\kappa+20c-24
\end{array}                                                        \tag{1}
\]
The minimum is over the exponents. The fifth entry is $-11.95$,
not zero. There are no further rows: $3b>a$ covers any six by a
three-three split, and $7b>1$. Bounds on the unit simplex below use
$\sum x_i=1$; for the initial convolution it can be $1+O(1/\log x)$.
All structural inequalities which use fixed slack persist.

## 2. Why the apparent fifth convolution disappears

For any vector $y$ of positive exponents let $y_\pi$ be its block sums
for a set partition $\pi$. Say it is eligible if it has the split in §1.
On an ineligible vector of at most five entries above $b$, put
\[
 C(y)=\sum_\pi \left(\prod_{B\in\pi}(-1)^{|B|-1}(|B|-1)!\right)
                       F_{\#\pi}(y_\pi).
\]
All coarsenings remain ineligible. By partition Möbius inversion
$F(y)=\sum_\pi C(y_\pi)$ on this domain. For a block of size $s$,
the factor $(-1)^{s-1}(s-1)!$ is the sum of permutation signs on its
single cycles; summing over all partitions of that block gives zero
unless $s=1$. This proves the inversion, also for repeated **values**
of distinct labels.

* At five, every pair is below $a$, since its complementary triple
  exceeds $3b$. The largest exponent is at most $(4a-1)/3+o(1)<d$:
  the four others are at most $a$ minus it. The largest three
  sum to at most $3a/2$ by adding their three pair tests. Thus every
  pair exceeds $d$. Every three-group merger retains a singleton,
  so the $F_3$ entries vanish. The $1+4$ splits also vanish;
  the ten $2+3$ partitions have coefficient 2 and value $c$.
  The ten single mergers have coefficient $-1$ and value $\kappa$.
  Hence $C=F_5-10\kappa-20c+24=0$.
* At three with minimum at least $d$, the three coarsenings into
  two all have value $c$, so $C=(3c-2)-3c+2=0$.
* At four order $y_1\le\cdots\le y_4$. Each singleton is below $a$
  by its complementary triple. If $y_1+y_4<a$, then $1<3a-2b+o(1)$,
  impossible. Thus $y_2+y_3<a$, in particular $y_2<a/2<d$.

Extend $C$ by zero on eligible arguments. Write $R=1_{P^->x^b}$,
$R(1)=1$. On squarefree rough integers the sum
\[
 U(m)=\sum_{j=1}^4\frac{1}{j!}
  \sum_{\substack{m_1\cdots m_j=m\\m_i>1}}
           C((\log_x m_i)_i)\prod_i R(m_i)                       \tag{2}
\]
equals $\chi$ on ineligible arguments. On eligible arguments we delete
$U$ separately: a refinement might have become eligible although its
coarsening was not. On the squarefree support there are at most six
actual labels. Partition by the first qualifying split in a fixed order
and sum over true prime boxes; each $C$ in (2) is a fixed step weight
in their subset sums. The split gives a bilinear estimate on the
shorter exponent in $[a-o(1),1/2]$. Ordered prime boxes, SW on a prime
interval with coprimality, and assignment of boundary boxes use
H40:1911–1917,5791–5803,5853–5857. Equivalently, use all assignments
of labeled primes and divide by the factorial, with a fixed tie rule on
eligible subsets. This separately treats the possible six-prime products.

## 3. Arithmetic domain and scalar checks

Use **only** mixed entries having the H40:5716–5731 strong modulus
construction at $T=Q$ (in particular the group-zero short rows
against exterior groups through 6 with the stated enlarged-family
properties). Work on the original coherent family of retained roots,
with disjoint short and exterior restrictions. We require cap sum at
most $Q$ and short caps $\le .24999$ here. The strict shorter cut
lets us use ordinary sub-half pairing on all short squares.
We require the incidence windows, order two on the whole enlarged
modulus with gap $\delta=.000011$, and the order-three retained part
and pivot hypotheses of those lines. These are **not** implied by
a cap on single prime factors alone.

Use H40:5720–5731 for the enlarged-modulus averaging and the usual
bilinear and one-smooth estimates, now with
$\omega=(Q-.5)/2+5\cdot10^{-8}$. The original rough sequence is
coprime to the small added primes; average on that sequence **before**
opening (2). The endpoint still satisfies $Q-.49999<.033$. For
strong columns the incidence maximum in H40:5724 is below $a-.0001$,
$2(.466)+4\omega+2\delta<1$, and $\gamma$ through $.466$ remains
below $.5-2\omega$. The three lower ends for the divisor windows
exceed $.055,.0025,.3001$, using $D'+E'\le.3646$, and the other ends
have the same slack as there. Above $.466$ use the same first row of
the semivariable estimate with $.000061$ and target $Q-.49980$:
$12Q-5-3(.466)+.000755023<-.020$. The other tests are monotone in
these upper bounds. The smooth threshold has
$.25+7\omega+2\delta<I_0$; the intermediate split and direct
counts above $.54$ are unchanged.

In (2) expand each $R$ by H40:1882–1896,5787–5797. To spell out
the steps being used: its Dirichlet convolution decomposition has
one unrestricted factor and an exponential in prime-power labels
$p^h$ of coefficient $-1/h$ for $p\le x^b$. Absolute coefficients
of the exponential are bounded by one. Use the same $.06$ small-label
blocking, and remove powers above $x^b$ as in H. Each closed block
has exponent at most $.12$ and each separate large label at most $b$;
all four terminal remainders have combined exponent below $.24$.
A group of exponent at least $a-o(1)$ contains an SW block, large
label or a free factor of polynomial length (at least $.019$).
Cuts on slots or their unions occur only at $a,d$, apart from the
roughness cutoff. Their exact complements are tested separately at $a$,
not cut at a moving upper endpoint. Boundary costs follow from
$Q+a<1$: on a strip of relative width $\xi$ at exponent $v$ the
unweighted estimate is
$O((x\xi+x^{1-v}+x^{v+Q}+x^Q)(\log x)^{O(1)})$,
before divisor-moment Cauchy. Allowing nonsquarefree terms when
opening (2) costs a power by the two ranges split at $.32$ of
H40:5776–5778. This is the same analytic reduction for bounded
piecewise constant convolutions, not a claim that arbitrary
coefficients of the labels give a smooth estimate.

On a remaining box with no eligible subset and no unrestricted
factor exceeding $I_0$, call a factor large if it exceeds $\ell$.
These are all unrestricted. After normalizing scales to sum to one,
adjoining an unused small factor to a sum below $a$ keeps it below
$a$, since $a+\ell=1-a$ and the balanced case has already been used.
As in H40:5797–5801 there are at least three large factors.

If there are four, exactly one edge in each complementary pair
of edges exceeds $1-a$ (adjoin the small factors to either side).
A star forces its center above $1-3a/2>I_0$. In a triangle each
vertex is below $a-\ell$ by pairing with the fourth large factor,
and exceeds $2\ell$ by an incident edge. Thus three original slots
exceed $2\ell>d$, contrary to $y_2<d$ in §2.

If there are three, the remaining total $t$ gives $m_i+t<a$ for
each large exponent $m_i$, so each pair exceeds $1-a$ and
$m_i>\ell+t$. For $j=3$ at least one of the three slots has
exponent below $d$ by the cancellation in §2. For $j=4$ at most
two slots can reach $d$. Thus $t<d-\ell+o(1)<.12551$.
This use of a small slot is why the correction at three cannot
simply set every composite score to zero.

Use H40:1850–1871 for the three-smooth estimate with $s$ now in
$[.2629-\delta,.2629]$. Order two leaves a singly dense complement
longer than $M^{6/7}$ for residual length $M$, so H's one-level
choice is unchanged. At each corner
$q=Q\pm2\cdot10^{-9}$, $s=.2629-\delta,.2629$, $t=0,.12551$,
set $u=q-s$, $m=u-s$, $k=1+u-2q-t$. Use
\[
 \{2t-k-2m,2t-s-2m,t-k-m,2t-k-m+(k-u)/2\}
 \cup \bigcup_{j\in\{t,2t-u/3+(\delta-6t/7)/3\}}
          \{j+(s-2k)/3,j+(k+u-s)/3\}.
\]
For every $r$ in this list and $z=0,2t-s$ the affine power
$q-1/2-s/4+(2t+z+r)/12$ is below $-.000085$; both central powers
are below $-.008$. Together with the separately removed eligible
part, this supplies the mixed cancellation for $\chi$, conditional
on the stated H inputs. Below the classical threshold one may use
the true prime boxes directly. The primitive mean can remove
nonunits at cost $x^{1-b+o(1)}$ before the fixed divisor losses,
as in H40:5803. Its limiting mixed term is zero by disjointness
of the retained profiles.


## 4. Pricing the true correction

Use the ordered simplex measure of H40:5754–5756. For the
square $\chi^2$ on short rows the prime atom costs one. The other
four terms have upper bounds
\[
 c^2\log\frac{a(1-d)}{d(1-a)},\quad
 (3c-2)^2\frac{V_3}{p_3},\quad
 \kappa^2\frac{V_4}{p_4},\quad
 (10\kappa+20c-24)^2\frac{V_5}{p_5},
\]
with
\[
 \begin{array}{c|cc}
 r&V_r&p_r\\\hline
 3&((1-3d)^2-3(1-a-2d)^2)/12&d(1-d-a)a\\
 4&(5a-2)^3/72&(1-2a)^2a(3a-1)\\
 5&(5a/2-1)^4/1080&(1-2a)(a/2)^4 .
 \end{array}
\]
The two-prime integral is over the smaller exponent from $d$ to $a$.
For three labels above $d$, all are below $a$ by ineligibility and
$2d>a$. Remove the three disjoint corners of the translated triangle
and divide by $3!$. Its smallest coordinate product is at a vertex
by log concavity. For four fix the largest $w$. The others are at
least $1-a-w$ by §2. Their excess sums to $3a+2w-2$, so enlarge to
the whole ordered simplex of area $(3a+2w-2)^2/12$ for
$1-3a/2\le w\le a$. The product is bounded below by
$w(1-a-w)^2(2a+w-1)$, minimized at an endpoint by log concavity.
For five fix $w$ and measure deficits from $\min(w,a-w)$ on the
other four labels. Their sum is $5w-1$ below $a/2$ and $4a-1-3w$
above. Integrate its positive cube divided by $3!4!$ on both pieces.
The minimum product follows by the five-vertex test of H30:150–154:
in successive differences the domain is a simplex, and the script
compares all five values at this $a$.

Run **py -3 -B cross36.py**. With outward bounds on the logarithm
and rational arithmetic it gives
\[
 .075775373390+.069761369191+.003259400006+.007446563989
 < .15625=\frac5{32}.
\]
The displayed terms are separate upper bounds, not exact integrals.
Thus the squared norm including the prime is less than $37/32$.
This is not a 37-coordinate constraint; the numbers $37,32$ here
come only from the rounded ratio.

## 5. Transfer to one rectangle

Take a collection of orthogonal normalized short rows $S_i$ as in §3
and disjoint exterior columns $Y_j$ of geometric masses $m_j$, such
that **every** short-exterior pair is admitted in §3. Use on a column
a lift in the sense of H40:5677–5699, supported only on squarefree
divisors **all of whose prime factors** are $\le x^b$. Take levels $y_j\le2b$ with
$y_j+t_j<.5$ for retained cap $t_j$, using strict fixed retreats.
Thus ordinary counting applies directly. Its harmonic denominator is
\[
 g_b(y)=y-\int_{\min(y,b)}^y\frac{y-u}{u}\,du .
\]
Indeed a deleted divisor has at most one prime above $x^b$.
The ordinary lifted square of their sum is $\sum_j m_j/g_b(y_j)$
by the same divisor-closed-set calculation as H. Since the lift equals
one on the whole rough support, its presence does not change the
mixed zero. The restriction on the prime support and this smaller
denominator are essential.

Use the direct sum of the primes and composites, with normalized
pairings as in H. Let $Y$ be the sum of the lifted columns. Then
$\chi S_i=S_i\oplus T_i$, where the prime $S_i$ are orthonormal and
the $T_i$ on composites are orthogonal with squared norms bounded by
$5/32$. For this last assertion one only needs the actual prime-factor
boxes of (1) on sub-half short pairs, not a distribution theorem on
a product of new long tests. By §3, $(\chi S_i,Y)=0$. Thus Bessel
on both components, writing $w_i=(S_i,Y)_p$, gives
\[
 \boxed{\quad \sum_i |w_i|^2\ \le\ \frac5{37}
                          \sum_j\frac{m_j}{g_b(y_j)} .\quad}           \tag{3}
\]
A zero composite norm forces $w_i=0$ and needs no division. For one
complete rectangle and a common price $H>0$, completing the squares
gives prime score at least
\[
 \frac{H}{5/37+H}\sum_i m_i-H\sum_j m_j/g_b(y_j)
\]
for those short terms and columns taken together. Other columns
outside this rectangle **cannot** be ignored: if present they must
also be bounded or orthogonal. The estimate is on a composite-assisted
mixed pairing, **not** a statement of distribution of the primes at
$.5314$. Neither a full price optimization nor a proof of the
36-shift criterion is implied.
