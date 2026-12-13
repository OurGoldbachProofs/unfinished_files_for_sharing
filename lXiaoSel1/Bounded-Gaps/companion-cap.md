# Charging a nonhereditary cut on the companion and nowhere else

This note prices [two-pockets.md](two-pockets.md) (1) for the trial
of section9.md. It is a statement about one harmonic debit, not
the prime discrepancy.

## 1. Why the cut may be on just one side

Keep the root and companion on the **same** family of small-prime
lower gates, hereditary under inserting an extra coordinate.
The companion is further multiplied by the test
\[
     Y(\mathbf d)=\sum_{p\mid d_1\cdots d_{36},\, p>X^{.036}}
                         \log_Xp\le\lambda=.187 .
\]
Do not apply this upper cutoff to the root. On a retained label
passing all tests, the first-order erased root is the uncut
$V_i+o_w(1)$ of pair37.md §2, because the shared lower gates
are hereditary; a failing label contributes zero to *both* the
mixed and companion-square credits in that contraction. The ordinary
square does not increase over the uncut norm $I$. By a union bound
it therefore suffices, in addition to the common gate charges, to
deduct
\[
 \limsup_X \frac{37}{I}\int V_i^2\ 1_{Y>\lambda}\,d\mu_X^{36} .                \tag{1}
\]
Higher coincidences cost $O(1/w)$ in the primitive model as in
trial37.md. On the extended product of independent coordinate
measures, use the sum with multiplicity across coordinates; it
agrees on disjoint labels. Nothing here authorizes cutting just
the primed progression error after the score comparison. The
extra test applies to **every occurrence** of the companion,
including the full prime-square credit and all subsequent strips.
The high erased **root** square price does not change; the high
companion-square upper price can only decrease in the model.

## 2. Large primes as marked variables

Write $h,D,G_{a,j},C_{a,l},g_a$ as in pair37 with the section9
substitution, $g_a(x)=b_a+(1-b_a)/(1+c_a x/R)$ for $x\ge0$,
$A_a=c_a/R$. Set $k=240$, $T=.24999$. A retained label has
$\sum \log_X d_i\le T$. Its large primes, called marks here,
each exceed $X^{.036}$, so there are at most six with multiplicity.
Write the $i$th coordinate logarithm as $y_i+u_i$, where
$y_i$ is the mark sum and $u_i$ the residual integer exponent.
The cell function there is bounded by $(1+A_a h/2)g_a(y_i+u_i)$:
move the argument to the midpoint and use the relative variation
of the linear denominator. The integer midpoint flooring decreases
this value. Bound the square of the sum of the two profiles by
twice the sum of squares.

At fixed marks one may insert
\[
       \exp\{k(T-Y)-k\textstyle\sum_i u_i\}\ge1
\]
on the retained support. First take the supremum of $C_{a,l}^2$
over $l<m$ with $(l+36)h>\lambda$, then drop the remaining
support constraint on the residual integers. This disregards
the small-coordinate cutoff, coprimality to the marks and exclusions
of extra large factors in the residuals, all on the nonnegative
side. For an unmarked coordinate we may use
\[
     J_a=\int_0^\infty e^{-ku}g_a(u)^2\,du.
\]
For a nonempty mark block of sum $y$ we may use $g_a(y)^2/k$,
decreasing with $y$. These bounds precede the common midpoint
factor squared. They follow by splitting the squarefree weight
$\mu^2(d)/\varphi(d)$ over the marks and the remaining integer.
The residual harmonic law, normalized by $K$, converges on
$[0,T]$ to Lebesgue measure by trial37 §3; we may first integrate
on this fixed interval and then bound by the positive integrals
through infinity. There is no requirement of convergence on an
unbounded interval. The mark of exponent $y$ has limiting measure
$dy/y$ by Mertens, since its exact mass is $1/(p-1)$. In ordering
each block of $j$ distinct marks one divides by $j!$ **before**
extending to repetitions.

## 3. A directed finite comparison

Use $m_*=20000$, each single mark in bin $i=\lfloor m_*y\rfloor$
having mass at most $1/i+o(1)$. Put
\[
    W(z)=\sum_{.036m_*\le i<Tm_*}\frac{z^i}{i},\qquad
    B(z)=\sum_{j=1}^{6}\frac{W(z)^j}{j!}.
\]
All polynomials can be truncated to degrees $<\lceil Tm_*\rceil$.
For a component $a$ form the nonnegative polynomial
\[
    L_a(z)=(1+A_a h/2)^2
       \left(J_a+\frac1k\sum_{i>0}[z^i]B(z)\,
            g_a(i/m_*)^2\,z^i\right).
\]
Finite sums commute with the limit. On a contributing tuple the
sum $i$ of all lower bin indices satisfies
$i>\lambda m_*-6$ and $Y\ge\max(\lambda,i/m_*)$.
Allowing a tuple with more than six marks in the upper bound can
only increase it. Therefore (1) is at most
\[
 \frac{2\cdot37(h/D)^2}{I}
 \sum_{a=0}^1
 \left(\max_{\substack{l<m\\(l+36)h>\lambda}} C_{a,l}^2\right)
 \sum_{\lambda m_*-6\le i<Tm_*}
    e^{k(T-\max(\lambda,i/m_*))}\,[z^i]L_a(z)^{36}.                            \tag{2}
\]

Run **py -3 -B -u companion_cap.py**. For $J_a$ the decreasing
integrand uses a left sum with step $1/500000$ until $ku\ge20$,
then the exponential tail alone, updating powers by upward
rounding. Exponentials use the directed recurrences in gated_check.py;
all arguments here are in $[0,25]$. The polynomial unit is $10^{-30}$,
and each entire $L_a$ is additionally scaled by $10^4$ before the
power, undone *after* the power. The exact input vector is pinned
in the script. The trial's lower $I$ is from pin37.compute with
the signed profiles and data set by section9.py. Results rounded up:

|component|$10^{12}J_a$ ceiling|$10^{15}$ times the debit|
|--:|--:|--:|
|0|1023313028|84061416655|
|1|1057677444|5771060292|

The new debit is thus **at most .000089832476947**. Common
lower-gate prices must still be paid, as must the actual
mixed-prime error. This proof does not alter those obligations.
