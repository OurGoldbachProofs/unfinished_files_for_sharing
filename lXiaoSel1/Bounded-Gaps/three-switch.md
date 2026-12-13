# A three-free-variable switch on the actual 37-shift moduli

**A second representative of the unpaid term, not a bound on its
sign.** We give a way to replace the three-prime part of section9.md
by a specific expression supported on products of at least four primes.
Unlike an attempted removal by bilinear incidence, this applies to
**all** the mixed moduli of that trial, including on the arithmetic
box of three primes near one third. The price is an additional tail
with weights different from the odd representation. No deduction of
an unconditional 168 is made.

The proof uses [Polymath8a](https://arxiv.org/pdf/1402.0811#page=79)
Proposition 6.11, Lemma 6.25 (in fact the prime-level (6.25)), and
Theorem 2.9. For comparison and attribution see the second companion,
Kloosterman correlations, §§11–15 in the
[Sharifi 182 bundle](https://math.ucla.edu/~sharifi/AI/prime_gaps_182_expository_bundle.pdf)
(combined PDF pp.111–119, hash in joint-incidence.md). We follow the
second-moment organization and central-frequency computation there.
We give up part of the permissible extra-coefficient length so that
**no finite-exceptional four-cycle estimate, sheaf extension, or
global Type III distribution theorem is needed**. A divisor of a
specified size will suffice instead of dense divisibility.

## 1. The divisor supplied by these weights

Use section9.md and thus pin37.md: $R=.287$, $T=.24999$,
$W$ the fixed wheel and $X$ sufficiently large for $W<X^{.00001}$.
For each mixed selected squarefree modulus $l$ let $s=\log_X l$.
Its nonwheel primes are the union of the selected root and selected
companion primes. Put all the former and the wheel in $l_1$, put
all remaining primes in $l_2$. For $\ .49999\le s\le .537$,
\[
     s-.24999\le \log_X l_1\le .28701 .
\]
Even when primes are selected twice the following is true. For
each label gate $(\gamma,\theta)$, the primes of $l_2$ through
$X^\gamma$ have total exponent at least $\theta+s-.537$.
Indeed the companion's missing primes and its primes already in
$l_1$ together cost at most the exponent of the product of the two
original labels divided by $l/W$, bounded by $.537-s$.
The gates are on the full labels; this argument allows an erased
root coordinate and lost constant terms.

Take $\rho=.0799$. We will need a divisor $S_l$ with exponent
$\beta$ satisfying
\[
  4s-2+2\rho+.0003\le\beta,\qquad \beta\le2-3s-\rho-.0003.                    \tag{1}
\]
Start with $l_1$. Its exponent is already below the upper bound.
If it is short, augment with private primes of $l_2$ of exponent
at most $.013$. The required addition is at most
$3s-2+.24999+2\rho+.0003$, which is less than
$.0355+s-.537$ throughout the range. Thus the first gate suffices.
If $s<.534$, the overshoot $.013$ fits the interval (1).
If $s\ge.534$, the private mass through $.002$ is at least $.013$,
and that through $.0006$ is at least $.002$. As in strip37.md §3
take the shortest prefix of the coarser tier that would allow the
target with all finer primes, proceeding from coarser to finer.
The two mass lower bounds prevent a positive overshoot before the
last tier, which overshoots by at most $.0006$. Even at $.537$
the width of (1) is $.0007$. All comparisons retain fixed slack.

## 2. A usable local Type III statement

Consider coherent primitive classes $a_l$ and moduli as above.
Only (1), not the label construction, is needed in this section.
Let $f=\alpha*\psi_1*\psi_2*\psi_3$, the first coefficient divisor
bounded on dyadic scale $M_0\ll X^\rho$, the others smooth on scales
$X^{.004}\le N_i\le X^{.492}$, with usual log-power derivative
bounds and $M_0N_1N_2N_3\asymp X$. Then, for every fixed $A,B_0$,
\[
 \sum_l\tau(l)^{B_0}
 \left|\sum_{t\equiv a_l\bmod l}f(t)
       -\frac{1}{\varphi(l)}\sum_{(t,l)=1} f(t)\right|
                \ll X(\log X)^{-A}.                                         \tag{2}
\]
The sums are on the indicated supports, with $X<t\le2X$ optional.
For $l<X^{.49999}$ this holds without (1), by bilinear BV with
one smooth variable the SW side (the complementary scale is also a
positive power). The outer cutoff is separable by Mellin smoothing
as in kl2-hb.md §5: the boundary strips of relative size $L^{-C}$
with $L=\log X$ cost $XL^{-A}$ for sufficiently large $C$ by short
divisors, then the integral costs log powers. Fixed divisor powers in
the large-modulus calculation cost $X^{o(1)}$. In this part every
saving will be by a fixed power.

Fix a dyadic modulus block $l\asymp Q$ and a dyadic divisor scale
$S_l\asymp S$. Write $N_*=N_1N_2N_3$, $H_i=Q/N_i$, $H=Q^3/N_*$.
All three $H_i$ grow by positive powers, and $H_i X^\epsilon\ll Q$
for sufficiently small fixed $\epsilon$. Use $\preceq$ below for
$X^{O(\epsilon)+o(1)}$ with a fixed number of such losses. Attach
arbitrary bounded modulus coefficients, keeping the same ones for
the chosen class and the mean. Poisson in the three smooth variables
gives the finite sum
\[
 \mathfrak F(h,a/m;l)=l^{-1}
 \sum_{\substack{x_1,x_2,x_3\bmod l\\x_1x_2x_3=a/m\bmod l}}
         e_l(h_1x_1+h_2x_2+h_3x_3)
\]
with $(m,l)=1$, scalar of size $Q/H$ and the three normalized
Fourier transforms. Terms with any $h_i=0$ are independent of the
class, so omit them. Truncate $0<|h_i|\ll H_i X^\epsilon$ by rapid
decay. Separate the transforms in $l/Q$ by a smooth Fourier series on
a fixed interval: two derivatives cost $X^{O(\epsilon)}$ times log
powers, hence we may absorb one factor into the modulus coefficient
and use bounded weights on the triple.

For a nonzero frequency triple write $h_i=b_i\ell_i$ where $b_i$
is its full positive $l$-supported part. Set
\[
 B=b_1b_2b_3,\qquad b=\operatorname{rad}(B),\qquad
 A_b=\prod_i\operatorname{rad}(b_i),\qquad l=b q,\qquad
 Q_0=Q/b,\quad H_b\asymp H X^{3\epsilon}/B.
\]
At a prime $p\mid b$ where $j$ coordinates vanish, the local factor
of $\mathfrak F$ is $(-1)^{3-j}(p-1)^{j-1}/p$ by solving for a zero
coordinate. These factors together have modulus at most $A_b/b^2$
and are independent of $m,q$. On $q$ the remaining sum is
$\mathrm{Kl}_3(a^\dagger \ell/m;q)$ with
$\ell=\ell_1\ell_2\ell_3$ and $a^\dagger=a_lB/b^3$ interpreted
locally on $q$: CRT multiplies each Fourier argument by $\bar b$.
Use the normalized hyper-Kloosterman sum with factor $1/q$.
The new classes are coherent for fixed $b_1,b_2,b_3$.

Thus the class-dependent error before subtracting the mean is
bounded by
\[
 \preceq \frac{Q}{H}\sum_{\mathbf b}\frac{A_b}{b^2}\mathcal T(\mathbf b),
 \quad
 \mathcal T(\mathbf b)=
 \sum_{0<|\ell|\ll H_b}\tau_3(|\ell|)
 \left|\sum_{\substack{q\asymp Q_0\\(b\ell,q)=1}}\eta_{bq}
       \sum_{(m,bq)=1}\alpha(m)
          \mathrm{Kl}_3(a^\dagger\ell/m;q)\right| .                          \tag{3}
\]
The $\ell_i$ are units also at $b$; any such outer restriction can
be dropped in (3). The bounded modulus coefficients $\eta_{bq}$
continue to encode the family and its witnesses. Empty Fourier
blocks do not occur in the estimates below.

## 3. The second moment with a single inherited divisor

Transfer the witness by taking $v=(S_l,q)$, whence
$S/O(b)\le v\ll S$. Write $q=r v$ and split $v\asymp V$;
then $r\asymp R_0=Q_0/V$. By Cauchy in $\ell,v$, with $v$ weights
$1/v,v$, we have $\mathcal T^2\preceq H_b\mathcal T_2$ with
\[
 \mathcal T_2=
 \sum_v v\sum_{\ell\in\mathbb Z}
   \Psi(\ell/H_b)
   \left|\sum_r\eta_{r,v}
      \sum_m\alpha(m)\mathrm{Kl}_3(a^\dagger\ell/m;rv)\right|^2 .
\]
Here $\Psi$ is a smooth nonnegative majorant. The exact conditions
$(br,v)=(b,r)=1$, $(m,brv)=1$ and $(\ell,rv)=1$ are imposed, the
last one inside the absolute value if it depends on $r$.
Assign one factorization to each $q$; there is no cost for choosing it.

Expand the square. Put $g=(r_1,r_2)$, $r_1=g u$, $r_2=g u'$,
$w'=vg$, $C=w'uu'$. The product of the two hyper-Kloosterman
sums, the second conjugated, is periodic in $\ell$ modulo $C$ with
the unit condition $(\ell,C)=1$. Write $m,n$ for the coefficient
indices. Complete this sum, using
\[
  C^{-1}H_b \widehat\Psi(c H_b/C)\ll
  K_0^{-1}(1+|c|/K_0)^{-3},\qquad K_0=C/H_b .
\]
For nonzero $c$ the local bound (6.25) of Polymath8a gives the complete
sum bound $\preceq \sqrt C\sqrt{(c,w')}$. Indeed the private primes
see just one hyper-Kloosterman factor, and at a shared prime the bad
case requires zero local frequency. This use only needs primitive
local arguments; in particular a degenerate difference of two
parameters at a nonzero frequency is harmless. For **all** $K_0>0$,
\[
 K_0^{-1}\sum_{c\ne0}(1+|c|/K_0)^{-3}\sqrt{(c,w')}
 \ll \sum_{d\mid w'}d^{-1/2}=X^{o(1)}
\]
by integrating from zero over nonzero multiples. The noncentral
contribution is therefore
\[
 \mathcal T_{2,\ne0}
 \preceq \sum_{g\ll R_0} V^2 M_0^2 (R_0/g)^2 R_0\sqrt{V/g}
 \ll M_0^2 Q_0^3 V^{-1/2}.                                                  \tag{4}
\]

At $c=0$ use the stronger complete bound
\[
   \preceq \frac{(w',D_0)}{uu'},\qquad D_0=mu^3-n(u')^3 .
\]
For a private prime $p$ the sum of $\mathrm{Kl}_3$ on units is $-1/p$.
For a shared prime the unit correlation with arguments
$\alpha,\beta$ is $p1_{\alpha=\beta}-(p-p^{-2})/(p-1)$:
by multiplicative orthogonality the nonprincipal transforms have
magnitude $\sqrt p$, the principal one has magnitude $1/p$.
The match has the stated inverse cubes by CRT and coherence.
With the completion scalar and the outer $v$ this is
$\preceq H_b(w',D_0)/(g u^2(u')^2)$ per term.

When $D_0\ne0$, sum $(vg,D_0)\le g(v,D_0)$ over $v\asymp V$
at cost $\preceq gV$, using $d\mid D_0,\ d\ll V$ for nonempty
multiples. The remaining cost at each $g$ is
$\preceq H_b M_0^2 V(g/R_0)^2$. When $D_0=0$, coprimality gives
$m=(u')^3 k$, $n=u^3 k$, with $O(M_0(g/R_0)^3)$ choices even
if the upper bound is small (then there are none). The cost is now
$\preceq H_b M_0 V^2(g/R_0)^5$ at each $g$. Thus
\[
             \mathcal T_{2,0}\preceq
      H_b(M_0^2 Q_0+M_0 Q_0 V).                                              \tag{5}
\]

In (4) use $V\gg S/b$ and in (5) use $V\ll S$. After the square
root and (3), the residual $\mathbf b$ weights are
$A_b/(B^{1/2}b^{13/4})$ and $A_b/(B b^{5/2})$, respectively.
Both are absolutely summable: for $A_b/(B^a b^v)$ the local factor
is $1+p^{-v}[(1+p^{1-a}/(1-p^{-a}))^3-1]$.
The terms of (3), divided by $X$, are consequently bounded by
\[
 \preceq X^{-1/2} M_0^{1/2} Q S^{-1/4}
       + X^{-1} M_0 Q^{3/2}
       + X^{-1} M_0^{1/2} Q^{3/2} S^{1/2}.                                 \tag{6}
\]
These save powers at least $.000075,.1146,.00015$ before retreats
by (1) and $s\le.537$. Fix $\epsilon$ sufficiently small. Averaging
over primitive choices prime by prime recovers the primitive mean
on each modulus while keeping the modulus coefficients fixed. Thus
we may subtract it with the same estimate; taking the phases of the
resulting discrepancies gives (2). There was no use of one fixed
integer progression in place of coherent CRT residues.

## 4. A smooth cubic correction

Let $U(x)$ and $\chi(x)$ be fixed smooth functions between zero and
one, with
\[
 \begin{array}{ll}
 U=1\text{ on }[.010,.4892],&
 U=0\text{ off }(.005,.490),\\
 \chi=1\text{ on }[0,.074],&
 \chi=0\text{ on }[.0798,\infty).
 \end{array}
\]
Take $\chi$ compactly supported on the left as well. For definiteness
use the standard smooth step
$S(x)=e^{-1/x}_+/(e^{-1/x}_++e^{-1/(1-x)}_+)$, where a term
$e^{-1/u}_+$ is zero for $u\le0$; use this step rescaled on
the indicated gaps and reflected for decreasing transitions
(with a harmless increasing step from $-1$ to $0$ for $\chi$).
For $X<t\le2X$ write $x(d)=\log_t d$ and
\[
 Z(t)=\frac13\sum_{mabc=t}(\mu*\mu*\mu)(m)
       \chi(x(m))\,U(x(a))U(x(b))U(x(c)).                                   \tag{7}
\]
In particular $a,b,c>1$. The centred discrepancy of
$(\log t) Z(t)$ obeys (2) on the mixed moduli. Indeed insert smooth
dyadic blocks **meeting the original support** before separating the
arguments. The extra coefficient has scale $\ll X^{.0798+o(1)}$;
all three free scales are between $X^{.005+o(1)}$ and
$X^{.490+o(1)}$. To separate, regard the product in (7) and
$(\log t)/L$ as a fixed smooth function of the four
$\log_X$ variables, with an extra compact bump in their sum equal
to one near 1 and supported away from zero. Fourier inversion gives
separate multiplicative twists on all four variables. Retain
log-power frequencies; tails are negligible by rapid decay and the
same elementary divisor count. All three smooth-factor seminorms
cost fixed log powers. This proof does not use a prime estimate for
an unrestricted variable.

For the next steps use the fixed last-row threshold $b_*=.499995$
and let $H_i^\star,J_i^\star$ be the high retained label cuts
$\rho_{\rm cell}>b_*-T$ and $\rho_{\rm cell}>b_*-R$, respectively,
of section9.md. (The cell radius is unrelated to the exponent
$\rho$ in §1.) Write
\[
 \mathscr L(F)=
 \frac K{M I\log(2X+176)}
 \sum_{i=1}^{37}\sum_{\substack{X<t\le2X\\t\equiv b+h_i\bmod W}}
       (\log t) F(t) H_i^\star(t)J_i^\star(t),
 \qquad M=(X/W)K^{37}.
\]
Then
\[
                       \mathscr L(Z)=O(1/w)+o_w(1).                           \tag{8}
\]
For the centred part use (2) and the expansion of trial37.md §§4–5.
For each assignment of one of the 36 retained colours to every
nonwheel prime, the classes of $t$ are primitive and coherent; taking
expectation over assignments with multiplier $36^{\omega(l/W)}$
restores the colour sum. The selection of terms may depend on labels,
not on a choice of the sequence at each modulus. Fixed divisor
weights absorb this multiplier. Replacing the primitive coprime
sum for $Z$ by the unrestricted sum is legitimate by the small-prime
deletion below **on the centred side as well**. We spell this out
to avoid multiplying an error for the unweighted mean by an
uncontrolled label sum.

## 5. Small primes and reinstating the centre

Here are the details used in (8). In Fourier inversion as in §4,
for four frequencies of total size at most $T_0-1$ (take $T_0\ge1$)
the local series is the product of three linear quotients
\[
  \prod_{i=1}^3
       \frac{1-e^{i\tau\log_X p} z}{1-e^{i\sigma_i\log_X p}z}.
\]
The extra factor $\log t$ can be kept outside. For degree $a\ge1$
the absolute coefficient is at most
$8(a+1)^2\min(1,T_0\log_X p)$. Denote the multiplicative majorant
by $g(t)$, $g(1)=1$. Two consequences suffice.

1. $\sum_{X<t\le2X} g(t)\ll (1+T_0)^C X/L$, and with
   $P^-(t)\le X^\eta$ the right side gains $\sqrt\eta$ after
   increasing $C$. For the first, expand $\log t$ into prime-power
   contributions. By Chebyshev
   $\sum_{p^a\le Y} a(\log p)8(a+1)^2\ll Y$, including $a\ge2$
   by summation. The remaining harmonic sum is at most an Euler
   product $\ll (1+T_0)^C$, by splitting at $X^{1/T_0}$ and
   using Mertens. For the second, pull out $\sqrt{T_0\eta}$ and
   replace $\min(1,T_0\log_X p)$ by its square root everywhere.
   The harmonic product still has polynomial cost, by partial
   summation for the small primes.
2. For either actual square $A(t)^2=(H_i^\star(t))^2$ or
   $(J_i^\star(t))^2$ one has (10) of rough-core.md with $T_0$
   in place of $T$ and the same exponents $38,36$, respectively.
   The proof in its §§4–5 applies with
   $Z_0=X^{1/(4000T_0)}$, $\rho_p=32 T_0\log_X p$ for
   $p\le Z_0$, and $\tau(d_*)^5$ in place of $\tau(d_*)^4$.
   Indeed the small-prime local bound is
   $\rho_p(a+1)^2/4$; at $a=1$ retain just $\sqrt{\rho_p}$
   and at $a>1$ also charge the divisor weight. Take the divisor
   exponent 150 in its (9), since at most 30 packed products occur.
   The prime support now runs through $X^R$ and the extra label
   cuts only delete terms in the local absolute majorant.
   The floor exponent is at most $2R+3(.08)<.82$.

Integrating the polynomial losses against the smooth Fourier weights
is legitimate. Consequently the small-prime part of the **actual**
sum costs $O(\sqrt\eta)+o_{w,\eta}(1)$ by Cauchy. For the **primitive
centre**, keep all $t$ initially. In the expansion into selections
for each $t$, multiply each local nonconstant test by
$1_{p\nmid t}$ (a prime selected twice carries that indicator just
once). The primitive condition on the wheel contributes
$1_{(t,W)=1}/\varphi(W)$. The remaining sum of centres equals
the nonzero-residue product expectation of $H_i^\star J_i^\star$
with the tests thus masked. Its absolute value is
\[
                 \ll K^{37}\prod_{\substack{p\mid t\\p>w}}(1+C/p).
\]
Indeed the argument of rough-core.md (11) applies, with one
erased coordinate rather than two or zero: at an unmasked prime a
single surviving colour has mean $O(p^{-2})$, matching colours have
pair mean $1/p+O(p^{-2})$, distinct colours cost $O(p^{-2})$,
and the erased constant adds $1/p+O(p^{-2})$. A masked prime only
has constant factors. Thus item 1 still gives small-prime cost
$O(\sqrt\eta)$ here: include the displayed product in the
multiplicative majorant, which changes the harmonic Euler product
by at most an absolute constant. The normalizing factor is exactly
of order $K W/\varphi(W)=L$ before the $t$ average.

Only once $P^-(t)>X^\eta$ (with $X$ large for fixed $w,\eta$)
does the wheel condition $(t,W)=1$ become automatic.
Replacing the remaining masks by 1 changes the
product expectation by $O_\eta(K^{37}X^{-\eta})$, by a telescoping
difference in the same local absolute bound. The unmasked expectation
is $O(K^{37}/w)$ by strip37.md §4: the retained labels cannot match
since $b_*-T>T$. Use item 1, then let $\eta$ decrease to zero.
This proves (8). In particular the proof does not multiply a
pointwise $\sqrt\eta$ error by an unbounded sum of absolute CRT
coefficients.

The part with repeated factors is negligible in the same limit:
after removing the small-prime part, the number of $t$ with
$p^2\mid t,\ p>X^\eta$ is $O(X^{1-\eta})$, and each physical
factor has subpower size by the shifted divisor bound. Retaining
all primes in (7) for squarefree $t$ at the end is allowed by
the uniform $O(\sqrt\eta)$ estimate.

## 6. The exact replacement and its four-prime coefficient

Let $\mathcal U$ consist of squarefree $t$ in $(X,2X]$ having
$P^+(t)<t^{.48915}$ and no divisor in
$[t^{.48915},t^{.51085}]$. Then
\[
 \sum_e \mathcal D_{3,e}
       = -\mathscr L\left(Z\,1_{\mathcal U}\,1_{\Omega\ge4}\right)
                    + O(1/w)+o_w(1).                                        \tag{9}
\]
Here the left uses **exactly** the section9.md vector and the
least-prime row for $r=3$. The right uses the common last-row cuts
in §4 and the new coefficient. To prove this:

* First restrict $Z$ to squarefree $t$ with $P^-(t)>X^\eta$
  as in §5, taking $0<\eta<.005$. On the terms having a divisor
  in the forbidden interval, use the same product bins as in
  pin37.md §1 and strip37.md §3. At fixed $\eta$ there are boundedly
  many primes, and (7) is a sum over assignments to four slots with
  coefficients $(-3)^{\#\text{ in }m}$ and smooth bounded functions
  of their exponents. Freezing these functions and the subset tests
  costs arbitrarily many logs by refining the mesh to $L^{-B}$,
  as in that proof. The near-half divisor provides an SW side
  of exponent at least $.48915-o(1)$. The centred discrepancy
  therefore vanishes by balanced.md with the actual gates;
  the unmasked mean costs $O(1/w)$ uniformly by §5.
  If a prime exceeds $t^{.51085}$ the term (7) is zero by support.
  Letting $\eta$ decrease restores the unrestricted squarefree
  sum on $\mathcal U$ with the errors in (8).
* With $\Omega<3$, (7) vanishes. At $\Omega=3$ there can be
  no nontrivial $m$ since all three other slots must be nonempty.
  Every prime exponent is $>.0217$ since the two others are both
  $<.48915$. Thus all six orders contribute 1, so $Z=2=w_o$.
* Finally, on each original least-prime row, changing the two
  high cuts from $b_e$ to $b_*$ adds only products of label
  families with all selected moduli at most $X^B$ from the
  original row. This follows by telescoping the two cuts and
  using the cell upper bounds exactly as in strip37.md §4.
  Their centred discrepancies are negligible by that row's
  bilinear estimate. The primitive means of both high products
  are $O(1/w)$ after normalization by disjointness. This proves
  (9), without claiming individual prime products are smooth.

On $\mathcal U$ with four primes of exponents $x_i$, there is
the exact formula
\[
           - Z(t)=6\left(\sum_{i=1}^4 \chi(x_i)-1\right)
                           \prod_{i=1}^4 U(x_i).                            \tag{10}
\]
For $m=1$, one of the three slots must be a pair. Of the six
pairs exactly three are below $.48915$ by complementation, and
each eligible pair contributes twice the product of the three
slot cutoffs. For one prime in $m$ there are six orders giving
$-6\chi(x_i)\prod_{j\ne i}U(x_j)$. Larger $m$ are impossible.
If every $x_i\ge.010$, this is (10). Otherwise suppose $x_1<.010$.
Every pair containing 1 is below $.48915$ because it is below
$.51085$ and cannot lie in the forbidden band. Moreover every
other $x_i>.0217$: if not, put that index in one pair and index
1 in its complement; both sums would be below $.48915$. Thus
all three eligible pair terms have full cutoff, and their sum
cancels the $m=p_1$ term since $\chi(x_1)=1$. The remaining
terms give (10) as well.

For example, on small open neighborhoods in the sum-one simplex:
$(.18,.18,.18,.46)$ gives $-Z=-6$;
$(.05,.29,.32,.34)$ gives zero;
$(.05,.09,.39,.47)$ gives zero; and
$(.065,.07,.38,.485)$ gives $-Z=6$.
These are coefficients, not signs of the mixed physical product.

Thus an alternative to section9.md (1) is
\[
 \liminf_{w\to\infty}\limsup_{X\to\infty}
 \left\{\sum_{r=5,7}\sum_e\mathcal D_{r,e}
       -\mathscr L(Z\,1_{\mathcal U}1_{\Omega\ge4})\right\}
                     >-.00012738.                                           \tag{11}
\]
This is **unproved**. Formula (9) avoids a direct estimate for an
arbitrary sum over three true primes but does not make it free:
(10) has both signs and the newly introduced $\Omega\ge5$ terms
are not the older paid odd tail. No numerical bound on (11) is
inferred from the number of remaining prime factors.

Replay **py -3 -B three_switch.py**. It checks the affine gate and
three exponent margins at all four endpoints, 184 ordered-scale
three-prime tests, and 11,758 four-prime tests of (10) including
both signs and an open transition. Smooth transition values are
replaced in the finite check by rational values with the same
plateaux; this is a combinatorial check only.

Internal independent check: another project participant reviewed
§§1–6, consulted Polymath8a pp.79–80 and found no blocking issue
in the extraction, inverse cubes, inactive factors, power bounds,
small-prime terms, common high cuts, or four-prime expression.
This is a paper cross-check of the switch, not validation of (11).
