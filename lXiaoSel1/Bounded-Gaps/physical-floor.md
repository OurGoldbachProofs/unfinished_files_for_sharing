# A floor for the naïve physical Cauchy charge on the old last row

**Scope.** This is a real positive-projection calculation for the
original section9.md trial and its **unrefined** last three-prime
row. It does not transfer unchanged to section7.md, which has new
weights and a different partition. It puts a lower bound on the
cost of one proof method, **not** on the signed error or its
absolute value.

## 1. Claim and projection

Let $\mathcal T$ consist of the original section9 three-prime
products on the last row. Their sorted actual prime exponents have
\[
       .067<x_1\le x_2\le x_3<.48915,\qquad x_1+x_2+x_3=1 .
\]
All proper pairs are then above .51085, so the no-divisor condition
is automatic. On $\mathcal T$ let $A_i=H^+_{i,.067}/K$,
$B_i=J^+_{i,.067}$, and for any subset $S$ use
\[
 \langle U,V\rangle_S=
 \frac{K^2}{MI\log(2X+176)}
   \sum_i\sum_{\substack{t\in S\\t\equiv b+h_i\bmod W}}
     (\log t)U_i(t)V_i(t).
\]
The original $\mathcal D_{3,.067}=2\langle A,B\rangle_{\mathcal T}$.
The Cauchy charge on the *whole* row satisfies
\[
      \liminf_w\liminf_X
        2\|A\|_{\mathcal T}\|B\|_{\mathcal T}>.00020.                          \tag{1}
\]
This alone exceeds the old row-combined .00012738 allowance.
One cannot certify that old test by applying Cauchy just at
the whole-row level and spending only that budget, even with
arbitrarily tight upper bounds for each individual square. One
can change rows or estimate signed sums; (1) does not address
either modification.

Let $S$ further require $.48903<x_3<.48915$. Define an auxiliary
probe $C_i$ with the 36-coordinate coefficients $E_iU$ of pair37,
**extending the cell formula** $(h/D)\sum_a C_{a,l}\prod g_{a,j}$
beyond $l<m$ to $l<n$. Restrict its upper retained radius to
$(.250005,.250066]$ and impose all four original gates plus
a fifth test: small-prime mass through .00004 at least .00036.
Use the usual physical $\psi_{\mathbf d}$ on the 36 coordinates.
The indicated radius uses cells 28509 through 28515 inclusive.
Every probe label is a passing retained label for $A_i$:
the original high-root boundary is $.499995-T=.250005$ and
every erasure-coordinate insertion preserves the original gates.

## 2. Genuine underlying distribution

The products $A_i C_i$ and $C_i^2$ on $S$ have selected moduli
of exponent at most $.537067$ once $W\le X^{.000001}$.
Through $.013,.002,.0006,.00015,.00004$, selected mass is at least
\[
   s-.537067+(.071,.032,.011,.003,.00036)
\]
at exponent $s$; the last test is needed on only one factor.
Apply the balanced proof in strip37 §3 with a private target
$s-\alpha+.000002$ at short exponent $\alpha=x_3\ge.48903$.
Ordinary bilinear BV applies up to $.4999995$, leaving explicit
positive Poisson exponent $2s-1+.000002$ above that point.
The five overshoots are the five cutoffs, changing at
$.518067,.528067,.534667,.536857$. The first mass is enough,
and each change is when the guaranteed finer mass reaches
the prior cutoff. At the upper end of every range,
\[
           6s-2.5(.48903)+3.5(.000002+d)\le1.999974
\]
where $d$ is the overshoot. Below $.5001$ it is $<1.91$.
Thus the large-modulus estimate with SW prime-product bins
applies on the entire set $S$. For $B_i^2$ on $\mathcal T$,
ordinary bilinear BV suffices since $2T<.5$ and each largest
prime has exponent at least $1/3$. The labels are tested with
the coherent colors as in trial37; all the primes of $t$ are
above $X^{.067}$, so the coprime-mean masks may be dropped with
vanishing normalized error.

Consequently, in the primitive contractions of trial37 §3,
$\langle A,C\rangle_S$ and $\|C\|_S^2$ are equal up to
$O(1/w)+o_w(1)$. Indeed on a matching retained label, the root
erasure after dividing by $K$ is exactly the uncut erasure up
to uniform $o_w(1)$ by the fixed cell moments and hereditary
property; insertions hitting the other labels are in the
$O(1/w)$ higher coincidences. The measure on $S$ simply
multiplies the corresponding gated harmonic strip energy.
This needs no estimate for the full square of $A$. Positivity of
$\|A-C\|_S^2$ gives
\[
     \|A\|_{\mathcal T}^2\ge
        2\langle A,C\rangle_S-\|C\|_S^2
        =\|C\|_S^2+O(1/w)+o_w(1).
\]

## 3. Directed checks

The ordinary three-prime mass with largest exponent in $(a,b)$ is
\[
  \int_a^b\frac{1}{z(1-z)}
       \log\frac{1-z-u(z)}{u(z)}\,dz,\qquad
                     u(z)=\max(.067,1-2z).
\]
This is the ordered logarithmic density of profile-dual.md §4:
integrate $x_1$ from $u(z)$ to $(1-z)/2$. For an interval of
integration use the left endpoint for $u$, the right for $z$
in the denominator and logarithm, and zero if the resulting
logarithm is negative. Otherwise take the first nine terms of
the positive odd-power series for $2\operatorname{atanh}$.
This gives lower bounds .596250280861 on $\mathcal T$ by 1000
pieces, .000907698871 on $S$ by one.

For $C$ use the **lower** directed energy of the indicated cells,
and the signed-profile failure charge of pair37 §3 on precisely
these cells, including the fifth test with $\kappa=55000$ and
tilts 20,40. This is a full erasure profile restricted by
retained-label gates, so it needs no additional partial-erasure
correction. All other parameters are those of section9.
For $B$ use its lower energy above $.212995$ through $l<m$
and subtract the previously proved global .000018358131961 debit.
The resulting lower floors are respectively .000135377299 and
.189902485841. Thus (1) follows by squaring and multiplying the
two mass and two energy bounds, with a factor four.

Run **py -3 -B physical_floor.py** (SHA256 CBA9F5D3...).
This argument has not been independently checked. In particular
the crucial projection was on a portion that can now be removed
by the better distribution statements of two-pockets.md. This
illustrates why (1) is specific to an *unrefined* Cauchy split.
