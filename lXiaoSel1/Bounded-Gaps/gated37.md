# A hereditary 37-shift gate and a finite odd-prime criterion for 168

**Status: paper candidate and directed finite arithmetic, awaiting an
independent chain check. This is not a proof of 168.** The former trial
gave a positive harmonic score but left an uncontrolled family of mixed
progression errors. Here we change both real weights, check the model
loss, and reduce the whole remaining signed test to a particular sum
over products of 3, 5, ..., 833 different primes with **no divisor in
a prescribed interval about the square root**. In contrast to
[odd-cylinder.md](odd-cylinder.md), there is no additional
modulus-selector complement. The signed test on those integers
remains unproved.

The input arguments are [trial37.md](trial37.md) §§1–5,
[four-compact.md](four-compact.md) §2,
[rough-core.md](rough-core.md) §§3–5 for long free variables and weighted
small-prime deletion, and [balanced.md](balanced.md) §§1–5 for a coherent
bilinear estimate. This construction does not assume the 176, 180 or
186 numerical results.

## 1. The modified weights and the criterion

Use $k=37$, the diameter-168 tuple in README.zh.md, and
$R=.29,T=.2499,Y=.13,N=16384,h=R/N$ from trial37.md.
Divide the original radial vector and both real profiles by $10^{13}$
so its maximum is 1; the quotient is unchanged. $I$ below is the squared
norm of this rescaled **uncut** root. Keep $L=\log X$, the fixed wheel
$W=\prod_{p\le w}p$ with $w>176$, the admissible residue $b\bmod W$,
$K=L\varphi(W)/W$, $M=(X/W)K^{37}$.

For an original root label or a companion label let $d$ be the product
of its squarefree, pairwise coprime entries; define
\[
    u(d)=\sum_{\substack{p\mid d\\p\le X^{.0022}}}\log_Xp,\qquad
    G(d)=1_{u(d)\ge .0203}.                                                 \tag{1}
\]
Multiply **both** $U$ and $V_i$ by this gate on their own labels.
Denote the resulting sums in trial37.md (4) by $A_g$ and $B_{g,i}$.
As before, in $A_{g,i}^\sharp$ the detected colour has local factor
$1/(p-1)$, with no test of divisibility by that prime. Put
\[
 H_i(t)=A_{g,i}^\sharp(t-h_i),\qquad J_i(t)=B_{g,i}(t-h_i),\qquad
 D_i=\mathbb E_i[H_iJ_i],
\]
where the expectation is in the independent model $t\bmod p$ uniform
on nonzero residues, $w<p\le X^Y$. These expectations are finite,
explicit products after expansion, not assertions of independence
of prime values.

Define $\mathcal U_X$ to consist of squarefree $X<t\le2X$ with
\[
 \begin{gathered}
 \Omega(t)\in\{3,5,\ldots,833\},\quad
 P^-(t)>t^{.0012},\qquad P^+(t)<t^{.4994},\\
 \text{no divisor of }t\text{ belongs to }[t^{.4994},t^{.5006}].
 \end{gathered}                                                             \tag{2}
\]
Write $w_o(t)=-\sum_{m\mid t,\ m<\sqrt t}\mu(m)$ on this set. The
criterion is a **single** strict one-sided comparison:
\[
 \boxed{\displaystyle
 \liminf_{w\to\infty}\limsup_{X\to\infty}
 \frac K{MI\log(2X+176)}
 \sum_{i=1}^{37}\sum_{t\in\mathcal U_X}
  (\log t)w_o(t)
  \left(1_{t\equiv b+h_i\bmod W}H_i(t)J_i(t)-\frac{D_i}{\varphi(W)}\right)
  >-.0002396993705 .
 }                                                                           \tag{3}
\]
If (3) holds for one choice of admissible $b$ for each $w$, then
$H_1=\liminf_n(p_{n+1}-p_n)\le168$. We establish this implication
subject to the indicated paper arguments, **not (3)**.

## 2. Why cutting both sides is affordable

Use the finite one-axis measure
\[
 \mu_X=\frac1K\sum_{\substack{d\ \mathrm{squarefree}\\
                           p\mid d\Rightarrow w<p\le X^Y}}
     \frac1{\varphi(d)}\,\delta_{(\log_Xd,u(d))}.
\]
Its first marginal on the original cells tends at fixed $w$ to
$d\nu(t)=(1-\log^+(t/Y))\,dt$ as in trial37.md §3. Products of this
measure allow independent axes; removing the coprimality requirements
on the first-order matching terms of the local expansion costs
$O(1/w)$ in the normalized model by exactly that section's absolute
majorant. The gate is bounded by 1 and never needs to factor in this
step. In particular even if we extend the gate to auxiliary overlapping
labels, take the same sum of axis masses counting multiplicity; the
extension matters only on the discarded coincidences.

Let $E_{i,X}$ integrate the $i$th coordinate with $\mu_X$ and write the
profiles with subscripts $g$ for the cuts. The leading terms after
the model expansion are
\[
 \begin{aligned}
 K^{-37}\mathbb E A_g^2&=\int U_g^2d\mu_X^{37}+O(1/w),\\
 K^{-37}D_i&=\int (E_{i,X}U_g)V_{g,i}\,d\mu_X^{36}+O(1/w),\\
 K^{-36}\mathbb E_i J_i^2&=\int V_{g,i}^2d\mu_X^{36}+O(1/w).
 \end{aligned}                                                              \tag{4}
\]
These equalities are needed only for large $X$ at fixed $w$.
The uncut square is an upper bound for the first main term and converges
to $I$. If $V_{g,i}\ne0$, the retained coordinates **already** supply
small-prime mass $.0203$. Adding the erased coordinate cannot undo the
gate. Consequently $E_{i,X}U_g=E_{i,X}U$ there, and the uncut cell
inequality $E_iU\ge V_i$ gives
$E_{i,X}U_g\ge V_i-o_w(1)$ uniformly there, by convergence on finitely
many fixed cells. The prime credit in the model is therefore at least
\[
 \sum_i\int(2(E_{i,X}U_g)V_{g,i}-V_{g,i}^2)\,d\mu_X^{36}
 \ \ge\ \sum_i\int V_i^2\,d\mu_X^{36}
   -\sum_i\int_{u_1+\cdots+u_{36}<.0203} V_i^2\,d\mu_X^{36}-o_w(1).           \tag{5}
\]
Only a **companion-square loss** must be paid. No claim that a changed
root preserves the old quotient without this debit is being made.
There is no use of a discontinuous weak limit at the gate boundary.

For the original cells use the notation $\eta_j,g_j,g_j^*,F_s$
from trial37.md §1 with $F_s$ rescaled to $[0,1]$, and put
\[
 A=\sum_j\eta_jg_j^2,\quad B=\sum_j\eta_jg_j,\quad
 P(z)=\sum_j\eta_jg_j^2z^j/A,\quad
 D=\sum_s[z^s]P(z)^{37}F_s^2 .
\]
Thus $I=A^{37}D$, and the companion cell value is at most
$B\prod_{j\ne i}g^*(t_j)$ where $g^*$ is the zero-extended cell function.
With $\kappa=1200$ put
\[
 B_*=\limsup_{X\to\infty}\int g^*(t)^2 e^{-\kappa u}\,d\mu_X(t,u).
\]
The debit in (5) divided by $I$ has limsup at most
\[
 \frac{37 B^2 e^{\kappa(.0203)} B_*^{36}}{A^{37}D}
 <.0001.                                                                     \tag{6}
\]
For the last inequality gated_check.py checks
$A>.00197$, $B<.013$, $D>.029$, $B_*<.000678$ using §3,
and gives the directed ceiling $.000087523086$ for the resulting
conservative loss. Together with the original rational score
$37\int V_1^2\,d\nu^{36}/I>1.000579398741$, this leaves a model
floor **strictly greater than $1.000479398741$**, before
$O(1/w)+o_w(1)$. We deliberately use the looser $.0001$ debit.

## 3. Verification of the tilted one-axis integral

Let $a=175/R$, $b_0=1/50$, $g(t)=b_0+(1-b_0)/(1+at)$ and
$\gamma=.0022$. On every cell $g^*(t)\le(1+ah/2)g(t)$ by midpoint
rounding and the thinning factor $\sqrt{\eta_j/\nu_j}\le1$.
For fixed $s\ge0$, the limiting Laplace integral
$L_\kappa(s)=\lim_X\int e^{-st-\kappa u}d\mu_X$ exists and equals
\[
 \begin{aligned}
 L_\kappa(s)&=L_0(s)\exp[-J(s)],\qquad
 L_0(s)=e^{\gamma_E}Y\exp[-\operatorname{Ein}(sY)],\\
 J(s)&=\operatorname{Ein}((s+\kappa)\gamma)
                    -\operatorname{Ein}(s\gamma),\\
 \operatorname{Ein}(x)&=\int_0^x(1-e^{-v})\,dv/v.
 \end{aligned}
\]
Indeed the total mass tends to $e^{\gamma_E}Y$ by Mertens. After
normalization the prime inclusions are independent with probabilities
$1/p$. Taking logs of the finite product and using prime harmonic
summation gives the displayed integral; the quadratic error tends
to zero by dominated convergence against $\sum_p p^{-2}$. The
integrands vanish to first order at the lower endpoint before
division by $v$, so truncating the very small primes is harmless.
Also $L_0(s)\le1/s$ for $s>0$: without the smoothness cap, the
Laplace sum has limit $1/s$ by the one-axis partial sum
$Kt+O_w(1)$ and partial summation.

Since
\[
 g(t)^2=b_0^2+\int_0^\infty
   e^{-x}\big(2b_0(1-b_0)+(1-b_0)^2x\big)e^{-axt}\,dx,
\]
monotonicity of $L_\kappa$ gives the following upper rule with
$x_i=(i/256)^2$ for $0\le i\le1024$ and $x_{1025}=\infty$:
\[
 B_*\le(1+ah/2)^2
 \left[b_0^2 L_\kappa(0)+
 \sum_{i=0}^{1024}L_\kappa(ax_i)\big(W(x_i)-W(x_{i+1})\big)\right],\qquad
 W(x)=e^{-x}(2b_0(1-b_0)+(1-b_0)^2(x+1)).
\]
One may apply this finite upper rule already at finite $X$ and then
take the limit at its nodes. For $sY>10$ use $L_0(s)\le1/s$;
otherwise use $e^{\gamma_E}<1.784$ from
$\gamma_E<H_{1000}-3\log10<.578$ and the reciprocal exponential.
The directed result is $B_*\le.000677648084$.

The only exponential and Ein evaluations in the script have arguments
in $[0,25]$. At scale $10^{36}$ recur on $x^i/i!$, rounding down,
through $i=256$; the propagated error of each term is at most
$\sum x^j/j!\le e^{25}<3^{25}$ integer units. Include a unit for
each further division by $i$ for the alternating Ein series. The next
term is below one unit since $10^{36}25^{257}<257!$; the remaining
terms alternate with decreasing size. Total absolute error is below
$10^{16}$ units. For $\log10$ only a lower bound is needed: take 80
positive terms of the odd series with argument $9/11$. All following
operations use directed integer or rational inequalities; the only
floating output is diagnostic. The lower bound for $D$ is an independent
lower-end truncated convolution using trial37.py's carry-free routine.

## 4. Why every active mixed modulus admits the balanced estimate

Each selected prime of a mixed modulus divides at least one of the two
original labels. By (1) their products of primes **above** $X^{.0022}$
are at most $X^{.29-.0203}$ and $X^{.2499-.0203}$. Even with overlaps
the selected large-prime product is at most $X^{.4993}$. The fixed
wheel is $X^{o(1)}$. This control holds on every selected divisor, not
just on the unexpanded supports. Write $l=Wq$ for a modulus with
nonzero mixed coefficient and $s=\log_Xl\le.53992$.

For balanced $mn=t$ choose $t^{.4994}\le n\le t^{.5}$, so on dyadic
scales $N'=X^\alpha$, $\alpha\in[.4994,.5]+o(1)$, and
$M'\asymp X/N'$. For $s\le.49999$ use bilinear BV. Otherwise start
with $l$ and move selected non-wheel primes below or equal to
$X^{.0022}$ into a private divisor $r$, one at a time, until
$l/r\le X^{.49932}$. There are enough such primes by the previous
paragraph. With $Q\asymp l/r$ and $R'\asymp r$, up to dyadic $o(1)$
errors, $v=\log_XR'$ satisfies
\[
 s-.49932\le v\le s-.49932+.0022.
\]
Consequently
\[
 \begin{gathered}
 \log_X Q\le.49932<\min(\alpha,1-\alpha),\quad
 \log_X H=s+v+\alpha-1\ge.00006,\quad H=Q(R')^2/M',\\
 2.5s+3.5v+\alpha\le 1.9996<2 .
 \end{gathered}                                                               \tag{7}
\]
This is exactly the bilinear test in balanced.md §1 for $s\ge.5001$.
At $.49999<s<.5001$, where $QR'\ge N'X^\delta$ may fail, use the
intermediate-band variant of odd-cylinder.md §4: in (5) of balanced.md
completion costs at most $1+O(N'/(QR'))\ll X^{.00001+o(1)}$ since the
combined period contains one original modulus. The last exponent in (7)
is then below 1.8, so this extra cost on the off-diagonal term is
absorbed. The diagonal bound is unchanged. Reallocating the log-small
prime part of $r$ in balanced.md §2 consumes arbitrarily small fixed
slack. There is no remaining requirement on the shape of $q$.

## 5. Signed reduction to (2)

Let $c^g_{i;q,a}$ be the **new** coefficients of $H_iJ_i$ as in
trial37.md §4. The bound
$\sum_a|c^g_{i;q,a}|\ll L^{C_0}C_0^{\omega(q)}$ still holds by boundedness
of the gate. Also $D_i=\sum_{q,a}c^g_{i;q,a}/\varphi(q)$ by the independent
primitive model, and $|D_i|\ll K^{37}$ by (4). The following describes
the use of the earlier lemmas, with all changed cut points specified.

1. Use the representative $F_o$ of odd-cylinder.md (1) but choose the
   smooth step $c(x)+c(-x)=1$ equal to zero through $-.001$ and one
   from $.001$ onward. The free argument is now $>X^{.4995}$ and the
   complementary Möbius multiplier $\le2X^{.5005}$. The discrepancy and
   coprime PNT bounds of its (2) apply without change. All selected
   moduli are a subset of the original geometric support and have a
   split into factors dividing the original root and companion products,
   as required by kl2-hb.md and four-compact.md. These estimates are
   used for the filtered labels, not by assuming the old signed
   coefficients unchanged. Replace $\sum c^g_{i;q,a}\Delta_{Wq}(\Lambda;a)$ by
   \[
       \sum_t F_o(t)
       [1_{t\equiv b+h_i\bmod W}H_i(t)J_i(t)-D_i/\varphi(W)]
   \]
   with negligible normalized error. This removes the original coprime
   centre only after paying its PNT error term.

2. For each fixed $0<\eta<.0012$ discard $P^-(t)\le X^\eta$ at normalized
   cost $O(\sqrt\eta)+o_w(1)$ by rough-core.md §§4–5. The Fourier
   majorant for $F_o$ is the simple linear quotient in odd-cylinder.md
   §3. The gates only remove **labels**, so the square estimate (11) of
   rough-core.md after conditioning on the local divisibility bits
   still follows by taking absolute values of the local conditional
   contractions and then dropping supports. The CRT floor budget also
   stays unchanged. There is **no complex selector** or extra projected
   subfamily in this version. The ordinary unweighted estimate for the
   centre is the same with no labels, or the second part of (10) in
   odd-cylinder.md. Repeated remaining primes occur in
   $O(X^{1-\eta})$ integers and are negligible by divisor bounds.
   On any remaining subset the original separate coprime centres
   may be restored with negligible cost: each prime shared with
   $Wq$ must exceed $X^\eta$.

3. Delete the balanced part with the new threshold $[.4994,.5006]$
   by (7). In detail, at fixed $\eta$ label the bounded number of
   primes and divide by the factorial of their count. Freeze their
   log-bin indices at mesh $L^{-B}$ and select one subset of product
   exponent between $.4994$ and $.5$ relative to $t$, complementing
   if necessary. The boundary lists have ordinary count
   $O_\eta(XL^{-B}+X^{.501})$ since a product $de=t$ near either
   cut fixes $d$ up to relative length $O_\eta(L^{-B})$ at fixed $e$.
   The error is negligible by the translated divisor moments in
   odd-cylinder.md (12), which use only the coefficient bound and
   thus hold for the gate. Freeze the smooth weight on each list,
   drop repetitions at negligible cost, and split into the $n,m$
   products on the two sides. With $\eta$ fixed the $n$ sequence has
   the required SW property by fixing all but one prime and applying
   classical SW, including the auxiliary coprimality error
   $O_\eta(\tau(a)(N'X^{-\eta}+1))$ for a restriction $(n,a)=1$.
   The original detailed bin argument is in odd-cylinder.md §4.
   Use balanced.md for coherent per-prime classes and take the colour
   average *outside* the discrepancy estimates as in trial37.md §5.
   Coefficient, bin-count and colour multiplicity cost only fixed
   log powers after the divisor-weighted bound. In particular this
   removes the balanced **discrepancy**, not its uncentred main term.

4. The prime term in $F_o$ cancels pointwise. On even squarefree
   products pair complementary divisors to get zero. For the remaining
   unbalanced odd products the smooth cutoff is a step since
   $.5006-.4994=.0012>.001$. Thus $F_o(t)=(\log t)w_o(t)$.
   Toggling a prime $p\le t^{.0012}$ cannot cross $\sqrt t$ outside
   the forbidden interval, so the Möbius sum vanishes. If some prime
   exceeds $t^{.5006}$ the sum vanishes by summing all divisors of its
   nonunit complement. Therefore the only possible survivors are (2),
   independent of $\eta$. The normalized error is
   $O(\sqrt\eta)+o_{w,\eta}(1)$ for every fixed such $\eta$, hence
   $o_w(1)$ by taking $X\to\infty$ before $\eta\downarrow0$.

Finally the companion square has support at most $X^{.4998}$ apart
from the fixed wheel, so ordinary BV still evaluates it. Ordinary
CRT rounding for $A_g^2$ costs $X^{.58+o(1)}$. The prime-power and
dyadic boundary replacements of trial37.md §5 are unchanged. By
$A_g^2\ge2KA_gB_{g,i}-K^2B_{g,i}^2$ on a prime hit, the weighted prime
count divided by $MI$ is bounded below by the original score less the
debit in (6) (hence at least $1.000479398741$), **plus twice** the left
expression of (3) before its limits, and errors $O(1/w)+o_w(1)$.
The similarly normalized ordinary mass is at most
$1+O(1/w)+o_w(1)$. Thus the strict margin in (3) would give two
prime hits at arbitrarily large scales, proving the conditional claim.

## 6. What still has to be done

At three primes the coefficient $w_o=2$ throughout (2), but the bracket
in (3) is signed. At five primes near equal exponents it is $w_o=-6$.
Neither the sign of the field on a triple nor the positive model
comparison controls the sum. Extending the result to an unconditional
bound requires an actual one-sided estimate for (3) or a different
positive minorant with independently controlled loss.

Replay, standard library, no optimization flag:

~~~powershell
py -3 -B trial37.py
py -3 -B gated_check.py
py -3 -B balanced_check.py
py -3 -B odd_check.py
~~~

The latter two scripts test their own modules' original parameter
settings. The changed gate and aperture are checked by gated_check.py.
No script certifies the analytic estimates or the final signed gap.
