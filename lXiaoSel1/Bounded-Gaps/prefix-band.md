# A single root with two compatible corrections

**Internal candidate reduction, not a prime-gap theorem.** The
sufficient test below is still open. This replaces, rather than
adds, the credits in [prefix-gain.md](prefix-gain.md) and
[erase-band.md](erase-band.md). Use the repriced six losses in
[gate-full.md](gate-full.md). Numerical units below refer to the old
uncut root square $I$ unless otherwise indicated.

## 1. Ungated prefix, gated exterior

Use the notation in prefix-gain §1. On the complete 37-coordinate
prefix $D=\{s\le28505\}$ use the **uncut** lifted companion sum
$S$, not $S'$. Off $D$ keep $U_g$. In comparing the ordinary
squares the uncut baseline becomes
\[
    U_* = U + 1_D F,\qquad F=S-U,\qquad
    \Delta_*=1_{D^c}(U-U_g).
\]
Thus the actual root before the second correction is $U_*-\Delta_*$,
with the same physical label conventions. $U_*$ is a function of
cells only. Note that the actual companions in the prime lower bound
are **still gated**. The BV step of prefix-gain §1 therefore gives
a net score credit, using this new uncut baseline, of
\[
   G= I^{-1}\left(\|F\|_D^2-2\langle F,S-S'\rangle_D\right) .                  \tag{1}
\]
Indeed the change in the mixed term is $2\langle S-U,S'\rangle_D$
since $\langle U-U_g,S'\rangle_D=0$, while the increase in the
baseline square is $\|S\|_D^2-\|U\|_D^2$. This accounting has not
yet claimed any benefit from removal of $\Delta_*$.

Assign each failed companion to its first failed gate. For gate $j$
let $\epsilon_j$ bound the sum over all 37 detections of the
failed $V_i^2$ integrals, divided by $I$, using gate-full §2.
For the first five gates, the cell laws of prefix-gain §2 bound
$\sum_i \int_D F^2 1_{i\ {\rm fails}\ j}$ **with multiplicity**,
by the $j$th weighted row there, in units $h^{37}256^{37}$.
For the last gate use **37 times** its shell row (2), since that
estimate is for a union. Let $a_j$ be these six row bounds **before**
this factor of 37 and let $a_0$ be the unweighted $F^2$ row.

Apply Cauchy on the omitted-coordinate sums with both tests present.
In $D$ the omitted coordinate has length at most $.25$. For the
large-prime cap failure the retained exponent sum is $>.187$, hence
the inserted length is at most $.063$ up to the vanishing cell-law
error. Indeed the retained upper cell radius is $\rho_l>.187$ and
$(L-l+1)h\le T-\rho_l$ by the choice $L=m-2$. These arguments
hold first for the actual finite harmonic laws with $o_w(1)$ errors.
It follows that
\[
 G\ \ge\ a_0/I_0 -2\sum_{j=1}^6 \sqrt{\epsilon_j b_j a_j/I_0},\qquad
 b_1=\cdots=b_5=.25,\quad b_6=37(.063),                                      \tag{2}
\]
where the $a_0$ in the first term is taken downward and
$I_0=I/(16^{74}h^{37})$. The meaning of lower and upper estimates
here and in the sequel is in the same successive limits as max-kernel.

The first row of prefix_gain.ps1, with absolute allowance
$1.2\cdot10^{-8}$, gives $a_0/I_0>.00018395558$. Charge this same
allowance separately to each other row, rounding the subtraction
at the last gate upwards. The six loss ceilings in units $10^{-15}$
are $19622597559,361931136,81761737,5418538,638517677,10427214839$.
This gives $G>.00015281813895$ after the BV-paid modification. It
does not use a prime estimate on any of the eighth-row high strips.

## 2. Recompute the zero-erasure certificate for this new baseline

Because $\langle U_*,\Delta_*\rangle=\|\Delta_*\|^2$, the proof in
erase-null §1 enlarged as in erase-band §1 applies to $U_*$, with
$\Pi$ the projection onto $\mathcal K_E$, $E=56935$.
Take the **one new correction** with array $-\Pi U_*/2$, including
the cell-mass rescaling and permitting repeated primes between
coordinates only in this term. It leaves the new prime numerator
pointwise unchanged. Relative to the baseline just used in (1) the
extra improvement is at least
\[
                \frac{\|\Pi U_{*,0}\|^2}{2I_0},\qquad
                  U_{*,0}=U_*/16^{37}.
\]
The denominator here is still the **original** $2I_0$. The weighted
tail in erase-band (3) changes by the triangle inequality to at most
\[
 W_* \le \big(\sqrt W+\sqrt{r^{E-L} a_0^+}\big)^2
            <.000000793,\qquad r=2399/2400,                                \tag{3}
\]
where $a_0^+$ is the upward unweighted prefix row. Indeed the
perturbation has degree at most $L$, so can be estimated directly
in the weighted input norm. The new harmonic inner products are
computed afresh as follows.

Use $p,x_\omega,y_\omega,\Phi_\omega,g_i,C_i,c,P,z$ of erase-band
§§3–4, reserving $v_i(s)$ for the **single component radial coefficient**
of the lifted companion as in prefix-gain §3, not for a detection.
The $g_i$ here include $c^j/C_i$ as in erase-band. In
$\langle\Phi_\omega,\mathcal T U_{*,0}\rangle$ use the old $d_\omega$
formula **only for $s>L$**. In the added part fix the omitted
coordinate first. The other 36 axes have total $s\le L$ and the
omitted index ranges from 0 to $L-s$. By symmetry add
\[
 \sum_{i=0,1}\sum_{s=0}^L
   \frac{37\,v_i(s)}{16}\Big(\frac{C_i}{16}\Big)^{36} c^{-s}
   \overline{\sum_{j=0}^{L-s} y_\omega(j)}
   [t^s]\Big(\sum_{j<n} g_i(j)\overline{y_\omega(j)}t^j\Big)^{36}.            \tag{4}
\]
No power of $c$ is assigned to the independent omitted axis. The
Gram row denominators do not change.

## 3. New Fourier calculation

Run the two commands of prefix-gain §4, then
**pwsh -NoProfile -File erase_prefix.ps1** (C9863AA5, C# F0512375)
and **py -3 -B prefix_band.py** (38AE05A1). The numerical assumptions
of erase-band §4 are retained. The last script verifies the rational
assembly and uses the previous exact $W,I_0$ enclosures; it is not
an FFT replay.

The arrays of $v_i(s)$ are read in binary64 from prefix_input.bin.
Let $\kappa_{i,s}=37 v_i(s)(C_i/16)^{36}(cz)^{-s}/16$.
The program checks $|\kappa|<.70$ and
$P^{-1}\sum_s|\kappa_{i,s}|<.025$ numerically, so $.71,.026$
are safe upper bounds after the scalar roundoff of erase-band §4.
Form
\[
 B_i^+(l)=P^{-1}\sum_{s\le L}\kappa_{i,s}
                 \overline{\sum_{j\le L-s}y_\omega(j)}e^{2\pi i ls/P}.
\]
In the script the *input* prefix sum is not conjugated; the full
negative-frequency FFT output is conjugated before division by $P$.
Using $A_i(l)$ as in erase-band, add $A_i(l)^{36} B_i^+(l)$ to
the old $A_i(l)^{37} B_i(l)$, whose radial row now vanishes for
$s\le L$. The old alias proof still works, with an extra multiplier
at most $.71\sqrt n$ in place of 5 for (4), by Cauchy. Thus both
alias errors together are below $10^{-11}$.

The previous $\ell^2$ error for the vector $y_\omega$ is at most
$2\cdot10^{-9}$, so each prefix sum errs by less than
$4\cdot10^{-7}$ including its summation, using $\|y_\omega\|_1\le\sqrt n$.
With $.026$ as above, the resulting absolute error on $B_i^+$ is
below $4\cdot10^{-8}$ including scalar and FFT roundoff.
Extend the previous positive cost $C$ by
$\sum (|\widehat B_i^+|+a/9)a^{35}$ using the same
$a=|\widehat A_i|+2\cdot10^{-8}$. The new telescoping term is
bounded by $\sum(36\cdot10^{-8}|\widehat B_i^+|a^{35}
+4\cdot10^{-8}a^{36})$, at most $4\cdot10^{-7}$ times the
increment in the cost. The summation path now has at most $4P$
additions; the ordinary roundoff of summation and powering still
costs less than $10^{-9}$ times $C$. The positive cost sum has
relative error $<10^{-8}$ and is guarded at 500. The script deducts
$8.1\cdot10^{-7}C+2\cdot10^{-10}$ before clipping as in erase-band.
The last output **4096 34991637** gives the new Schur lower bound
$.000034991637$ before (3). The additional credit is therefore
$>.00006379697803$.

## 4. Combined implication only

The two new credits total $>.00021661511698$. The allowance for
the signed three-prime error is half of
\[
 .0019374-.000016559002338+.00021661511698
       -2(.000623769681+\mathrm{tail}).
\]
With the old tail $.000078198295$ this is $>.00036676$ after halving.
Using [tail-envelope.md](tail-envelope.md) and its separate replay
for $\mathrm{tail}=.000000146392$, the sufficient open test is
\[
 \boxed{\liminf_{w\to\infty}\limsup_{X\to\infty}\sum_e
     \mathcal D_{3,e}>-.00044481.}
\]
No claim is made that this hypothesis follows from an improvement
of the comparison terms.
