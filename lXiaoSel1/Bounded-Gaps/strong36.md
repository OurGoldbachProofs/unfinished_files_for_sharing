# A three-layer short sum for the 36-shift trial

**Internal paper result, conditional on the specified analytic inputs.
No upper bound of 162 is claimed.** The remaining inequality concerns
the true primes and is open. This changes the short/long decomposition,
not the underlying root. For the tuple, root, normalization and limiting
conventions use [grade036](grade036.md). H denotes the pinned
[Song–Yue preprint](audit168.md), with raw TeX lines.

## 1. The new split

Take $A=.0355$, $Y=.0985$, $g=.000010$, and $h=.296/8192$ as physical
units. On a retained root of 35 slots let $t$ be its total physical
size, $i=\lceil t/h\rceil$, $F(p)$ the sum of fragments strictly
below $p$ including residual mass, and $U(A)$ that strictly above $A$.
Use $F(p)$ only as the prefix function here. As in H30:45–47, H40:4031
write $T$ for
\[
 2F(p)\ge 3p-g\qquad(g<p\le A).
\]
Define the new short part $S$ of the **exact marginal**, in three
disjoint pieces; $L$ is everything else in the exact marginal.

|piece|physical degree $i$|extra tests|
|:--|:--|:--|
|I|$\le6918$|none|
|II|$6918<i\le7163$|$T$ and $U(A)\le.1737$|
|III|$7163<i\le7264$|$T$ and $U(A)\le.14995$|

All retained fragments are physically at most $Y$ by the grade-zero
cell rule. The tests refer to the actual lengths, not their cell
ceilings. Use a recording threshold in physical units below $10^{-6}$.
Then $T$ is checked at $A$ and the finitely many jumps in $(g,A]$
(and by taking limits at endpoints). All new boundary sets are null
by the fragment density. An unrecorded total is included in $F(p)$;
it must not be silently dropped.

## 2. Distribution for the actual short Gram

We take H10:44–68 as analytic inputs (dense-divisor criterion,
prime distribution in coherent classes and sampled pairing, including
the cited upstream dependencies). We verify the following **new
compatibilities** directly, not by applying the conclusion of H for a
37-coordinate trial. In particular group numbering and restrictions of
H30:49–58 are not being asserted for our pieces.

For retained roots before imposing compatibility, a modulus is the
least common multiple of two sets of selected primes times the wheel.
If the modulus exponent is $v$ and the cap on the two sizes is $B$,
the loss of mass including missing factors and shared repetitions is at
most $B-v+o(1)$. The wheel costs only $o(1)$. For a surviving prime write
$p$ for its **physical exponent**. Use the following triples:
\[
\begin{array}{c|c|c|c}
\text{pieces}&r&B&d\\ \hline
\mathrm{I}\text{ against II or III}&1&.51244&.01066\\
\mathrm{II}\text{ against II or III}&2&.52130&.00019\\
\mathrm{III}\text{ against III}&3&.52494&.000010
\end{array}
\]
The exact extreme cap sums are $.512435546875,.5212880859375,.5249375$.
Piece I with itself is classical since $2(6918h)<.49999$.

For a single extra-tested leg with cutoff $\beta$ and $p>A$, the
mass at least $p$ plus $rp/2$ is bounded by
\[
 \max\{(1+r/4)\beta,(1+r/2)Y\}.
\]
Indeed if at least two fragments remain then $p\le\beta/2$; otherwise
the bound follows from $p\le Y$. This holds also for a pivot coming
from the other leg. Thus on the order-two and order-three pairs the
combined mass at least $p$ plus $rp$ is at most $B$ by
$3(.1737)<.52130$, $4Y<.52130$ and
$(7/2)(.14995)<.52494$, $5Y<.52494$, respectively. For $g<p\le A$
the two $T$ tests suffice instead. In either case the surviving mass
below $p$ is at least $rp-d-(B-v)-o(1)$ whenever $p>d$.

For the first row the **extended leg alone** has upper mass plus
$p$ at most $\max(1.5\beta,2Y)\le.26055$ above $A$. Its total is
greater than $6918h=.249966796875$, so the loss in the order-one
test is less than $.01066$; through $A$ use its prefix test.
Deletion/overlap again costs at most $B-v+o(1)$.

For $v\ge.49999$ put $\omega=(v-.5)_+/2+.00000025$ and
$\delta=d+B-v+.000001$. The estimates just given verify the
prime-factor criterion of H10:48–49. The maxima of
$108\omega+30\delta$, $280\omega+80\delta$, $240\omega+80\delta$
over the respective ranges are $.991617,2.99735,2.99374$.
It suffices to check $.49999,.5,B$ by affinity. The strict margins
permit a finite fixed subdivision, using the needed upper endpoints
for each parameter simultaneously and also covering the wheel.
Below that range use the classical estimate. Thus the prime Gram of
the three short pieces is geometric, including the vanishing of
every off-diagonal entry.

## 3. Conditional small-fragment bound

For clarity here is the extension of the unrestricted estimate
H20:6215–6226 needed when the cap depends on our cell. At a fixed
positive total $t$ under the fragment law, conditioned on all pieces
being at most $C$, put $S_a$ equal to the total at most $a$,
including the unrecorded part. For $t>a$ and $C\ge a$ we have
\[
 \Pr(S_a\le u\mid t,C)\ \le\ u/a\quad (0\le u<a).
                                                               \tag{1}
\]
For $t\le a$ of course $S_a=t$.

Indeed, mark a fragment in proportion to its length. By H10:7–20
the next remainder $r$ has density
\[
 \frac{\rho_D(r/C)}{t\rho_D(t/C)}
 \quad\text{on}\quad (\max(0,t-C),t).
\]
Conditionally the remaining fragments have the same capped law at
total $r$. To see the kernel with no assertion about infinitely many
labels, record down to $\epsilon<a$, apply the marking identity to
the selected fragment if larger than $\epsilon$, and let $\epsilon$
decrease to zero. The unassigned probability tends to zero, since
$\int_{(t-C)_+}^t\rho_D(r/C)\,dr=t\rho_D(t/C)$ by the Dickman
equation. The identity is valid for bounded tests of the fragments
above $a$ and their complement, so it can be iterated.

Keep this **same cap** until the first step with remainder at most $a$.
It occurs almost surely: while above $a$, the chance of removing between
$a/4$ and $a/2$ is bounded below by a positive constant depending only
on $a,C$ and the starting total (use monotonicity of $\rho_D$).
Conditionally on the pre-crossing total $t'$ and crossing on the next
step, the terminal remainder is uniform on $[(t'-C)_+,a]$, since
$\rho_D=1$ there. All its mass belongs to $S_a$. Mixtures over the
crossing histories give (1). This argument gives a bound at each
fixed $a$, not a simultaneous pathwise uniform lower bound over all
$a$. For a retained cell $j$ our cap is $Yt/(jh)$; it is at least
$Y/2>A$ for $j\ge2$ and at least $t$ for $j=1$.


## 4. Charging the failed roots without destroying signs

Use $q_{ab},E_a$ of [grade036 §2](grade036.md), with $k=35$ retained
slots. For clarity in this section $a,b$ as polynomial subscripts
refer to the three trial summands, not physical thresholds. At fixed
cell indices the squared marginal is nonnegative and **constant in
all the downward offsets and all fragment shapes**. We bound each
failure probability conditionally on the indices, acceptance and
offsets by a nonnegative function of the indices only, then integrate
this upper function times the **whole** square. Expanding the signed
products first and charging a larger probability separately to a
negative summand would be invalid.

For $U(A)$, flag a slot if it has an expanded fragment above $A$.
The probability given its cell is bounded by $r_j$, where $r_j=0$
when $jh\le A$, $r_j=1$ when $jh>Y$, and otherwise $r_j$ is a
rational upper bound for $\min(1,\log(jh/A))$. In the middle range
acceptance is automatic and the unrestricted marking identity gives
that logarithm as the expected count. The actual $U(A)$ is at most
the sum of the cell lengths $jh$ over flagged slots. Conditional
independence lets us increase the individual flag probabilities to
$r_j$ in this **increasing event** on the flags. Write $q_1$ for
$q_{ab}$ with coefficients multiplied by $r_j$ and $q_0=q_{ab}-q_1$.
For the loss at cutoff $\beta$ replace $q_{ab}^{35}$ in the mass
formula by
\[
 \sum_{l=1}^8\binom{35}{l}q_0^{35-l}
   \sum_{s:\,(s+l)h>\beta}z^s[z^s]q_1^l .                       \tag{2}
\]
The inner degree is the **sum of the zero-based indices of the
flagged slots only**. Nine flagged slots require more than $9A>.296$.
Use (2) on the degree band of the corresponding piece only.

For prefix failure cover $(g,A]$ by the 12 dyadic intervals
$(l,2l]$ with $l=A/2^j$, $1\le j\le12$. Failure there forces
$F(l)<3l$, up to the null set of fragments exactly at the fixed
endpoint. Given total $t$ and the accepted slot, use the Laplace
transform with parameter $D/l$. By (1) its value for the small mass is
at most $1/D$ for $t>l$, and it is $\exp(-Dt/l)$ for $t\le l$.
For $j=1$ take $D=5$, $l=A/2$, and for the other eleven tests use
$D=6$ with a common upper comparison length $l_* = A/4\ge l$.
In the first case put $l_*=l$. Writing $v$ for a slot index, use
\[
 w_v=\begin{cases}
 1/D,&(v-1)h\ge l_*,\\
 E(x),&vh\le l_* \text{ and }j=1,\\
 \max(1/D,E(x)),&\text{otherwise},
 \end{cases}\qquad
 x=D(v-1)h/l_*,\quad E(x)=1/\sum_{m=0}^{16}x^m/m!.
\]
This is valid even when the actual pivot lies **inside** the slot,
by taking the maximum. Rounding up to $10^{-31}$ gives fixed
rational weights. Multiply each coefficient of $q_{ab}$ by its
$w_v$ before the 35th power and use Markov's inequality with the
factors $3300000>e^{15}$ and $11\cdot66000000>11e^{18}$. The first
power is charged once, the second includes the full union bound.
Apply the costs only on the union of bands II and III.


## 5. Certificate and open inequality

Run **py -3 -B strong36.py** in this directory. All masses below
include $36(.296)/I$. The CDF factors are differences of the exact
Irwin–Hall numerators at the band endpoints, just as in
[grade036 §2](grade036.md). The script uses the same integer
convolution and interval rules there, including the 61-unit
logarithm allowance at argument at most 3. All chosen probability
upper bounds are themselves fixed rationals; take their **exact**
complements for the unflagged weights. In units $10^{-12}$:

|quantity|floor|ceiling|
|:--|--:|--:|
|mass before tests through 7264|1021864317732|1021864317733|
|flag charge II|90573682|90573683|
|flag charge III|293856516|293856517|
|first prefix charge|4771722|4771723|
|remaining eleven together|125990|125991|

Using the unrounded internal endpoints before taking the final floor,
\[
 \lim\langle S,S\rangle_x\ge 1.021474989820,\qquad
 m_L\le .017479583886.
\]
The latter is a **geometric mass**, not the prime norm of $L$.
Here $\langle\ ,\ \rangle_x$ is the true prime pairing of
[grade036 §4](grade036.md). By nonnegativity of the prime norm of
$L$, a sufficient condition for $H_1\le162$ is now
\[
 \boxed{\ \liminf_w\limsup_x\langle S,L\rangle_x
                 >-.010737494910.\ }                             \tag{3}
\]
This changes **both** sides of the earlier cross test. It is not a
proof of that test for the old decomposition. The largest sum of
caps in (3) is $.26246875+.296=.55846875$, outside the inputs
verified here. Neither disjointness of the retained restrictions
nor the small geometric mass of $L$ proves (3).
