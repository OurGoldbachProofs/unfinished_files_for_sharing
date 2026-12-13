# R29 · A crossed test on the original pair, and a signed upper bound

This is a paper deduction using the earlier distribution estimates, not a Lean verification or a claim of a positive twin-prime main term. It uses neither an auxiliary multiplier nor a random-model comparison.

## 1. What is counted

Use the notation of [R21](../../round21/lead/joint.md): \(H=\mathfrak S X/\log^2X\), \(\mathfrak S=2\prod_{p>2}(1-(p-1)^{-2})\), \([A,B]=\sum V(n/X)A(n)B(n+2)/H\), \(\langle A,B\rangle=([A,B]+[B,A])/2\), with a fixed nonnegative smooth unit-integral dyadic weight. Write \(m_X(A)=(\log X/X)\sum V(n/X)A(n)\). The sharp interval is obtained by approximating its indicator above and below in the terminal nonnegative bounds. The endpoint translations for the two signs cost \(o(1)\).

Let \(Y=1_{P^->X^{.265}}=P+F+G\) where the classes count respectively one, two and three prime factors with multiplicity. Write \(N=[Y,Y]\), \(b=[P,P]\), \(Q=\langle F,P\rangle\), \(Z=\langle G,P\rangle\). In particular \(\bar T/H=b+Q+Z\), \(\bar D/H=Q-b-Z\) for the reflected mean count and the reflected mean Liouville sum on the prime-conditioned sample. The ordinary limiting mass
\[
 m=1+\log(147/53)+\int_1^{94/53}\frac{\log w}{1+w}\,dw<2.11765021=:m_+
\]
is from [R27](../../round27/lead/gate.py). The original integer sample satisfies
\[
 \limsup N<5.762064,\qquad
 \limsup\left(Q+\tfrac12(b+[F,F]+Z+\langle F,G\rangle)\right)<2.837084,
 \qquad \limsup\frac{\bar D-.26346\bar T}{H}<2.089626.                  \tag{1}
\]

## 2. Two transferable tests, in a specified order

First fix an actual pointwise minorant \(L\le Y\) as in [R27 §§2–3](../../round27/correlation/axis-lower.md), using the common negative sieve with starting level \(4/7\), through exponent \(1/7\), then subtracting the upper terms with a marked prime up to exponent .265. Use the true small-prime presieve, then the second through fourth positional improvements. Only the following three **common** prices are used, not the selective improvements on true inputs in R27 §4, nor the reverse charge for omitted pairs in R28:
\[
 \ell=m_X(L)\ \ge\ .80342095039190+.05899573835789+.01700316244588
      -\mathrm{err}>.87941985-\mathrm{err}=:t-\mathrm{err}.
\]
The last grid is the R28 fourth refinement, replacing rather than adding to the previous fourth. The error notation allows arbitrarily small auxiliary errors after taking large \(X\); inequalities involving masses hereafter have this convention.

Let \(a=.144,\ d=.265,\ T_a=1_{P^->X^a}\), and \(k\) count the distinct prime divisors of exponent in \((a,d]\). Put
\[
 K=T_a(1-k/2),\quad E=T_a(k/2-1)_+,\quad J=K+E\ge Y .
\]
The second test \(W\ge K\) is [R26](../../round26/lead/two-slots.md) with the high endpoint shortened from .272 to .265, including the order 2–4 upgrades. The single-mark residual level is \(r(v)=.6-v\) up to .2 and \(\min((1-v)/2,1-5v/2)\) above; \(.3375\le r\le .456\), \(2a<r<4a,\ r>1/3\). Thus the placement and upper-mass derivation of [R25](../../round25/lead/signed-pairs.md) and R26 hold with this shortened interval. In particular the starting price is
\[
 g_0=\tfrac{10}3\left(1+\int_1^{.6/a-2}\frac{\log v}{1+v}\,dv\right)
      -\int_a^d\frac{\log((r(v)-a)/a)}{v r(v)}\,dv.
\]
balance.py runs the original directed arithmetic, not nearest-rounded quadrature. It gives \(g_0<3.068969364\), order 2–3 and 4 savings .023952046761086 and .0050287907699025 respectively. Write \(g=m_X(W)\), \(e=m_X(E)\); the bounds used are
\[
        m-e\le g\le G_*=3.039989,\qquad e\le e_*=.05674309 .
\]
Here \(g\) need not attain the upper bound. The first inequality holds because \(W+E\ge Y\); the last bound uses the ordered-prime simplex recursion as in R26.

## 3. Why the crossing is legitimate

The lower test transfers against each class \(P,F,G\) by [R27 §§2–3](../../round27/correlation/axis-lower.md). It also transfers against \(E\): on its support at least three marked primes occur, and three factors all of exponent at most .265 cannot make an integer on this dyad. Hence there are at least four factors, the least with exponent in \((.144,.25+o(1)]\). This is a medium true prime axis in the same placement proof as for G, including the initial \(4/7\) split and later detached columns. At fixed cutoff all weights are finite combinations of ordered prime-exponent tests. Endpoints follow by removing thin boxes and restoring them by the positive bounds in [CI §3](../../round20/sieve/CI-folded.md); repeated factors cost a power saving. This gives \([L,Y]=\ell m+\mathrm{err}\) and \([L,E]=\ell e+\mathrm{err}\) in either orientation. Also the [R20 Test A, with its fourth correction](../../round20/correlation/fourth.md) covers \(Y\) since it covers the .2-rough numbers. Using the same true E inputs on that comparison gives \([Y,E]\le A_0 e+\mathrm{err}\), \(A_0=10/3-.06501144\). A marked divisor which shares a prime with the input cannot divide its translate; the corresponding omitted local main terms cost \(O_\eta(\sum_{p\mid\text{input}}1/(p-1))=o(1)\) on each fixed rough support.

Crucially, freeze **all** parameters of L, including its exact presieve through \(X^\eta\). Now \(Y-L\) is nonnegative and supported on that fixed rough set. It is a bounded combination of genuine prime-product tests of fixed length: at most \(2/\eta\) factors, with labels given by the ordered lists and the finitely many exponent comparisons defining L. Constants may depend on this fixed choice. In particular the coefficient is neither an arbitrary integer sign nor a test on the translated coordinate. The full box transfer of CI §3 and [the balanced-axis supplement](../../round19/lead/balanced-axis.md) apply to W against this input. Choose the *independent* auxiliary cutoffs and slacks of W small enough for the frozen list and coefficient bound. Thus
\[
       [Y-L,W]=(m-\ell)g+\mathrm{err}.
\]
This uses no simultaneous equidistribution for the two expanded long sieve moduli. First take \(X\) large with all parameters fixed, remove the W errors for the fixed L, and only then remove the L errors. The comparisons with Y and E alone require no common presieve either.

## 4. The saving and its limitation

By positivity of \(Y-L\),
\[
\begin{aligned}
 N&=[L,Y]+[Y-L,Y]\\
  &\le \ell m+(m-\ell)g+(A_0-\ell)e+\mathrm{err}\\
  &\le m_+(G_*+t)-G_*t+(A_0-t)e_*+\mathrm{err}.
\end{aligned}
\]
Indeed \(m-\ell\ge0\); after replacing g by its upper bound, the coefficient of \(\ell\) is \(m-G_*-e<0\). The rational upper endpoint is \(5.76206398637\ldots\), in place of \(6.62308802759\ldots\) from the single majorant here. By [R27 §4](../../round27/correlation/axis-lower.md), \(\liminf\langle G,Y\rangle>.08789716\). Subtracting that true row once gives
\(N-\langle G,Y\rangle=2Q+b+[F,F]+Z+\langle F,G\rangle\).
Finally \((\bar D-.26346\bar T)/H=.73654Q-1.26346(b+Z)\), proving (1). This improves the two like-for-like upper bounds \(2.994410,2.205503\) of [R22](../../round22/lead/combined.md). It is not a bound on either single orientation of Q. No gain in the unconditional lower bound for b follows: in particular the upper bound on the signed expression is still positive and is compatible with \(\bar D/\bar T=1\).
