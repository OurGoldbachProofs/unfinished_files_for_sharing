# Returning the multiple-mark correction with its sign

**Paper estimate on the actual shift.** This replaces the error estimate for the unsigned observable in [CI-observable](../../round20/sieve/CI-observable.md), not the signed observable or the separate inner-parity statistic. It pays a genuine correlation of the rough population with a signed weight. It does not price the remaining composite pairs.

## 1. Two parameter sets, one correction

Take a fixed nonnegative smooth \(V\) of integral one, compactly supported in \((1,2)\), and integer \(X\to\infty\). Put
\[
 L=\log X,\quad S=2\prod_{p>2}(1-(p-1)^{-2}),\qquad H=SX/L^2,\quad
 [A,B]=H^{-1}\sum_jV(j/X)A(j)B(j+2),\quad
 m_X(A)=\frac{L}{X}\sum_jV(j/X)A(j).
\]
Use \(P=1_{\mathbb P}\), \(b_X=[P,P]\). For each row let
\[
 T=1_{P^->X^a},\quad k(j)=\#\{q\mid j:\ q\ {\rm prime},\ X^a<q\le X^h\},\quad
 K=T(1-\lambda k),\quad E=T(\lambda k-1)_+,\quad J=K+E,\quad
 C=J-P,\quad c_X=m_X(C).
\]
The threshold variables depend on X. Repetitions of the same mark count once. Let \(e=\lim m_X(E)\); existence follows from [R21's density recurrence](../../round21/correlation/e-mass.md). The main claim is the lower bound
\[
 \liminf\{[J,J]-[K,K]\}\ \ge\ \rho e,
 \qquad
 \begin{array}{c|ccc|c}
 &a&h&\lambda&\rho\\ \hline
 \text{half}&.154&.260&1/2&4.23256\\
 \text{unit}&.132&.245&1&2.03701.
 \end{array}                                                       \tag{1}
\]
The mechanism is to estimate \([E,K]\) and \([K,E]\) **from below**, instead of discarding the positive terms in
\([E,J]+[J,E]-[E,E]\). Exactly
\[
 [J,J]-[K,K]=[E,K]+[K,E]+[E,E],
\]
and the last term is nonnegative by its actual summands. Below, both orientations are proved separately; no exchangeability is assumed.

## 2. A lower estimate for the unmarked sieve

On an E input use \(u\) for the logarithm to base X of a subproduct of actual prime factors. For lower-sieving the opposite end through \(X^a\), set
\[
 d(u)=\min(1-u,(2+3u)/5).
\]
Here we are lower-sieving T, **not** restricting it to have zero marks. Only an available axis and the two-slot condition of [Pascadi, Prop. 4.4 (4.15)](https://arxiv.org/html/2505.00653v2#S4) will be used.

* Half: at least three marks occur. Three primes of exponent at most .260 cannot exhaust the integer, and seven factors above .154 are impossible. For four to six factors there is a nonempty proper subproduct in \([.25,.45]\) in exponent, or within \(o(1)\) of this interval. A single factor in that interval suffices. Otherwise at most one is above .45, since two such and two others are too large. If there is one, the smallest two have sum at most \(2(.55+o(1))/3\). If none, four factors all strictly below .25 are impossible (the input is larger than X); for at least five factors the smallest two have sum at most \(.4+o(1)\). Every such pair has sum at least .308. Thus \(d(u)\ge.55-o(1)\).
* Unit: take any two distinct marks, of exponents \(p\le q\). If \(q\ge3/13\) take \(u=q\). Otherwise take \(u=p+q\in(.264,6/13)\). Both choices give \(d(u)\ge7/13\).

Take \(d=.55\) or \(d=.528=4a\), respectively. These choices obey \(2<d/a\le4\). In both orientations
\[
                  \liminf [E,T]\ \ge\ e\cdot\frac2d\log(d/a-1).
                                                                     \tag{2}
\]
Here and below a displayed one-orientation bound includes its transpose.

We give the details needed to apply [M6 §§2–4](../batch03/M6-exact-low-factors.md) at zero selected output labels and with a possible two-prime input axis. Use true ordered-product boxes as in [M5 §3](../batch03/M5-switching.md). Repeated factors on an input cost \(O_a(X^{1-a})=o(H)\) on the original sums. Off repetitions, E is a bounded nonnegative constant on each such box away from cutoff boundaries. Partition into relative cells \(1+L^{-A}\), discarding boundary cells of \(O_a(X(L^{-A}+X^{-a}))=o(H)\) for large fixed A, by freezing the other factors and using their bounded reciprocal-prime mass. Choose one witness axis in each remaining cell; exponents can move by \(o(1)\). Either side uses a positive F weight given by V, frozen with negligible error. Translating this weight by 2 costs \(o(H)\) before normalization. The axis coefficient is 1-bounded by unique prime ordering, or bounded by a fixed factorial that may be divided out. It is rough and Siegel–Walfisz: for a two-factor axis freeze one prime, skip primes not coprime to the progression or auxiliary coprimality condition as required, and use prime SW on the other true prime of scale at least \(X^{a-o(1)}\). Summing costs only a bounded harmonic factor. This is the [product input argument](../../round17/repository/product-refund.md), not an assumption that a sieve survivor is prime.

For fixed small \(\delta>0\), choose \(s=(d-50\delta)/a>2\). Assign the descending large lower Rosser list through \(X^a\) to capacities \(u-\delta,\ d-40\delta-u+\delta\) in exponent, and take a unit third bin. The first square test holds by \(2a<d-50\delta\); all further square tests follow from the even cube tests, or the preceding even test. Thus the two capacities suffice by greedy placement. The geometric-band presieve up to \(X^\xi\), \(\xi=\delta/(100M)\), \(M\ge50\) an integer, has small modulus exponent \(<(4M+7)\xi<\delta/10\) and goes in slot one. The two large-exponent constraints are bounded respectively by \(u+d-39\delta\) and \(5(d-39\delta)-3u\), up to \(o(1)\), strictly less than 1 and 2 by the axis calculation. The analytic epsilon may be taken sufficiently small after these choices. Proceed as in M6 with one routing witness per occupied dyadic tuple and separation of the crossed order and prefix tests. At fixed \(\xi\) the length, multiplicity bound and logarithmic losses are fixed. Both residues \(\pm2\) are reduced on the odd moduli. A large prime in the modulus may now divide the input, unlike in M6: the principal loss for a fixed input is bounded by \(O_{a,\xi}(L \sum_{p\mid j}1/(p-1))=O_{a,\xi}(L/X^a)\), by the absolute harmonic divisor sum and the input factor count. This is negligible.

With the small upper U and its nonnegative error R the correct lower test is \(U B^--R\), not a product of signed minorants. As in M6 §4 the large expectation divided by its survival density is bounded below by \(f(s)\); the elementary evaluation \(sf(s)=2e^\gamma\log(s-1)\) holds through **4**, not only through 3, by [R13 §5](../../round13/sieve/rosser-sign.md). The small-error cost in the normalized coefficient is \(O(\Delta_M/\xi)\) with the factorially small \(\Delta_M\) of M6. At fixed \(\delta\), take X to infinity then M to infinity, and finally send \(\delta\) to zero. This proves (2) including the endpoint 4.

## 3. Upper estimate for the actual marked term

Use now a **different** SW axis, a single mark on the E input (at least one exists), with exponent \(a<u\le h\). For an output mark of exponent v put
\[
 x(v)=\min\{(1-v)/2,\ 1-5v/2,\ 3a\}.
\]
In both rows \(x(v)>1/3\), \(2a<x(v)\le3a\) and \(u<x(v)\). Therefore
\[
                \limsup [E,\lambda Tk]\le
                e\cdot\lambda\int_a^h\frac{2\,dv}{v x(v)}.            \tag{3}
\]
Indeed put the output mark in slot two and sieve its quotient through \(X^a\) with an upper Rosser tail at residual level \(x(v)-50\delta\), taking the lower envelope over each fixed cell. This majorizes every marked T hit, whether or not the mark divides its quotient. The eligible sieve primes are strictly smaller than the mark. The odd cube tests imply all square tests. Use capacities \(u-\delta,\ x-50\delta-u+\delta\) in slots one and three and put the small label in slot one. The exponent inequalities have slack by \(2x+v\le1,\ 2x+5v\le2\). The ordered separations, principal coprimality replacement and limiting small sieve are those in §2 with the upper sign as in [CI §4 (6)](../../round20/sieve/CI-folded.md). The principal tail multiplier is at most \(2/x\) in the limit, because \(2<x/a\le3\); the mark contributes \(dv/v\) by Mertens without a symmetry divisor. Refine the v partition after the other limits. The lower and upper discrepancy arguments need not use one and the same axis: they apply to separate actual sums before taking their difference.

For half, the price in (3) divided by e is
\[
 2\log\frac{.25(1-a)}{.75a}
 +\log\frac{h(1-2.5\cdot.25)}{.25(1-2.5h)}
 <1.318122522.
\]
For unit let \(t=1-6a=.208\); the corresponding price is
\[
 \frac{2}{3a}\log(t/a)+4\log\frac{h(1-t)}{t(1-h)}<3.142902352 .
\]
Subtract from (2) in each orientation and add the two resulting bounds. The [rational calculation](correction_check.py) gives a sum greater than \(4.23256665e\) or \(2.03701566e\), respectively. This proves (1) with slack, without needing a prime pair or any upper bound on \([E,E]\).

## 4. Application to the unsigned arithmetic tests

For either parameter set write \(Y^\circ=[C,C]+[P,C]+[C,P]=[J,J]-b_X\). These are **different** Y statistics. In the half case \(Y^\circ\) is exactly the sum \(Y_0+Y_1\) of [the two local research problems](../batch03/arithmetic-targets.md). In the unit case \(J=1_{P^->X^{.245}}\), not the .265 indicator.

Use the signed upper W and \(D=W-K\ge0\), as in [R20](../../round20/sieve/CI-observable.md), with the [fourth replacement](../../round20/correlation/fourth.md) for the half case and [unit-price](../../round21/correlation/unit-price.md) for the other. Their input transfers give, in the successive limits there,
\[
 [K,K]=2g_X m_X(K)-g_X^2+[D,D]+\mathrm{err},\quad g_X=m_X(W).
\]
In the unit case [CI §3](../../round20/sieve/CI-folded.md) applies also with W itself and K as inputs: the ordered comparison lists remain fixed at each auxiliary choice, the residual unmarked capacity is at least .3775 for a single mark, the improved products still have residual \(>1/3\), and the total level remains \(\le5/8\). Thus the rough product boxes, grouped small SW axis and two long HB3 variables there incur the same logarithmic and power losses; changing the marked coefficient to 1 keeps the absolute harmonic bound for the recombined polynomial. This transfer is stronger than testing only the \(I\) of unit-price.

Now \(m_X(K)=1+c_X-e+o(1)\le g_X\) up to \(o(1)\), so \(2g_Xm_X(K)-g_X^2\) decreases as \(g_X\) increases from its actual value. Drop \([D,D]\ge0\), insert (1), and use the following upper bounds \(G,e_*\) in the successive limits:
\[
 \begin{array}{c|cc}
       &G&e_*\\\hline
 \text{half}&3.09276&.035174825\\
 \text{unit}&1.962873&.668975
 \end{array}
\]
from [R20](../../round20/correlation/fourth.md), [R21](../../round21/correlation/e-mass.md) and [unit-price](../../round21/correlation/unit-price.md). Since \(2G-\rho>0\), this gives
\[
 b_X\ge 2G c_X-\{G(G-2)+(2G-\rho)e_*\}-Y^\circ+o(1).
\]
Explicitly the half bound is \(6.18552c_X-3.44834-Y^\circ+o(1)\), and the unit bound is \(3.925746c_X-1.190642-Y^\circ+o(1)\). The half case alone and the previous \(c_X>1.7228\) give
\[
             b_X\ \ge\ 7.20807-Y_0-Y_1+o(1).                        \tag{4}
\]
Thus a joint upper bound of 7.20 along an unbounded sequence for the same V would suffice. It is **not proved**. This slack replaces the previous budget; no previous margin or overlap saving can be added to it. The unit formula is separate and does not improve the upper bound on the signed prime statistic in unit-price.
