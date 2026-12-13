# A six-plus-three section for the actual ninth prime-product layer

*Internal conditional reduction, not a proof of an unconditional
prime gap or a claim of priority.* This changes the signed trial and
the treatment of the ninth layer in [pin37.md](pin37.md). It does not
assume that note's last inequality.

## 1. Trial and product routing

Keep the pin37 wheel, diameter-168 tuple, $N,R,T,n,m$, gates, rows
$(e,f,B)$, near-half exclusion $\eta=.0217$, and harmonic and actual
integer definitions. In the two profiles of [pair37.md](pair37.md)
take $(c_0,b_0)=(175,.04)$, $(c_1,b_1)=(175,.06)$, and use the
new signed rows in [section9.txt](section9.txt). In the first gate
take $\tau_0=\tau_1=10$; keep $\kappa=480$, the other gates and
the large-argument majorant of pin37. The directed arithmetic now
gives harmonic score $>1.001937423964$.

For all odd layers **except 9** use the same actual sets as pin37,
indexed by $e<\log_tP^-(t)\le f$. **Only at 9**, route the
nonzero-$w_o$ terms by the gap
\[
  D(t)=\min_{d\mid t}|1-2\log_t d|,\qquad e<D(t)\le f.
\]
Indeed $D(t)>\eta$ on all remaining products, and $w_o(t)\ne0$
implies $D(t)\le\log_t P^-(t)$: in the alternating divisor sum some
pair obtained by toggling the least prime must straddle $\sqrt t$.
The nearer of the two divisors gives this bound. Hence the table
covers all these terms and $P^-(t)>X^e$. The new routing still
gives a short exponent at least $(1-f)/2$ by definition of $D(t)$.
Thus pin37 §1 pays all the same **centred** low-modulus terms.
The gap condition and $w_o\ne0$ are determined by finitely many
subset comparisons of prime-product bins. These are independent
of the modulus. Deleting $w_o=0$ points is legitimate even before
separating the centre. For the short square the same prime-bin
argument applies. This is the reason the ninth-layer estimate
below can use a tolerance $e$ varying by row.

In the actual long square, apply the variable sieve-depth formula
of pin37 §2 with $r=9$, $j=3$, **always undistinguished**. There
is no claim that the least prime of a product routed by $D(t)$
has exponent at most $f$. At $r=11$ keep pin37 §2, and at $r=13$
use that formula with $j=5$ and distinguish the least prime in the
first seven rows only. All these depths have the same $.00001$
strict slacks: the script checks $2R+A+j/5000+.00001<1$ in each.
Keep the old long-square estimates for $r\ge15$ and all short-square
estimates at $r\ge11$.

|$10^4 e$|$10^3 A_9$|$10^3 A_{13}$|$10^{11}Q_{9,e}$ ceiling|
|---:|---:|---:|---:|
|217|425|423|3702386263|
|240|425|422|1746457669|
|280|423|419|487790117|
|320|421|413|147615112|
|360|417|408|48436577|
|400|413|405|16808401|
|440|409|401|6632291|
|480|403|409|3209390|
|530|395|405|1351958|
|590|387|401|521892|
|650|379|395|197300|
|670|377|395|146752|

## 2. The symmetric simplex moment

The number needed in the ninth short-square charge is an upper
bound on $\limsup_X (L/X)\sum w_o(t)^2$ on the actual set in §1,
where $L=\log X$. In this section enlarge that set by dropping
$D(t)\le f$, retaining $x_i>e$, $\sum_{i=1}^9x_i=1$ and
\[
   |1-2x_A|>e\quad(A\subseteq[9]),\qquad
   x_A=\sum_{i\in A}x_i,\qquad
   w=-\sum_A(-1)^{|A|}1_{x_A<1/2}.
\]
An upper bound is
\[
   \frac{1}{9!}\int
       \frac{w^2\,dx_1\cdots dx_8}{x_1\cdots x_9},\qquad
   x_9=1-\sum_{i=1}^8 x_i,                                                   \tag{2}
\]
over these constraints. No surface-area factor is used.

To see the normalization directly, first designate a last prime and
give it weight $\log p_9$, counting each product with weight $\log t$
after division by $8!$. For fixed $d=p_1\cdots p_8$ the last-prime
log sum over $X/d<p_9\le2X/d$ is at most $(1+o(1))X/d$ uniformly
when $X/d\ge X^e/2$. Write $x_i=\log_Xp_i$ for $i\le8$; the true
$\log_t$ exponents are within $O(1/L)$ of these and of the stated
$x_9$. Thus one may enlarge the finitely many faces by $O(1/L)$
and use harmonic prime summation on the first eight axes. Equivalently
partition first into fixed boxes, then shrink the mesh: the boundary
hyperplanes have measure zero, the integrands are bounded away from
the coordinate singularities, and any boxes touching the faces
contribute vanishing total in this order of limits. Dropping repeated
prime exclusions on this upper side is harmless. This first gives
$1/8!$ and denominator $x_1\cdots x_8$. Permuting the nine entries
preserves the measure on the eight free coordinates (the substitutions
exchanging $x_9$ with $x_i$ have Jacobian of absolute value one).
Average over the omitted index and use $\sum_i x_i=1$ to obtain (2).

Separate the **six smallest** entries, without ordering within this
group, and leave three unordered large entries. The symmetry factor
becomes $1/(6!\,3!)$. For each large entry $y$ it suffices to test
all $x_A+y$ with $A\subseteq[6]$, and also all $x_A$ alone.
These are all subset tests up to complementation. Put
\[
   g(y)=\sum_{A\subseteq[6]}(-1)^{|A|}1_{x_A+y<1/2}.
\]
Complementation in nine entries flips the sign, and the alternating
sum over the six entries is zero. Therefore for the three large
entries $y_1,y_2,y_3$,
\[
     w=-2\{g(0)-g(y_1)-g(y_2)-g(y_3)\}.                                      \tag{3}
\]
This separated formula preserves the **actual signs** before squaring.

## 3. The six-dimensional grid and the one-dimensional intervals

Here use grid $m_*=320$ and units $U=20000$; let $V=m_*U$,
$b_*=V/2$, $a_*=eV/2$. These are temporary constants unrelated to
the wheel or trial. All nine positions are measured in units of
$1/V$. Write the first six as $k_i U+\xi_i$ with
$0\le\xi_i<U$, $k_i\ge\lfloor m_*e\rfloor$, and order just the
integer bins $k_1\le\cdots\le k_6$. One can use the **full product**
of the six fractional intervals even on tied bins. Divide by the
factorial of each tie size: the underlying integrand and constraints
before any upper estimates are symmetric in the tied axes. In (2)
bound the first six $dx_i/x_i$ by $d\xi_i/(Uk_i)$, so the fractional
variables now have independent uniform laws. A necessary condition
at each recursive step is that the remaining positions all fit with
bin at least the next chosen bin:
\[
  k_j\le\left\lfloor
   \frac{m_*-\sum_{i<j}k_i}{10-j}\right\rfloor .
\]
The residual sum for the last three in these units is
$R(\xi)=R_0-\sum_i \xi_i$ with $R_0=V-U\sum_i k_i$; each lies between
$k_6U$ and $R_0-2k_6U$.

For the 64 subsets let $K_A=\sum_{i\in A} k_i$, $n_A=|A|$,
$s_A(\xi)=UK_A+\sum_{i\in A}\xi_i$ and
$c_A=U(K_A+n_A/2)$ its centre. Because $m_*e>6$, the intervals
$[UK_A,(K_A+n_A)U]$ are narrower than the forbidden width $2a_*$.
For the test without a large entry, a necessary below condition is
$UK_A+a_*<b_*$ and a necessary above condition is
$(K_A+n_A)U-a_*>b_*$. They are mutually exclusive. If neither holds
the box is discarded; otherwise they determine $g(0)$.

For each large entry in scaled units $y$, sort the 64 subsets
by $K_A$; ties can be broken arbitrarily. On any feasible point the
below subsets form a nonempty prefix: a supposed above subset
with no greater $K_A$ than a below one would require a difference
in actual subset sums greater than $2a_*>6U$, impossible. The empty
subset is below since on a nonzero term no largest factor lies above
the forbidden interval (and we keep that restriction). Equivalently,
if one $x_i>1/2$ every subset not containing it is below and every
subset containing it is above, so $w=0$.

For every possible prefix $P$, suffix $S$, use the exterior bounds
\[
 \begin{split}
  l&=\max(k_6U,\ \max_{A\in S}(b_*+a_*-(K_A+n_A)U)),\\
  h&=\min(R_0-2k_6U,\ \min_{A\in P}(b_*-a_*-K_AU)).
 \end{split}
\]
Ignore a maximum over an empty suffix. Omit $l\ge h$. The intervals
are disjoint since $2a_*>6U$, and their $g$ is the alternating prefix
sum. They need no further ordering of the actual $y$ inside a common
interval. Sort the triple of interval indices, with repeated indices
permitted, and divide by the factorial of each repeat count, absorbing
the remaining $1/3!$. Bound the three large denominators below by the
product of the three $l$'s. Evaluate (3) before any area enlargement.

## 4. Three different upper bounds on an averaged section area

Fix a first-six box and three interval indices from §3. We need
the mean, over $\xi$, of the allowed $dy_1\,dy_2$ area, with
$y_3=R(\xi)-y_1-y_2$. The bounds exploit the common dependence of
the interval endpoints on the **same** six fractions. Using independent
worst-case interval lengths loses much of the gain.

**Exterior area.** Set $d_i=h_i-l_i$, $s=\sum_i d_i$,
$c=R_0-\sum_i l_i$. For a translated residual $v$ the unrestricted
box section has area
\[
  F(v)=\frac12\sum_{A\subseteq[3]}(-1)^{|A|}
                     \left(v-\sum_{i\in A}d_i\right)_+^2 .
\]
This is inclusion-exclusion for three nonnegative coordinates with
fixed sum. It vanishes off $[0,s]$ and is symmetric unimodal about
$s/2$: convolve the three interval indicators, translating to centre
them; convolution with a centred interval preserves symmetry and
decrease away from zero by comparing the values at the endpoints
of the moving integral. Thus on $[c-6U,c]$ the maximum is zero if
disjoint from $[0,s]$, and otherwise
$F(\min(s/2,c,s-c+6U))$ by reflection.

**Affine widths.** In each interval independently choose a prefix
subset $B$ maximizing $c_B$ and a suffix subset $A$ minimizing $c_A$.
Use
\[
  h'(\xi)=b_*-a_*-s_B(\xi),\qquad
  l'(\xi)=b_*+a_*-s_A(\xi).
\]
Replace $l'$ by the constant $k_6U$ if the suffix is empty or the
affine lower bound at the centre would not exceed it. These choices
are fixed on the whole box. They give genuine upper and lower
bounds on all feasible positions, without asserting simultaneous
attainment. Each variable width is at most $(h'-l')_+$.
The section projects with Jacobian of absolute value one on any
two coordinates, so its average area is at most
$\sqrt{W_iW_j}$ for each pair, with
$W_i=\mathbb E[(h'_i-l'_i)_+^2]$, by Cauchy. In the centred
difference the nonzero coefficients are $\pm1$ on the symmetric
difference of the two masks. The constant lower endpoint uses mask zero.

**Common slack.** Using only the three affine lower bounds, or only
the upper bounds after reflection, gives two further mean area bounds:
\[
 \frac12\mathbb E[(R(\xi)-\textstyle\sum_i l'_i)_+^2],
 \qquad
 \frac12\mathbb E[(\textstyle\sum_i h'_i-R(\xi))_+^2].
\]
For the lower-bound expression the coefficient of $\xi_j$ is the
number of appearances of $j$ in the three selected lower masks minus
one. For the upper-bound expression the signs are reversed with the
upper masks. In either case the count of absolute-one coefficients
is six minus the population of the bitwise XOR, and the count of
absolute-two coefficients is the population of the triple intersection.

For $a$ coefficients of absolute value one and $d$ of absolute value
two, let $u$ be the value of the affine expression at the centre,
$m=a+d$, $\Delta=(a+2d)U/2$. The uniform variables are independent
and symmetric after centring. The expectation of its squared positive
part is zero at $u\le-\Delta$, is $u^2+(a+4d)U^2/12$ at $u\ge\Delta$,
and otherwise equals
\[
 \frac{2}{(m+2)!\,2^d U^m}
   \sum_{i=0}^a\sum_{j=0}^d(-1)^{i+j}\binom ai\binom dj
               (u+\Delta-(i+2j)U)_+^{m+2}.
\]
Integrate the positive-part square successively over intervals of
length $U$ and $2U$ to verify this identity. All three methods
bound the *same* expected area, so one may take the minimum.

## 5. Exact evaluation of the geometric bound

section9.cs enumerates the six bins with their
necessary sum restriction and merges the subset lists, encoding a
subset by $1024K_A+64n_A+\operatorname{mask}(A)$. There is no
carry from the last two fields into $K_A$. The suffix minima of
$(K_A+n_A)U-a_*$ give the exterior lower endpoints, and prefix and
suffix centre extrema give the chosen affine masks. The routine
I() uses the preceding exact expectation and rounds it upwards
to an integer. Area() returns **eight times** the exterior area:
it evaluates the inclusion-exclusion square at twice the maximizing
argument. The full-set term vanishes there. Accordingly take the
minimum of that value, four times each common-slack moment, and
eight times the geometric mean of the two least width moments.
A floating square root only supplies a candidate integer; a
checked integer square compares it with the exact product and raises
it as needed.

Write the result as $B_8$, the signed quantity in braces in (3)
as $t_0$, and the product of factorials of the three interval
multiplicities as $m_3$. With integer scale $10^{11}$ each interval
triple charges, rounded upward,
\[
   10^{11}\frac{V B_8\,t_0^2}{2l_1l_2l_3\,m_3}.
\]
Indeed two differential factors in (2) cancel two of the three
remaining powers of $V$, and the factor four from (3) combines
with the eighth of the area. In unwinding the first six bins,
divide each partial sum by the new bin index and the current
run length for repeated bins, rounding up after division. This
accounts exactly for the outer $1/k_i$ factors and the remaining
tie factorials up to the stated upward rounding. Only integer
ceilings are used in the displayed weight bound. Compilation uses
checked arithmetic in addition to arbitrary precision for the
positive-part moments. The last-column bounds in §1 are the results
of all twelve runs. They are cumulative bounds for $D>e$, not
claims to have measured the actual mass of each individual row.

## 6. Remaining actual condition

Recompute the two signed harmonic arrays, $X_e,Y_e,Z_e$, and the
failed-gate charge with these new weights. As in pin37 §4 each
absolute debit is at most
$\sqrt{(X_e+Z_e)Y_eP_{r,e}Q_{r,e}}$. The new directed ceilings are:

|$10^4e$|$10^{15} Z_e$|$10^{12}$ charge at 9|at 11|at 13|at 15 and up|
|---:|---:|---:|---:|---:|---:|
|217|14494344|8552481|7662966|1140062|536797|
|240|86896291|37339610|57715941|7361370|2244014|
|280|183484041|39039212|79817922|8126449|1846576|
|320|324513875|36855102|96270883|7896832|1328142|
|360|437190561|25972919|82734242|5341867|623463|
|400|549857656|17642961|66303829|3318712|252426|
|440|663903941|12139316|49905666|1902116|87537|
|480|760399379|9456047|45059780|1113313|28068|
|530|920752322|6624425|31286177|433215|4353|
|590|1184366483|4716677|16577437|90799|265|
|650|1238683945|2409154|2782631|7870|12|
|670|4979065345|17715928|33825989|40483|0|

The four gates cost at most $.000018358131961$ and the combined
absolute charge for $r\ge9$ at most $.000832132014$ before rounding
the entries. Thus
\[
   .0019374-.000018358131961-2(.000832132014)>.0002547778.
\]
With the **new trial**, a sufficient condition for $H_1\le168$ is
\[
 \boxed{\liminf_{w\to\infty}\limsup_{X\to\infty}
       \sum_{r\in\{3,5,7\}}\sum_e \mathcal D_{r,e}>-.00012738.}               \tag{1}
\]
Here $\mathcal D_{r,e}$ is exactly the actual signed expression in
pin37 §1 with the new vector and profiles. For the remaining three
layers the index is still the **least prime** row. No estimate is
asserted for (1). It concerns three infinite families, not three
finite computations. The deterministic ninth-layer volume enters
only after the short-square bilinear BV transfer. It is **not**
a substitute for the actual mixed progression estimate at any layer.

### Reproduction

Run in this directory from PowerShell 7 with a runtime supporting
UInt128 and Python 3.12:

~~~powershell
.\section9.ps1
py -3 -B section9.py
~~~

Compare the twelve **Q*1e11 ceiling** values from the first command
with the exact integer list Q9 in the second script. The second
script by itself checks the debit **conditional on those inputs**.
Both commands were run in preparing this draft. The Python replay
requires no third-party library; it imports pin37.py, strip37.py,
gated_check.py and trial37.py. Keep [section9.txt](section9.txt)
(SHA256 c6a9b2399c2e626c2b480efab7a0279a08bd6d5739576d8c9fcd9c562807f575).
As before, the optional numerical design is not part of verification.
Finite replays do not prove the analytic bridge or (1).
