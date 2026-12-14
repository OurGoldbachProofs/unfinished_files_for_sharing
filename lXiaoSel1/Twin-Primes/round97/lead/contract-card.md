# R97q.2 · Applying the cumulative LD52 bounds to exactly the same contraction

This is a stronger **sufficient condition**, not an estimate proving it.
Keep \(z,a_X,W,R,D_X,U_P,B_X\) of [R97q](contract.md), each \(h=\pm2\) separately.
Assume the genuine sieve inputs of [LD52 §§1–2,4](../long-divisors/reclaim.md),
including the use of the nonnegative packets of R95r-B. On this account the result is
\[
 \begin{split}
 \liminf_X (U_P+4 B_X/3)&>.25932368,\\
 .67996531<\liminf_X (D_X+4 B_X/3)&\le
       \limsup_X (D_X+4 B_X/3)<1.795014 .
 \end{split}
\]
Consequently \(\liminf_X D_X<.67996531\) would suffice; the alternate estimate
\(\liminf_X U_P\le0\) would imply \(\limsup_X B_X>.19449276\).
Neither one is proved. Use a sequence realizing the liminf of the tested quantity,
as in R97q §3. The right endpoint for D alone in the displayed argument
is still 1.795014, not .67996531.

Indeed take the **whole** true two-factor square
\(M^*_X=[1_{\Omega(n)=2}R(n)^2]_P\), with the prime as the separate first layer.
For \(n=pq,\ p\le q\) prime, \(q>\sqrt X\), so \(R(n)=\min(1,\log_X p/a_X)\)
also on squares. Set \(t_i=i/10000\) for \(2057\le i\le2500\), \(b_i=(i/2500)^2\),
with \(b_{2056}=0\). With the *actual* \(N_t=[1_{\Omega(n)\le2,\ P^-(n)>X^t}]_P\),
\[
 B_X+M_X^*\ \ge\ \sum_{i=2057}^{2500}(b_i-b_{i-1})N_{t_i}
     \ \ge\ m_*+o(1),\quad
 m_*=\sum_{i=2057}^{2500}(b_i-b_{i-1})m_i
 =\frac{612092407980443277}{625000000000000000}.
\]
The first inequality holds term by term since \(a_X<.25\); the second uses
only the finite collection of lower bounds \(m_i\) from LD52's directed rounding.
In particular one has not subtracted lower bounds to count an interval.
R97q §1 gives \(U_P+4B_X/3\ge(16m_*-4)/45+o(1)\) with \(M^*_X\) replacing
the former restricted sample. There is **no** change in the discrepancy or
its comparison at these parameters. This replaces the old constants; the
two gains cannot be added.

As a different choice, at the fixed radius \(a=.212\) use the single bound
\(N_a>1.00130+o(1)\) of LD52. Here the same argument with \(I=1/a\)
gives lower endpoints .25119597 and .60174353 for \(U_P+4B_X/3\) and
\(D_X+4B_X/3\), respectively; the latter upper endpoint is 1.980391.
Now every residual leg in R97q (6) has \(m'>X^{.576}\), and the coefficient
at \(t=1\) still includes \(-B_X\). These two radii are alternatives.

## Reproduction

Run py -3 -B contract97.py. The script imports the directed LD52 ledger
(reclaim52.py, SHA-256 prefix 0375B378) and independently encloses the logs
from the reference by 80 positive atanh terms and a geometric majorant.
Threshold and coefficient checks are integer or rational. For both integer
ramps \((c-d)_+\) with \(c=13,64\) it checks the lcm identity and its Möbius
inverse on \(1\le n\le131074\), 262148 tests each way, digest e1a0bfeb650f0574…
For \(X=65536,\ a=.212\), the actual log ramp and the exact arithmetic supports
give 5708 shifted primes, 10720 reference hits, 666 twin hits and 48810
expanded terms with \((t,m')>1\), at each sign. Direct and grouped double-precision
sums for \(HD_X\) agree to \(10^{-9}\): about −14.09134421215 and 1.85255351505
at \(h=-2,+2\). These finite values illustrate the rearrangement only.
