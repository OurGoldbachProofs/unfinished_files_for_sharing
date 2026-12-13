# A shorter proof for the smooth Möbius subtraction, without a smooth-modulus condition

**Scope.** This replaces only the discrepancy calculation in step 1
of [gated37.md](gated37.md) §5 and [shell-debit.md](shell-debit.md).
It makes no assertion about the odd residual or the gap bound.

Let $c$ be smooth with $c(x)=0$ for $x\le-.001$ and $c(x)=1$ for
$x\ge .001$. Put
\[
 T_0(t)=(\log t)\sum_{md=t}\mu(m)c(\log_X(d/m)).
\]
For all fixed $C,J>0$ one has
\[
 \sum_{\substack{Q\le X^{.53992}\\Q\ {\rm squarefree}}}
  \tau(Q)^C\max_{a\in(\mathbb Z/Q\mathbb Z)^\times}
   |\Delta_Q(T_0;a)|\ll_{C,J,c} X(\log X)^{-J} .                              \tag{1}
\]
Here $\Delta_Q$ is the sum on the indicated class in $(X,2X]$ minus
the average over primitive classes. The classes can vary arbitrarily
with $Q$. The only substantive inputs besides elementary estimates
are the prime-modulus Weil bound for Kloosterman sums and the
elementary across-modulus energy lemma [energy.md](energy.md) §1.
No factorization of $Q$ into prescribed sizes is needed.

## 1. Blocks

Smooth the outside interval at relative scale $(\log X)^{-B}$ and
separate this weight by Mellin inversion exactly as in
[kl2-hb.md](kl2-hb.md) §5. That endpoint argument requires only
$.4+.53992<1$ and divisor-bounded coefficients, hence applies uniformly
to the whole modulus range. Extend $c$ to a smooth compactly supported
function agreeing on $[-2,2]$, and separate
$c(\log_X(d/m))$ by ordinary Fourier inversion, retaining only log-power
frequencies as in [odd-cylinder.md](odd-cylinder.md) §1. Split
$\log t$ among the factors. Keep only dyadic blocks meeting the
original smooth supports *before* separation.

The free $d$ has size $\gg X^{.4995}$, so $m\ll X^{.5005}$.
With $z=X^{.251}$ and $\mu_z=\mu1_{[1,z]}$, expanding
$\mu*(\delta_1-\mu_z*\mathbf1)^{*3}$, which vanishes below $z^3$,
gives
\[
 \mu(m)=\sum_{j=1}^3(-1)^{j+1}\binom3j
             (\mu_z^{*j}*\mathbf1^{*(j-1)})(m)
\]
in this range. Use smooth dyadic blocks for all free variables and
ordinary blocks for each restricted $\mu_z$ variable. These arguments
are performed within the original support before the separating
transforms; in particular there is no extra coupled cutoff on $m$.
Product dyadic scales for the multiplier and $d$ are $X^D$ and
$T\asymp X^{1-D}$ with $D\le.5005+o(1)$. Write $Q\asymp R=X^s$.

When $D\le.459$, count the free $d$ by floors for each multiplier and
partial summation. The total exponent is at most $.459+.53992=.99892$.
For $D>.459$, apply the following dichotomy to the multiplier factors'
nonnegative log scales (take 1 as the minimum dyadic scale).

* They can be grouped into two parts with exponents $v,D-v$,
  $D/3\le v\le D/2$; or
* some single factor has exponent $>2D/3$. This factor must be free,
  since each restricted Möbius scale is at most $.251+o(1)$.

Indeed if no single scale lies in $[D/3,2D/3]$ and all lie below
$D/3$, sum to the first crossing of $D/3$. This choice uses scales only.

## 2. The two estimates

In the second case complete the two free variables by the local CRT
identity (3) of kl2-hb.md §3. For each fixed complementary product and
$Q$, the absolute cost is $O(X^{2\varepsilon+o(1)}\sqrt Q)$: the
nonzero frequencies are truncated at $X^\varepsilon$ times their
Poisson scales, and for the inactive factor $r\mid Q$ use
$\sum_{0<h\le Z}(r,h)\le Z\tau(r)$ on each frequency. The remaining
factor is bounded by Weil on each active prime. The resulting total
exponent is at most
\[
 \tfrac32(.53992)+.5005/3<.977 .
\]
The logarithmic twists have the required derivative bounds; no
bilinear correlation of two Kloosterman sums is used.

In the first case complete just $d$. The zero mode cancels; the
Ramanujan mean costs $X^{D+\varepsilon+o(1)}$ over the dyadic moduli
by [kl1-mobius.md](kl1-mobius.md) (3). For the actual phase use
$M'=X^{D-v},N'=X^v$, **the longer side first**, and a uniform cutoff
$Z\asymp (R/T)X^\varepsilon$ for each nonempty frequency range.
In particular $s\ge1-D-\varepsilon-o(1)$, so $N'\ll R$.
The weights separate by group, and the Fourier transform of the
smooth $d$ weight depends on $Q,h$ only. Positive and negative
frequencies are separate. Thus the across-modulus lemma, including
the $T/Q$ Poisson prefactor, gives
\[
 \ll X^{s+D+\varepsilon+o(1)}
    {N'}^{-1/4}(1+R/{M'}^2)^{1/4}.
\]
The two powers, omitting $\varepsilon+o(1)$, are at most
\[
 \begin{split}
 s+D-v/4&\le .53992+11(.5005)/12<.99872,\\
 5s/4+D/2+v/4&\le5(.53992)/4+5(.5005)/8<.98772 .
 \end{split}
\]
All subpower losses, including divisor weights, and a sufficiently
small fixed $\varepsilon>0$ fit strictly within these inequalities.
This proves (1) after restoring the sharp interval as above.

The separate estimate
$\sum_{(t,Q)=1}T_0(t)\ll_J X(\log X)^{-J}$ on the same interval
follows unchanged by the coprime Möbius harmonic moment of
[rough-core.md](rough-core.md) §3: the main cutoff
$c(\log_X(y/m^2))$ is 1 for $m\le X^{.4995}$ and vanishes above
$2X^{.5005}$. Its bounded variation allows partial summation, and
the free-variable floor error is $X^{.5005+o(1)}$.

No upper bound on the largest prime of $Q$ or special support split
appears here. The separate **balanced** estimate still needs a
shared/private factorization, supplied by the hereditary gates.
