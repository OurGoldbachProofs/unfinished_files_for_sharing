# Independent review of the full-support C4 saving

12 December 2026. Paper review by the author of deep/04-06.md and
round2/c3.md. I did not write [tensor.md](tensor.md) or
[c4c5.md](c4c5.md). The SHA-256 digests read for this review are

* tensor.md — 5d231ceda6cc6355947e7de3b0ab2b5e6f9006d759c394d7ca4a9f7c3de5c6d2
* c4c5.md — 95618617f2e52c1b5f6b45e99e642738cd9ae777dc651ed5c5051cd130d5c6d7

**Verdict.** The arithmetic improvement in tensor (2)–(3) follows
from the cited [joint §§1–4](../slopes/joint.md) inputs. I give the
weighted-sieve detail below because the cited lower bound is stated
for sets and requires a main term greater than one. The two savings
are additive with the respective *restricted* portions of $y$ used
in their proofs. Retaining slack already present in tensor gives
\[
 J(Y)\le 11/3-.00104-\delta
\]
on central misses for sufficiently small fixed $a$ and sufficiently
large $N$ depending on $a$, using the fixed $\delta>0$ of c4c5.
This remains far above $1/9$. The review covers the attachment to
the stated joint identities, distribution, geometric and numerical
steps and compatibility of the two deductions. No Lean claim or
independent global certification of all earlier inputs is intended.

## Moment and sign checks

From joint (4), (9), (10), $r+y=C_Nh+o_{L^2}(1)$,
$h=1+o_{L^2}(1)$ at fixed $a$, and $\mathbf E r=(4-G)/3+o_*(1)$.
Since $r,y\ge0$, their second moments stay bounded in the iterated
limit. Multiplication by $r$ and restoration of the negligible
diagonal give
\[
 J(Y)=1+(C_N-2)\mathbf E r-\mathbf E(ry)+o_a(1)
      =3+\tfrac23(1-G)-\mathbf E(ry)+o_*(1).
\]
The diagonal vanishes identically in the positive product $ry$ by
prime versus composite support. On misses the lower bound is
$1/9-o_*(1)$, so a contradiction by this route requires a saving
exceeding $32/9$ by a fixed margin.

For tensor lines 42–72 the signs are diagonal isometries on the two
slope axes. Applying them to both objects in a dyadic approximation
preserves the grids and errors, and the inverse applies the same
signs. For random signs the expected squared row sum is exactly
the removed diagonal because distinct global slope indices are
independent within a row. Thus one choice has small square and
small absolute off-diagonal value.

For the explicit sign, the Bonferroni remainder at even order $m$
for $j$ events is at most $\binom jm$. This can be applied before
expanding the nonnegative square. The CRT error at
$Z=\exp(\sqrt L)$ is bounded by
$R^2 Z^m N^{o(1)}=N^{1/2-2a+o(1)}$, below $K_q\gg N^{1/2+a}$ by a
power. For $\ell\nmid Nq$, the likelihood ratios for the two states
of $\ell\mid x$ relative to $1/(\ell-1)$ are $(\ell-1)/\ell$
and $(\ell-1)^2/(\ell(\ell-2))$. The larger ones have a bounded
product. Conditioning on $\ell\nmid k$ changes the success probability
to $1/(\ell-1)$. Forcing $\ell\mid k$ instead costs at most
$(\ell-1)/(\ell(\ell-2))$ including its probability. At $q$ the
success state is impossible and forcing absence has bounded cost.
Summing over $m$-sets costs $O(Q)(O(\log L))^m/m!$, and the
no-event probability is $\ll (N/\varphi(N))/\sqrt L$.
The outside unit density cancels this last numerator, and
$LQ/\sqrt L\ll_a S/\sqrt L=o_a(1)$. Thus the sign changes the
row from $y-v$ to $y+v+o_{L^2}(1)$, with $v=v(Y)$.
The change of contraction is $4\mathbf E(yv)=32+4G+o_*(1)$,
and the signed row mean is $(17+G)/3+o_*(1)$. This check concerns
sign-invariant data alone. The transformed centering is different.

## Distribution and the lower sieve

For each fixed table and allowed $b_q$, the coefficient on the
selected prime $q$ can be treated as an arbitrary bounded sequence.
It is fixed across the moduli of (6). The hypothesis would be lost
if the coefficient varied with the remaining free prime. Both choices
of $w'$ still leave at least one prime in $k$.

The product-box argument in [the conditioned-rows proof, §2](../../../C-conditioned-rows.zh.md)
gives the asserted modulus estimate with this change. For clarity,
if $Z^\pm$ are the two box masses bracketing the selected mass $Z_b$,
the absolute discrepancy for a modulus is bounded by the sum of the
two absolute box discrepancies and $(Z^+-Z^-)/\varphi(d)$.
Nonnegativity of $b_q$ is used here. Thus the boundary mass
$O_a(NL^{1-K}+N^{1-a}L^{O(1)})$ pays only a logarithmic loss.
A product with coincident small intervals has at most $m!$
labelings for fixed $m\le1/a$, also on the upper cover.

For an individual box, principal-character exclusion costs at most
$O_a(N^{1-a}L^{O(1)})$ in total, by summing $N/\ell$ against
$1/\varphi(d)$ over $\ell\mid d$, $\ell\gg N^a$. With conductor
$t\mid d$, $d=tu$, the conditions of being coprime to $u$ split
across the two coefficients. At small $t>1$ Siegel–Walfisz applies to
the free prime with $O(L)$ deletions for $Nu$. At $t\asymp W>L^{D_1}$
the primitive large sieve gives, up to logarithmic factors,
\[
 \frac{\sqrt{X_1X_2(X_1+W^2)(X_2+W^2)}}{\varphi(u)W}.
\]
This is bounded by tensor line 99. The extremes $N/W$ and $W\sqrt N$
save respectively an arbitrary chosen logarithm and $N^\eta$,
and the middle terms save a fixed power. Summing $1/\varphi(u)$
costs a logarithm. One chooses the mesh first and then the savings
for the polynomially many boxes. This proves the needed uniformity
over the observed labels, with absolute errors.

**Set-to-weight detail for tensor line 104.**
[Matomäki, Lemma 2 and the preceding definitions, p. 3](https://users.utu.fi/ksmato/wp-content/uploads/sites/1432/2025/04/Goldbach_k2pl2p1.pdf#page=3)
use a set, a main mass $X>1$, bounded remainder coefficients and a
dimension condition on the inverse product. For nonnegative rational
weights on $m=x/p$ multiply by a common integer until all weights are
integral and the scaled main mass exceeds one. Realize the copies of
each $m$ by distinct positive integers congruent to $m$ modulo the
product of all sieving primes below $p$. All relevant divisibility
tests and the sifted indicator are unchanged. Divide the inequality
by the scaling integer. The sieve bounds are uniform in the set,
and absolute remainders suffice. At each fixed $N,p$, finite
approximation then gives real weights. If $Z_b=0$ there is nothing
to prove. This also covers very small positive label masses.

Here $X=Z_b/(p-1)$ before scaling. The density is $1/(\ell-1)$ at
$\ell<p$, $\ell\nmid N$, so $pd$ is squarefree and coprime to $N$.
The inverse product is bounded by the all-odd-prime product and
satisfies the dimension-one condition. Mertens gives the passing
product $(1+o(1))e^{-\gamma}S/\log p$. The mark is the largest prime
factor of $pd$, so summing the absolute remainders in fact needs
no multiplicity loss. Repeated prime factors after sifting have size
at least $N^{.135}$, hence their weighted count is
$\ll_a N\sum_{n\ge N^{.135}}n^{-2}\ll_a N^{1-.135}$.
Unique orientation is essential to this count.

From [Merikoski, the equations before Lemma 8, p. 10](https://arxiv.org/pdf/1908.08816#page=10),
integrating $(sf(s))'=F(s-1)$ from $2$ gives
$sf(s)=2e^\gamma\log(s-1)$ for $2<s<4$. With
$t=\log p/L$, $s=(.5-\eta-t)/t$, multiplication by the Mertens
product and prime harmonic measure gives
\[
 \frac SL \frac{2}{.5-\eta-t}
     \log\frac{.5-\eta-2t}{t}\frac{dt}{t}.
\]
All parameters lie in a compact interior range for sufficiently
small fixed $\eta$. The restriction to a fixed inner interval
absorbs $\log x=L+O(1)$. Exhaustion and $\eta\downarrow0$ are
lower-limit arguments at fixed $a$. The loss is uniform since
$\mathbf E[b h']\le1$. No level exactly $N^{1/2}$ is required.


## Geometry, numerical margin and combined bound

On the marked simplex every pair sum exceeds $.27$. With the
uniform coefficient approximation of joint §2, the unsquared
profile is therefore $5-m-\sum_i(4u_i-1)_++O(a)+o_a(1)$.
If at most two coordinates are below $.25$ its limiting value is
at least $.08$. For $m\ge6$ it is at most $-1$.
For four factors and three small ones the limiting value is
$2-4u_4$, and for five factors it is $-\sum_i(4u_i-1)_+$.
Consequently the two discarded regions in tensor (8) suffice.

For four factors $d=1-t-u_4\ge.33$, $d-t\le.25$, and the
integral in the inner coordinate is at most
$d^{-1}\log((d-t)/t)$. For five factors, the ordered simplex of
four deficits has volume at most $.23^3/(3!\,4!)$ in three
coordinates. The permutation Jacobians have absolute value one
after elimination of the last coordinate. The minimum product on the
slice is attained at a vertex by concavity of its logarithm.
Two lower endpoints cannot sum with the other two to $1-t$
since $2t+.54<1-t$, and three upper endpoints leave $.19-t<t$.
The vertex therefore has entries $t,.46-2t,.27,.27$.
These checks give
\[
 \nu_4<.0174,\qquad \nu_5<.006,\qquad \nu_4+\nu_5<.0234.
\]
For example $\log(50/27)<.617$ follows by summing through degree
five in $\exp(.617)$. The rational bound for $\nu_5$ is below
$.005963$.

For the reverse charge apply the same product distribution to
$x$ with four or five factors and its square on $N-x$. The linear
boundaries can be covered as in the conditioned-rows proof even
without a fixed separation between successive prime coordinates.
The ordered volume accounts for their multiplicities. The
divisor-weighted discrepancy is obtained by Cauchy from arbitrary
log savings and the per-modulus bound $\ll N/\varphi(d)$.
This gives $QT(\nu_4+\nu_5)+o_a(ST/L)$. On the actual restricted
support the two-root upper sieve bounds the number of entries by
$O_a(SH/L^2)$ since both $x,N-x$ avoid all primes below $N^a$.
Thus the uniform $o_a(1)$ error replacing $w$ by $U(N-x)$ costs
$o_a(1)$ after normalization. All subsequent enlargements use
nonnegativity, also for the composite-only restriction. The
exceptional cost is at most $(4/3)\cdot.0234+o_*(1)=.0312+o_*(1)$.

For the lower integral I obtain, retaining the paper's rational
roundings,
\[
 2\left(\frac{.451\cdot.036}{.365}
     +\frac{.370\cdot.035}{.36}
     +\frac{.287\cdot.0338}{.355}\right)
       =.21556009\ldots>.2155.
\]
The lower bounds on the three log heights and three log widths
follow by inserting the respective ratios $11/7,42/29,4/3$ and
$28/27,29/28,30/29$ into $2(z+z^3/3+z^5/5)$,
$z=(x-1)/(x+1)$. The original rounded numbers give
$.0064(.214\cdot4/3-.128)=.0010069333\ldots$ as stated.

Write $y^{A}$ for the restricted contribution with the tensor mark
and bad sets removed, using **all** slopes supported by $w$.
Choose $b_q=\min(r_q/4,1)$. Then
$4\mathbf E[b h]=\mathbf E r+o_*(1)$ by the $L^2$ controls of
$r-C_Nh$ from above and $1-h$ in norm. Since $r y^{A}\ge4b y^{A}$,
the unrounded proof on a central miss yields
\[
 \mathbf E[r y^{A}]
   \ge .0064\left(.2155\cdot4/3-4\cdot.0312\right)-o_*(1)
   = .0010402133\ldots-o_*(1).
\]
Here $h$ belongs to the unrestricted positive weight. Its substitution
for the composite-only $h'$ would be unjustified.

Finally fix the small parameter of c4c5 §1 (called $b$ there,
unrelated to $b_q$), then take $a$ sufficiently small and $N$
sufficiently large. That proof uses a least prime at most
$N^{.00105}$ on the composite side. Here the least prime exceeds
$x^{.135}\ge(N/4)^{.135}$. Thus its restricted quantity $y^0$
on $M$ satisfies $y^{A}+1_My^0\le y$ entrywise in the label.
The exceptional labels in c4c5 cost $o_a(1)$ in the $r$ moment
by Cauchy. Its endpoint estimate gives
$\mathbf E[1_M r]\ge 4/3-4(.21/3)+o_*(1)>1+o_*(1)$ on a miss.
The extra saving $\delta$ therefore adds. The strict numerical
slack above $.00104$ absorbs the remaining iterated errors.
Neither contribution requires any change to the signed comparator
or an independence assumption between the two estimates.
