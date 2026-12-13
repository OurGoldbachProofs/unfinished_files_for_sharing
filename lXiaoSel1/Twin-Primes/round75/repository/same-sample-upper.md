# R75 supplement · A full semiprime upper bound on the same interval

Fix \(h_0=+2\) **or** \(h_0=-2\) separately, and use the original sample of [R75](../lead/rolling.md):
\[
 H_X=2\prod_{p>2}\left(1-\frac1{(p-1)^2}\right)\frac X{\log^2X},
 \qquad
 C_\beta(X;h_0)=\#\{X<n\le2X:\ P^-(n)>X^\beta,\ \Omega(n)=2,\ n+h_0\ {\rm prime}\}.
\]
There is no averaging over shifts. With the paper inputs of R20,
\[
 \boxed{\displaystyle\limsup_{X\to\infty} C_{.302}(X;h_0)/H_X
          <2.737518.}
\]
In particular the same bound holds for the average of the two signs, not for their sum. Parameterizing by the prime instead of n shifts the dyadic endpoints by at most two and changes the sign of the displacement. The error from this translation is \(O(1)\) with the same threshold. For \(h_0=-2\) all the quoted distribution estimates apply with residue sign reversed; the linear forms remain reduced at the same odd moduli and the local densities are unchanged. This is the same convention as [R38](../../round38/lead/rough-302.md), not a claim of coincident solutions for the two shifts.

## Pieces

Write \(u=\log_X P^-(n)\), measure \(du/(u(1-u))\). For the outside intervals \((.302,1/3]\) and \((.4,.5]\) use [R20 test A, (1)](../../round20/correlation/folded-semiprime.md), together with [its fourth replacement, test A only](../../round20/correlation/fourth.md):
\[
 10/3-.055563963194215-.009447478752333 < K=3.268322 .
\]
The lower interval uses the genuine small prime as a Siegel–Walfisz axis. The higher one uses the double HB3 argument on the two balanced input primes. These are prices on the shifted **prime output**, applied to the true product input. They are not a modulus distribution for the product of two selected primes. The outer costs are at most
\(K\log(349/302)<.472746124636\) and \(K\log(3/2)<1.325190533063\).

On the central \((1/3,.4]\) use only the unchanged [R20 (2) central integrand](../../round20/correlation/folded-semiprime.md) from its two-bin true-axis estimate. The price per unit measure is
\(2/\min(1-u,(2+3u)/5)\). There is no extrapolation of the two outer discounts here. At \(3/8\) switch primitives:
\[
 \left[5\log u-2\log(1-u)-3\log(2+3u)\right]_{1/3}^{3/8}
 +\left[2\log\frac u{1-u}+\frac2{1-u}\right]_{3/8}^{2/5}
 <.939580601646 .
\]
All cutoffs can first be approached on compact interiors; omitted boundary strips have vanishing normalized cost by the ordinary product BV upper sieve (including a fixed neighborhood of .5 before shrinking it). In particular \(1/2<u\le\log_X\sqrt{2X}\) costs \(o(H_X)\); squares are \(O(\sqrt X)=o(H_X)\). Adding the three limsup bounds is legitimate without knowing coincidence of their extremal subsequences. [Exact rational check](same_sample_upper.py) rounds the total up to 2.737517259344. This is a conservative bound, not an asymptotic or an optimality claim.

The .3973948 figure in R75 charges the **removed** two-prime slice from .279 to .30438. It is not an estimate of the full surviving class \(C_{.302}\). On the sample above \(N_\beta=C_\beta+\#\{X<n\le2X:n,n+h_0\ {\rm prime}\}\) exactly for all large X. The full cap here is larger than the available lower bound for N, hence subtraction by itself yields no positive lower bound on prime pairs.
