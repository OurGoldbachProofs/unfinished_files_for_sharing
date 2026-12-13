# Odd-only residual and a finite unbalanced reduction on a divisor cylinder

**Internal candidate for review.** This note gives a different representative
from [rough-core.md](rough-core.md). It is stronger for parity and weaker
for largest-factor support: do **not** intersect the two conclusions.
The inputs are the long-variable reduction in [four-compact.md](four-compact.md),
the weighted small-factor argument of rough-core.md §§4–5, and the bilinear
estimate in [balanced.md](balanced.md). These are paper calculations, not
kernel checks. We do not evaluate the surviving signed sum.

## 1. A pure odd representative

Fix a real smooth increasing step $c$, $c(x)=0$ for $x\le-.002$,
$c(x)=1$ for $x\ge.002$ and $c(x)+c(-x)=1$. For $X<t\le2X$ put
\[
 F_o(t)=\Lambda(t)-(\log t)\sum_{md=t}\mu(m)c(\log_X(d/m)).                   \tag{1}
\]
The subtracted term has a smooth free argument $d>X^{.499}$, with
$m\le 2X^{.501}$. Exactly as in rough-core.md §3, for all actual mixed
moduli $l=Wq$ of trial37.md §4, and every fixed $A,D$,
\[
 \sum_l\tau(l)^D\max_{(a,l)=1}|\Delta_l(F_o-\Lambda;a)|\ll_{A,D,w}XL^{-A},
 \qquad
 \sum_{(t,l)=1}(F_o-\Lambda)(t)\ll_A XL^{-A}.                               \tag{2}
\]
Here and below all $t$ sums are on $(X,2X]$, and $L=\log X$. For the first
estimate retain dyadic blocks meeting the support before separating variables.
The cutoff $c$ has a smooth compact extension agreeing on $[-2,2]$;
Fourier inversion separates $d,m$ with twists $d^{i\tau/L}m^{-i\tau/L}$.
Truncate at log powers by rapid decay and reabsorb the tail by the
same elementary short-divisor count as for the product cutoff. The
three-term identity for $\mu$ in rough-core.md §3 applies with unchanged
$z=X^{.251}$. For the second estimate the inner main multiplier at
$t=y$ is $c(\log_X(y/m^2))$, equal to one for $m\le X^{.499}$ and zero
for $m\ge2X^{.501}$. The same coprime PNT for $\mu(m)/m$ applies with
bounded total variation.

At prime $t$, (1) vanishes exactly. At squarefree $t$ with an even
number of prime factors, $\mu(t/d)=\mu(d)$ and the sum in (1) equals
$\tfrac12\sum_{d\mid t}\mu(d)=0$ by pairing complements. Therefore the
only nonzero squarefree terms have **odd** $\Omega(t)\ge3$.

Call $t$ balanced if some divisor has size between $t^{.4986}$ and
$t^{.5014}$ inclusive. If it is unbalanced and squarefree with odd
$\Omega(t)\ge3$, (1) reads
\[
 F_o(t)=-(\log t)\sum_{m\mid t,\ m<\sqrt t}\mu(m).                            \tag{3}
\]
Indeed in this region $|\log_X(d/m)|>.0028$ for $md=t$. If a prime
$p\mid t$ satisfies $p\le t^{.0028}$, pair each divisor $m\mid t/p$
with $mp$: the two cannot straddle $\sqrt t$ without one landing in
the balanced interval. Thus (3) vanishes. Also, if a prime exceeds
$t^{.5014}$ the sum is zero by summing all divisors of its complement.
Let $\mathcal U$ be the unbalanced squarefree integers in our dyadic
range with
\[
    P^-(t)>t^{.0028},\quad P^+(t)<t^{.4986},\quad
    \Omega(t)\in\{3,5,\ldots,357\}.                                          \tag{4}
\]
The upper bound 357 is the floor of $1/.0028$. On the three-prime
part of $\mathcal U$, (3) is exactly $2\log t$. There is no such
constant conclusion on other layers.

## 2. A nontrivial family of actual moduli

The notation $q$ in this section excludes the fixed wheel $W$.
Let $s(E)=\sum_{p\in E}\log_Xp$ and put $\gamma=.00005$. For squarefree
$q$ separate $S(q)=\{p\mid q:\log_Xp>\gamma\}$ and $T(q)$ the remaining
prime factors. Define
\[
 a_*(S)=\max\{s(J):J\subseteq S,\ s(J)\le.04265\},\qquad
 \Phi(q)=f(a_*(S(q))+s(T(q))),
\]
where $0\le f\le1$ is a fixed smooth compactly supported function,
zero through $.0415$ and one on $[.04151,1]$.
All moduli in question have $\log_X q\le.5399$.

* If $q$ has a divisor of exponent in $[.04151,.04260]$, then
  $\Phi(q)=1$. This includes the six-prime box in balanced.md §6.
* If $\Phi(q)\ne0$, $q$ has a divisor $r$ with
  $.0415\le\log_X r\le.04265$: take the maximizing subset if
  large enough, else append the small primes until first crossing.
  The overshoot is at most $\gamma$.

Use the collected coefficients $c_{i;q,a}$ of trial37.md (6), with
**one term for the selected prime even if both root labels select it**.
Write
\[
 \begin{aligned}
 K_i^\Phi(t)&=\sum_{q,a}c_{i;q,a}\Phi(q)\,1_{t\equiv a\bmod q},\\
 D_i^\Phi&=\sum_{q,a} c_{i;q,a}\Phi(q)/\varphi(q),\\
 \mathcal D_i^\Phi(F)&=\sum_{q,a} c_{i;q,a}\Phi(q)\Delta_{Wq}(F;a).
 \end{aligned}                                                               \tag{5}
\]
The class $a$ includes the fixed wheel component $b+h_i$; the wheel
condition is applied separately to $K_i^\Phi$. With $I,M,K$ as in
trial37.md, the proposed reduction is
\[
 \boxed{\displaystyle
 \frac{K}{MI\log(2X+176)}
 \left\{\mathcal D_i^\Phi(\Lambda)
       -\sum_{t\in\mathcal U} F_o(t)
          \left[1_{t\equiv b+h_i\bmod W}K_i^\Phi(t)
                           -D_i^\Phi/\varphi(W)\right]\right\}=o_w(1).
 }                                                                            \tag{6}
\]
In particular, the surviving number of prime factors is limited by an
**absolute integer independent of an accuracy parameter**, and balanced
products disappear on this weighted family, after centring. The expression
on the right inside braces is still a true shifted weighted sum.
The complementary selector $1-\Phi$ remains an open term; it is not zero.
For instance the active five-prime box in coherent-bridge.md §3 has no
divisor in the required range.

## 3. Why the selector preserves the small-prime estimate

One cannot simply restrict the signed CRT sum to a chosen subfamily and
quote the unfiltered square estimate. We give the argument explicitly.
Write $H_i,J_i$ for the two real factors of rough-core.md (2).
For a retained colour $j\ne i$ and $p>w$ write
$x_{p,j}=1_{p\mid t+h_j-h_i}$. The local factor is
$(1-p x_{p,j})/(p-1)$. An erased label stays the constant $1/(p-1)$.
For an array $R=(R_p)$ let $H_i^R,J_i^R$ be obtained by replacing all
$x_{p,j}$ by $R_p x_{p,j}$ in both factors before multiplying.

Use Fourier inversion $f(v)=\int\widehat f(\tau)e^{i\tau v}\,d\tau$
with the normalization absorbed into $\widehat f$. For $p\le X^\gamma$
let $z_p=e^{i\tau\log_X p}$ and independently choose with equal probabilities
\[
 R_p=z_p\ \pm\sqrt{z_p-z_p^2}.
\]
Either choice of the complex square root gives the same law. The identities
needed for the **unconjugated** product $H_i^R J_i^R$ and the two
**conjugated** square bounds are different:
\[
 \mathbb E R_p=\mathbb E R_p^2=z_p,\qquad
 \mathbb E(R_p\overline{R_p})=1+|1-z_p|,\qquad
 |R_p|\le1+\sqrt2.                                                           \tag{7}
\]
The square root is not multiplied by an extra $i$. At a prime selected
twice in the expansion the two indicators must agree or their product
is zero. Thus averaging the unconjugated product charges its small
selected primes by $e^{i\tau s(T(q))}$ **exactly once each**, not twice.

At primes above $X^\gamma$, first treat the indicator multiplier as a
formal variable taking values 0 and 1 in both factors. At a fixed $t$
only the set $\mathcal A(t)$ of such primes dividing at least one of
the 36 translations can contribute, and $|\mathcal A(t)|\le B_0$
for a fixed constant, e.g. $B_0=72/\gamma$. Replace squares of the
formal variables by themselves. In the resulting multilinear polynomial,
after the small-prime average, multiply each coefficient indexed by
$S\subseteq\mathcal A(t)$ by $e^{i\tau a_*(S)}$. This is the exact
large-prime part of the selector. To **bound** its absolute value
use subset inversion: the sum of absolute coefficients is at most
$3^{B_0}$ times the largest absolute vertex value, which is at most
$2^{B_0}$ times their mean. Therefore if $R_p$ at these large primes
are independent 0/1 variables with probability $1/2$ each, then
\[
 |K_i^\Phi(t)|\le 6^{B_0}\int|\widehat f(\tau)|
                    \mathbb E_R|H_i^R(t)J_i^R(t)|\,d\tau.                    \tag{8}
\]
The constant is very large but fixed. The random law is independent
of $t$; the bounded active set is used only to prove the majorization.
Formula (8) is used solely for negligible tails and absolute estimates,
not as a substitute for the signed summand in (6).

In the product model where each $t\bmod p$ is uniform on nonzero
residues, $D_i^\Phi=\mathbb E_i K_i^\Phi$. For a small prime $p$
conditional on $p\nmid t$, the retained single-factor mean after
averaging over $R$ is $(1-z_p)/p+O(1/p^2)$. A matching pair in
$H_i^R\overline{H_i^R}$ or $J_i^R\overline{J_i^R}$ costs
$(1+|1-z_p|)/p+O(1/p^2)$; a distinct pair costs $O(1/p^2)$.
At $p\mid t$ every indicator vanishes. Thus in (11) of rough-core.md,
with the extra independent average of $R$, we may use the same powers
$K^{38},K^{36}$ times at most
\[
 \exp\left(C\sum_{w<p\le X^\gamma}\frac{|1-z_p|}p+
           C\sum_{X^\gamma<p\le X^{.13}}\frac1p\right)
      \ll_\gamma (1+|\tau|)^C.                                             \tag{9}
\]
The first sum is $O(1+\log(2+|\tau|))$ by splitting at
$\log_X p=(1+|\tau|)^{-1}$ and using Mertens; the second is $O_\gamma(1)$.
The conditional $p\mid t$ tilt remains $1+O(1/p)$. The exceptional
erased colour is unchanged. In particular $|D_i^\Phi|\ll K^{37}$
by Cauchy and rapid Fourier decay.

For fixed $R$ the CRT floor errors in rough-core.md §5 remain
$X^{.82+o(1)}$ before the small-prime prefactor, since (7) affects
a selected factor by at most a constant and leaves unselected constants
unchanged. In the independent product main term average over $R$
**before** the local absolute moment estimate, then (9) applies.
All the divisor packing, random small-prime exclusions and tilted
Selberg weights of rough-core.md §§4–5 are unchanged. The weight
$F_o$ needs just the first of the two local Fourier calculations:
for the $c(\log_X(d/m))$ term in (1), at frequency $\sigma$ its local
series is
\[
 \frac{1-e^{-i\sigma \log_X p}z}{1-e^{i\sigma\log_Xp}z},
\]
whose positive-order coefficients are bounded by
$2\min(1,|\sigma|\log_Xp)$. Cauchy with the small-prime majorant
and integration of the two rapidly decreasing Fourier weights give
\[
 \frac K{MI\log(2X+176)}
 \sum_{\substack{t\equiv b+h_i\bmod W\\P^-(t)\le X^\eta}}
              |F_o(t)K_i^\Phi(t)|
 \ll\sqrt\eta+o_w(1),\qquad
 \sum_{P^-(t)\le X^\eta}|F_o(t)|\ll X\sqrt\eta+o(X).                           \tag{10}
\]
For the latter use the same proof with no sieve labels, no wheel and
the zero exponent of $K$; one may omit finitely many small primes in
the random Selberg exclusion, paying a bounded constant. The prime-power
term in (1) on this deleted set is negligible. For each finite $X$
the expansions and independent averages are finite and both Fourier
densities are integrable; interchanges are justified also after the
polynomial costs in frequency by rapid decay.

## 4. Deleting the balanced configurations

Fix $0<\eta<.0028$. First restrict to squarefree $t$ with
$P^-(t)>X^\eta$. Thus the number of prime variables is bounded
independently of $X$ (allowed to depend on $\eta$). We claim
\[
  \frac K{MI\log(2X+176)}\mathcal D_i^\Phi
   (F_o\,1_{\mathrm{balanced,\ squarefree},\,P^->X^\eta})=o_{w,\eta}(1).       \tag{11}
\]

For a balanced product choose a subset of the prime variables whose
product $n$ lies in $[t^{.4986},t^{.5}]$, by complementing if needed.
Write $m=t/n$. The selection is made on boxes, as detailed below,
with a fixed deterministic ordering of labelled subsets. For every
modulus of nonzero selector write $Wq=b' r$ using §2. In the notation
of balanced.md, $Q\asymp b'$, $R\asymp r$. Put
$s=\log_X(QR)$, $v=\log_X R$, $\alpha=\log_X N$ for a dyadic scale of
$n$, ignoring $o(1)$ from fixed constants, the wheel and box edges. Then
\[
 s\le.53992,\qquad .0415\le v\le .04265,\qquad .4986\le\alpha\le .5 .
\]
On $s\le.4999$ use ordinary bilinear BV. On $s\ge.5001$,
\[
 s-v\le.49842<.4986,\qquad
 \log_X H=s+v+\alpha-1> .04,\qquad
 2.5s+3.5v+\alpha\le1.999075<2 .
\]
The other tests of balanced.md (1) hold with fixed slack.
In the narrow intermediate band $.4999<s<.5001$ its assumption
$QR\ge NX^\delta$ may fail. Inspect the proof: the only use of that
comparison is to complete the second moment over an interval shorter
than $b[P,P']$ in (5), and that modulus is always at least a constant
times $QR$ since $G\ll R$. Allow the extra factor
$1+O(N/(QR))\ll X^{.0001+o(1)}$ in (5) by splitting off whole periods.
The corresponding test $2.5s+3.5v+\alpha<2$ here has left-hand side
at most $1.899525$, easily absorbing this loss. The $D=0$ contribution
uses a trivial length bound and is unchanged. The support and exponent
arguments there, including moving private small primes to the common
modulus, still hold: $QR$ is unchanged up to constants, and the worst
other margins are strict. This proves the required variant for the
intermediate band. In particular no assertion at *exactly* the BV
endpoint is needed.

Here are details permitting the use of the bilinear estimates.
Write each $t$ as an ordered list of $r_0$ prime factors, divided by
$r_0!$ in the squarefree sum. Partition each prime range by intervals
of log length at most $L^{-B}$, for a fixed sufficiently large $B$.
Use all lists of bin indices, so no ordering relation between the prime
variables remains. Each list fixes all balanced subset tests except
when, for some proper nonempty subset with product $d$,
\[
        |\log d-\theta\log t|\ll_\eta L^{-B},
        \qquad \theta=.4986\ \text{or}\ .5 .
\]
These exceptional products have count $O_\eta(X L^{-B}+X^{.502})$:
write $t=de$, fix $e\asymp X^{1-\theta}$ and count $d$ in the resulting
relative interval. A bounded number of labelled representations
suffices at fixed $\eta$. At all other lists choose the first qualifying
subset and approximate the coefficient $F_o(t)$ by its value for the
log-bin centres using (1). For composite squarefree $t$ the coefficient
is just a smooth function of finitely many log sums times $\log t$,
so the absolute error is $O_\eta(L^{-B})$. The prime case contributes
zero. Remove the no-repetition condition after this step: tuples having
a repeated prime cost $O_\eta(X^{1-\eta})$ integers with bounded
multiplicity and $O_\eta(L)$ weight.

For these physical errors use
\[
 |K_i^\Phi(t)|\ll L^{C_0}\prod_{j\ne i}\tau(t+h_j-h_i)^{C_0},
 \qquad \sum_{X<t\le2X}|K_i^\Phi(t)|^2\ll X L^{C_3}.                          \tag{12}
\]
Indeed at most one residue for each $q$ can contribute, and all its
prime factors divide the product of the shifted integers. Apply the
coefficient bound in trial37.md §4, then Hölder over 36 translates
and ordinary divisor moments. Thus Cauchy handles the exceptional
products for large enough $B$. In the coprime means the absolute
coefficient sum weighted by $1/\varphi(Wq)$ costs a fixed log power,
so the same errors are harmless there as well.

Within each remaining list the coefficients on $n$ and $m$ count
products of primes in fixed bins, with bounded multiplicity depending
on $\eta$. The sharp $(X,2X]$ cutoff is allowed as in balanced.md §1.
For the SW hypothesis on the $n$ side, fix all but one of its prime
variables and apply classical Siegel–Walfisz on the resulting subinterval
at scale at least $X^\eta$; summing the reciprocal products of the
other variables costs at most a fixed log power. Any auxiliary excluded
prime dividing $n$ is $>X^\eta$, so its cost is bounded by
$O_\eta(NX^{-\eta}+1)$ times a fixed multiplicity, and the divisor-loss
SW formulation follows. The large-modulus part of SW uses direct
counting as in balanced.md §7. All implied constants are uniform
over the lists at fixed $\eta,B$; there are only a log-power number
of lists. Finally use the global independent CRT-colour averaging of
trial37.md §5 outside the modulus sum, absorbing at most $36^{\omega(q)}$
and the original coefficient bound by divisor losses in (2) of
balanced.md. This proves (11).

## 5. Reassembly without losing the centre

By (2), first replace the discrepancy by the actual weighted sum of
$F_o$ minus
\[
     \frac{D_i^\Phi}{\varphi(W)}\sum_{X<t\le2X}F_o(t)                         \tag{13}
\]
up to errors negligible in the normalization of (6). In fact the full
and coprime totals of $F_o$ differ by $O_A(XL^{-A})$ uniformly, using
(2) and the $O(\omega(Wq)L)$ cost for $\Lambda$. This happens **before**
any small-factor deletion. It avoids assuming uniform cancellation in
the coprime mean of the deleted pieces.

Now apply (10) and $|D_i^\Phi|\ll K^{37}$ to the actual sum and (13)
respectively. The latter uses
$K X K^{37}/(MI\varphi(W)\log(2X+176))=O(1)$.
The nonsquarefree remainder with $P^->X^\eta$ is negligible by
(12) or pointwise divisor bounds. On any remaining subset one may
restore the actual coprime centre in (13): $p\mid(t,Wq)$ requires
$p>X^\eta$, so the total for each modulus changes by at most
$O_\eta(X^{1-\eta}L^{C})$ before division by $\varphi(Wq)$, and the
weighted sum absorbs this error. This permits the use of (11).
The survivors are now exactly (4), with coefficient (3), independently
of $0<\eta<.0028$. Hence the normalized difference in (6) is
$O(\sqrt\eta)+o_{w,\eta}(1)$ for every such $\eta$. Take $X\to\infty$
at fixed $w,\eta$ and then $\eta\downarrow0$, proving the stated reduction.

**What remains.** The complement of the smooth selector is not covered
by (11), and the true unbalanced odd prime products in (6) are not
evaluated. This is not a proof of a positive lower bound for the total
sieve score. The complex random variables are used only to control
absolute errors in a signed identity. For a purely odd approximation
on *all* moduli one may use (1), (2), (10) with $\Phi=1$ and keep the
small-prime error $O(\sqrt\eta)$; in that case one cannot assert (4).
No parity barrier has been bypassed.

Replay: python -B odd_check.py for exact finite checks of local random
coefficients, parity and support, the real-cylinder inequalities and
the examples. These checks are not a verification of the analytic chain.
