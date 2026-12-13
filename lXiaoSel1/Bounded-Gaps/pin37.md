# Pinning the minimum and smoothing a forbidden cut: toward four odd layers

*Internal paper reduction. No claim of an unconditional 168, of formal
verification, or of priority.* The attempt here replaces the actual
weights and remaining test of [pair37.md](pair37.md); it does not
combine bounds from incompatible trials.

## 1. Data and exact scope

Keep the diameter-168 tuple, wheel, credit, square, local bits, erasure,
centre, bins of prime products and signed normalization of
[strip37.md](strip37.md) §1. Use both profiles of pair37 and the same
integer midpoint and correlation definitions, with the changes
\[
 R=Y=.287,\quad T=.24999,\quad N=32768,\quad h=R/N,\quad
 n=32732,\quad m=28507,\quad\eta=.0217.
\]
Use the two rows in [pin37.txt](pin37.txt) for $F$. The first
$(\gamma,\theta)$ gate becomes $(.013,.0355)$; leave the next three
as in strip37 (1). Test each gate on each whole label product as
before. For $e<\log_t P^-(t)\le f$ use the following rows. The last
column supplies $z$ for the $r=11$ short square. $A$ governs the
$r=11$ long square; an asterisk selects the undistinguished version.

|$e$|$f$|$B$|$A$|$z$|
|---:|---:|---:|---:|---:|
|.0217|.024|.536550|.423|3|
|.024|.028|.535720|.422|3|
|.028|.032|.534890|.418|4|
|.032|.036|.533790|.413|4|
|.036|.040|.532960|.408|5|
|.040|.044|.532120|.401|6|
|.044|.048|.531290|.396|7|
|.048|.053|.530250|.391|8|
|.053|.059|.529000|.398*|10|
|.059|.065|.526930|.392*|15|
|.065|.067|.526520|.375|18|
|.067|.500|.499996|.386*|18|

Now put $\alpha_*=(1-\eta)/2=.48915$. In $\mathcal S_{r,e}$
use $P^+(t)<t^{\alpha_*}$ and **no** divisor in
$[t^{\alpha_*},t^{1-\alpha_*}]$, with $r$ distinct actual primes.
Keep $b_e=B-.000001$, and $\rho>b_e-T$ on $H_{i,e}^+$ and
$\rho>b_e-R$ on $J_{i,e}^+$, using the 36-dimensional **cell upper**
radius. Keep $w_o=-\sum_{a\mid t,\,a<\sqrt t}\mu(a)$, and use
\[
 \mathcal D_{r,e}=
 \frac{K}{MI\log(2X+176)}
 \sum_i\sum_{\substack{t\in\mathcal S_{r,e}\\t\equiv b+h_i\bmod W}}
     (\log t)\,w_o(t)\,H_{i,e}^+(t)J_{i,e}^+(t),\qquad
 M=(X/W)K^{37}.
\]
The two actual factors are signed. A small primitive centre alone
does **not** bound this sum.

Pair37 §§1–3 apply to the new harmonic data. For the first gate use
$\kappa=480$ with $\tau_0=0,\tau_1=30$ and 896 for the last node;
for the other three use the unchanged parameters. For all four, when
$s\gamma\ge10$, the Laplace upper bound may simply be replaced by
$1.0001/(s+\kappa)$. Indeed $L_0(s)\le1/s$ and subtracting the
integrals of $(1-e^{-v})/v$ gives
\[
 L_\kappa(s)\le\frac1{s+\kappa}
  \exp\left(\int_{s\gamma}^{(s+\kappa)\gamma}e^{-v}\frac{dv}v\right)
   \le \frac{\exp(e^{-10}/10)}{s+\kappa}.
\]
Here $e^{10}>2^{10}$ and $e^x\le1/(1-x)$ for $0<x<1$ suffice.
This keeps the series arguments small; the bound is pointwise at
the left endpoint of each integration interval. The uncut score
lower bound in the new data is $1.001485845210$.

For the analytic reduction use strip37 §§2–4 *with these replacements*.
In particular $S=.537$ is an upper bound on $s=\log_X(Wq)$ for
selected moduli. The descending greedy divisor selection now has
overshoots $.013,.002,.0006,.00015$ in order, at breakpoints
$.518,.528,.5346$ obtained by $S-2\theta_{\rm next}+\gamma$.
All the statements in strip37 (4) hold with $(f,B)=(\eta,S)$
and with the first eleven rows. In detail, use $\alpha=(1-f)/2$,
$S-2(.0355)+.000035\le\alpha$, and for overshoot $d$
\[
  6s-2.5\alpha+3.5(.000035+d)<2 .
\]
Check the largest $s\le B$ of each range which occurs. For
$s\le.5001$ the bound is below $1.91$, covering the intermediate
completion cost. The final row is ordinary bilinear BV with fixed
strict slack. Thus all near-half products are removed. Toggling the
least prime of a surviving nonzero $w_o$ forces $P^-(t)>t^\eta$
and, on each row except the last, a divisor with short exponent at
least $(1-f)/2$. In particular $r\eta<1$, so $r\le45$ when odd.
One still has $b_e-T>T$, excluding primitive retained matches.
As usual the small-factor deletion precedes the fixed-power product
bins; it does not replace the full-product discrepancy theorem.

## 2. Long square: select the least prime, then vary the sieve depth

Use (5) of strip37 with $X_e+Z_e$ as in pair37, and modify its
factor $P_{11,e}$. Set $r=11,\ j=4$. On a row without an asterisk,
mark the **actual smallest** prime of $t$ and an arbitrary unordered
set of $j-1$ of its other primes. Write $d$ for their product and
$u=\log_Xd$. The average of $u$ over these choices is
\[
  \log_Xt\left(x+\frac{j-1}{r-1}(1-x)\right)
   \le \bar u+O(1/L),\qquad x=\log_t P^-(t),\quad
   \bar u=f+\frac{j-1}{r-1}(1-f).
\]
Thus $\sum(A-u)_+\ge\binom{r-1}{j-1}(A-\bar u-O(1/L))$.
Only **after** this inequality, on the upper side, forget
minimality and the identity of the other primes. Distinguish a slot
with $e<\log_t p\le f$ and allow all other marked primes above $t^e$.
Divide the ordered sum by $(j-1)!$, not $j!$. For the starred rows
use all unordered $j$-subsets as in strip37, with $\bar u=j/r$,
no distinguished slot and denominator $\binom rj j!$. Write $C$ for
the combined denominator, respectively $\binom{r-1}{j-1}(j-1)!$
or $\binom rj j!$.

Take $D'=5000$, $k_p=\lfloor D'\log_Xp\rfloor$ and $i=\sum_{p\mid d}k_p$.
On marks with $i<D'A$, set
\[
 \sigma_i=\min\left(e-.00001,\frac{1-2R-(i+j)/D'-.00001}{2}\right).
\]
This lies strictly in $(0,e)$ and $2R+(i+j)/D'+2\sigma_i<1$;
the script checks $2R+A+j/D'+.00001<1$ also. Apply the actual tilted
Selberg comparison in [shell-debit.md](shell-debit.md) §4 separately
for each of these finitely many $i$, with sieve depth $X^{\sigma_i}$.
The support is disjoint from the marks, even on the lower boundary.
Overlapping indicators in the other shifts are accounted for there.
The CRT floor error after summing all such marks costs at most
$X^{2R+(i+j)/D'+2\sigma_i+o(1)}$; its power saving is uniform.
Multiplicity from the distinguished slot is bounded. The remaining
cost per marked product in the normalized single square is
$(X_e+Z_e+O(1/w)+o_w(1))/(\sigma_i d)$.

Put $a_k=10^{-12}\lceil10^{12}/k\rceil$ for
$\lfloor D'e\rfloor\le k<\lceil D'A\rceil$, zero otherwise.
Put $a'_k=a_k1_{k<D'f}$ on the distinguished rows, $a'_k=a_k$
on starred rows. A prime in a bin has total harmonic mass at most
$\log(1+1/k)+o(1)\le a_k+o(1)$. The endpoint $k=D'f$ excluded
in a distinguished slot can only arise from
$X^f\le p\le(2X)^f$; its harmonic mass is $o(1)$, so it contributes
$o_w(1)$ by precisely the same summed sieve estimate, including floor
errors. The other factors have bounded harmonic mass. Therefore we may
take, with $a(z)=\sum_k a_kz^k$ and $a'(z)=\sum_k a'_kz^k$ (not a derivative),
\[
 P_{11,e}=
  \frac1{C(A-\bar u)}
   \sum_{i<D'A}\frac{A-i/D'}{\sigma_i}
           [z^i]\{a'(z)a(z)^{j-1}\}.
\]
The program uses carry-free integer products after removing the common
denominators. For $r\ge13$ simply retain $P_{r,e}$ from strip37 (5):
$\sigma=.0089<e$ and $2R+.405+2\sigma<1$.

## 3. Short square: smooth exactly, then subtract a subcube

As in strip37 §6 bilinear BV pays the transfer to the ordinary
unweighted $w_o^2$ moment, since $2T=.49998$ and all prime factors
are above $X^\eta$. For $r=11,13,15,17$ set $q=r-1,\ M_*=2000$.
Put $k_a=\lfloor M_*\log_Xp_a\rfloor$ for the first $q$ primes,
singling out the last prime by its logarithm. Put
\[
  l_0=979,\qquad l_1=1021-q,\qquad
  U(v)=\frac{\#\{l_0\le h'<l_1:v\le h'\}}{l_1-l_0}.
\]
For every actual surviving product
\[
 w_o(t)=-2\sum_{A\subseteq[1,q]}(-1)^{|A|}
           U\left(\sum_{i\in A} k_i\right).
\]
Indeed complementing in all $r$ positions gives the factor $-2$
as in strip37 (7). A subset not using the last position has floor
sum at most $978.3+o(1)$ or greater than $1021.7-q$ by the forbidden
interval. The ramp is exactly $1$ or $0$, respectively. Values
strictly between $0$ and $1$ are only used on the enlarged Cartesian
set. This reduces the moment without asserting that the original
arithmetic can be smoothed across any actual subset. The formula
still does not depend on the omitted prime.

Let $z$ be the table value plus $r-11$ (capped at 26). Use
$D_*=10^{12}$, and $a_k$ here for a **different integer** array,
the upward rounded value of
\[
 D_* e^{-zk/M_*}
 \left(\frac1k-\frac1{2k^2}+\frac1{3k^3}\right)
\]
with the series upper endpoint used for the exponential. This
majorizes the tilted bin mass in units of $D_*^{-1}$ by the
alternating series for $\log(1+1/k)$. For integer $b'$ set
\[
 V(b')=\frac4{q!D_*^q}
 \sum_{b'\le k_1,\ldots,k_q<1000}\prod_j a_{k_j}
 \left(\sum_{A\subseteq[1,q]}(-1)^{|A|}
           U\left(\sum_{j\in A}k_j\right)\right)^2 .
\]
Take $v=V(\lfloor M_*e\rfloor)$ and $v'=V(\lfloor M_*f\rfloor+1)$.
For $rf<1$ we may take
\[
 Q_{r,e}=e^{z(1-e)}\min\left(v,\frac{v-v'}{1-f}\right);
\]
for $rf\ge1$ use $e^{z(1-e)}v$ alone.

To prove the second choice, for each actual $t$ retain **only**
designations of the last prime for which some first prime has
$\log_t p\le f$. At most one designation can fail since there is
at least one such prime. When there is a failure the omitted logarithm
is at most $f\log t$, so we still count at least $(1-f)\log t$
after dividing by $q!$. The retained first primes must have some
$k_j\le\lfloor M_*f\rfloor$ for all sufficiently large $X$, since
$\log_Xt=1+O(1/L)$. Carry out the usual last-prime PNT upper bound
uniformly for product of first primes $\le 2X^{1-e}$. Insert the
tilt and enlarge the first-prime bins, allowing repetitions but
retaining the stated necessary condition. The entire integrand
before expansion is **nonnegative**, so replacing each bin by its
upper mass is valid. Now and only now can we subtract the excluded
subcube. Crucially, both evaluations use *identical* $a_k$ and
the same exterior $e^{z(1-e)}$. No independent upper bound is
subtracted from another estimate.

For an exact evaluation of $V$, take the four-group identity in
strip37 §6 with $B_*=l_1$, but for $P_v(i)$ replace its prefix
array $C_v(i)$ by
\[
 \sum_{l_0\le h'<l_1}\sum_{s\le h'-i}P_v(s)
\]
and divide the resulting moment by $(l_1-l_0)^2$. This array is a
difference of two second-prefix sums. The total outside mass uses
the **whole** one-prime bin range, not the truncated prefix.
All signed additions are integer additions before division.
For $r\ge19$ retain the cruder antichain $Q_{r,e}$ of strip37 §6.

## 4. What this reduces and what remains

With $X_e,Y_e,Z_e$ of pair37 on the new data, Cauchy charges at most
$\sqrt{(X_e+Z_e)Y_eP_{r,e}Q_{r,e}}$ per layer and row. The replay
pin37.py gives the following directed ceilings:

|$e$|$10^{15}Z_e$|$10^{12}$ charge at 11|at 13|at 15 and above|
|---:|---:|---:|---:|---:|
|.0217|40416676|7773476|3773308|544538|
|.024|238942141|58041897|19888422|2256687|
|.028|482642285|80165199|23224971|1854610|
|.032|837747607|96657361|22805007|1333474|
|.036|1080339912|83052671|15568798|625863|
|.040|1339507017|66552808|9422005|253374|
|.044|1586895704|50087397|5175356|87856|
|.048|1834998714|45215848|2886471|28165|
|.053|2151512011|31386592|1078608|4367|
|.059|2589185247|16622638|215372|265|
|.065|2651309205|2789925|19043|12|
|.067|6305821294|33798875|106916|0|

The gate charge is at most $.000029850877123$ and the absolute
charge at $r\ge11$ is at most $.000683298159$ before rounding the
individual entries. Thus
\[
 .0014858-.000029850877123-2(.000683298159)>.0000893528 .
\]
A sufficient **open condition** for $H_1\le168$ is therefore
\[
  \boxed{\liminf_{w\to\infty}\limsup_{X\to\infty}
    \sum_{r\in\{3,5,7,9\}}\sum_e\mathcal D_{r,e}>-.00004467.}                  \tag{1}
\]
The strict inequality more than pays the remaining doubled debit
in the positive prime comparison. These are **four infinite families
of actual integers**, not four finite computations. The tolerated
negative covariance is smaller than in pair37; the new test is not
a verbatim consequence or a logical strengthening of the old one.

Run Python 3.12 with assertions enabled in this directory:

~~~powershell
py -3 -B pin37.py
~~~

The directed part uses only the standard library, local modules
strip37.py, trial37.py, gated_check.py, and the vector pin37.txt
(SHA256 8db9fb83a63b3e05d70a591cc5d3ff9ef12d8a5af99cab54211fca36b0da84df).
The optional floating design is not used for verification. The
scripts certify finite inequalities and arithmetic only, not the
analytic estimates, their chain of application, or (1).
