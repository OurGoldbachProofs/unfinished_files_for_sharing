# A capped trial with two unpaid layers: genuine three- and five-prime products

**Conditional reduction. The final signed estimate is open.** This
is not an unconditional bound of 168 and makes no claim of priority.
The change is to use the joint-incidence input on the actual moduli
of a slightly modified weight. In particular this does *not* import
a discrepancy claim for the same harmonic score after a change to
the sieve coefficients.

## 1. Precise statement

Use the admissible diameter-168 tuple and wheel of trial37.md, with
the two signed rows of section9.txt and all definitions of
section9.md §1, pair37.md §§1–3, and strip37.md §§1–4, **subject
to the following changes**. In particular $R=.287$, $T=.24999$,
$N=32768$, $h=R/N$, $n=32732$, $m=28507$, and the harmonic norm
$I$ is that of the uncut 37-coordinate root.

* On both whole labels (before selection) require small-prime
  exponent mass at least $\theta$ through exponent $\gamma$, for
  \[
    (\gamma,\theta)=(.013,.038),\ (.005,.025),\ (.002,.016),\
                      (.0006,.0055),\ (.00015,.0015).
  \]
  The **companion alone** must also satisfy
  $\sum_{p\mid d,\ p>X^{.036}}\log_Xp\le.187$.
  Use those same cuts throughout the ordinary, prime and mixed
  terms as applicable. In $H_i$ the detected coordinate is erased
  by using its constant local value $1/(p-1)$; it is still part
  of the whole root for testing the five lower gates.
* The residual products $X<t\le2X$ are squarefree, $\Omega(t)=r$
  odd, $3\le r\le15$, $P^+(t)<t^{.4685}$, and
  $D(t)=\min_{d\mid t}|1-2\log_t d|>.063$. Keep only
  $w_o(t)=-\sum_{d\mid t,\ d<\sqrt t}\mu(d)\ne0$.
  These conditions imply $\log_t P^-(t)\ge D(t)>.063$.
* For $r=3,5,7$ use the following rows with $e<D(t)\le f$.
  Set $b_e=B-.000001$. The last two columns are upper ceilings
  for $r=7$ only; they are **not** assertions about $r=3,5$.

|$e$|$f$|$B$|$10^{11}Q_{7,e}$|$10^{12}$ times absolute debit|
|--:|--:|--:|--:|--:|
|.063|.066|.536460|207617441|1829455|
|.066|.070|.534800|142324805|19131261|
|.070|.075|.533540|84825698|29907351|
|.075|.080|.532290|47600662|34137545|
|.080|.088|.528190|27236863|67162327|
|.088|.100|.525190|11352062|60859569|
|.100|.110|.522690|2510754|32085803|
|.110|.500|.499996|557148|70123057|

* For $r=9$ still use $e<D(t)\le f$, but with the last three
  **old** rows of pin37.md, i.e.
  $(.059,.065,.526930),(.065,.067,.526520),(.067,.500,.499996)$.
  For $r=11,13,15$ use those three old rows applied to
  $\log_t P^-(t)$, not $D(t)$. In either case still impose the new
  residual conditions, even inside the .059--.065 row.

For each $r,e$ let $\mathcal T_{r,e}$ consist of precisely the
products just specified. Use the upper retained cell radius
$\rho=h(36+\sum_{j\ne i}\lfloor\log_X d_j/h\rfloor)$. In
$H^+_{i,e},J^+_{i,e}$ take $\rho>b_e-T,\rho>b_e-R$ respectively.
They are signed weights, not positive parts. Define, with
$K=(\log X)\varphi(W)/W$ and $M=(X/W)K^{37}$,
\[
 \mathcal D_{r,e}=\frac K{MI\log(2X+176)}
  \sum_{i=1}^{37}
  \sum_{\substack{t\in\mathcal T_{r,e}\\t\equiv b+h_i\bmod W}}
   (\log t)\, w_o(t)\,H^+_{i,e}(t)J^+_{i,e}(t).
\]
The new sufficient condition for $H_1\le168$ is
\[
 \boxed{\displaystyle
  \liminf_{w\to\infty}\limsup_{X\to\infty}
       \sum_{r\in\{3,5\}}\sum_e \mathcal D_{r,e}
                             >-.00050015 .}                                 \tag{1}
\]
One admissible choice $b$ per wheel suffices. This is **unproved**.
Two layers mean two infinite arithmetic families. At $r=3$ the
coefficient $w_o=2$. At $r=5$, if $N_2$ is the number of pairs
with exponent sum below $1/2$, $w_o=14-2N_2$ by complementation.

## 2. Adaptive coverage on all mixed moduli

We use the notation of [two-pockets.md](two-pockets.md), with
$W\le X^{.000001}$ at fixed $w$ and sufficiently large $X$.
At $s=\log_X l\le .537$, the selected masses through
$.036,.013,.005,.002,.0006,.00015$ are bounded below by
\[
       s-(.436001,.461,.487,.505,.526,.534)                                   \tag{2}
\]
respectively. The first bound uses the maximum total of the wheel,
root primes above .013, and all companion primes above .036:
$.000001+.287-.038+.187=.436001$. The others use the two whole
labels as in two-pockets §2. Negative lower bounds are harmless.

For the whole mixed support we claim the shorter convolution
exponent $\alpha\in[.4685,.5]$ is paid. For each of the first
seven rows we also claim all $\alpha\ge(1-f)/2$ through $s=B$,
down to $\alpha=.445$ in the seventh row. Use pin37 for
$\alpha\ge.48915$; its old gates are still satisfied on every
selected modulus. Small $s\le.49999$ uses bilinear BV. In
$.49999<s\le.515$ take the private exponent target
$s-\alpha+.000035$ as in strip37. Start with the .036 material.
This suffices by (2), and there is more than .036 through .013,
so the greedy overshoot can be reduced to .013. Above $s=.5001$
there is also more than .013 through .005, giving overshoot .005.
In the first range $6s-2.5\alpha+3.5(.000035+.013)<1.95$,
which absorbs the additional intermediate loss. In the second
$6s-2.5\alpha+3.5(.000035+.005)<2$. The other conditions are
the same: $Q$ is below both $M,N$, the private Poisson length
has exponent at least $2s-1+.000035>.000015$, and $QR$ is
at least $X^{.49999}$, strictly larger than the short side.
Here and below $M,N$ in convolution estimates are locally scoped.

For $.515<s\le .537$ use §§2–4 of two-pockets, with the following
specific routing and breakpoints:
\[
 d_*=\begin{cases}
  .002&s<.5301,\\
  .0006&.5301\le s<.5354,\\
  .00015&.5354\le s .
 \end{cases}
\]
Take the same $t_0=s-\alpha+.000010$,
$u_0=.5-\alpha-d_*-.000050$, $v_0=t_0-u_0$.
Initially make available all selected primes through .013
together with **private companion** primes in $(.013,.036]$,
excluding any selected large root primes. Their total is
at least $s-.436001$ by the very same bound in (2), so fits $t_0$.

If $\alpha\ge.4615$, the .013 tier alone suffices initially.
Otherwise first fill **only** $u_0$ from the indicated private
companion primes in $(.013,.036]$, in decreasing order without
crossing the target. Here $u_0>.036$. If a prime is left, the
residual of $u_0$ is $<u_0/2\le.0275$ because at least one was
taken and no taken prime is smaller than the first rejected one.
The combined residual is now $<.0275+s-.5+.002060<s-.461$.
If none is left we already have sufficient mass by subtraction.

Descend the .013 and .005 tiers as in two-pockets. The available
mass at each next tier reaches twice the previous cutoff:
$s-.487>.026$, $s-.505>.010$, then if necessary
$s-.526\ge.0041$ and $s-.534\ge.0014$. The final crossing
therefore supplies exactly the two bounds (3) there. The reserved
large root and wheel now weigh at most .249001; the private
pockets do not intersect them. Start the third group with the
remaining large companion part above .036, bounded by .187.
In carrying out (4) of two-pockets, all unused, nonreserved
pieces outside this initial group are at most .036. The tests
of (5) there go through: **section7.py**, gate_geometry(), checks
all affine corners of the three tiers intersected with each
specified range $s\le B$, including *lower* tiers, not just
the endpoint. Every strict joint margin has at least .000010.
This justifies using joint-incidence.md rather than referring to
an unspecified stronger distribution theorem.

Apply the same bin and color argument as strip37 §§2–4. The
near-half region is removed with the whole support, then the
least-prime toggle gives $D(t)\le\log_tP^-(t)$ wherever $w_o\ne0$;
thus $\Omega\le15$. On the displayed $D$ rows some short side is
at least $(1-f)/2$; the last row admits a fixed-power SW side
from any one prime and ordinary bilinear BV. The three inherited
rows use their previous coverage since the common gates imply
the original ones. All these tests are decided in the prime
bins before choosing a factorization of the *modulus*. At each
row a term dropped by either of the two high cuts has modulus
at most $X^B$, including the fixed wheel. The two high families
have disjoint retained first-order contractions since $b_e-T>T$.
Hence the residual is the actual product in §1, up to
$O(1/w)+o_w(1)$, with no additional main term.


## 3. Charges for the new trial

Uncut $37\int V_1^2/I>1.001937423964$ by the unchanged harmonic
vector. For the common lower gates use the signed-profile failed
square bounds of pair37.md §3 with the large-argument estimate of
pin37.md. Here are all parameters in order, with 896 as final node
for each.

|$\gamma$|$\theta$|$\kappa$|$\tau_0,\tau_1$|$10^{15}$ debit for 0|$10^{15}$ debit for 1|
|--:|--:|--:|--:|--:|--:|
|.013|.038|430|10,10|53050599455|3565424574|
|.005|.025|920|20,40|1862788048|1127149386|
|.002|.016|1200|20,40|549233128|224695670|
|.0006|.0055|3600|20,40|1082491|328336|
|.00015|.0015|12000|20,40|494281|127425|

Their sum is at most .000060381922794. For the additional
companion-only upper cut use [companion-cap.md](companion-cap.md),
which contributes at most .000089832476947. Its large primes
are marked individually *in the upper comparison*, not in the
new harmonic vector. Neither strong support rule is imposed only
on the error term.

In pricing physical absolute values, compute the high erasure
mass and companion mass for **the actual cell thresholds of §1**.
Use the uncut upper strip energies $X_e,Y_e$ of pair37, and for
$X_e$ further add the signed-erasure failure charge $Z_e$ of
pair37 evaluated on all five common gates. The removed companion
labels cause no positive error in $Y_e$ because the upper cut
acts on its *whole* coefficient. High root erasure still uses
all coordinate insertions, and the signed-profile correction
uses the **absolute** erasure convolution for each lower gate,
not a signed sum prior to possible deletion. Thus the Cauchy
price for each row is at most
$\sqrt{(X_e+Z_e)Y_e P_{r,e} Q_{r,e}}$,
where $P$ bounds the long square and $Q$ the short signed moment
as in pair37 §4. A change to the gating does not obstruct the
positive tilted comparison of shell-debit §4: the underlying
labels have the same radial supports and the same bound on each
coefficient, and all tests precede the CRT selections.

## 4. The seventh layer

Use the undistinguished long-square marker formula of
section9.md §1 with $r=7,j=2,A=.390,D'=5000$. For clarity,
if $u$ is the sum of the two marked exponents, the sum of
$(A-u)_+$ over pairs is at least
$\binom72(A-2/7-o(1))$. After this lower bound forget the other
five primes except for roughness. Thus the denominator with
ordered marks is $\binom72\,2!(A-2/7)$; the variable sieve-depth
comparison of pin37 §2 permits this since
$2R+.390+2/5000+.00001<1$, using
$\sigma_i=\min(e-.00001,(1-2R-(i+2)/5000-.00001)/2)$
as there. All these marks have exponent $>e$ on the actual
$D$ row even though $D$ need not be the least exponent.

For the short square use the exact analogue of section9 §§2–5:
\[
 \frac1{7!}\int
       \frac{w^2\,dx_1\cdots dx_6}{x_1\cdots x_7},
 \quad \sum x_i=1,\quad
 x_i>e,\quad |1-2x_A|>e\quad(A\subset[7]).
\]
Drop the upper constraint $D\le f$ only in this nonnegative
comparison. The four smallest positions supply bins and the
last three supply two-dimensional sections. The normalization
after this split is $1/(4!\,3!)$. With $g$ now the alternating
sum on the 16 subsets of the first four, the weight is still
$-2(g(0)-g(y_1)-g(y_2)-g(y_3))$ by complementation. Consequently
section9.cs changes to section7.cs as follows:

* Fix grid 800 and units 20000. Visit **four** entries, leaving
  $7-\text{count}$ slots at each recursive step. The interval
  lengths for subset uncertainty are at most four bins, less than
  the forbidden width since $800e\ge50.4$. Use 16 masks; tied
  ordinary bins and repeated section intervals still receive
  their separate factorials.
* The exterior range has width $4U$ and the mean residual
  is at $R_0-2U$, with $U=20000$. The number of unit absolute
  coefficients of the common slack is $4-$popcount of the
  triple XOR, and the count of double coefficients remains the
  popcount of the triple intersection. The exact positive-part
  moment, geometric mean upper bound, symmetry of the exterior
  area, and final scaling $V/2$ are unchanged. The code retains
  the larger array allocations and six-bit mask packing. For
  four axes the cache offset $6U$ is still sufficient: the
  only cached centers are within $4U$ of zero because the sum
  of the absolute coefficients is at most eight.
* Upward integer arithmetic is retained. For the selected runs
  the checked build completes, including all section numerator
  and denominator products. No floating approximation is used
  as a lower estimate; the floating square root only seeds an
  upper comparison checked by integer squaring.

The resulting $Q_{7,e}$ and individual upward prices are in §1.
Before rounding the separate rows to $10^{-12}$ the aggregate
price rounds up to .000315236365.

## 5. Higher layers and terminal comparison

Use the last three rows of the section9 method on the smaller
nonnegative comparison domains. Thus for $r=9$, $A$ in thousandths
is $387,379,377$ as in A9 of section9.py.
For $r=9$ use the $Q_9$ integer ceilings from section9.ps1,
not from the new four-axis program. For $r=11,13,15$ the
respective long-square choices are pin37 $A=(.392,.375,.386)$,
distinguish only the middle row; section9 $A=(.401,.395,.395)$
all undistinguished; and strip37 hprice. The short tilts
for these three orders are $(15,18,18)$ plus $0,2,4$
respectively. No $r\ge17$ occurs since $17(.063)>1$.
Here is the actual output, rounded up in units of $10^{-12}$.

|$e$|9|11|13|15|
|--:|--:|--:|--:|--:|
|.059|4720469|16590765|90872|265|
|.065|2411016|2784781|7876|12|
|.067|17719309|33832444|40491|0|

The unrounded subtotal through order 15 after order 7 rounds up
to .000078198295. The aggregate for **all** these orders from
7 on rounds up to .000393434659 before rounding individual rows.
A conservative remaining score is therefore at least
\[
 .0019374-.000060381922794-.000089832476947
                      -2(.000393434659)=.001000316282259.
\]
The factor two comes from the original mixed credit, not the order
of a marked tuple. Twice the allowance in (1) is .00100030, leaving
strict room. The usual prime-counting comparison therefore gives
two hits on arbitrarily large translates **if** (1) holds.

Reproduction, PowerShell 7 for the C# checks:

~~~powershell
pwsh -NoProfile -File .\section7.ps1
pwsh -NoProfile -File .\section9.ps1
py -3 -B -u section7.py
~~~

Match the eight Q7 ceilings and last three Q9 ceilings before
accepting the terminal arithmetic. The Python computation imports
the earlier integer scripts and reads section9.txt; it does not
need an optimizer or Lean. Neither the finite checks nor a partial
paper review verifies the last inequality.
