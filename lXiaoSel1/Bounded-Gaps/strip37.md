# Six odd layers on disjoint high-radius strips: a conditional criterion for 168

**Paper candidate, not a proof that $H_1\le168$.** We change the trial,
the gates, and the outstanding estimate. The older terminal inequalities
are **not** assumed. Unlike [shell-debit.md](shell-debit.md), there is
no main-term subtraction in the new test. Every charged cross term is
between label families disjoint on the 36 retained coordinates.
The unpaid orders are $3,5,7,9,11,13$; these are six infinite arithmetic
families, not six finite cases.

The new proof uses the trial machinery of [trial37.md](trial37.md),
[long-clean.md](long-clean.md) for the smooth subtraction at unrestricted
squarefree moduli, [rough-core.md](rough-core.md) §§4–5 for deleting small
factors, [balanced.md](balanced.md) §§1–5 for the bilinear estimate and
[odd-cylinder.md](odd-cylinder.md) §§1,3,4 for the odd representative
and prime product bins. Previous reductions [gated37.md](gated37.md)
§§2,3,5 and [shell-debit.md](shell-debit.md) §4 give details of the
gating, contour of the argument, and tilted Selberg bound; changes
are specified below. In particular one does not take an intersection
of residual sets from incompatible weights.

## 1. New test

Take the same admissible diameter-168 tuple and fixed primorial wheel
$W$ at $w>176$, residue $b$, $L=\log X$, $K=L\varphi(W)/W$,
$M=(X/W)K^{37}$. Use trial37 (1), (4) with the following
replacements:
\[
 R=Y=.2885,\quad T=.24999,\quad N=32768,\quad h=R/N,\quad
 C=n_0=N-36,\qquad m_0=\lfloor T/h\rfloor-35 .
\]
Use [strip37.txt](strip37.txt) divided by $10^{13}$ for the radial
vector $F$, and the same cell midpoint formula for $g_j$ with this $N$.
Now $\nu$ is Lebesgue measure on all the coordinate cells: a label
$x<R$ already has all prime factors at most $X^R$. Thus
$b_j=\eta_j=h$ and $g_j^*=g_j$ exactly. There is no earlier $.13$
prime cap. Denote the uncut root by $U$, its squared integral by
$I$, and the uncut companion functions by $V_i$ as there.

On each label product $d$, root and companion independently, impose
all four tests
\[
 \sum_{\substack{p\mid d\\p\le X^\gamma}}\log_Xp\ge\theta,\qquad
 (\gamma,\theta)\in
 \{(.01,.032),(.002,.016),(.0006,.0055),(.00015,.0015)\}.                    \tag{1}
\]
Use the gated physical root $A_g$ and companions. As in gated37,
$H_i(t)=A^\sharp_{g,i}(t-h_i)$ uses the **constant** $1/(p-1)$
on the erased coordinate $i$ of the root, and
$J_i(t)=B_{g,i}(t-h_i)$ is the physical companion. The ordinary
nonnegative sieve weight remains $A_g^2$. For either physical sum
define the upper retained radius of a label by
\[
 \rho=h\left(36+\sum_{j\ne i}\lfloor\log_X d_j/h\rfloor\right).
\]
This **cell upper bound**, not just the size of the integer product,
is used to cut the labels.

For $r$ odd, choose squarefree $X<t\le2X$ with $r$ prime factors,
$P^+(t)<t^{.493}$, and no divisor in $[t^{.493},t^{.507}]$.
Write $\mathcal S_{r,e}$ for these integers with
$t^e<P^-(t)\le t^f$ using the following table:
 
| $e$ | $f$ | $B$ | $\alpha_{\min}$ needed below $B$ |
|---:|---:|---:|---:|
|.014|.016|.538|.492|
|.016|.020|.537|.490|
|.020|.024|.536|.488|
|.024|.034|.534|.483|
|.034|.044|.532|.478|
|.044|.050|.530|.475|
|.050|.500|.499996|ordinary bilinear BV|

Set $b_e=B-.000001$. In $H_{i,e}^+$ keep only labels with
$\rho>b_e-T$, in $J_{i,e}^+$ keep only those with $\rho>b_e-R$.
The superscript denotes a radius restriction, **not** a positive part.
In every row $b_e-T>T$. Define
\[
 w_o(t)=-\sum_{d\mid t,\ d<\sqrt t}\mu(d),\qquad
 \mathcal D_{r,e}=\frac K{MI\log(2X+176)}
  \sum_{i=1}^{37}\sum_{\substack{t\in\mathcal S_{r,e}\\t\equiv b+h_i\bmod W}}
     (\log t)w_o(t)H_{i,e}^+(t)J_{i,e}^+(t).
\]
The new sufficient condition is
\[
 \boxed{\displaystyle
 \liminf_{w\to\infty}\limsup_{X\to\infty}
 \sum_{r\in\{3,5,7,9,11,13\}}\sum_e\mathcal D_{r,e}>-.0002640 .}              \tag{2}
\]
It suffices to have the condition for one admissible residue $b$ per
wheel. The paper argument and directed arithmetic below establish the
reduction, **not (2)**.

## 2. Harmonic budget and real errors before strip selection

With these replacements trial37 (3) has the same expression but with
$A_j=G_j^2$, $Z=\sum_j A_j$, $P(z)=\sum A_jz^j/Z$ and
$C_s=\sum_jG_jF_{s+j}$, giving
\[
  \frac{37h}{Z}\,
  \frac{\sum_{s<m_0}[z^s]P^{36}C_s^2}
       {\sum_{s<n_0}[z^s]P^{37}F_s^2}
   >1.0008220497 .                                                           \tag{3}
\]
The same formula for any retained cell subset in place of $s<m_0$
gives the corresponding norm of $E_iU$ summed over $i$ and divided
by $I$. Here $E_i$ denotes integration in coordinate $i$.
Use nonnegative truncated convolutions at scale $10^{30}$, lower
numerators and upper denominators for (3), the opposite direction for
upper strip norms. The vector scale cancels; for the gate bound
normalize $F$ to maximum one. In gated37 §2 notation
$A>.00202,B_{\rm cell}<.0142,D>.0104$. Each gate is hereditary
under adding a coordinate. Thus by gated37 (5) and a union bound only
the lost companion-square masses are charged. The tilted Laplace
calculation of gated37 §3, now with $Y=R$ (using the full law on
$X^R$-smooth labels for the majorant), gives the following ceilings
at the same nodes $x_j=(j/256)^2$ through the indicated final node,
with one final interval to infinity:

|$\gamma$|$\kappa$|final $j$|moment|debit|
|---:|---:|---:|---:|---:|
|.01|560|450|.000792662190481|.000050988785918|
|.002|1200|896|.000736830019176|.000013225791055|
|.0006|3600|896|.000630741882902|.000000089420126|
|.00015|12000|896|.000660928129323|.000000079542196|

Total loss is at most $.000064383539295$.
As in gated37 §5 the normalized ordinary mass is at most
$1+O(1/w)+o_w(1)$, using CRT with support $X^{.577}$.
The companion-square prime term is within BV since $2T=.49998$.
The mixed contribution before cutting into strips has selected moduli
$l=Wq\le WX^{R+T}\le X^{.53850}$ at fixed $w$ for sufficiently
large $X$. The divisor-power coefficient bound of trial37 §4, the
primitive-colour averaging in §5, and all boundary and prime-power
replacements remain valid. Use
\[
 F_o(t)=\Lambda(t)-(\log t)\sum_{md=t}\mu(m)c(\log_X(d/m))
\]
with $c(x)+c(-x)=1$ and smooth transition from $-.001$ to $.001$.
The two bounds of long-clean.md (discrepancy and coprime mean)
replace the mixed $\Lambda$ discrepancy by $F_o$ tested against
\[
 1_{t\equiv b+h_i\bmod W}H_i(t)J_i(t)
 -\mathbb E_i[H_i J_i]/\varphi(W)
\]
as in gated37 §5 step 1. Here $\mathbb E_i$ uses independent
$t\bmod p$ uniform on the nonzero classes for $w<p\le X^Y$.
In particular no assertion of level $.53850$ for $\Lambda$ is used.

As in gated37 §5 step 2, at fixed $0<\eta_0<.014$ remove
$P^-(t)\le X^{\eta_0}$ with normalized error
$O(\sqrt{\eta_0})+o_w(1)$, then drop repetitions. In the proof of
rough-core §§4–5 take the divisibility bits through $X^Y$ instead of
$X^{.13}$; only the constant in the Mertens product changes. The
sieving primes remain below $X^Y$, and floor costs there have exponent
at most $.577+3(.08)<1$. The gates only delete labels in the local
absolute majorant. Reinstating coprime centres on the remaining set,
when needed for a progression estimate, costs negligibly as every
common prime now exceeds $X^{\eta_0}$; the elementary coefficient and
divisor bounds sum the extra $X^{-\eta_0}$ gain.

## 3. Moving the paid modulus threshold with the smallest factor

Let $s=\log_X l$ and $S=.53850$. The selected mass in nonwheel primes
through $X^\gamma$ is at least $s-S+2\theta$ by (1): the product of
larger nonwheel primes divides the union of label supports, even
with double participation. For $.49999<s\le S$ and a proposed
short-side exponent $\alpha$ between $.475$ and $.5$, aim for a private
divisor of exponent at least $v_0=s-\alpha+.000035$. The mass through
$X^{.01}$ is sufficient because $S-.064+.000035<.475$.

Descend the four cutoffs from largest to smallest. At each tier, take
only the shortest prefix of the current range of primes that would
reach $v_0$ together with the accumulated mass and **all** smaller
available primes. If the actual prefix already reaches $v_0$ stop;
otherwise continue at the next tier. At the last tier take the first
crossing. The chosen exponent $v$ lies between $v_0$ and $v_0+d(s)$,
where we may take:

|range of $s$| $d(s)$ |
|---|---:|
|$(.49999,.5165)$|.010|
|$[.5165,.5295)$|.002|
|$[.5295,.5361)$|.0006|
|$[.5361,S]$|.00015|

Indeed whenever the available finer mass is at least the maximum
single current exponent, this tier cannot cause a positive overshoot.
The corresponding three lower bounds on $s$ are exactly
$S-.032+.01,\ S-.011+.002,\ S-.003+.0006$. The shared exponent is
at most $\alpha-.000035$ and the Poisson length exponent at least
$2s-1+.000035>.000015$. One checks
\[
 2.5s+3.5v+\alpha\le6s-2.5\alpha+3.5(.000035+d(s))<2                         \tag{4}
\]
for **all** $s\le S$ with $\alpha\ge.493$, and also for $s\le B$
with the corresponding $\alpha_{\min}$ in each of the first six
rows of §1. Check the upper end of each range, allowing equality
in the upper endpoint of $s$; strip37.py does these rational tests.
For $s\le.5001$ the upper bound in (4) is below 1.91, so an extra
$O(X^{.00001+o(1)})$ in completion for the intermediate range of
balanced.md is harmless as in gated37 §4. The other strict conditions
there are unchanged. Use the same log-small reallocations, or
ordinary bilinear BV below $s=.49999$.

Consequently a subset of the prime factors with product exponent in
$[.493,.5]$ relative to $t$ suffices on all mixed moduli. This deletes
the discrepancy for all integers having some divisor in
$[t^{.493},t^{.507}]$, complementing if needed. The detailed
justification uses the prime product bins in gated37 §5 step 3:
after fixing $\eta_0$ there are boundedly many primes. Partition
log scales into intervals of mesh $L^{-B'}$, freeze the smooth
cutoff and choose the subset by the bins. Boundaries of the specified
cuts and any of the table cuts cost
$O_{\eta_0}(XL^{-B'}+X^{.53})$ in ordinary count by fixing the
complementary product or factor and counting the other in its short
interval (for cuts far from $1/2$, fix the smaller-scale product).
These are negligible by the divisor moments as there, taking $B'$
sufficiently large. The factors in each group have independent prime
intervals; the shorter group has SW including the coprime insertions
by fixing all but one prime. Duplicate factors may be restored in
these auxiliary products with negligible error. Thus the modulus
estimate applies to the centred errors, including after any **label**
cut in §1. Gating or selecting labels is not the same as imposing
a modulus-dependent cut on the prime variables.

Away from the forbidden interval $F_o$ vanishes on primes and even
squarefree products, and on odd products with a prime $>t^{.507}$
or a prime $\le t^{.014}$, by complementary pairing and toggling
as in gated37 §5 step 4. On the remaining integers $F_o=(\log t)w_o$.
This leaves exactly the sets in §1 for odd $3\le r\le71$.
The surviving expression is independent of $\eta_0$; take the limit
in $X$ first and let $\eta_0$ decrease to zero.

For a row $(e,f,B)$ with $f\le.050$ and $w_o(t)\ne0$, toggling
the smallest prime $p$ must carry some $d\mid t/p$ from below
$\sqrt t$ to above it. Thus one of $d,dp$ is within $f/2$ of $1/2$
in $\log_t$ scale. Complement it if necessary to obtain a short
side of exponent at least $(1-f)/2$. This is exactly the table
threshold. Therefore a product of physical label sums with all its
moduli at most $X^B$ has negligible **centred** error on this
weighted set, using (4) and the same prime-bin argument. In the
last row every selected prime product has a prime supplying an SW
side of exponent at least $.05$, and bilinear BV suffices up to
$X^{.499996}$.

## 4. Why the separate centre disappears

Write $H_i^- = H_i-H_{i,e}^+$ and $J_i^- = J_i-J_{i,e}^+$ for
this row. The two terms $H_i^- J_i$ and $H_{i,e}^+J_i^-$ in
$H_iJ_i-H_{i,e}^+J_{i,e}^+$ have nonwheel modulus at most
$X^{b_e}$, since the erased coordinate is constant.
For sufficiently large $X$, $W\le X^{.000001}$. Their centred
errors are paid by §3. For the remaining product the first-order
primitive contraction matches the retained labels exactly and
integrates the erased label as in gated37 (4). Such a match is
impossible: one radius is $>b_e-T>T$ and the other is at most $T$.
Therefore
\[
 |\mathbb E_i[H_{i,e}^+J_{i,e}^+]|\ll K^{37}/w .
\]
This gives only $O(1/w)$ after normalization since $|w_o|$ is bounded
on this fixed finite list and each set has cardinality $O(X/L)$,
for example by the last-prime count in §6. It says nothing about
the sign on actual shifted integers. We now have the original model
credit (3), minus the §2 gate debit, **plus twice**
$\sum_{3\le r\le71,\ r\ {\rm odd}}\sum_e\mathcal D_{r,e}$ and
$O(1/w)+o_w(1)$ as a normalized lower bound, as in the final
minorant argument of gated37 §5.

## 5. Asymmetric pricing: the long square

Define $X_e$ to be the ratio in (3) with numerator over all
$s<n_0$ satisfying $(s+36)h>b_e-T$, and $Y_e$ the analogous one
with $s<m_0$, $(s+36)h>b_e-R$. Thus the primitive model of the
gated $H_{i,e}^+$ square divided by $K^{38}$ is at most
$IX_e/37+O(1/w)+o_w(1)$ by shell-debit §3. The companion square
divided by $K^{36}$ has the analogous bound with $Y_e$. We drop
the gates only on nonnegative first-order main terms.

Apply Cauchy to $\mathcal D_{r,e}$, putting the **whole** $w_o(t)^2$
on the $J_{i,e}^+$ side and bounding $\log t/\log(2X+176)$ by 1.
The first squared factor in the normalized comparison is
\[
 \frac{\displaystyle\sum_i\sum_{t\in\mathcal S_{r,e},\
    t\equiv b+h_i\bmod W}(H_{i,e}^+(t))^2}{(X/W)K^{37} I}
 \ \le\ X_e\,P_{r,e}+O(1/w)+o_w(1).                                         \tag{5}
\]
Use $A_0=.405$, $\sigma=.0089$, $j=\lceil A_0 r\rceil-1$,
$V_z(e,B')=\int_e^{B'}e^{-zv}dv/v$, and
\[
 P_{r,e}=\min_{z\in\{4,8,\ldots,60\}}
   \frac{e^{zA_0-1}V_z(e,A_0)^j}
        {\sigma\binom rj(A_0-j/r)zj!}.
\]
In this formula and below $e$ in the exponent base is Euler's number,
not the lower bin endpoint. To check (5), insert all $j$-prime
marks $d\mid t$ of weight $(A_0-\log_Xd)_+$ as in shell-debit §5.
Their sum is at least $\binom rj(A_0-j/r-O(1/L))$. For each mark use
the **single-square** tilted Selberg bound in shell-debit §4:
the bit cutoff is now $X^R$, the underlying primitive-square bound is
the one just given, and $R_s=X^\sigma$ is less than $X^e$.
The selected square modulus at most $X^{2R}$ gives CRT error exponent
$2R+A_0+2\sigma=.9998<1$ after summing all marks. The main bound per
mark before multiplying by its weight is
\[
 \frac X{Wd}\frac{K^{37}}{\sigma}
    \left(IX_e/37+O(1/w)+o_w(1)\right).
\]
In particular no unspecified multiplicative sieve constant is used.
Summing the marks by $(A_0-u)_+\le\exp(z(A_0-u)-1)/z$ gives (5);
there is no antichain factor on this side.

## 6. The short square and its signed-subset moment

The second factor squared satisfies
\[
 \frac{\displaystyle\sum_i\sum_{t\in\mathcal S_{r,e},\
  t\equiv b+h_i\bmod W}w_o(t)^2(J_{i,e}^+(t))^2}{(X/W)K^{35}I}
 \ \le\ Y_e\, Q_{r,e}+O(1/w)+o_w(1),                                        \tag{6}
\]
where $Q_{r,e}$ bounds $\limsup_X (L/X)\sum_{t\in\mathcal S_{r,e}}w_o(t)^2$.
Indeed the moduli on the left are at most $WX^{2T}$, within **bilinear**
BV for the products of primes in this set. Use the bin argument of
§3 with one prime singled out, noting $w_o^2$ is fixed by the subset
comparisons; all factors exceed $X^{.014}$. Coprime centres can again
be dropped in favour of a common total, since any shared prime exceeds
$X^{.014}$. The resulting mean is the primitive companion-square
bound times $\sum_t w_o(t)^2/\varphi(W)$, with the required
normalization by $KW=L\varphi(W)$. The product of the two denominators
in (5) and (6) is exactly $(MI/K)^2$.

Here is a finite way to bound the ordinary moment without pricing every
ordering by the largest possible $|w_o|$. Write $q=r-1$. Sum over all
ordered distinct primes $p_1,\ldots,p_r$ of a product $t$, singling out
$p_r$ and giving it weight $\log p_r$. This counts $\log t$ after
division by $q!$. Put $d=p_1\cdots p_q$; necessarily
$d\le2X^{1-e}$. For a fixed such $d$, the upper bound for the last
prime sum in $(X/d,2X/d]$ is $(1+o(1))X/d$ by PNT, uniformly as
$X/d\ge X^e/2$. Consequently we may use the first $q$ harmonic
prime factors with multiplier $1/q!$. The same argument without
$w_o^2$ bounds the unweighted counts by $O(X/L)$.

For $r\in\{15,17\}$ (also diagnostically 13) put $m_*=1200$,
$k_j=\lfloor m_*\log_Xp_j\rfloor$ for $1\le j\le q$, and
$B_*=600-q/2$. For all surviving true products
\[
  w_o(t)=-2\sum_{A\subseteq[1,q]}(-1)^{|A|}
       1_{\sum_{j\in A}k_j\le B_*} .                                         \tag{7}
\]
In fact pairing with the complement in all $r$ factors, which flips
the Möbius sign, reduces $w_o$ to minus twice the alternating sum
over subsets *not* using $p_r$: the total alternating sum on the
$q$ factors is zero. The gap about $1/2$ makes the floor comparison
exact, since $q/2\le8<.007m_*$ and $\log_Xt=1+O(1/L)$.
In particular the right side is known before summing the last prime.
The bins obey $\lfloor m_* e\rfloor\le k_j<600$ for large $X$.

Fix $z>0$. Insert $\exp(z(1-e+o(1)-\sum_{j=1}^q\log_X p_j))\ge1$
using $d\le2X^{1-e}$. Then extend to the full Cartesian product of
bins and allow repetitions, using the square of (7) as a **nonnegative**
weight even outside the original support. The tilted harmonic mass
of one bin has limsup at most
$\exp(-zk/m_*)\log(1+1/k)\le\exp(-zk/m_*)/k$ by Mertens.
Choose integers $a_k$ majorizing $10^{11}$ times this last bound,
zero outside the listed bins. It follows that we may take
\[
 Q_{r,e}=\frac{4\exp(z(1-e))}{q!\,(10^{11})^q}
 \sum_{k_1,\ldots,k_q}\prod_j a_{k_j}
     \left(\sum_{A\subseteq[1,q]}(-1)^{|A|}
           1_{\sum_{j\in A}k_j\le B_*}\right)^2 .                             \tag{8}
\]
The bin majorization is applied to the square **before** any expansion;
rounding upward individual signed summands would be invalid.

To reproduce (8), write $P_v(i)=[x^i](\sum_k a_kx^k)^v$,
$C_v(i)=\sum_{l\le B_*-i}P_v(l)$ and $T_*=\sum_k a_k$.
For an ordered pair of subsets let $k,l,m,n$ be the cardinalities
in their intersection, first only, second only, and outside. Then the
integer sum in (8) equals
\[
 \sum_{i=0}^{B_*}\sum_{k+l+m+n=q}
 \binom q{k,l,m,n}(-1)^{l+m} P_k(i) C_l(i) C_m(i) T_*^n .
\]
Here $P_0(i)=1_{i=0}$. This is the routine jmoment() in strip37.py,
using exact signed integer additions and products. For $r=15,17$ start
$z=7,9$ respectively and add 2 if $e\ge .024$, another 5 if $e\ge .034$,
and another 4 if $e\ge .044$.

For odd $r\ge19$ it suffices to use the antichain bound
$|w_o|\le\binom q{q/2}$ of shell-debit §5 in the same last-prime
calculation, with no lattice required:
\[
 Q_{r,e}=\min_{z\in\{4,8,\ldots,48\}}
 \frac{\binom q{q/2}^2}{q!}\exp(z(1-e)) V_z(e,.5)^q .
\]
There is no term when $re\ge1$ by strict roughness.

## 7. Total charge and replay

From (5) and (6),
$\limsup_w\limsup_X|\mathcal D_{r,e}|\le
\sqrt{X_eY_eP_{r,e}Q_{r,e}}$. The script gives the following ceilings,
all in units of $10^{-12}$:

| $e$ | $r=15$ | $r=17$ | all $r\ge19$ |
|---:|---:|---:|---:|
|.014|8065172|520933|2767014|
|.016|32648862|1848791|7276525|
|.020|25951060|1194111|2152720|
|.024|27159745|1049465|679639|
|.034|3013877|62988|2492|
|.044|156279|1572|1|
|.050|181559|1211|1|

Summing **before** rounding the table gives a charge at most
$.000114734007$; this upper bound is used **twice**. By (3) and §2
the remaining surplus over one exceeds $.000528198148$ using the
unrounded bounds (or $.00052819$ just with the printed ceilings).
Thus (2) would leave a strictly positive comparison for arbitrarily
large $X$ at a sufficiently large fixed wheel. As the ordinary
weight is nonnegative, two shifts must be prime, giving the
conditional gap conclusion.

Run in this directory, assertion mode, Python 3.12 standard library:

~~~powershell
py -3 -B strip37.py
~~~

Only [strip37.txt](strip37.txt) with SHA256
024a72949cf9b573aac749a2874d9f324f2b0a77106eb5c901eb4e18b8ee28a0
is used for this trial. The script imports trial37.py's carry-free
integer convolution and gated_check.py's directed series, not the
older vector or floating design. The powers in (3) are truncated
after **each** product. A one-shot short cyclic transform would alias
the long tail and is invalid for the erasure costs. For the
harmonic integrals use the log-ratio series of shell-debit §6 with
260 terms and the same geometric tail bound. All exponential calls
use gated_check.py's error margins for nonpositive exponentials on
$[0,25]$ in absolute argument, squaring a reciprocal bound for the
positive exponentials above. Square roots of nonnegative rationals
are rounded up by integer square root at scale $10^{23}$.

No numerical script checks the asymptotic inequalities or supplies
the missing real signed covariance in (2). Nonmatching labels make
the primitive-model contraction small, **not** the actual prime or
almost-prime sum. This is why (2) remains a separate research target.
