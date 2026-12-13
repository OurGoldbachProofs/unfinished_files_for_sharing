# Optimizing the root on a sub-half prefix

**Candidate arithmetic reduction, not a bound on the signed test.**
This uses the full deletion estimate [gate-full.md](gate-full.md),
but **replaces** the zero-erasure credit of erase-band. The two credits
are not added. We change the root on a prefix where all changes in the
prime numerator can be evaluated by Bombieri–Vinogradov (BV). In units
of the uncut root square this yields a credit $>.00013602$.

## 1. Completing the square where it is legal

Use [section7.md](section7.md) §1 with the wheel, 37 shifts, signed
root $U$ and erased companions $V_i$ of pair37 and section9, in
the real normalization of [erase-null.md](erase-null.md) §1.
Write $U_g$ for the five-gate root, $V'_i$ for the corresponding
six-gate companions. As functions on all **37** label coordinates
extend each companion constantly in the missing $i$th coordinate.
Write $S'=\sum_i V'_i$, $S=\sum_i V_i$.
With $h=.287/32768$, $m=28507$, $L=m-2=28505$ define
\[
        D=\{s=\textstyle\sum_j x_j\le L\},\qquad
        U_{\rm new}=1_D S'+1_{D^c} U_g .
\]
Apply this change on actual labels, retaining squarefreeness and
pairwise coprimality as for the old root. We do **not** change the
companions or the upper bound for their squares. Here $U_{\rm new}$
specifies the harmonic coefficients of the physical root, not a
pointwise change at individual integers.

On $D$, all retained sums are $<m$ and $(L+37)h\le T=.24999$.
For each detected prime the old-to-new mixed difference is evaluated
against its own companion. Its every selected modulus (including
the wheel) is at most $X^{2T+.000001}$ at fixed wheel and sufficiently
large $X$. BV with divisor weights thus suffices, using the CRT
coefficient argument of trial37 §§3–4; as there, the coefficients
are bounded profiles independent of the counted integer and the
many possible residues occur at bounded-divisor multiplicity.
The limiting first-order contraction after summing over detections
is precisely $2\langle 1_D(S'-U_g),S'\rangle$ in the 37-coordinate
independent harmonic law. Indeed the entire inserted coordinate in
the mixed term is integrated, including any cuts that the changed
coefficient places on it. All fixed-wheel errors here and below
are $O(1/w)+o_w(1)$. The original aggregate of retained, uncut
profile products has not been reinterpreted by assuming independence
at actual primes.

If an original root fails then each of its retained companions
fails a lower gate, so $\langle U_g,S'\rangle_D=\langle U,S'\rangle_D$.
The old denominator was upper bounded by $\|U\|^2$; now bound by
$\|1_{D^c}U\|^2+\|1_D S'\|^2$, by the same ordinary CRT contraction.
Thus relative to the **original upper comparison** the net improvement is
\[
          2\langle S'-U,S'\rangle_D+\|U\|_D^2-\|S'\|_D^2
                         =\|S'-U\|_D^2.                                    \tag{1}
\]
Outside $D$ the old proof is unchanged. In particular all root
high strips in the old unpaid sums start above $.250005$ or at
the strict cut $>.250005$ and see none of this replacement.
Equivalently prove the old prime inequality first, then add the
BV-evaluated difference; no inference of positivity from gate
insertion on signed factors is needed.

## 2. Tilt the entire square after excluding failures

Set $F=S-U$. Where every retained companion passes, the integrand
in (1) is $F^2$. Elsewhere use zero as a lower bound. In all
computations below use the normalization
\[
 \mathscr A(\omega,b)
   =256^{-37}\sum_{s\le b} F(x)^2\prod_{j=1}^{37}\omega(x_j).
\]
Indeed the cell mass is $h$ and $I=h^{37}256^{37} I_0$ with
$I_0<.268029188709585$ from the exact unweighted convolution in
erase_band.py; no FFT output contributes to this normalization.

Use the upper one-axis mass $h u_j$ for the tilt
$\exp(-k S_y)$ of gate-full, capped by $h$ since this tilt is at
most one. For each small-prime lower gate $(y,\theta)$ and choice
of excluded coordinate $i$, failure means the other 36 coordinates
have total $S_y<\theta$. Its indicator is bounded by $e^{k\theta}$
times this tilt on those 36 axes. Since all functions being bounded
are nonnegative squares, for any integer $d>0$ one has the following
simple bound **simultaneously over the 37 omissions**:
\[
 e^{k\theta}\sum_i\prod_{j\ne i}u_{x_j}
    \le d e^{k\theta}\prod_{j=1}^{37}(u_{x_j}+1/d).
\]
It retains the single-omission terms in a positive expansion.
Use the five rows of gate-full in their indicated order, with
$d=64,76,85,90,100$ respectively. For each row subtract
$d e^{k\theta}\mathscr A(u+1/d,L)$ from $\mathscr A(1,L)$,
rounding $1/d$ up at the input scale.

For the last gate, failure of **any** retained large-prime cap
implies the full 37-coordinate large mass is $>.187$ and the full
small mass through $.036$ is $<T-.187$. This is impossible when
$s\le L_*=21313$, as $(L_*+37)h\le.187$. Consequently subtract
just
\[
    e^{240(T-.187)}
       \big(\mathscr A(u,L)-\mathscr A(u,L_*)\big),                           \tag{2}
\]
using the law $y=.036,k=240$. The same **upper** cell array occurs
on both prefixes: this is an exact difference evaluating a
nonnegative square on the intervening shell, not subtraction of
an upper bound for an unknown error. None of these comparisons
requires disjoint prime occurrences in the extended product law;
on the original labels these tests agree with the physical ones.

## 3. Numerical formula

Let $f_a(s)$ be the normalized section9 radial row, $g_a(j)$
the normalized midpoint factors, $v_a(l)=h\sum_{j<n-l} f_a(l+j)g_a(j)$.
Thus $C$ in raw notation includes the factor $10^9$ whereas $v$
already includes the insertion measure. For each **ordered**
component pair $a,b$ put
\[
       P_q(r)=[z^r]\Big(\sum_j \omega_j g_a(j)g_b(j)z^j/256\Big)^q .
\]
For clarity use $B$ for a prefix endpoint. The contribution to
$\mathscr A(\omega,B)$, with $\sum_{r}$ restricted to $0\le r\le B$, is
\[
\begin{split}
 &\sum_r P_{37}(r) f_a(r) f_b(r)\\
 &+\frac{37}{256}\sum_r P_{36}(r)
  \sum_{x\le B-r}\omega_x\big(
      v_a(r)v_b(r)-f_a(r+x)g_a(x)v_b(r)-f_b(r+x)g_b(x)v_a(r)\big)\\
 &+\frac{37\cdot36}{256^2}\sum_r P_{35}(r)
   \sum_{x+y\le B-r}\omega_x\omega_y g_a(x)g_b(y)v_a(r+x)v_b(r+y).
\end{split}                                                                  \tag{3}
\]
The three lines arise from $U^2$, from the 37 same-index squares of
lifts and both mixed orientations, and from the ordered distinct
lifts respectively. The factor $g_a(x)$ in the last line is from
the coordinate omitted by the *other* lift. Each line is symmetric
in $a,b$, so the off-diagonal pair is evaluated just once and doubled.
The last inner double sum is computed with a prefix in $y$ before
summing in $x$, not estimated by a rectangle.

## 4. Reproduction and tolerances

Run **py -3 -B -u prefix_input.py** (1BB3DFD8) then **pwsh -NoProfile
-File prefix_gain.ps1** (EB14C4BD). The generator creates or checks
prefix_input.bin 6FD198E7; the C# sources are prefix_gain.cs
75BC522F and prefix_scan.cs 5EC2D12F. The second program reads
the same powers but integrates law 6 only up to $L_*$.

* The generator uses exact integer upper cell masses and upper
  exponential scalars with the rounding rules of max-kernel §§6–7.
  For each power normalize its base to total one, then round up at
  each step on scale $10^{31}$. As there, for each coefficient of
  $P_q$ the error before binary conversion is at most
  $150n\cdot10^{-31} (\sum \omega_j g_a(j)g_b(j)/256)^q$.
  Multiply this bound by the number of retained degrees and the
  maximum absolute angular coefficient. In (3) upper bounds on
  those coefficients in order are $100,\ 37\cdot22\cdot750/256,\
  37\cdot36\cdot750^2/256^2$: use $\omega_j\le2$, $|f_a|\le10$,
  $|v_a|\le1/8$, $\sum g_a\le3000$, all checked. Thus
  $\sum_x\omega_x|g_a(x)v_a(r+x)|\le750$; the same-index lifted
  square inside the middle line costs at most $2(L+1)/64<1500$.
  This gives at most $2.828\cdot10^{-9}$ for the sum of all seven
  weighted rows, charged **twice** to include the repeated prefix.
* The final evaluation is binary64, under the same nearest-rounding
  assumptions as erase-band §4. Each real input is converted from a
  ratio of integers (one rounding). Every path in the expanded sum
  has fewer than $2\cdot10^5$ rounding factors, counting the two
  prefix/inner sums, the outer sum, scalar products and binary inputs.
  Hence absolute error is at most $10^{-10}$ times the sum of
  **absolute summands before cancellation**. The companion accumulation
  in the code evaluates that absolute sum in parallel, to the same
  relative tolerance, by replacing each signed term of a prefix,
  cross product or angular summand by its magnitude. The two reported
  absolute totals sum to less than 5. The computed power inputs
  are bounded by $10^{51}$, using $\sum \omega g_a g_b/256
  \le6000/256$ and $(6000/256)^{37}<10^{51}$.
  A conservative bound $10^{80}$ on intermediate values suffices;
  a per-operation absolute underflow allowance $10^{-307}$ is
  negligible at these scales. Use $1.2\cdot10^{-8}$ for **both**
  the power and floating errors combined.

The full weighted net in the first run is $5.16976109399018\cdot10^{-6}$
and the excluded prefix in (2) adds $3.13022139418555\cdot10^{-5}$.
Their sum exceeds $.00003647197503$. Subtracting $1.2\cdot10^{-8}$
and dividing by the displayed upper bound on $I_0$ yields
$>.00013602$. The resulting allowance, with gate-full and **without**
erase-band, is
\[
 \tfrac12(.0019374-.000016559002338
       -2(.000623769681+.000078198295)+.00013602)>.00032646.
\]
Thus a sufficient **still open** test for 168 is now
$\liminf_{w\to\infty}\limsup_{X\to\infty}
 \sum_e\mathcal D_{3,e}>-.00032646$. This is not an estimate
of the signed term itself.
