# Grade-zero 36-shift trial: exact truncated harmonic score and the missing arithmetic

**Not a prime gap proof.** There is an exact finite inequality below.
The arithmetic transfer uses the standard sampled-profile and classical
Bombieri–Vinogradov pairing inputs, not the 168 paper's improved cutoff.
The final signed sum in §4 is **open**. It cannot be discarded.

## 1. A 36-coordinate trial

Use $k=36,\ \rho=.296,\ N=8192,\ h=\rho/N,\ Y=.0985,\ L=10^{12}$
and $n=N-k+1=8157$. Use the full coordinate measure of H
10_preli.tex:7–20, cap 1, in [the pinned source](audit168.md).
Write $t$ for a coordinate's physical length (total size times $\rho$).
Put $j=\lceil t/h\rceil$. Within a nonzero cell expand every physical
fragment by $jh/t$, accepting the coordinate only if the largest expanded
fragment is at most $Y$. Use a recording threshold with physical value
below $10^{-6}$; unrecorded pieces cannot affect this test, as the
expansion is at most two for $j\ge2$ and all fragments fit in cell 1.
Define the value at the point $t=0$ to be zero. Thus only grade zero
is used. By the fragment identity, at fixed $t>0$ the probability of
acceptance is
\[
 p_j=\rho_D(jh/Y).
\]
Indeed imposing a physical cap $Yt/(jh)$ at that size gives this
Dickman density divided by the unrestricted density 1. Thus a cell
has mass $p_j/N$ and conditional downward offset $j-t/h$ uniform
on the unit interval.

The first three rows of [grade036.txt](grade036.txt) divided by $L$
are positive weights $g_r(j)$ in cells $j=1,\dots,n$; the next three
divided by $L$ are **signed** heights $f_r(k),\dots,f_r(N)$. Use zero
elsewhere. If every coordinate passes and $m=\sum j_i\le N$, take
\[
 F=\sum_{r=0}^2 f_r(m)\prod_{i=1}^k g_r(j_i).
\]
Take zero otherwise. It is the square of this sum, not a sum of
squares, that supplies the sieve weight. Total physical support
is at most $\rho$. The cuts have null boundary, and all arrays are
fixed and bounded. The floating-point generator smooth36.py
uses general eigenvectors in a spline span and the parameters of
grade036.py. The stored integers, **not** the optimization
or its repeatability, define the trial.

## 2. Exact reduction to polynomial products

For $a,b\in\{0,1,2\}$ put
\[
 q_{ab}(z)=\sum_{j=1}^n \frac{p_j}{N} g_a(j)g_b(j)z^{j-1},\qquad
 E_a(l)=\sum_{j\ge1}\frac{p_j}{N}g_a(j)f_a(l+j).
\]
Use $E_i F$ to denote integration of the actual coordinate $i$
when the argument is $F$ rather than a degree. With $s$ counting
the sum of the zero-based indices of all or the retained coordinates,
respectively,
\[
 I=\sum_{a,b}\sum_{s=0}^{n-1} [z^s]q_{ab}^k f_a(k+s) f_b(k+s).
\]
Let $c=\lfloor.24999/h\rfloor=6918$. Let $D(t)$ be the CDF of the
sum of $k-1=35$ independent uniform offsets. Then
\[
 J_c=\frac{k\rho}{I}\sum_{a,b}\sum_{s=0}^{n-1}
 [z^s]q_{ab}^{k-1}\, E_a(k-1+s)E_b(k-1+s)
 \{1-D(s+k-1-c)\}.                                                \tag{1}
\]
This is exactly $\rho/I$ times the sum over $i$ of the squared norms
of $E_iF$ restricted to retained physical size $\le ch$. The indicator
acts **after** the marginal; it is independent of the erased coordinate.
The factor in braces is the probability of the cut conditional on
all retained indices and their acceptance. This follows from the
offset law in §1, and not from replacing continuous degrees by upper
integer sums. Outside the CDF's range take 0 or 1 as appropriate;
on it use
$D(t)=\sum_{l=0}^{\lfloor t\rfloor}(-1)^l\binom{35}{l}(t-l)^{35}/35!$.
For the full harmonic score $G$ replace the braces by 1.

## 3. Reproducible integer certificate

Run **py -3 -B grade036.py** with trial37.py available
for its nonnegative, no-carry packed product only. No NumPy or network
required. The text SHA256 is
7294deda6765ce7b154695e16eeb089e428a0751a6cd25038d37b64ec4f5221c.
The verifier uses scale $U=10^{31}$ and computes, with outward rounding,
\[
  .999999999999\le I\le1,\qquad
  \boxed{1.000404597807\le J_c\le1.000404597808},\qquad
  1.038954573706\le G\le1.038954573707.
\]
All three displays are widened to multiples of $10^{-12}$.

Here $v=jh/Y\le nh/Y<3$. The Dickman equation gives $p_j=1$ for
$v\le1$ and, above 1,
\[
 p_j=1-\log v+1_{v>2}\int_2^v\frac{\log(t-1)}{t}\,dt.
\]
Use the positive odd series at $(v-1)/(v+1)\le1/2$ for the logarithm.
The integral, by $z=(t-2)/t$, equals
\[
 \sum_{r\ge1}\frac{2}{r+1}
       \left(\sum_{\substack{l\le r\\l\ {\rm odd}}}\frac1l\right)
       ((v-2)/v)^{r+1}.
\]
Every coefficient is at most 2, the argument at most $1/3$.
After 60 log terms and 90 integral terms, both omitted tails cost
less than $1/U$ by the checked geometric bounds. Flooring each term
therefore costs at most 61 or 91 units including the tail.

Each $q_{ab}$ is bounded coefficientwise in units $1/U$; multiply
only nonnegative arrays, rounding down/up after each truncated
convolution. Packing uses a byte width with at least the sum of the
two maximum entry bit lengths plus the bit length of the shorter
array, so no carry between adjacent coefficients is possible.
Compute each $E_a$ by reversing the signed height list and convolving
its positive and negative parts separately against $p_jg_a(j)$, using
opposite mass endpoints in the subtraction. Unscaled erasures have
denominator $NUL^2$. At the final signed products take extrema of the
four endpoint products, before adding both copies when $a\ne b$.
The denominators of $I$ and the raw marginal sum are respectively
$UL^2$ and $U(NUL^2)^2 35!$; divide outward by $I$.

## 4. A sufficient signed inequality for 162

For instance take the tuple
$0,2,6,8,12,18,20,26,30,32,36,42,48,50,56,62,68,72,78,86,90,96,98,102,110,116,120,128,132,138,140,146,152,156,158,162$,
verified by diameters.py. It is the first 36 elements
of the admissible tuple of [audit168.md](audit168.md).

Use H 10_preli.tex:22–38,53–68 (or the cited underlying pairing
results with their wheel and limiting conventions). On one allowed
wheel class over $[x,2x)$, let $A(n)$ be the divisor sum from $F$
and $D_x=\sum' A(n)^2$. At tested position $i$ take the **exact
discrete** harmonic marginal and split it by the retained physical
size of the root at $ch$, producing divisor sums $S_i$ on $\le ch$
and $L_i$ on $>ch$. On $n+h_i$ prime their sum equals $A(n)$.
With all limits using the underlying wheel convention define
\[
 \langle U,V\rangle_x
 =D_x^{-1}\sum_i\sum_n'1_{\mathbb P}(n+h_i)U_i(n)V_i(n).
\]
Since $2\rho<1$ the ordinary norm has the usual asymptotic.
The short-square moduli are at most $Wx^{2ch}$, where $2ch<.5$
with fixed positive retreat. The classical discrepancy bound and
ordinary prime pairing give $\langle S,S\rangle_x=J_c+o(1)$
(in the iterated limit). Also the geometric cross term of short and
long retained root restrictions is exactly zero, by disjoint supports.
This does **not** give zero on primes: their mixed moduli can extend
to exponent $ch+\rho$.

The actual prime score is
\[
 J_c+2\langle S,L\rangle_x+\langle L,L\rangle_x+o(1).
\]
In particular a sufficient open condition is
\[
 \boxed{\liminf_{w\to\infty}\limsup_{x\to\infty}
           \langle S,L\rangle_x>-.000202298903.}                   \tag{2}
\]
Here $w$ denotes the wheel cutoff for the fixed-wheel version;
with a slowly growing wheel one uses its corresponding subsequence
limit instead. Strictness and nonnegativity of the last square would
then give score $>1$ for arbitrarily large $x$, hence at least two
hits and $H_1\le162$. An even weaker sufficient condition retains the
last square in the test. Neither has been proved. In particular, the
upper endpoint $ch+\rho$ exceeds the improved strong range of
[cell14666.md](cell14666.md), and being grade zero alone does not
supply the strong prefix tests.
