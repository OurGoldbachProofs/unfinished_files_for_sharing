# A max-envelope kernel for the five- and seven-prime errors

**Internal candidate reduction. Not an unconditional gap of 168.**
No claim of independent acceptance of the full chain. This note does not
invoke a general level of distribution for primes. The actual signed
three-prime sum at the bottom of §1 is still open.

## 1. Same trial, different test of its error

Use exactly the tuple, signed two-profile weight, wheel, five common gates,
companion cap and actual quantities $\mathcal D_{r,e}$ of
[section7.md](section7.md). No new test is imposed on the ordinary
weight, on the retained labels of the prime main term, or on its radius.
The change below acts only on *centred discrepancies already isolated*
in section7. We claim the upper comparisons
\[
 \limsup_w\limsup_X
 \left|\sum_{r\in\{5,7\}}\sum_e \mathcal D_{r,e}\right|
                       \le .000623769681.                                    \tag{1}
\]
Here and below writings $\limsup_w,\limsup_X$ mean the successive limits
at infinity in that order from outside inward. Keep the previous bound
$.000078198295$ at orders $9,11,13,15$. The comparison left after
**twice** both charges is at least
\[
 .0019374-.000060381922794-.000089832476947
          -2(.000623769681+.000078198295)=.000383249648259.
\]
Consequently the following *single* sufficient test remains:
\[
  \boxed{\liminf_{w\to\infty}\limsup_{X\to\infty}
           \sum_e\mathcal D_{3,e}>-.00019162\quad\Longrightarrow\quad H_1\le168.}
                                                                                \tag{2}
\]
This is on genuine squarefree products of three primes, not all products
with at most three prime factors. It retains exactly the eight signed
three-prime rows and their high cuts in section7 §1; the five-prime
region is not charged with a three-factor estimate. Neither (1) nor a
finite computation by itself supplies the hypothesis in (2).

Use $D(t)=\min_{d\mid t}|1-2\log_t d|$, not just the least prime.
At $D(t)\le.100$ keep each of the six section7 rows separately at each
of $r=5,7$. Above .100 use the section7 high thresholds with
$B_{\rm old}=.499996$ at *both* orders; this enlarges the .100--.110
high support. The difference has negligible **centred** discrepancy by
section7 §2, with the same actual products and the old short side
$\ge.445$. The primitive mean stays negligible by disjointness
($\rho_H>T\ge\rho_J$), including after any bounded pairwise masks
on retained labels. At seven use one row $.100<D(t)\le.145$,
since $D(t)\le1/7$ for the nonzero weights.

At five above .100 split off branch A with *all ten* pair sums of
prime exponents $x_i=\log_t p_i$ below $1/2$. Use branch B for the
other nonzero weights. With $k$ upper pairs the coefficient is
$w_o=2(k-3)$ by complementation, so A means exactly $w_o=-6$.
The two branches are treated separately in (1). Subdivide each into
$e<D(t)\le f$ in increments of .005 starting at .100 and ending at
.200 for A and .145 for B. Indeed any upper pair has sum
$>(1+D(t)-o(1))/2$ while the other three entries sum to at least
$3D(t)$, hence $D(t)\le1/7$ in B. All tests on the arithmetic products
are placed in the prior logarithmic subdivision of
[strip37.md](strip37.md) §§2–4. They do not depend on a selected
modulus. Equality faces make no contribution to the limiting
integrals. As usual use vanishing angular extensions at finite $X$;
the strict slack in the dispersion inequalities absorbs these.

## 2. A factorization test with a fallback for *retained* labels

Write $S=.537$, $R=.287$, $T=.24999$, and use $\epsilon=.000022$,
$\iota=.000001$. For a row endpoint $f$ set
\[
 a=(1-f)/2,\qquad
 d_0=\begin{cases}.00022&f\le.135,\\ .00036&.135<f\le.165,\\
                      .00058&.165<f\le.200.\end{cases}
\]
Take $B$ to be the downward multiple of $10^{-6}$ at
$\min(S,.55-f/8-(11d_0+14\epsilon)/8)$.
Write $G_B=4B-2+4d_0+5\epsilon$ and
$C_B=2a-.6-(4B-2)-6d_0-7\epsilon$.
The rows with $f\le.100$ have $B=S$.

Let $H,J$ denote a retained 36-label on each side in one fixed
detection. We test the following *union* of alarm events, all
independent of the erased coordinate. Put $h_i=\rho_i$ for their
upper cell radii here (not the shift of the tuple), and
$S_i(y)=\sum_{p\mid d_{i,\rm ret},\ p\le X^y}\log_X p$ for $i=H,J$.

* **Radius**: $h_H+h_J>B-\iota$.
* **Two giants**: both labels have a prime with exponent above their
  own cutoff. On H the cutoff is
  $\min(a-.2491,C_B+\frac52(B-2\iota-h_H-T)_+)$;
  on J replace $h_H,T$ by $h_J,R$.
* **Tier $y$**: for each interval $(y,p_*]$ below, put
  \[
       (h_H-R-S_H(y))+(h_J-T-S_J(y))+\tau_y(f)>0.                           \tag{3}
  \]
  The left endpoints in order are
  $.00022,.00036,.00058,.0012,.0025,.005,.008,.013,.025,.036,.050,.063$;
  each right endpoint is the next left endpoint, the last being infinity.
  Omit $p_*\le d_0$. Take
  \[
  \tau_y=\begin{cases}
  \min(.03701+3p_*+.005,\ S-B+4(p_*-d_0)+4p_*)&p_*\le.005,\\
  .03701+3p_*+.005 & .005<p_*\le.013,\\
  \min(.037+2p_*+.010+2\epsilon,\ S-a+\epsilon+p_*+.005)
           & .013<p_*\le.063,\\
  S-a+\epsilon+\max(.005,\ d_0+\min(G_B/2,(G_B-.063)_+)) & y=.063 .
  \end{cases}                                                               \tag{4}
  \]
  The code rounds $G_B/2$ upward by at most one micro-unit.

**Claim.** On a pair triggering none of these alarms, every mixed
squarefree modulus selected in that pair is paid by bilinear
distribution. In particular this is not a typical-modulus assumption.

To prove it, let $s=\log_X l$ for the selected modulus, wheel included
with exponent $\le\iota$. Its nonwheel factors divide the product of
the two **retained** labels (erased factors contribute only constants).
Then $s\le B$. For $s\le.49999$ use sub-half bilinear BV as in section7.
For $s>.49999$ choose the shorter convolution exponent
$\alpha\in[a,.4685]$ supplied by $D(t)$. Small changes of endpoints
are absorbed in the final strict bounds. Set
\[
 d=\min(.005,d_0+(B-s)/4),\quad
 u_0=.5-\alpha-d-\epsilon,\quad v_0=s-.5+d+2\epsilon,\quad
 r_0=u_0+v_0=s-\alpha+\epsilon,
\]
\[
 G=4s-2+4d+5\epsilon,\qquad C=\min(a-.2491,\ C_B+\tfrac52(B-s)).
\]
The targets are positive, $C\ge G+d$, and
$C\le2\alpha-.6-(4s-2)-6d-7\epsilon$; compare first at $s=B$,
then use $d-d_0\le(B-s)/4$.

Available pieces are selected nonwheel primes of exponent $\le C$.
Their total must be at least $r_0+G+d$. Otherwise the larger ones
weigh $>\alpha-\epsilon-G-d-\iota\ge a-\epsilon-G_B-d_0-\iota>R$
(the last bound follows from the displayed $B$; the code checks it
at all endpoints). They cannot be in only one label. Both labels
then have a giant as defined above, since $s\le h_H+h_J+\iota$.

Process pieces $>d$ in decreasing order, into pockets with targets
$u_0,v_0,G$, using any available fit without crossing a target.
If the third pocket is empty, allow one prime larger than $G$ to
finish it, up to $C$. When no prime was left out, enough mass
remains at $\le d$ for all residual targets plus $d$ for rounding.
This also holds if the large single-prime exception occurred:
in this exceptional case we do **not** need $d$ extra because
only the two private targets remain (the last total may overshoot).
Indeed the usable mass excluding the exceptional prime $p_0$ is
at least $r_0$, or the selected primes $>C$ alone would weigh
$>\alpha-\epsilon-C-\iota\ge.2491-\epsilon-\iota>.249$.
But each label individually has mass at most $.249$ above $C$:
on the root the $.013$ lower gate implies $.287-.038=.249$
even before erasure, and the companion cap gives $.187$.
Thus again both labels would have a giant. This is the reason
for the extra cap $a-.2491$; the whole crossed mass of $p_0$
cannot be counted as unused.


If any piece was rejected let $p$ be the exponent of the **last**
one, in tier $(y,p_*]$. Just after rejection the three residuals
are each $<p$; the third is at most
$\min(G/2,(G-p)_+)$ because at least one earlier piece of size
$\ge p$ must already have entered that pocket. (When $p>G$ it
is already full.) Let $U$ be the sum of residuals at that point.
Among pieces strictly smaller than $p$ the selected mass at
$\le y$ is at least
\[
  S_H(y)+S_J(y)-(h_H+h_J-s+\iota)\ge s-R-T-\iota+\tau_y.
\]
Here (3) did not fire. This is at least $U+d$:
indeed $\tau_y\ge S-s+U+d$ follows as follows.

* For $p_*\le.005$, $U<3p$ and $p>d$ imply $B-s<4(p_*-d_0)$,
  $d<p_*$. Always $S-s<.03701$ and $d\le.005$.
* Up to .013 use $U<3p$ again. For finite tiers above .013 use
  both $U<2p+v_0$ and $U<r_0+p$.
* On the last tier use
  $U\le r_0+\min(G/2,(G-.063)_+)$. Here $d+G/2$ and $d+G-.063$
  are increasing functions of $s$, and $d\le.005$ when the
  positive part vanishes.

All later processed pieces $>d$ were accepted, and no later
crossing above $G$ is possible, since the third pocket was
already used. This proves that the remaining small mass suffices.
At $\le d$, cross the residual $u_0$ first, then the **total**
private target $r_0$, then (if necessary) $G$. The private
excess is at most $d$, hence the reserve of $d$ above. We obtain
\[
  u_0\le u\le u_0+d,\quad r_0\le r=u+v\le r_0+d,\quad G\le g\le C .
\]
Here $g$ is the third pocket; all other pieces including the wheel
form the fourth. Compare [joint-incidence.md](joint-incidence.md) (1)
and [two-pockets.md](two-pockets.md) (5). Put $q=s-r=\alpha-\delta$,
$\epsilon\le\delta\le d+\epsilon$, $z=q-g$,
$H=2s-1+\delta$, $T_*=1-\alpha+H+2v-z$ (exponents only).
Then $H>.000002$ and
$2v-H-(\alpha-q)=1-2\alpha-2u\ge2\epsilon$.
The remaining strict constraints follow from
\[
  H+2v+z-\alpha\le 2(2s-1)+4d+4\epsilon-g,\qquad
  H+2v+3T_*/2-z-\alpha
       \le \tfrac52\{g-2\alpha+.6+2(2s-1)+6d+6\epsilon\}.
\]
The middle term $T_*/2$ is weaker than the maximum of the other two.
All four group exponents are positive. We use $q+2r<.66$ instead
of the illustrative $.64$ in joint-incidence §1. This only affects
its §2 diagonal. For $k=0$ the progression modulus divides $qr_1r_2$
of size $X^{.66+o(1)}$, and the short-divisor argument there uses
$X^{.25}$, still strictly below $X$ after multiplication. This is
within [balanced.md](balanced.md) §3, which allows $2/3+o(1)$.
No other use of $.64$ was made. In this application
$q+2r\le 2B-a+.005+\epsilon<.66$.

These were the inequalities needed for a fixed short exponent and
a fixed coherent residue choice. As in section7 choose one witness
per modulus before dispersion; there is no need to use the same
pieces for different prime-product bins, or any multiplicativity of
the pair mask. All log-small transfers take place *after* choosing
the margins, as in joint-incidence. The coefficient bound is
unchanged by a bounded mask in the label expansion. This proves
the claim.

## 3. Why a union of alarms costs a sum, without inclusion-exclusion

For each angular bin $i$ cover each alarm $u$ by a product
$A_u(H)B_{u,i}(J)\ge1$. All $A_u$ are fixed across the bins within
a batch in §5; this distinction matters. The products can exceed one
on other pairs. Choose constants $c_u>0$ and define
\[
 A(H)=\max_u c_u A_u(H),\qquad B_i(J)=\max_u B_{u,i}(J)/c_u.
\]
Multiplying each physical cross coefficient by
$M_i(H,J)=\min(1,A(H)^2B_i(J)^2)$ does not change its limiting
contribution: where it differs from one §2 pays *every* selected
modulus, the arithmetic product tests are fixed first, and the
primitive mean has no retained first-order match by the older high
cuts. The latter observation also applies to the difference of the
two bounded masks. This is **not** an estimate for an arbitrary
prime-product subset of an already uncentred sum.

On $L^2([0,\infty),dx)$ let the vectors for a label be
\[
    a_H=1_{[0,A(H)^2]},\qquad
    b_{i,J}=B_i(J)^2\,1_{[0,1/B_i(J)^2]},
\]
with zero vector if the corresponding scalar vanishes.
Their inner product equals $M_i$ and their norms are $A(H),B_i(J)$.
Equivalently there are just finitely many interval atoms for each
finite expansion. The proof of the tilted Selberg square in
[shell-debit.md](shell-debit.md) §4 works with squared vector norms:
in the CRT expansion replace scalar pairings by inner products.
Bounded norms suffice for the local absolute-change estimate and
the summed floor error, regardless of dimension. The first-order
primitive contraction matches retained labels, hence matches their
vectors exactly. For H the vector is independent of the inserted
coordinate. On the J side the corresponding arithmetic square
uses ordinary bilinear BV at radius $2T$, as in strip37. The
vector $b_{i,J}$ may vary *between* angular bins, but not with
individual products within a bin. The labels in this argument
always refer to the old high strips, which are fixed in a batch.

Let $P_i$ bound the long-square price of **all** terms from bin $i$
onwards, and $Q_i$ the corresponding short-square price with $w_o^2$.
Such prices, independent of the inserted profile, are given in §4.
Write $\Delta P_i=P_i-P_{i+1}$, similarly for $Q$, ending at zero.
Let $\lambda_i$ be positive nondecreasing numbers. For Cauchy in
the actual integers use $\sqrt{\lambda_i}a_H$ in the long square,
$w_o b_{i,J}/\sqrt{\lambda_i}$ in the short square, discarding the
bounded factor $\log t/\log(2X+176)$ only **after** inner products.
By summation by parts the long square costs at most
\[
    P_*\,\mathcal X(A^2),\qquad P_*=\sum_i\Delta P_i\lambda_i,
\]
in the normalized pair37 convention, where $\mathcal X$ is the
harmonic upper measure of §6. Indeed the same vector $a_H$ occurs
in every bin. The short square, by BV separately in each bin,
costs at most
$\sum_i m_i\,\mathcal Y(B_i^2)/\lambda_i$ with $m_i$ the actual
limiting short moment in that bin and $\sum_{i\ge j}m_i\le Q_j$.
Thus for any nonnegative $v_i$,
$\sum m_i v_i\le\sum\Delta Q_i\max_{j\le i}v_j$.

Bound the square of each maximum by the sum of its component
squares. For alarm $u$ let $X_u$ bound $\mathcal X(A_u^2)$,
and $Y_u$ bound $\sum_i m_i\,\mathcal Y(B_{u,i}^2)/\lambda_i$.
Choose $c_u^2=\sqrt{Y_u/X_u}$, obtaining the total price
\[
                        \sqrt{P_*}\sum_u\sqrt{X_uY_u}.                       \tag{5}
\]
Zero costs are interpreted by a limit through strictly positive
finite constants, taken last. All asymptotic estimates involve
fixed bounded profiles before that limit. In particular one must
not take a different H vector at each $D(t)$ and still claim
the cumulative expression for $P_*$.


## 4. Angular moments: genuine five-factor geometry

In each batch use the prices on the cumulative set $D(t)>e$ within
the same branch, dropping upper faces for the nonnegative comparison.
For the upper price on the short $w_o^2$ moment use the integral
[section9.md](section9.md) (2) with five or seven in place of nine.
The normalization follows by distinguishing a last prime and averaging
the omitted exponent as there. For seven use section7 §4, also for
$e=.100$ in the single upper seven batch. For five separate the two
smallest exponents, leaving three large variables in the exact
two-dimensional section. Replace six by two in section9 §§2–5,
so the symmetry factor is $1/(2!\,3!)$. Four subset masks suffice;
the gap width exceeds two bins. In section5.cs the
outer range is $2U$ with center at the residual minus $U$, the
number of unit coefficients is $2-\operatorname{pop}(i\oplus j\oplus k)$
and the number of doubled coefficients is the popcount of their
triple intersection. The signed sum tested in the inner loop is
$t_*=-w_o/2$. First replay the unpartitioned calculation at mesh 2000
through .088. Then use mesh 4000 for A ($t_*=3$) and B
($t_*\ne3,0$). Compare all 20+9 outputs to QA and QB. In particular
these are not volumes for a rectangular relaxation ignoring sign
changes. The resulting upper prices are $Q_i$.

For the long square up to .100 use section9 §1 with one undistinguished
mark at five ($A=.39$) and two at seven (as in section7). Above .100
at seven use exactly the same two-mark formula at $e=.100$.
At five use **two** undistinguished marks, in the following way.
Write $a_e=(1-e)/2$, $v=x+y$ for their total exponent. In both
branches each exponent is at least $e$. All inequalities are
limiting inequalities; one can enlarge the positive comparison by
the vanishing $\log_t$ to $\log_X$ change. The grid below can
equivalently be applied to the actual $\log_X$ marks; the omitted
vanishingly thin bands have zero limiting harmonic mass.

* In A each pair has sum $\le a_e$. The other three therefore sum to
  at most $3a_e/2$. Each marked value plus their average is $\le a_e$.
  Consequently
  \[
   1-3a_e/2\le v\le a_e,\quad
   \min(x,y)\ge L(v)=\max(e,(1+2v-3a_e)/3).
  \]
  The average of $v$ over the 20 ordered distinct pairs is $2/5$.
  Hence the sum of $(.425-v)_+/.025$ over those pairs is at least
  $20$ by convexity. If using $\log_X$ this is $20-o(1)$, which
  is enough. Denote this weight by $W(v)$; the counting divisor is 20.
* In B an upper pair leaves a complementary triple of total exponent
  $\le a_e$. Therefore at least six ordered pairs satisfy
  $2e\le v\le a_e-e$ and $\min(x,y)\ge L(v)=e$. Use weight 1 on
  this projected region and counting divisor 6. No upper pair need
  be chosen as part of a congruence weight: the counting lower bound
  is pointwise and all projected marks are summed.

Write $D'=20000$, $v_j=j/D'$, $v_j^+=(j+1)/D'$. At $v$ in that
cell use the tilted Selberg square from shell-debit §4 at depth
\[
 \sigma_j=\min(e-.00001,\ (.426-v_j^+-.00001)/2).
\]
Then $2R+v_j^++2\sigma_j<1$ and $\sigma_j>0$ in every used cell;
$P^-(t)>X^e$ on the cumulative set. Each ordered pair contributes
the upper measure $dx\,dy/(xy\sigma_j)$ before its counting weight,
by the two marked primes with the rest relaxed to roughness. For
fixed $v$ integrate over $L(v)\le x\le v-L(v)$, giving
$2\log((v-L(v))/L(v))/v$ when nonempty, zero otherwise.
In max_kernel.py function ph, use lower $v_j$
for $L$, the positive decreasing factor $2W(v)/v$, and upper
$v_j^+$ in the numerator of the ratio. For $z=1-2L(v_j)/v_j^+$
positive, the logarithm is at most
\[
       2\left(z+z^3/3+z^5/5+z^7/7+z^9/9+
                                    z^{11}/(11(1-z^2))\right).
\]
Round each resulting cell contribution upward to $10^{-12}$. This
gives $P_i$. In particular the A/B division is a comparison for
the real *long* square as well as the short one. The markers need
not be prime occurrences on a selected modulus.

## 5. Choices of envelopes and cumulative weights

The batches are (a) each separate old five or seven row through
.100; (b) one combined upper seven row at $f=.145$; (c) a batch
of 20 upper five bins in A and a separate batch of nine bins in B.
For a single bin set $\lambda=100$. For A use
\[
 (100,133,156,174,189,202,214,226,236,245,
                 254,262,270,279,286,293,300,306,312,318),
\]
and for B its corresponding prefix. The following constructions
are on top of each batch's common old H and J high cuts.

**Tiers.** For the alarm at $y$ take
\[
 A_y(H)^2=\exp(k_y(h_H-R-S_H(y))),\quad
 B_{y,i}(J)^2=\exp(k_y(h_J-T-S_J(y)+\tau_y(f_i))).
\]
For an omitted tier in bin $i$ put its J entry zero. The $k_y$ in
the order of §2 are
$5100,3500,2250,1150,655,480,350,220,180,155,135,120$.
Use §6 for the two masses, extract the factor $\exp(k_y\tau_y)$
on J, divide by $\lambda_i$ and take the running upper maximum.

**Two giants.** Round the exponent cutoff on each side **down** to
the largest member not exceeding it among
$.095,.100,\ldots,.200,.210,.225,.240$. Let $M_i,N_i$ denote the
resulting events on H and J respectively. They are nested increasing
with $i$: both $C_B$ and $B$ are nonincreasing along each batch,
as is $a$. This can be checked on the displayed finite endpoints.
Choose a positive nonincreasing $r_i$ and take
\[
 A_M^2=\max_i r_i 1_{M_i},\qquad B_{M,i}^2=1_{N_i}/r_i .
\]
Let $x_i,y_i$ be §6 upper masses on these individual giant events,
using their running upper maxima for $x_i$ and for $y_i/\lambda_i$
respectively. More precisely, let $\tilde x_i=\max_{j\le i}x_j$,
$\tilde y_i=\max_{j\le i}(y_j/\lambda_j)$. The two costs in (5)
are bounded by
\[
   \sum_i r_i(\tilde x_i-\tilde x_{i-1}),\qquad
   \sum_i \Delta Q_i\,\tilde y_i/r_i.
\]
The first formula follows by telescoping the nested *events*, then
using the upper bound on each cumulative mass; no subtraction of
independent upper bounds for the measure of a difference is used.
The second follows since $\tilde y_i/r_i$ is nondecreasing.

**Radius.** Recall $h=R/N$, and $h_H=h(l+36)$, $h_J=h(j+36)$ for
retained cell sums $0\le l<n$, $0\le j<m$.
Put $b_i=\lfloor(B_i-\iota)/h\rfloor+1-72$; the radius alarm is
$l+j\ge b_i$. Take positive nondecreasing $r_l$ and
\[
       A_R^2=r_l,\qquad B_{R,i}^2=1/r_{b_i-j}
                         \quad\text{if } b_i-j<n,
\]
zero on J otherwise. Here all $b_i\ge\max(m,n)$.
Writing $X_l,Y_j$ for the un-tilted upper masses of §6 on these
strips (zero off their index ranges), the two bounds in (5) are
\[
 \sum_l r_l X_l,\qquad
 \sum_l\frac1{r_l}\sum_i\Delta Q_i
                  \max_{t\le i}\frac{Y_{b_t-l}}{\lambda_t}.
\]
The second uses a running maximum separately at every $l$.
Taking $X_l$ on additional lower indices is harmless. In particular
the rounding below $B$ is done on the two cell radii **together**.

In either of the last two alarms the required sum of two factors
is of the form $\sum r_j A_j$, $\sum B_j/r_j$ for nonnegative
coefficients $A_j,B_j$. Reverse the list for giants. To obtain a
valid nondecreasing choice start with singleton blocks; if the next
$B/A$ is smaller, merge the two blocks by adding their coefficients,
repeating until ordered. Use $r=\sqrt{\sum B/\sum A}$ in each block.
The price in (5) for this alarm is then
$\sum_{\rm blocks}\sqrt{P_*\,(\sum A)(\sum B)}$.
The script needs no optimality assertion, and rounds each square
root upward. If a block has a zero entry take the corresponding
finite-scale limit, preserving monotonicity. The scale of (5)
does not have to be the same for distinct alarms.

## 6. Harmonic coordinates of the tilted profiles

All tests now involve only the retained 36 coordinates. For their
long square we deliberately use
\[
       \left|\int U_{\rm gated}(\cdot,x)\,dx\right|^2
          \le (n-l)h\int_0^{(n-l)h}|U(\cdot,x)|^2\,dx.                      \tag{6}
\]
This holds first for the finite normalized inserted measure with
the length replaced by its mass, converging to the stated length
uniformly on the fixed cells. Deletion may spoil signed cancellation,
but $|U_{\rm gated}|\le|U|$ pointwise. The inserted measure comes
from the two independent erased singles after first-order contraction;
non-first-order coincidences still cost $O(1/w)+o_w(1)$ as in pair37.
For J the companion cut multiplies the **whole** signed profile by
zero or one, hence its square is bounded by the uncut one. These are
bounds at the harmonic contraction, not pointwise inequalities on
a filtered integer convolution.

Use the notation $F,G,C,\mathcal A$ in [pair37.md](pair37.md) §1
with the actual section7 vector, and $n=32732,m=28507$.
For a coordinate with cell mass at most $h\,u_j$ put
$L_{ab}(z)=\sum_j u_j G_{a,j}G_{b,j}z^j$. Entrywise upper masses
are substituted only in integrals of **nonnegative squares**, before
signed expansion. For a fixed retained sum $l$ the H mass in (6)
is bounded by
\[
 \frac{37h}{\mathcal A}\sum_{a,b}
 [z^l]L_{ab}^{36}
       (n-l)\sum_j G_{a,j}G_{b,j}F_{a,l+j}F_{b,l+j}.
\]
The J formula replaces the last multiplier by $C_{a,l}C_{b,l}$
and restricts $l<m$. For ordinary cells take $u_j=1$.

For the tier weight, the normalized harmonic law on a coordinate
$x=\log_X d$ is multiplied by $\exp(-k S_y(d))$. Write this as
$e^{-kx}\prod_{p\mid d,\ \log_X p>y}(1+(e^{k\log_X p}-1))$.
Expand in unordered distinct marked primes. The remaining integer
has positive harmonic measure; dropping the coprimality restriction
to the marks is an upper bound. At fixed $y>0$ only boundedly
many marks fit. Mertens on the marks and the ordinary harmonic law
on the remaining integer give an upper density, on the compact
interval in use, of
\[
      \exp_*\!\left(1_{v>y}\frac{1-e^{-kv}}v\,dv\right)*
                        (e^{-kx}1_{x\ge0}\,dx),
\]
where the convolution exponential includes the point mass at zero.
Thus an upper $u_j$ is $[z^j]\exp(\sum_{i\ge\lfloor y/h\rfloor}
W_i z^i)\sum_{m\ge0}e^{-kmh}z^m$ where
\[
                 W_i=e^{kh}(1-e^{-kih})/i.
\]
Indeed floor each mark index in the convolution. Its kernel is
decreasing on the active interval and its upward rounding inside
the last exponential costs at most $e^{kh}$ per mark. Even a
partly active first cell may be included in full.
Multiply the resulting masses by $\exp(k(h_i-R))$ on H or
$\exp(k(h_i-T))$ on J, using the exact upper cell radii, before
summing on the old strips.

For either giant event at a fixed downward-rounded cutoff $c$ and
retained sum $l$, bound its indicator by the number of primes above
$c$. On one coordinate the upper density is
$\int_c^x dv/v$ for $x>c$, zero otherwise. The corresponding $u_j$
is at most $\sum_{\lfloor c/h\rfloor\le i\le j}1/i$. Replace
$L^{36}$ in the two formulas by $36L_{\rm plain}^{35}L_{\rm marked}$.
Choose the appropriate cutoff **after** extracting $[z^l]$.
All these comparisons permit the $O(1/w)$ higher-order errors,
since the tests use fixed bounded profiles.

## 7. Directed computation and scope

The following standard-library Python and PowerShell 7 commands
in this directory reproduce the calculation. Neither a trust in a
floating optimizer nor a Lean invocation is involved.

~~~powershell
pwsh -NoProfile -File section5.ps1
pwsh -NoProfile -File section7.ps1
pwsh -NoProfile -File max_kernel.ps1
py -3 -B -u max_profile.py
py -3 -B -u max_kernel.py
~~~

Check the printed short-moment integers against the arrays in
max_kernel.py and section7.py. The first six low five rows use
the first six output values from section5.ps1. The A and B values
are printed alternately until only A remains. The new Python
profile program recomputes three JSON records, checks existing
ones bit for bit, and reports SHA256; the final driver checks those
hashes before evaluating the prices. The earlier exploratory
max_mark.json is **not** an input: use max_capmark.json, whose
giant cutoffs respect the single-prime crossing in §2.

* Nonnegative integer convolutions use carry-free decimal Kronecker
  substitution with an explicit precision bound and traps on both
  rounding and inexactness. A signed convolution subtracts the
  negative part from the positive part. The coordinate moment
  limit uses units $U=10^{31}$. For each component pair normalize
  a polynomial to mass one then round upward; every multiplication
  is truncated below degree $n$ and rounded upward. A product of
  $j\le37$ factors has coefficientwise nonnegative excess with
  $\ell^1$ norm at most $(1+n/U)^{2j-1}-1\le150n/U$ by induction
  over the multiplication tree. Thus subtracting $150n$ units,
  floored at zero, gives a lower coefficient. The script takes
  the correct endpoint separately by sign before forming the lower
  denominator or upper numerator.
* For $b=\exp(\sum W_i z^i)$ use $b_0=1$ and
  $j b_j=\sum_{i=1}^j i W_i b_{j-i}$. The divide-and-conquer
  recurrence adds the cross contributions after the left indices
  are complete and before the right indices are evaluated.
  Exponentials at small nonnegative $t\le.1$ use the odd Taylor
  polynomial of degree 35 for $e^{-t}$ with its next term checked
  below one unit. Repeated powers and inverse powers round in the
  indicated directions; final profile units are $10^{-52}$.
  The finite prices are purely rational upper comparisons.
* The computed upper prices, in units $10^{-12}$, are:

| upper endpoint | five | seven |
|---:|---:|---:|
|.066|124264|2286|
|.070|1500989|24680|
|.075|3025382|42637|
|.080|4510670|54495|
|.088|10507622|110361|
|.100|16495696|140629|
|above .100, A|476963022| |
|above .100, B|103444651| |
|above .100, seven| |6822307|

The total before rounding the displayed batches rounds up to
623769681 units. On A the radial, giant and tier prices separately
round up to 426410924, 38181476, 12370623; on B they round up to
87642623, 6993248, 8808781. This gives (1) with the qualifications
above. The residual in (2) still has three actual prime variables.
No three-prime hypothesis was used to price the other orders.
