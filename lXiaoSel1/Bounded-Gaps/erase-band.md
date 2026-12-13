# Long zero-erasure corrections via a weighted variance frame

**Paper and finite calculation, not an unconditional prime-gap bound.**
Use [max-kernel.md](max-kernel.md) §1 and the same 37 coordinates, actual
gates and signed sums throughout. This replaces [erase-null.md](erase-null.md)
§§2–5, not an additional credit. In the open sufficient condition for 168
we obtain, subject to the calculation below and the upstream estimates,

\[
 \boxed{\liminf_{w\to\infty}\limsup_{X\to\infty}
          \sum_e\mathcal D_{3,e}>-.00022358.}                                  \tag{1}
\]

The arithmetic statement **inside this box remains open**. The price
of the old five-prime and higher layers is not recomputed for a changed
distribution problem: the prime numerator is pointwise unchanged.

## 1. A larger nullspace

Use the first section of erase-null verbatim with the *one* change
that the total coordinate degree bound on the correction is
$E=56935$ instead of $n$. Thus $k=37$, $N=32768$, $n=N-36$,
$h=.287/N$, each coordinate takes values $0,\ldots,n-1$, and
$\mathcal K_E$ consists of arrays with every single-coordinate sum
zero, supported on $|x|=\sum_i x_i\le E$. Let $\Pi$ be its ordinary
orthogonal projection and keep the physical correction (2) in
erase-null with $B=\Pi U$. The cellwise mass rescaling and the permission
for primes to repeat **between** coordinates are essential. Every prime
in a single coordinate is still at most $X^{.287}$, so the same prime
detection identity applies exactly. Each correction tuple has product
at most $X^{(E+37)h}<X^{.499}$; all CRT floor errors for its square are
$O(X^{.998+o(1)})$ as before by the fixed-fold divisor bound. Local
diagonalization errors and the gate-loss square completion of that
section are otherwise unchanged. There is no such long correction
to be dispersed on products of three, five or more primes.

Divide $U$ by $16^{37}$ and use counting norm, writing the rescaled
array as $U_0$, $I_0=\|U_0\|^2$. In particular the old and new
normalizations give the same *relative* guaranteed improvement
$\|\Pi U_0\|^2/(2 I_0)$.

## 2. A contraction controlling the whole radiating band

Put $r=2399/2400$, $S_j=\sum_{x=0}^j r^{j-x}$,
$m_j(f)=\sum_{x=0}^j r^{j-x} f_x/S_j$,
\[
 (L f)_0=0,\qquad
 (L f)_j=\sqrt{r S_{j-1}/S_j}\,(f_j-m_{j-1}(f)),\quad 1\le j<n.
\]
Adding one sample to a weighted mean gives the prefix identity
\[
 \sum_{y\le j} r^{-y}|(L f)_y|^2
 =\sum_{i\le j} r^{-i}|f_i|^2-r^{-j}S_j|m_j(f)|^2.                            \tag{2}
\]
Take the final prefix to see weighted contraction. For ordinary
contraction sum the prefix identities with weights $\lambda_j r^j$,
where $\lambda_j=1-r$ for $j<n-1$ and $\lambda_{n-1}=1$; indeed
$\sum_{j\ge i}\lambda_j r^{j-i}=1$. By polarization, $K=L^*L$ satisfies
\[
 (K f)_i=f_i-\sum_{j\ge i}\lambda_j r^{j-i}m_j(f).
\]
In particular $J=1-K$ (identity minus $K$) is symmetric, entrywise
nonnegative and stochastic; $J$ and $K$ have operator norm at most 1.

Write $\mathcal T=L^{\otimes37}$. Tensor both contractions. Every
row of $\mathcal T$ at $|y|\le E$ lies in $\mathcal K_E$ by lower
triangularity and zero row sums. Thus
\[
 \|\Pi U_0\|^2
 \ge\|1_{|y|\le E}\mathcal T U_0\|^2
 \ge\|\mathcal T U_0\|^2-W,\qquad
 W=\sum_{s<n}r^{E-s}\sum_{|x|=s}|U_0(x)|^2.                                   \tag{3}
\]
For the last step bound $1_{|y|>E}$ by $r^{E-|y|}$ before contracting.
This is a genuine tail deduction, not an assumption of exact
support at the output. The extension in §1 is what makes it cheap.

## 3. Harmonic witnesses and upper Gram rows

Let $G_i(j)$ be the midpoint factors rounded to $10^{-9}$ in
erase-null §1, $F_i(s)$ the corresponding signed radial rows divided
by $10^{13}$, $C_0=14.5,\ C_1=15.375,\ c=12287/12288$. Redistribute
the normalization by
\[
 g_i(j)=G_i(j)c^j/C_i,\qquad F'_i(s)=F_i(s)(C_i/16)^{37}c^{-s}.
\]
Then $U_0=1_{|x|<n}\sum_{i=0,1} F'_i(|x|)\prod_j g_i(x_j)$.
Put $p=g_0$, $x_\omega(j)=p(j)e^{2\pi i\omega j/N}$,
$y_\omega=Kx_\omega$, $\Phi_\omega=\mathcal T x_\omega^{\otimes37}$.
Use the Hermitian convention conjugate-linear in the first slot.
For $\omega\bmod N$ put
\[
\begin{split}
 d_\omega&=\langle\Phi_\omega,\mathcal T U_0\rangle
   =\sum_{i=0,1}\sum_{s<n} F'_i(s)[t^s]
      \Big(\sum_{j<n} g_i(j)\overline{y_\omega(j)}t^j\Big)^{37},\\
 \Gamma_\omega&=\sum_{\nu\bmod N}|\langle\Phi_\nu,\Phi_\omega\rangle|
   =\sum_{\nu\bmod N}\Big|\sum_{j<n}
       p(j)y_\omega(j)e^{-2\pi i\nu j/N}\Big|^{37}.
\end{split}
\]
For any coefficients supported on any selected rows the Gram
inequality
$\|\sum a_\omega\Phi_\omega\|^2\le\sum |a_\omega|^2\Gamma_\omega$
follows by $2|ab|\le|a|^2+|b|^2$. Apply it with $a_\omega=d_\omega/
\Gamma_\omega$ on the selected frequencies and their conjugates
(omit zero Gram rows). Cauchy and real symmetry give
\[
 \|\mathcal T U_0\|^2\ge
 D_*:=2\sum_{\omega=25}^{4096}\frac{|d_\omega|^2}{\Gamma_\omega}.             \tag{4}
\]
Conjugates are distinct here; dropping the unselected frequencies
does not treat the chosen ones as orthogonal.

## 4. Finite evaluation and error budget

Run in this directory, with no Python optimization:

* **pwsh -NoProfile -File erase_band.ps1** (8686A3E0; C# EC77EA53).
  Last two columns of the final row must be **4096 35026212**.
  The C# computation uses binary64 and is not an exact integer replay;
  the following is the analytic margin used for it.
* **py -3 -B erase_band.py** (DB693C66). This is an independent
  exact-integer calculation of the scale and weighted tail, **not**
  a second evaluation of the FFT. It takes $35026212$ from the preceding
  run. Both scripts check the frozen trial, section9.txt C6A9B239.

Put $P=8N$ and $z=8191/8192$. At each frequency suppress $\omega$ in
the notation and form
\[
 A_i(l)=\sum_{j<n} g_i(j)\bar y_j z^j e^{-2\pi i jl/P},\qquad
 B_i(l)=P^{-1}\sum_{s<n} F'_i(s)z^{-s} e^{2\pi i ls/P}.
\]
Then $\sum_{i,l} A_i(l)^{37}B_i(l)$ gives $d_\omega$ plus aliases
with degree $s+aP$, $a\ge1$. Since $\|g_i\|_2<1$, $\|y\|_2\le1$,
the un-tilted polynomial in §3 has coefficient absolute sum at
most 1 even after the 37th power. Each alias has multiplier at most
$5 z^P$, using $\sup|F'_i|\le5$. Both rows cost $<2\cdot10^{-13}$
in total. Taking a circular convolution without this tilt and
deduction would not justify (4).

Here are details of the floating assumptions and tolerances, to
permit reproduction or replacement with interval arithmetic. Assume
ordinary IEEE binary64 nearest rounding, including the square root,
unit roundoff at most $1.12\cdot10^{-16}$. One may add $10^{-307}$
absolute roundoff per real operation at underflow. In magnitude
calculations its square root costs $<10^{-152}$, negligible even
when summed over all frequencies. The recurrences before raising
to powers have only bounded amplification (at most $n^2$ on the two
prefix scans and $P$ per FFT), and taking powers below concerns
numbers of modulus at most $1.000001$. No exponent is near overflow.

1. Midpoint floors use checked integer operations, numerator
   $<4\cdot10^{16}$, and the radial integers satisfy $|v|\le10^{14}$.
   The largest phase index before masking is $<2^{31}$. Positive
   scalar preparation (including repeated $c,z$ and reciprocals)
   has relative error $<3\cdot10^{-11}$: expand each path as a product
   of fewer than $2\cdot10^5$ unit errors or their inverses, counting
   the rounding of each copy of the base. The guards on the computed
   squared norm $<.9999$, radial values $<4$ and tilted radial values
   $<90$ therefore imply the true bounds $1,5,91$ used here. Summing
   the norm introduces less than another $4\cdot10^{-12}$ relative.
2. The quadrant-reduced twiddles use the sine and cosine Taylor
   polynomials through degrees 25 and 24, with omitted terms
   $\le1.571^{26}/26!<4\cdot10^{-22}$. The decimal $2\pi$ entry is
   within $10^{-15}$ (for instance by Machin's formula with alternating
   tails). The angle error is $<10^{-15}$; each absolute term sum
   is below 3 and each path through the 12-step recurrence, including
   summation, has fewer than 70 roundings. Thus the complex twiddle
   error is below $10^{-13}$. A butterfly costs at most
   $2\cdot10^{-13}$ times the sum of the two input moduli; in 18 stages
   an output error is at most $5\cdot10^{-12}$ times the input
   $\ell^1$ norm.
3. In the two scans for $Kx_\omega$ the coefficient of each input
   to the subtracted part is a sum of nonnegative paths for $J$.
   In the forward scan, both the numerator path and each positive
   denominator path use at most $4n+4$ unit roundings, counting the
   error in $r$ every time; the reverse scan costs at most as much.
   Allowing $10^6$ unit factors or reciprocals per combined path
   suffices, with the denominator compared by its positive input
   expansion. Thus, including the original phases and the last
   subtraction, each absolute error is below
   $10^{-9}(p+Jp)_j$, up to the negligible underflow allowance.
   This is $\le2\cdot10^{-9}$ in $\ell^2$. By Cauchy the resulting
   product inputs to the Gram and $A$ transforms err by
   $<3\cdot10^{-9}$ in $\ell^1$, with exact norms $\le1$.
   For $B$ the input norm after normalization is
   $\le91 n/P<12$. Thus **every** complex $A,B$ or raw Gram entry
   before taking powers errs by less than $10^{-8}$. This includes
   evaluating a magnitude where needed.
4. For the Gram row take each computed magnitude plus $2\cdot10^{-8}$,
   raise to power 37, sum and enlarge by a factor $1+10^{-8}$ and
   an additive $10^{-12}$. All operations in that bound are positive
   and fewer than $N+100$ roundings along a path before the enlargement.
   This is an upper denominator, also if the exact row vanishes.
   For the numerator let $a=|\widehat A|+2\cdot10^{-8}$ and accumulate
   $C=\sum (|\widehat B|+a/40)a^{36}$ over both rows. The difference
   between the exact tilted sum and the exact sum on computed inputs
   is bounded by
   \[
      10^{-8}\sum(37|\widehat B| a^{36}+a^{37})\le4\cdot10^{-7} C
   \]
   by telescoping. Formally one can take $a$ with the *computed*
   magnitude; the guard still dominates both complex moduli. Roundoff
   in $|\widehat B|$ here costs $<10^{-12}C$ with the negligible
   underflow term. The positive sum $C$ has relative error $<10^{-8}$
   even counting all $2P$ additions. The complex-power product paths
   (at most 37 factors, each complex product with absolute roundoff
   $\le10^{-15}$ times the product of input moduli), followed by
   $2P$ additions, cost $<10^{-10}C$ in absolute error since
   $\sum |\widehat B||\widehat A|^{37}\le1.000001 C$. The guard $C\le100$
   suffices for absolute rounding of the final magnitude and clipping.
   The script subtracts $8.1\cdot10^{-7} C+10^{-10}$ before clipping
   at zero, more than sufficient including aliases. Remaining positive
   operations and summation in (4) are covered by multiplication by
   $1-10^{-8}$ before flooring in units $10^{-12}$.

Finally, the exact convolution script computes $\sum_{|x|=s}|U_0|^2$
from the three ordered profile pair types, rounding each product sum
outwards according to the **sign** of its radial coefficient as in
erase-null §3. A raw power uses the input sequence
$G_i(j)G_{i'}(j)/500$ in units $10^{-41}$, so restore $500^{37}/16^{74}$
and the two radial scales. The powers of $r$ in (3) round upward at
each step in the same units. The results are
\[
 \begin{split}
 .268029188709584&<I_0<.268029188709585,\\
 W&<.000000759640325,\qquad D_*\ge .000035026212,\\
 (D_*-W)/(2I_0)&>.000063923208960 .
 \end{split}
\]
Adding this one credit to $.000383249648259$ in max-kernel §1 gives
more than $.000447172857219$, which proves the **implication** (1)
with the unchanged factor of two in front of the remaining signed
error, not the needed lower bound on that error.
