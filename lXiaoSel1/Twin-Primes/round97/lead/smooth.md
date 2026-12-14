# R97r · A fixed smooth signed square with the sharp absolute order scale

**Result and limits.** We change the fixed-shift test, not the sample. For the new test the true absolute tail is almost factorial. We obtain its exact scale on both sides, including a lower bound on primes at the other endpoint. This still gives **no sign estimate for the low orders**. Inputs are [R97n](order-tail.md) (BV with the one-dimensional lower sieve), [R97o](jumps.md) (square transfer and integrated finite differences), [R97m.2](parity-square.md), and the cumulative bounds in [LD52](../long-divisors/reclaim.md). The small two-root majorant used below is also proved in [R97r-Q §4](../repository/joint.md), independently of the latter's distribution results. No external priority or formal verification is claimed.

## 1. Statement

Fix \(h=2\) or \(-2\) separately. Use \(L=\log X,\ v_d=\log_X d,\ P=1_{\mathbb P}\),
\(H=2X L^{-2}\prod_{p>2}(1-(p-1)^{-2})\) and
\([A]=H^{-1}\sum_{X<n\le2X}P(n+h)A(n)\), \(B_X=[P(n)]\).
Here \(\omega\) counts distinct primes, \(\Omega\) counts with multiplicities,
and \(\lambda=(-1)^\Omega\). For the single explicit \(C^\infty\) function
f below, \(f(0)=1,\ f|_{[.48,\infty)}=0\), put
\[
 R_f(n)=\sum_{d\mid n}\mu(d) f(v_d),\quad
 U_X=[\lambda R_f^2],\quad E_J(X)=[1_{\omega(n)>J} R_f^2].
\]
Write \(E_J^+=\limsup_X E_J(X),\ E_J^-=\liminf_X E_J(X)\).
With the z of LD52 (5) at \(a=.48\), we have
\[
 \boxed{\begin{split}
 \liminf_X\{U_X+(1+z^2)B_X\}&>.20570236722,\\
 E_{90}^+ &<3.81\cdot10^{-10},\\
 \lim_{J\to\infty}\frac{J}{\log\log J}(E_J^\pm)^{1/J}&=2e .
 \end{split}}                                                       \tag{1}
\]
For the lower estimate of the last line one can even keep just squarefree n of
orders \(J+2\) through \(J+501\). For a class of other fixed transitions §5
gives an obstruction to improving the constant \(2e\).

In particular \(\liminf_X[1_{\omega\le90}\lambda R_f^2]<.2057023668\)
would suffice, by taking the **same** subsequence in (1). We have not proved this.
The truncation here approximates the **entire signed convolution on both sides**.
A one-sided sufficient test could already be made artificially shorter by
discarding positive even orders and bounding all odd errors by an upper sieve.
That would not approximate \(U_X\). The absolute order estimates are after
combining all terms on n, not after taking absolute values in the expansion
\[
 U_X=H^{-1}\sum_{\substack{X<Gdem\le2X\\ \mu^2(Gde)=1}}
       P(Gdem+h)\,\mu(G)\lambda(m) f(v_{Gd})f(v_{Ge}),\qquad m>X^{.04}G .
\]
Here the common divisor G is extracted exactly as in R97m.2 (4);
m need not be coprime to Gde. The term \(G=d=e=1\) still contains \(-B_X\).

## 2. Smoothing without moving the two endpoints or growing the radius

Take LD52 §3 with \(K=3.243310,\ a=.48\), first positive knot \(b=.2057\),
last \(d=.3048\), and its 992 positive masses \(w_i\) at \(t_i\).
Write \(G_0=Y/Y(a)\) on \([0,a]\), extended by 1 afterwards,
\(g_0=G_0',\ c_0=g_0(0+),\ I=\int_0^\infty g_0^2,\ z=G_0(d)\).
This G is unrelated to the common divisor. The slopes of Y are positive,
nonincreasing, and after the last knot exceed
\(1-2d\sum w_i/K>.80\), since \(Y(x)\le x\).
Thus \(1/a\le c_0\le1/b<5,\ g_0(d+)>.80c_0,\ G_0(b)\ge b/a\).
Use the continuous piecewise linear extension of \(G_0\) to the left with slope \(c_0\).

Fix \(\delta=10^{-12}\). Define positive widths
\[
 \tau_1=\delta/2,\quad
 \tau_{i+1}=\delta\,2^{-u-1}\left(\frac1{\log_2(u+2)}
                          -\frac1{\log_2(u+3)}\right)
       \quad (2^u\le i<2^{u+1},\ u=0,1,\ldots).
\]
They sum to \(\delta\), and for \(i\to\infty\)
\(\tau_i\asymp_\delta 1/(i\log i\,(\log\log i)^2)\) by the mean-value theorem.
Let T be the sum of independent uniforms on \([0,\tau_i]\), with probability
law \(\nu\) and mean \(s=\delta/2\). This law has a smooth density:
differentiating any fixed number of the first factors once gives a finite
measure and convolving the next two gives a continuous density, preserved by
the remaining probability measure. Set
\[
 f(x)=\frac{\mathbb E(1-G_0(x+T))}{1-c_0s},\qquad
 G_*(x)=1-f(x),\quad g_*=-f'.
\]
The support of f on the positive axis is within the original radius.
For \(b\le x\le d\),
\[
 (1-c_0s)(G_*(x)-G_0(x))\ge s(g_0(d+)-c_0(1-G_0(x)))>0.
\]
Indeed \(x+T<a\) and \(1-b/a<.80\). Monotonicity now pays the **old** step
lower test with values \(G_0(t_i)^2\) from each \(t_i\) up to the next,
and \(z^2\) from d onwards. On true semiprimes with smaller exponent x
the square is \(G_*(x)^2\). Summing the nonnegative differences of the
step test against the true cumulative lower bounds gives
\([1_{\Omega=2}R_f^2]\ge\sum w_iG_0(t_i)^2-z^2 B_X+o(1)\).
There is no new coefficient \(G_*(d)^2\) on B.

Jensen gives
\[
 I_*=\int_0^\infty g_*^2\le\frac{I-c_0^2s}{(1-c_0s)^2}
       \le I+\frac{c_0^2s}{(1-c_0s)^2},
\]
using \(I\le c_0\). The odd composite leakage is at most
\(K(I_*/2-1)+o(1)\) by the reflection isometry and true cap of R97m.2 §1.
The transfer holds for this smooth test: use the \(r=1\) representation
in §3 and [R97o §2](jumps.md), then the isometry for \(g_*\) by \(L^2\)
continuity. In particular repeated primes have vanishing square price.
Thus the old LD52 (5) lower endpoint \(>.20570236725\) decreases by at
most \(K c_0^2s/(2(1-c_0s)^2)<2.03\cdot10^{-11}\), as claimed.

## 3. Explicit upper bound at any fixed order; optimization as the order grows

For every integer \(r\ge1\), on \(x\ge0\),
\[
 f(x)=\int (t-x)_+^r\,dc_r(t),\qquad
 dc_r(t)=\frac{(-1)^{r+1}}{r!} f^{(r+1)}(t)\,dt,\qquad
 \|c_r\|\le C_r:=\frac{c_0}{1-c_0s}
                   \frac{2^{r-1}}{r!\prod_{i<r}\tau_i}.
\]
This is integration by parts and \(r-1\) differentiated uniforms applied to
the positive second-derivative measure of \(1-G_0\), whose mass is \(c_0\).
All \(c_r\) are supported in \([b-\delta,a]\subset[a_0,1-a_0]\), \(a_0=.2\).
Consequently
\(\log C_r\le r(\log\log r+2\log\log\log r+O_\delta(1))\).

Write \(\beta=2/(2r+1)\). Binomial expansion of the positive integral
[R97o (4)](jumps.md) after the substitution \(w=\log(1+\xi^2)\) gives
\[
 M_j(1)=\frac{(r!)^2}{(2r+1)!(2r+1)\pi}\,\beta^j B_{r,j},\qquad
 B_{r,j}=\sum_{m\ge0}\frac{(r+3/2)_m}{m!}
         \left(1+\frac{m}{r+1/2}\right)^{-j-1},                    \tag{2}
\]
where \((u)_m\) is the rising factorial. For \(j\ge r+2\),
\[
 B_{r,j}\le e^{r+1}\left(1+\frac{r+1/2}{j-r-1}\right).
\]
Indeed bound the coefficient by
\({m+r+1\choose r+1}\le e^{r+1}(1+m/(r+1))^{r+1}\), and sum the
decreasing majorant by its first term and integral. For \(r=2,\ j\ge10\)
one can instead take \(B_{2,j}\le1+2.5/(j-7.5)\le2\), using
\((1+m)^3\le(1+m/2.5)^{7.5}\) as coefficient bound.

Use R97o (5) at \(\ell=j+1\) prime factors, then the true cap K and sum:
\[
 E_J^+\le
 \frac{4K C_r^2}{a_0(1-2^{-2r-1})}
 \frac{(r!)^2}{(2r+1)!\pi}\,
       B_{r,J}\frac{\beta^J}{1-\beta},\qquad J\ge r+2 .              \tag{3}
\]
Here \(B_{r,j}\) decreases in j. This is first for finitely many orders;
the omitted tail goes to zero by the bound for any fixed \(1<\rho<3/2\)
in R97o (3), even with \(r=1\). Thus (3) contains no untracked constant
depending on r. Taking \(J=90,\ r=2,\ \pi>3\) gives the stated finite cutoff.

As \(J\to\infty\), choose \(r=\lfloor J/(2\log\log J)\rfloor\) only
**after** the X limit for each J. Then \(2\log C_r\le J+o(J)\),
\(\log B_{r,J}=o(J)\), and \(\beta\sim2\log\log J/J\).
The factorial ratio is at most 1. This proves the upper half of (1).

## 4. On genuine shifts, isolating the full rounded edge

This part works for **any** fixed probability \(\nu\) supported on
\([0,\delta]\) in place of the uniform convolution, with its own mean s.
We use only the terminal jump of \(g_0\) at a. Set
\[
 \eta=.004,\quad \sigma=.001,\quad
 D_y(v)=\sum_{A\subseteq[j]}(-1)^{|A|}(v-y_A)_+,\qquad
 D_y^\nu(v)=\int D_y(v-t)\,d\nu(t).
\]
For \(j\ge2\) and \(r_y=\sum y_i\), the latter has support in
\([0,r_y+\delta]\). Define
\[
 \mathcal E_j=\int_{r_y<\delta}\int_{\mathbb R}|D_y^\nu(v)|^2\,dv\,
                      \frac1{j!}\prod_{i=1}^j\frac{dy_i}{y_i}.
\]
We claim
\[
 \liminf_X[1_{\mu^2(n)=1,\ j+2\le\omega(n)\le j+501} R_f^2]
                         \gg\mathcal E_j                         \tag{4}
\]
with a constant independent of j. Finiteness follows from Jensen and
\(M_j(\delta)<\infty\) at degree one.

First fix j, \(0<\epsilon<\delta/j\). Repeat [R97n §3 (5)](order-tail.md):
take \(t=p_1\cdots p_j\) distinct unordered primes of exponents
\(y_i>\epsilon,\ r_y<\delta\), a prime q with
\(a-r_y-\delta<z_q=v_q<a\), and \(n=tqm,\ P^-(m)>X^\eta\).
Use squarefree n and \(W=|D_y^\nu(a-z_q)|^2\ge0\). The true weighted
number of labelled triples with \(P(n+h)=1\) divided by H is at least
\[
 \frac{2\log2}{3\eta}\sum_{t,q}\frac{W}{tq}+o_X(1).
\]
Indeed \(a+\delta+3\eta<.5\) leaves the required BV room. Enlarging the
q interval does not affect the lower linear sieve for each t,q, since
the error is summed by modulus with multiplicity \(\le\tau^2\) and a
bounded weight at fixed j. Ignored primes of t in the sieve and repeated
prime factors are treated exactly as in R97n; their cost tends to zero
at fixed j and \(\epsilon\).

For every knot \(b'\) including a, reject a row if \(1<u<m,\ u\mid m\)
has \(v_u\) in either of the intervals
\[
 [b'-r_y-\delta,b'],\qquad [b'-z_q-r_y-\delta,b'-z_q].              \tag{5}
\]
The second kind cannot occur: its upper endpoint is below \(2\delta<\eta\).
For the first kind the following explicit cost matters since \(\delta\)
has already been fixed. With \(m=uw\), \(N=X/(tqu)>X^{.04-\delta}\).
The number of w in \((N,2N]\) with \(P^-(w)>X^\eta,\ tquw+h\) prime
is at most
\[
             \frac{2\mathfrak S_2 N}{\sigma^2 L^2}.                \tag{6}
\]
Majorize on odd w by the product of two squared ramps of radius
\(\sigma\), on w and on \(tquw+h\). On the counted support both equal
1. On expanding, use odd lcm moduli D,E for the two legs. The CRT density
is \(1/(2DE)\) when \((E,tquD)=1\), zero otherwise. Rounding costs
\(X^{4\sigma+o(1)}\). All primes in tqu exceed \(X^\epsilon\); removing
the restriction \((E,tqu)=1\) from the model costs \(O_\epsilon(X^{-\epsilon}
L^{O(1)})\) in density, by the bound \(3^{\omega(E)}\) on the lcm
coefficients and the bounded number of forbidden primes. The remaining
density is asymptotic to \(\mathfrak S_2/(\sigma^2 L^2)\) by the independent
two-ramp calculation of [R97r-Q (5)](../repository/joint.md): the
coprime odd local factor divided by both one-root factors is
\((1-2/p)/(1-1/p)^2\), and parity contributes 2. This proves (6)
uniformly for large X at fixed \(\epsilon,j\).

Similarly the count of \(X^\eta\)-rough u in \([U,2U]\), \(U\ge X^\eta\),
is at most \(2U/(\sigma L)\) for large X: keep the single odd ramp
and use \(X^{2\sigma+o(1)}\) rounding error. Its odd-modulus quadratic
model before the parity factor \(1/2\) is \((2+o(1))/(\sigma L)\),
by the single-root calculation there with only the prime 2 removed.
Covering one first-kind interval by at most \(2+2\delta L/\log2\)
such dyads bounds its reciprocal cost by \(4\delta/(\sigma\log2)+o(1)\).
Thus all rejections combined cost at most
\[
 \left(\frac{8\cdot993\,\delta}{\sigma^3\log2}+o(1)\right)
                 \sum_{t,q}\frac{W}{tq}.
\]
The coefficient is below 12, while \(2\log2/(3\eta)>115\).
In particular we used no estimate uniform in j for the individual
BV errors, only for the final main-term comparison.

The second derivative of \(1-G_0\) consists of the positive downward
jumps of \(g_0\). For every outer divisor \(d_0\mid qm\), the sum over
the divisors of t in \(R_f\) for the knot \(b'\) is a scalar times
\(D_y^\nu(b'-v_{d_0})\). At \(1,m,qm\) this is zero:
\(v_m>1-a-\delta>.5\) and \(b'\ge b\). The other divisors except q
are excluded by (5); at q only \(b'=a\) can contribute. Consequently
\[
        R_f(n)=-\frac{g_0(a-)}{1-c_0s}D_y^\nu(a-z_q)
\]
exactly on the retained support. This bound did not replace a small
smoothed square by the unsmoothed one. All factors below \(X^\eta\)
recover t, q has at most five choices and \(1\le\omega(m)\le500\).
By Mertens on the compact lists the limit of \(\sum W/(tq)\) is
\[
 \int_{\substack{r_y<\delta\\y_i>\epsilon}}\!
 \int_{a-r_y-\delta}^a |D_y^\nu(a-z)|^2\frac{dz}{z}
                       \,\frac1{j!}\prod_i\frac{dy_i}{y_i}.
\]
Let \(\epsilon\downarrow0\) at fixed j and use \(1/z\ge1/a\) to
obtain (4).

## 5. The absolute scale is attained; a limitation for other fixed smoothings

Set \(\Phi(\xi)=\int e^{i\xi t}d\nu(t)\). By ordinary Plancherel,
nonnegative integration, and restriction to \(0<y_i<\delta/j\),
\[
 \mathcal E_j\ \ge\ \frac{1}{\pi j!}\int_0^\infty
       \frac{|\Phi(\xi)|^2}{\xi^4}
       \left(2\int_0^{\xi\delta/j}(1-\cos t)\frac{dt}{t}\right)^j d\xi.
                                                                  \tag{7}
\]
Indeed \(D_y\) has second derivative the alternating point masses, with
transform a product of \(1-e^{i\xi y_i}\). Compact support and continuity
justify the square identity for each y. The integral in parentheses is
\(2\log(\xi\delta/j)+O(1)\) when its upper endpoint is large, by one
integration by parts.

For the specified smoothing let \(B=j\log j\). On \([B,2B]\) the mean
of \(-\log|\Phi|\) is \(o(j)\). To see this, the absolute transform
is the product of the absolute sinc factors at \(\xi\tau_i/2\). For a
single \(h=B\tau_i\) the mean of its negative logarithm is
\(O(h^2)\) when \(h\le1\), and \(O(1+\log h)\) otherwise. This follows
from Taylor at zero and the bounded integral of \(-\log|\sin x|\) per
period. Sum the nonnegative means by Tonelli. The first \(\sqrt j\)
terms cost \(O(\sqrt j\log j)\); for the rest
\[
              h\ll_\delta A/i,\qquad A=j/(\log\log j)^2.
\]
Up to a constant times A, sum \(O(1+\log^+(C A/i))\) by Stirling;
beyond it sum \(O((A/i)^2)\). The total is \(O_\delta(A)+o(j)=o(j)\).
Hence at least half the original interval has
\(|\Phi|\ge\exp(-o(j))\). On that set the parenthesis in (7)
is \(2\log\log j+O_\delta(1)\). Since the length and the denominator
contribute only \(\exp(o(j))\) and \((j!)^{1/j}\sim j/e\), we get
\[
          \liminf_{j\to\infty}\frac j{\log\log j}\mathcal E_j^{1/j}
                              \ge 2e .
\]
With (4) at \(j=J\), this finishes (1).

In fact **no fixed probability on this same transition interval**,
used for all knots as in §2, can give a smaller *limsup* constant.
To see it, \(\Phi\) is analytic and bounded by 1 on the upper half-plane
with \(\Phi(i)>0\). Apply the submean inequality for log modulus on the
disk to \(\Phi(i(1+z)/(1-z))\) at center zero. Fatou for the nonnegative
negative logarithm as the radius tends to 1 gives
\[
       \int_1^\infty\frac{-\log|\Phi(\xi)|}{1+\xi^2}\,d\xi<\infty .
\]
Since \(\int^\infty d\xi/(\xi\log\xi\log\log\xi)\) diverges, arbitrarily
large B satisfy \(-\log|\Phi(B)|\le B/(\log B\log\log B)\).
Take \(j=\lfloor B/\log B\rfloor\); throughout an interval to the right of B
of length \(|\Phi(B)|/2=\exp(-o(j))\) we have
\(|\Phi|\ge|\Phi(B)|/2\), by \(|\Phi'|\le\delta\). Substitution in
(7) gives the same \(2e\) lower comparison along this subsequence.
This proves
\[
             \limsup_J \frac{J}{\log\log J}(E_J^-)^{1/J}\ge2e .
\]
It does not assert a universal bound for other sieve tests, nor for
kernels changed with J, nor for a signed tail.

**Equivalent growth for the specified square.** For \(y\to\infty\),
both \(\log\liminf_X[y^\omega R_f^2]\) and
\(\log\limsup_X[y^\omega R_f^2]\) are asymptotic to \(2y\log\log y\).
For the first take \(J=\lfloor2y\log\log y\rfloor\), use \(y^J E_J^-\)
and (1). For the second, the summation of the individual limiting
upper costs bounds the weighted limsup because [R97o (3)](jumps.md)
applies at any larger fixed multiplier by choosing a higher degree.
The first J terms for any fixed J cost \(O_J(y^J)\). For the rest use
\(y^{j+1}((2e+\epsilon)\log\log j/j)^j\) by (1). Up to \(j=y^2\)
replace \(\log\log j\) by \(\log\log y+\log2\) and maximize
\(j\log(A/j)\) by \(A/e\); the number of terms costs only \(O(\log y)\)
in the logarithm. Past \(y^2\) the base including y is below \(1/2\).
Now shrink \(\epsilon\). This concerns the actual absolute price,
not the sign in the twin-prime criterion.
