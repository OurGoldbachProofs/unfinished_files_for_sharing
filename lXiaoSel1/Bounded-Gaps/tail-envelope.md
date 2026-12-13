# Max envelopes at orders 9 to 15

**Substitution for one upper debit, not a bound of 168.**
Keep all actual signed rows for $r=9,11,13,15$ exactly as in
[section7.md](section7.md) §§1,5. Do not change the routing or
the two old high cuts. Replace the sum of their absolute charges
$.000078198295$ by $.000000146392$ as follows.

For every product that contributes, $w_o(t)\ne0$ implies
\[
        .063<D(t)\le\log_t P^-(t)\le1/r
\]
by the toggle argument in [section9.md](section9.md) §1. The upper
row endpoint $f$ bounds $D(t)$ even when the row is imposed on
$\log_t P^-(t)$; we need not reverse this implication. For each
of the three original ranges indexed by $e=.059,.065,.067$ take
a **single** upper angle $F$ as follows:
\[
\begin{array}{c|ccc}
 r\backslash e&.059&.065&.067\\\hline
 9&.066&.070&.115\\
 11,13,15&.066&.070&.100
\end{array}
\]
Order 15 in the third column is empty. This gives a bilinear
grouping of true factors with short exponent in
$[(1-F)/2,.4685]$; choose the subset closest to $1/2$ on each
prime box. Boundaries have the same negligible cost as in section7.
No multiplication by the number of possible closest subsets occurs
in the positive prices: the grouping is used only for a negligible
centred error, with a deterministic tie rule.

Apply [max-kernel.md](max-kernel.md) §§2–3,5–6 to each actual row
as a separate single-bin batch at $F$. All inequalities of §2
hold there; the four endpoint tests are checked in the script.
In particular the complement of the alarm union costs only
a negligible centred error, and the primitive mean vanishes to
limiting accuracy by disjointness of the retained strips.
Regardless of the order, these arguments need only the grouped
bilinear witness, the label geometry and the true product bins.
The masked positive square comparisons on the alarm cover use
the same scalar prices $P,Q$ for genuine products as section7 §5:
in particular at order 9 no upper bound on the least exponent by
$f$ is used. Absolute high-strip prices of §6 are evaluated on
**larger** retained strips in the first two columns by taking the
last row's old cut $.499995$ for the price arrays. This is only
a nonnegative majorization after the Cauchy step, not a replacement
of the arithmetic sums by the larger ones. The actual two strips
are always subsets of these larger ones.

Run **py -3 -B -u tail_envelope.py** (0F9D8475) after the replay
of section7 and max-kernel. Inputs are rounded up to $10^{-12}$
for $P$ and $10^{-11}$ for $Q$. Single-bin costs in $10^{-12}$,
each rounded up separately:

|$r$|.059|.065|.067|
|---:|---:|---:|---:|
|9|6795|3707|90049|
|11|23882|4282|17516|
|13|131|13|21|
|15|1|1|0|

Before the individual last roundings the total rounds up to 146392.
This does not alter the $r=5,7$ charge or imply a sign or size for
the remaining three-prime sum. It is compatible with any prefix
change supported at full radius $\le T$ whose prime difference has
been separately evaluated by BV, and with a zero-erasure correction
that leaves every pointwise prime detection unchanged.
