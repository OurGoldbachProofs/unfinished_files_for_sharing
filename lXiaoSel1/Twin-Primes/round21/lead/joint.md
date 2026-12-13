# R21 · An upper bound for a symmetric true sign by sharing one correction

**Paper argument.** Both the input and the output are the actual two integers at distance 2. There is no dilation and no replacement of a prime by a random model. The true upper bound below still falls well short of a useful upper bound on the parity ratio.

## 1. Joint test

Write \(X<h\le2X\), \(H=\mathfrak S X/\log^2 X\), and take the two signs of the shift as in [paired-price](../repository/paired-price.md). Use \([A,B]=H^{-1}\sum A(h)B(h+2)\) and \(\langle A,B\rangle=([A,B]+[B,A])/2\). Up to an endpoint error \(o(1)\) this is the mean of the tests with shifts \(+2,-2\) in the same orientation. Denote by \(P,F,G\) the indicators of primes, two-prime and three-prime products of least factor \(>X^{.265}\), including multiplicity. Then \(Y=1_{P^->X^{.265}}=P+F+G\) on the interval and its two neighboring endpoints for all large X. Put
\[
 b=[P,P],\quad Q=\langle F,P\rangle,\quad Z=\langle G,P\rangle,\quad
 \bar T/H=b+Q+Z,\qquad \bar D/H=Q-b-Z .
\]
Here \(\bar D\) is the average of the actual Liouville sums over the two reflected rough populations with a prime at the other end. The translated endpoint correction in identifying \(\bar T,\bar D\) is negligible, and no symmetry of the conditioned one-direction populations is assumed.

Let W be the signed upper polynomial of [CI](../../round20/sieve/CI-folded.md) including [the fourth improvement](../../round20/correlation/fourth.md), and use the arithmetic correction
\[
 E=1_{P^->X^{.154}}(k-2)_+/2,\qquad
 k(j)=\#\{q\mid j:\ q\text{ prime},\ X^{.154}<q\le X^{.260}\}.
\]
This E has disjoint support from Y. Pointwise \(Y\le W+E\) since on the .154 rough population the latter equals \((1-k/2)_+\), and off that population it is nonnegative. At the small presieve it may use the exact small survival indicator. For \(I=P+F\), a fixed nonnegative combination of admissible prime-product inputs, CI §3 gives
\[
 \limsup\langle I,W\rangle\le (1+c_2)g,\qquad
 c_2=\log(147/53),\quad g=3.09276
\]
in the prescribed order of auxiliary limits. One can instead keep an arbitrarily small slack above g, then send it to zero in the endpoint inequality. By the [multiple-mark estimate](../correlation/e-mass.md), in **each** orientation
\[
 \limsup [I,E]\le\limsup [Y,E]< e_*:=.11410901 .
\]
The estimate uses E as true product input and an upper test on the opposite integer, which contains the whole .265-rough population. It is charged **once**, not once on a prime and again on a semiprime. In particular
\[
 b+2Q+\langle F,F\rangle+Z+\langle F,G\rangle
       =\langle I,Y\rangle
       \le (1+c_2)g+e_*+o(1).                                      \tag{1}
\]
The equality is elementary but the two orientations are essential. Using a one-direction bound on \([P,F]\) as if it bounded \([F,P]\) by the same observed value would be wrong.

## 2. A true negative contribution, with no prime-only assertion

In [paired-price](../repository/paired-price.md), let \(G_*\) be the subset of G with largest-factor exponent in \((.368,.378]\). For each orientation one has \(\liminf[G_*,P+F]_\pm>.00027510\). This is paid for the **union**, not separately for each output. The two possible output types occur in (1) as \(Z\) and \(\langle F,G\rangle\). Their sum exceeds .00027510 in liminf. None is an E correction, as both endpoints are .265 rough. No contribution from two-prime to prime is used as a negative term. This yields
\[
 \begin{split}
 \limsup\{Q+\tfrac12 b+\tfrac12\langle F,F\rangle\}
 &\le \tfrac12\{(1+c_2)g+e_*-.00027510\}<3.180823,\\
 \limsup\bar D/H&<3.180823,\\
 \limsup(\bar D-.26346\bar T)/H&<2.342803 .                        \tag{2}
 \end{split}
\]
The union costs here are independent of the expansion establishing the nonnegative comparison; they are not charged a second time against the original one-sided totals. The R17 cap was 3.21264 for either sign. A direct update to its whole-population estimate using [e-mass](../correlation/e-mass.md) alone yields \(g+e_*<3.206870\). The estimate in (2) is on a **symmetric** sample, not a 3.180823 bound on each orientation or on \(\bar T/H\). In one orientation the same [multiple-mark note](../correlation/e-mass.md) proves \(\limsup Y_{\rm core}<2.671425\) on the R20 definition.

An upper estimate \((\bar D-.26346\bar T)/H\le o(1)\) along any unbounded sequence would suffice by applying the R16 lower bound and R6 triple upper bound in each direction and averaging: \(\bar D+2bH=\bar T-2ZH\) up to endpoints. No such estimate, nor even a positive lower bound on \(b+Z\), follows from (2). The gap is between certified bounds, not an estimate of the actual signed value. The calculation is reproduced by joint_check.py.
