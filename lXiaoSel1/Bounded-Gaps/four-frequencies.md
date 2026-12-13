# Keeping the two row frequencies as summation variables

**Paper candidate.** This is an extension of [pole-lines.md](pole-lines.md)
using the *actual* numerator and completion weights. It is not an
operator norm bound, does not allow arbitrary coefficients on the
row frequencies, and does not prove the 168 gap. No priority claim.

## 1. Statement and inputs

Fix $\delta=10^{-8}$. The claim is the estimate (1) of
[packet-primes.md](packet-primes.md), both for $\Lambda$ and its
three-prime choices, on the family
\[
   l\ {\rm squarefree},\qquad l\le X^{.52535},\qquad
   \prod_{p\mid l,\ p>X^\delta}p\le X^{.29859}.                              \tag{1}
\]
The class is a coherent choice of one unit per prime, not a separate
maximum at each modulus. We use the arithmetic reductions of
joint-incidence §§1–5, smooth-numerator §§1–4 and pole-lines §§3–5.
The geometric inputs are precisely those pinned in pole-lines §§1–2,
not a formal iteration of a one-dimensional differencing theorem.
In particular we use the [182 companion, §§4,7,8 of the second
companion](https://math.ucla.edu/~sharifi/AI/prime_gaps_182_expository_bundle.pdf#page=97),
SHA256 5362E977880AF92A73A79B411A9C66DAF0B93AF4EC0ED6BEC320090386F4B881,
and [Fu, Proposition 0.8](https://arxiv.org/pdf/math/0702436#page=13).
The prime-field identities used here are (3.7)–(3.8) on PDF p.58 of
that same bundle. All power bounds allow the small losses of
smooth-numerator §6, always chosen sufficiently small relative to
$\delta$. Write $\ell(A)=\log_X A$. The numerical comparisons are
checked in [four_frequencies.py](four_frequencies.py).

## 2. Two plane lemmas

Use the local convention of pole-lines §2. At most eight factors,
each a normalized $\mathrm{Kl}_3$ or its conjugate, are translated by
pairs $(a_i,b_i)$ and have common multiplier $C\ne0$. Extend each
by zero on zeros and poles. Work at a sufficiently large odd prime
$p$, all geometry over the algebraic closure.

**(a) An isolated pair.** For the product with arguments
\[
             C\frac{(x+a_i)(y+b_i)}{y-x+b_i-a_i},
\]
the complete two-variable Fourier sums are $O(p)$, except at $O(1)$
frequency pairs with bound $O(p^{3/2})$, provided **one pair**
$(a_i,b_i)$ occurs just once. There is no requirement here that its
pole line be isolated. This extends (3) of pole-lines.

Only the transversal test there changes. On the line with difference
$c=b_i-a_i$ of this isolated pair take $y=x-c+T^3$. The wild
phases after the cubic cover have coefficients of $1/T$ of the form
\[
              \sum_{j:\ b_j-a_j=c}
                      \pm3\zeta_j C^{1/3}(x+a_j)^{2/3},\qquad \zeta_j^3=1.
\]
All other factors are lisse at a generic spot. Each such coefficient
is nonconstant and nonzero generically, since the term for the
isolated pair cannot be cancelled. Indeed the cubic radicals at
distinct $-a_j$ belong to distinct nontrivial character spaces in
the Kummer extension of the rational function field, by their
valuations; alternatively apply inertia at $-a_i$ alone. Thus at two
generic spots the finite lists of coefficients are disjoint. All
wild characters of any positive-rank constituent belong to this
list, since on the punctured transversal the constituent occurs in
the tensor. This proves exactly the variation and absence of a tame
part used to exclude punctual and affine-line Fourier supports.
The generic ray slopes are still at most $1/3$. The projection,
strict-support, weight and zero-extension arguments of pole-lines
§2 now give (a).

**(b) A different plane.** Write $c_i=b_i-a_i$. If one $c_i$
occurs just once, for all but $O(1)$ values of $w$ the same
Fourier bound holds in the two variables $(z,\nu)$ for the product
with arguments
\[
                C\nu^2\,\frac{(z+a_i)(z+w+b_i)}{w+c_i}.                      \tag{2}
\]
In particular exclude all $w=-c_i$.

Here is the change to the inertia tests. On a generic ray the pole
order at infinity is four for each argument. After the tame cubic
cover the leading degree-four phases from Fu have coefficients
proportional to
\[
                   \sum_i \pm\zeta_i(w+c_i)^{-1/3}.                           \tag{3}
\]
Each is nonzero generically by the isolated term at $-c_i$. There
are only boundedly many exceptional $w$: one can multiply over the
cubic determinations, clear denominators and use the degree bound.
Thus every wild character of the tensor has break $4/3$, **not**
one. The same holds on an affine line of any direction with both
components nonzero, since the leading scalar is common and nonzero.
On a generic parallel to either axis the break is $2/3$: for the
$z$ direction the leading test is still (3); for the $\nu$ direction
the corresponding sum is
\[
            \sum_i\pm\zeta_i
               \left(\frac{(z+a_i)(z+w+b_i)}{w+c_i}\right)^{1/3}.
\]
It is nonzero in the function field with generic $z,w$, by inertia
at the isolated $w=-c_i$ (the numerator there is not identically
zero). The same bounded-degree argument on the coefficients in $z$
excludes just $O(1)$ specializations of $w$ where the test can
vanish identically. These pole orders are prime to 3; the leading
degree on the cubic cover is below $p$ and cannot be cancelled by
an Artin–Schreier coboundary. All lower terms have smaller breaks.

The projection/stationary-phase argument of pole-lines §2 excludes
nonlinear Fourier curves by absence of slope one on the generic
ray; it needs no upper bound of one. A punctual support gives a
linear additive twist, likewise impossible. A Fourier affine line
would have inverse generically a linear twist of a pullback by a
linear form. Its restriction to a generic parallel in the kernel
direction would have only slope zero or one at infinity. This
contradicts the tests just made in **every** direction. The same
bounded complexity, strict-support, weight and boundary estimates
as before apply to (2). This proves (b). No claim about a uniform
choice of exceptional frequency pairs as parameters vary is needed.

## 3. Four-variable complete sums

Consider the product with arguments
\[
          C\frac{(\nu(x+a_i)-h)(\nu(y+b_i)-h)}{y-x+b_i-a_i},\qquad
                       \nu\ne0,                                              \tag{4}
\]
zero on the complementary divisors and on $\nu=0$. Write $(A,B,H,V)$
for additive Fourier variables dual to $(x,y,h,\nu)$, without factors
of $p^{-1}$. Assume an isolated pair as in (a). Then the following
local bounds hold.

* For $H\ne0$ the bound is $O(p^2)$, except for $O(p)$ **triples**
  $(A,B,H)$ with bound $O(p^{5/2})$. There is no restriction on $V$.
  When $A+B=0$ the sum vanishes.
* For $H=0$ the sum vanishes unless $A+B=0$, and is $O(p^{7/2})$
  in any case.
* If $H=A=B=0$ and one pole line is isolated, the sharper bound is
  \[
                        O(p^3)+O(p^{7/2})\epsilon_p(V),
           \qquad 0\le\epsilon_p\le1,\quad \sum_V\epsilon_p(V)\ll1.           \tag{5}
  \]

Indeed for fixed $\nu\ne0$ translate $x,y$ by $h/\nu$; summation
in $h$ contributes $p\,1_{H+(A+B)/\nu=0}$. For $H\ne0$ this fixes
at most one $\nu$, and (a) with multiplier $C\nu^2$ proves the
claim: each $\nu$ has at most $O(1)$ exceptional $(A,B)$, each
determining $H$. For $H=0$ sum (a) trivially in $\nu$. Finally if
$A=B=0$, put $x=z,y=z+w$ after the translation. Apply (b) at
$(0,V)$ and sum over $w$; the $O(1)$ exceptional $w$ cost $O(p^2)$
each before the outer factor $p$. For the others take
$\epsilon_p(V)$ to be the fraction out of $p$ of $w$ at which
$(0,V)$ is exceptional. This gives (5).

**Bookkeeping point.** At the last bullet one must allow both terms
of (5). The $p^3$ term will cost a factor $p$ relative to $p^2$,
with no restriction on $V$. It must not silently be charged only
on an exceptional set.

## 4. Restrict to a short box by the earlier two-axis method

Through $s=\ell(l)\le .52528$ use pole-lines directly. Above this
put
\[
  G=4s-2,\quad .10112<G\le .1014,\qquad
  b=.00841,\quad b_0=(3G-.2)/15-3\delta,\qquad
  R=6G-.6+66\delta < .008401 < b.                                            \tag{6}
\]
Use the scale selection of pole-lines §3, but use $.4015$ instead
of $.4013$ as the cutoff for the old balanced test. The lower and
upper Type III tests are respectively below $.30271$ and above
$.3231$, and $6s-2.5(.4685)+7\delta<1.981$. In the short bilinear
corner $.4\le\gamma\le .4015$ write $A_0=\ell(HV_*)$ and $d=\ell(D)$.
Then
\[
 G+10\delta\le\gamma-d\le G+12\delta,\qquad
 G\le A_0\le G+10\delta,\qquad A_0+d\le\gamma-\delta.
\]
In particular $d>.29859$. Keep all notation of pole-lines §§3–4
and smooth-numerator §§3–4. The principal cost relative to $N^2z$
before any saving is bounded by
\[
 \mathcal R=\frac{Q(H_GV)^2}{D^2 z f^2 w_2^2 t^2},\qquad
 \mathcal R t^2\preceq \frac{X^{R-4(\gamma-.4)}}{(zfw_2)^2g'} .              \tag{7}
\]
The axes in the absolute majorant of smooth-numerator (6) give
exponent at most $2A_0-d<-.0957$ relative to $1/t^2$. When
$\mathcal R t^2\le X^{-\delta}$ finish trivially; otherwise
\[
 X^{.3943}< Q,\quad Qg'\preceq X^{.2+2G+22\delta}<X^{.40281},
 \quad g'\le w_2<X^{.0043},\quad
 K=Nw/(Df)\succeq X^{G+10\delta}w/f .
\]
Discard $\nu=0$ and $d_\nu=(\nu,Q)>X^{.01}$ as in that proof.
For a fixed $d_\nu$ and $d_*=(h,\nu,Q)\mid d_\nu$ the principal
cost in (7) gains a further factor $1/d_\nu$ by its weighted
frequency count. The term $h=0,\nu\ne0$ may be kept: the associated
axis error above is negligible. Expand the local corrections as in
pole-lines §3. The $ce>X^{.020}$ cost saves $.010$; the arbitrary
first periodic mask has modulus
$a_*=\operatorname{lcm}((2,Q),d_\nu,c,e)g'<X^{.035}$.

Here and below periods are formed by successively crossing the
specified exponents, starting the first with $a_*$. Each overshoot
is at most $\delta$. Write $W=\ell(w/f)\ge0$.

1. If $W>.026$, take just **two** differencing steps in $k,k'$
   as in pole-lines, crossing $.093,.093$; each shift length has
   exponent $>.034$. The terminal modulus has exponent between
   $.2082$ and $.21681$. The fixed-$u,u'$ argument of its §5 now
   uses the four vertices $0,x_1,x_2,x_1+x_2$: one is isolated
   unless $x_1x_2=0$. For each of these last two failure types,
   given the second shift component the first is fixed modulo
   the assigned divisor. Thus the mean analogue of (10) there has
   losses $q_3/K^2+q_3^{-1/2}+H_1^{-1}+H_2^{-1}$, saving $>4b$
   before the fourth root. The diagonal terms suffice as well.
2. If $W\le.026$, discard $t>X^{.009}$ by (7) and the convergent
   tail of $\sum t^{-2}$. Discard $U<X^{.056}$ by the true
   numerator-pair count as in pole-lines §4: $\ell(H_GV)>.10111$,
   and after the $z,f,w_2$ cancellation the exponent before
   $1/t^2$ is at most $R+2(.056+.026+.009-.10111)<0$.
   Use three periods crossing $G-b_0,G-2b_0,G-4b_0$. The fourth
   period has exponent $>.138$ and at most $.2-G+7b_0+22\delta$,
   while $8b_0<.056$. Hence the complete two-coordinate proof
   (7)–(10) of pole-lines gives a saving $b_0$, uniformly at each
   fixed $(h,\nu)$ in the remaining expansion. In particular it
   permits the following discards since $R-b_0<.0016$:
   \[
   \begin{array}{lll}
        t>X^{.0016} &\text{(sum the tail)},\\
        (zfw_2)^2g'd_\nu X^{4(\gamma-.4)}> X^{.0016},\\
        \mathcal R t^2/d_\nu\le X^{b_0-\delta}.
   \end{array}                                                               \tag{8}
   \]
   We only use discards independent of the actual residues of
   $h,\nu$ once their gcd choices have been fixed. Further discard
   $U<X^{.068}$ by the true count, since
   $R+2(.068+.026+.0016-.10111)<0$.
3. In what remains, (7) and (8) force
   \[
      \ell Q\ \ge\ 2d-2A_0+b_0-\delta+\ell(z f^2w_2^2 d_\nu)
            > .40127,\qquad
      \ell(Q/(N d_\nu))>.0012 .                                            \tag{9}
   \]
   The displayed weak inequality is understood before the negligible
   retreats; the strict inequalities include room for them.
   If $.005\le W\le.026$, use the same three periods but cross
   $G+.005-2^{i-1}b$ at step $i=1,2,3$. Then
   $\ell(q_4)>.1409$ and
   \[
      \ell(K^2/q_4)\ \ge\ 3G-.2+.025-7b-2\delta >8b .
   \]
   All terms of pole-lines (10) suffice as $.068>8b$.

This leaves $0\le W<.005$, (8) reversed and $U\ge X^{.068}$.
Before differencing discard pairs with $(u,u')>X^{.009}$ in
absolute value: the fraction in the full box $|u|,|u'|\asymp U$
is $O(X^{-.009})$ by the common-divisor sum. This saves more than
$R$. The absolute envelope used here is $|c_u|\preceq z$ throughout.
No distribution assumption on these coefficients is involved.

## 5. Keeping all four smooth weights

Fix the divisors from §4. Change variables
\[
 h=d_* h_1,\qquad \nu=d_\nu\nu_1,\qquad
 J_h=\frac{Qwt}{D d_*},\qquad J_\nu=\frac{Qw}{D d_\nu}.
\]
The normalized Fourier measure is the Schwartz weight
$\widehat\Psi(h_1/J_h,\nu_1/J_\nu)/(J_hJ_\nu)$ with the factor
$1/d_\nu$ outside, **including** the local entry normalization
$Qd_*$ (the $d_*$ in the numerator cancels the step size).
The two other weights are the smooth numerator weights at scale
$K$ from smooth-numerator (4). At primes of $d_\nu$ put the
remaining exact gcd masks and local entries divided by their trivial
bounds into $a_*$. At other primes the requirement $\nu\ne0\bmod p$
is a local factor: it is included in (4) or in the correction at
that prime. In particular the excluded global axis $\nu=0$ stays
excluded automatically because a nonempty product of such primes
remains. There is no need for an extra nonsmooth cutoff in the
fourth variable. Corrections, the $g'$ mask and the prime 2 are
bounded periodic factors of $a_*$; all factors on the final modulus
are precisely (4). This follows from (3.7)–(3.8) cited in §1 with
$x=(k+B')/(w_2u),\ y=(k'+B')/(w_2u')$. The twists from CRT
and the phase multiplier are units, independent of all four
summation variables.

Use three periods crossing $G-2^{i-1}b$ at step $i$, with
$q_4=Qg'/(q_1q_2q_3)$. Write
\[
 P=\ell(q_4),\quad \kappa=\ell(K),\quad j=\ell(J_\nu),\quad j_h=\ell(J_h),
 \qquad L=P-\kappa,\quad M=P-j_h,\quad T=P-j .
\]
Here $L,M,T$ denote **exponents of dual lengths**, not physical
lengths. From §§4–5,
\[
 \begin{gathered}
 .1559<P\le .2-G+7b+22\delta<.15776,\qquad
 .10111<\kappa<.10641,\qquad \kappa+.0012<j\le j_h<.1117,\\
 .0442<M\le T<L<.05665,\qquad
       \ell U-.009>.05665,\qquad  P/2>M,\qquad P/2>8b .                     \tag{10}
 \end{gathered}
\]
Take the absolute value **after the complete sum in the four
variables** for a fixed $u,u'$ and divisor choice. Difference
only by shifts in the two numerator directions, as in pole-lines
(7), but apply Cauchy in all four variables. Truncate the Schwartz
weight outside $X^\epsilon$ times its natural lengths at negligible
cost using a smooth cutoff; take $\epsilon$ sufficiently small.
The shift lengths $H_i=\lfloor K/q_i\rfloor$ still have exponents
at least $2^{i-1}b+8\delta$. The result is bounded in normalized
units by
\[
   \preceq \sum_{i=1}^3 H_i^{-2/2^i}
            + \left(\operatorname{Avg}_{u,u',\mathbf r,\mathbf s}
                         |\mathcal C| \right)^{1/8},                         \tag{11}
\]
where we have included the outer denominator average by Hölder.
The denominator normalization is $U^2$ and the shift normalization
$\prod_i H_i^2$; the zero difference pair at each stage was put
on the diagonal. The final sum $\mathcal C$ is normalized by
$K^2J_hJ_\nu$. Its smooth weight has the derivative bounds at these
scales by the product rule. The translates in (4) are subset sums
of the three vectors
\[
                 q_i(r_i/(w_2u),s_i/(w_2u'))\quad\bmod p .
\]
All period choices in this argument are independent of $u,u'$.

Complete $\mathcal C$ on $q_4$. By ordinary Poisson summation and
rapid decay it suffices to average absolute complete bounds in
integer frequency boxes
\[
     |\alpha|,|\beta|\preceq X^L,\quad |\xi|\preceq X^M,\quad
                      |\eta|\preceq X^T,
\]
normalized by $X^{2L+M+T}$, with the generic factor
\[
           \frac{q_4^2}{K^2J_hJ_\nu}=X^{2P-2\kappa-j_h-j}.                   \tag{12}
\]
Indeed Poisson gives the actual complete sum divided by $q_4^4$
per frequency; we have extracted $p^2$ per prime and multiplied by
the dual box volume. At $p\mid q_4$, $A,B$ are the reductions of
$u\alpha,u'\beta$ times a **common unit**, while $H,V$ are the
reductions of $\xi,\eta$ times respective units. Additive twists
from $B'$ affect only a phase of modulus one.

## 6. Averaging the local losses

All assignments below have subpower divisor cost. We show that,
apart from a separate $X^{-P/2}$ bound including (12) on part of
the double axis, the average remaining loss after (12) is at most
\[
                              \preceq X^{P/2-M+2\delta}.                      \tag{13}
\]

**Vertex failures.** Temporarily put $\mathbf v_i=q_i(r_i,s_i)$.
Set aside all primes satisfying one of
\[
   \mathbf v_1=0,\qquad \mathbf v_2=0,\qquad
   \mathbf v_3=\lambda\mathbf v_1+\mu\mathbf v_2,\qquad
                               \lambda,\mu\in\{-1,0,1\}                     \tag{14}
\]
modulo $p$, with priority to the first two, forming three products
$c_1,c_2,c_3$. These tests do **not** involve $u,u'$. Else the
first four subset sums have an isolated vertex (use 0 if possible,
otherwise $\mathbf v_1$), and (14) rules out its collision with
any of the last four. Scaling each coordinate by a unit preserves
this fact. On the discarded primes charge $p^2$ above the generic
$p^2$ by the trivial bound. This is paid in the mean: $c_i\le H_i$
for $i=1,2$ by nonzero difference pairs, and for fixed first two
shifts the third pair is prescribed modulo $c_3$. Thus the proportion
is $O((c_1c_2c_3)^{-2})$ provided $c_3\le H_3$. If $c_3>H_3$
use $O(H_3^{-2})$ and the trivial physical bound
$|\mathcal C|\preceq1$ **instead of completing**; this case saves
more than $8b$. For the remaining shifts the following bounds
are uniform in the specified six components of the shifts.

At the other primes charge $p^{1/2}$ for the exceptional triples
with $H\ne0$ (product $e$ of these primes), and initially
$p^{3/2}$ for the primes with $H=0,\ A+B=0$ (product $d_0$).
A prime with $H=0,\ A+B\ne0$ kills the sum. Write
$a=\ell(d_0)$ and $c=\ell(e)$, so $a+c\le P$.

**First case: $(\alpha,\beta)\ne(0,0)$ as integers.** If $a\le M$,
for each fixed $u,u'$ choose a divisor $e'\mid e$ by a prefix so
$d_0e'\le X^M$ and
$\ell(d_0e')\ge\min(a+c,M)-\delta$; all prime factors are small.
The triple $(\alpha,\beta,\xi)$ is in $O(p)$ residue classes modulo
each prime of this divisor product. On $d_0$ these are the two
independent linear congruences, and on $e'$ use §3. All three
box lengths dominate $d_0e'$. Thus the normalized loss exponent
after this count is at most
\[
        \tfrac32 a+\tfrac12 c-2\min(a+c,M)+2\delta
                    \le P/2-M+2\delta .
\]
For $a+c\le M$ use $P/2>M$, otherwise use $a\le M$.

If $a>M$ ignore the exceptional-triple restrictions completely.
The $\xi$ constraint $d_0\mid\xi$ saves $M$. The other constraint
\[
                         u\alpha+u'\beta=0\bmod d_0                         \tag{15}
\]
saves **$a$**, not merely $\min(a,L)$. To check this, the left
side cannot be zero as an integer: by the gcd cut and (10), any
nontrivial solution of the equality would have a nonzero coordinate
of size $\gg U/X^{.009}>X^{L+\epsilon}$. Hence (15) is empty if
$d_0$ exceeds a small constant times the product of the enlarged
box lengths (choose the constant to cover the sum of both products).
Otherwise, say $\beta\ne0$, fix $u,\alpha$. Count nonzero products
$u'\beta$ in the prescribed class, with subpower divisor multiplicity.
There are $\preceq U X^L/d_0+1\preceq U X^L/d_0$ of them. The case
$\alpha\ne0$ follows by swapping roles. We may enlarge all unused
unit conditions for these upper counts. Thus the loss exponent is
at most $\tfrac32 a+\tfrac12 c-a-M\le P/2-M$. This is where an
arbitrary independent maximum over denominators would fail.

**Second case: $\alpha=\beta=0$ as integers.** These two restrictions
save $2L$, and $e=1$ by §3. The condition $d_0\mid\xi$ saves
$\min(a,M)$. If $a\le M$ this is enough. Otherwise refine the
charge at the primes of $d_0$ using (5). Write $d_0=d_1d_2d_3$.
For $d_1$ the $O(p^3)$ term saves the further $d_1^{1/2}$ in
the denominator. For $d_2$ use the term with $\epsilon_p(V)$;
for fixed $u,u'$ the normalized $\eta$ count, with the product of
these weights, is $\preceq1/d_2+X^{-T}$ by CRT and (5).

Use $d_3$ for failure of an isolated pole line. For every such
prime one of the three relations (14) holds after projection
$(r,s)\mapsto u'r-us$, by the same simple-vertex rule on this
one-dimensional image. As (14) failed in the plane, the projected
congruence is nontrivial; under the unit restrictions it prescribes
one value of $u'\bmod p$ given $u$. Hence the normalized denominator
count for this assignment is $\ll1/d_3+1/U$. Apply this **after**
the uniform $\eta$ estimate, so that the exceptional weights
may depend arbitrarily on $u,u'$. Since $\ell U>T$, the further
saving from all three divisors in exponent is at least
\[
 \tfrac12\ell d_1+\min(\ell d_2,T)+\min(\ell d_3,\ell U)
                           \ \ge\ \min(a/2,T).
\]
Consequently the loss exponent here is at most
$\tfrac32 a-2L-M-\min(a/2,T)$. If $a\le2T$ this is nonpositive
because $L\ge T$. Otherwise after adding (12) it is at most
$-P/2$, by substituting $L=P-\kappa,M=P-j_h,T=P-j$. This last
bound suffices directly by (10); we keep it separately. Thus
the precise combined exponent including (12) in all cases is at most
\[
                    \max\big(1.5P-2\kappa-j+2\delta,\ -P/2\big).            \tag{16}
\]

## 7. Reassemble

For the first term of (16), use
$j\ge P+3G-7b-\ell(g')-d+\ell(w)-\ell(d_\nu)$,
$\kappa\ge G+10\delta$, $d\le\gamma-G-10\delta$, (8) and (10).
It follows that
\[
 1.5P-2\kappa-j+8b+2\delta
 \le .5-6.5G+18.5b+\ell(g'd_\nu)+(\gamma-.4)+13\delta
 \le .5-6.5(.10112)+18.5(.00841)+.0016+13\delta<-.00009 .
\]
The second term of (16) is also strictly below $-8b$.
Thus (11) saves $b$ up to the specified tiny retreats. Multiplying
by (7) proves a strict saving for the principal sum with the
required $t^{-2}$. The zero mode, tails, summation over $w$ and
restoration of the original arithmetic coefficients follow the
earlier reductions, in particular smooth-numerator §6.

The substantial inputs not re-proved here include the cited
geometric theory, the earlier dispersion and Type III reductions,
and the admissible sequence reductions. The finite checker addresses
only elementary exponent inequalities, arithmetic counts and local
identities. No claim that this handles the entire range to $.537$,
or the complementary rough moduli, is intended.
