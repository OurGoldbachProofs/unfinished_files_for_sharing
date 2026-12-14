# Two distinct rows evaluated at the same untested quotient

**B36. Fixed positive difference. Local paper calculation.** We prove the one-prime estimates and the reduction. The single *off-diagonal* bound (4) is open. In particular we do not claim that the two legs of a row are independent. No assumption on a twin-prime count is made. The only analytic inputs in §§2–4 are the classical large sieve for primitive characters, Siegel–Walfisz, PNT and Mertens, in the same forms used in [B33 §2](../batch33/center.md). We use the price of its ordinary integral, not the open lower estimate.

## 1. A test with no primality restriction on s

Write \(X\to\infty\) through positive integers, \(I=(X,2X]\), \(L=\log X\), \(Z=\lfloor L\rfloor\),
\(H=\mathfrak S_2X/L^2\), \(\mathfrak S_2=2\prod_{\ell>2\ {\rm prime}}(1-(\ell-1)^{-2})\).
As in B33 put
\[
 a=1/7,\quad b=2/7,\qquad
 w(t)=4t(1-t)-1_{a<t\le b}\min(4t^2,13/50),\qquad
 W_0=\int_a^{1/2}\frac{w(t)}{t(1-t)}\,dt .
\]
The actual four-prime quantity in that problem is
\[
 A_2(X)=\frac1H\sum_{\substack{n=pq\in I,\ m=n+2=rs\\
 X^a<p<q,\ r<s;\ p,q,r,s\ {\rm prime}}} w(\log_n p)\,2\log_m r .
\]
It is not a count on prime n or prime m. A lower bound at \(2(\log 2)W_0-.007\) is sought.

Fix \(\eta=1/10000,\ \beta=1/2-\eta\). Take odd **prime** labels
\[
      X^a<p\le X^\beta,\qquad X^\eta<r\le X^\beta,\qquad p\ne r.
\]
Impose \(p,r>Z\), automatic eventually. We use one constant lower weight for each pair:
\[
 \omega_{pr}=\left(\inf_{X\le u\le2X} w(\log_u p)\right) 2\log_{2X+2}r.
\]
This is in \([0,1]\). The infimum includes one-sided limits at a jump if the corresponding side is accessible. Define for integers \(v\ge2\)
\[
 c_d(v)=\sum_{e\mid(d,v)} e\mu(d/e),\quad
 R(v)=\sum_{d\le Z}\frac{\mu(d)}{\phi(d)}c_d(v),
 \qquad E(v)=1_{\mathbb P}(v)-\frac{R(v)}{\log v}.                    \tag{1}
\]
In each row \((p,r)\) use **all integer** points \(q,s\) with \(pq\in I,\ rs=pq+2\). We have \(q>X^{1-\beta},s>X^{1-\beta}\); in particular the factor order at a true hit is automatic. On this range \(R(v)/\log v=O(1)\) since \(|c_d(v)|\le\phi(d)\).

For each integer s, let \(\mathcal R_s\) be the pairs of these labels such that \(q=(rs-2)/p\) is integral and \(X<rs-2\le2X\). Put
\[
 C_{pr}(s)=\omega_{pr} E((rs-2)/p),\qquad D(s)=\sum_{(p,r)\in\mathcal R_s} C_{pr}(s).
\]
The letter s in the test below runs over **ordinary integers with \((s,6)=1\)**, never a prime condition. This is a deliberate weakening of what one would need to prove by a second moment over *all* integers.

Use ordered pairs of rows at a common s. A star means precisely
\[
 |\{p,r,p',r'\}|=4,\qquad |r-r'|>\sqrt{X/s}.
\]
Define the unnormalised signed sum
\[
 \mathcal V_X=\sum_{(s,6)=1} s
       \sum_{\substack{(p,r),(p',r')\in\mathcal R_s}}^{*}
                   C_{pr}(s)C_{p'r'}(s).                            \tag{2}
\]
This sum does not contain a diagonal, is not required to be nonnegative at finite X, and has no additional factor of two. Both values in (1) are taken on the actual integer quotients, with a **minus** in the shift when starting from s. Neither quotient is a variable with freely chosen prime density.

We prove, with \(\ell_\eta=\log((1-\eta)/(1-\beta))\),
\[
 \liminf A_2(X)\ \ge\ 2\ell_\eta(W_0-4\eta)
      -\sqrt{\ell_\eta\limsup (\mathcal V_X/H^2)}.                     \tag{3}
\]
As usual the assertion is vacuous for infinite upper limit. Thus the single research test is
\[
 \boxed{\displaystyle \limsup_{X\to\infty}\mathcal V_X/H^2\le .000046 .}       \tag{4}
\]
It is stronger than the desired one-sided estimate, not a reformulation of it. The use of the entire second moment makes the condition sufficient only. Replacing the products in (2) by their absolute values fails even on the actual integers: the quotient by \(H^2\) then grows at least on the scale L (§5).

## 2. Absolute one-leg estimates on joint rows

Parameterize a row by consecutive integer i:
\[
 q_i=q_0+ri,\qquad s_i=s_0+pi,\qquad p q_0+2=r s_0,\qquad 1\le i\le M .
\]
The point \(i=1\) is the first in the row; \(M=X/(pr)+O(1)\gg X^{2\eta}\). For \(v_i=q_i\) and separately for \(v_i=s_i\), for every fixed \(A>0\) we have
\[
 \sum_{p,r}\ \sum_{d\le Z}
 \max_{u\bmod d}\ \sup_{J\subseteq[1,M]\ {\rm interval}}
 \left|\sum_{\substack{i\in J\\i\equiv u\bmod d}} E(v_i)\right|
       \ll_{A,\eta} X L^{-A}.                                     \tag{5}
\]
In particular the row weights, a single class and the interval can be chosen after seeing both labels. This assertion is **not** a bound against an arbitrary function of i. More generally one may replace Z throughout (1) and (5) by any fixed positive power of L, but we keep Z as stated.

Here are details for q. Work on dyadic labels \(p\asymp P,\ r\asymp R_1\), put \(Q=X/P\); \(q\asymp Q\). A class of i corresponds to a class of q modulo d together with
\[
                 q\equiv -2p^{-1}\pmod r.
\]
For fixed d and a fixed q-class j modulo d use the coefficients \(a_v=1_{\mathbb P}(v)1_{v\equiv j\bmod d}\) on a fixed interval \([Q/2,3Q]\). The maximal version of the ordinary character large sieve gives
\[
 \sum_{r\asymp R_1}\ \sum_{\chi\bmod r}^{\!*}
     \sup_{J'}\left|\sum_{v\in J'}a_v\chi(v)\right|^2
 \ll L^2(R_1^2+Q)Q.
\]
Here r is prime, the star denotes primitive characters, and \(J'\) runs over intervals in the fixed range. To obtain the displayed form, pad to an interval of dyadic length and split each subinterval into at most two dyadic pieces of each length. Cauchy over the pieces costs \(O(L)\); apply the ordinary large sieve separately on each piece and sum its coefficient square mass, once at each of \(O(L)\) scales.

There is a detail in summing **maximal** errors over residue classes. Split each interval into dyadic pieces *before* the character estimate; for a fixed r and each piece apply Parseval over all classes modulo r to the discrepancy from the principal term. Then sum over the pieces and r. Since a class \(-2p^{-1}\bmod r\) occurs at most \(O(1+P/R_1)\) times, the sum over p,r of the squares of the maximal discrepancies for the fixed d,j is
\[
 \ll (1+P/R_1) R_1^{-1} L^2(R_1^2+Q)Q.
\]
This argument uses every nonprincipal character as primitive at prime r. One cannot simply put the individually maximizing interval inside Parseval. Apply Cauchy over \(O(P R_1)\) pairs. Relative to \(X^2\), the square of the resulting total absolute error is at most a constant times
\[
 L^2(1/P+1/R_1)(1+R_1^2/Q)
 \ll L^2 X^{-\eta}.                                                  \tag{6}
\]
Indeed \(R_1^2/(P Q)\ll X^{-2\eta}\) and \(R_1/Q\ll X^{-2\eta}\). We may sum over the polynomially many powers-of-log choices d,j and dyads. The principal term on a q-interval is the number of primes in the j-class, divided by \(r-1\): q always exceeds r. For a unit class replace that count by \(\phi(d)^{-1}\int dt/\log t\) using Siegel–Walfisz at both ends. For nonunits it vanishes. The errors are summable to every log power since \(Q\gg X^{1/2}\) and each dyad has \(O(P R_1)\) pairs. Changing \(r-1\) to r costs \(O(X/R_1)\) per dyad before the fixed log powers. Dividing the integral by r and replacing by a sum over all i of \(1/\log q_i\) on the corresponding interval costs \(O(1)\) per row by monotonicity. There are \(O(X^{1-2\eta})\) rows.

To see why (1) has this same prediction, average \(1_{i\equiv u\bmod d}c_j(q_i)\) over a period \([d,j]_{\rm lcm}\). The average is zero unless \(j\mid d\), since r is a unit modulo j and a primitive additive phase of denominator j is being averaged on the progression. If \(j\mid d\) the average is \(c_j(q_u)/d\). Hence for \(d\le Z\) the model mean is
\[
 \frac1d\sum_{j\mid d}\frac{\mu(j)}{\phi(j)}c_j(q_u)
   =\frac{1_{(q_u,d)=1}}{\phi(d)} .
\]
The incomplete-period loss is at most a fixed power of L per row, also after partial summation against \(1/\log q_i\). This proves (5) for q. Interchange p,r and use \(s\equiv 2r^{-1}\pmod p\) for its companion. The translated endpoint changes no bound.

## 3. The ordinary part is paid exactly once

Let \(A_2^-\) use the selected p,r labels and the lower weights, so \(A_2^-\le A_2\). By (5) both terms with just one centered factor E and one local model \(R/\log\) are \(o(H)\), even with absolute values taken *after* summing over each row. Indeed each model summand in (1) is periodic apart from the log, with period at most Z, and its periodic coefficients are bounded by 1. Separate its classes and apply partial summation; the loss is only polynomial in L.

On a complete period the mean of \(R(q_i)R(s_i)\) is
\[
    \mathfrak S(Z)=\sum_{d\le Z}\frac{\mu^2(d)c_d(2)}{\phi(d)^2}.
\]
For distinct squarefree denominators, a prime in their symmetric difference gives a zero mean. For equal ones work prime by prime. The affine map between q and s modulo d has both slopes units. At an odd prime the two zeros are distinct and the mean of the two Ramanujan factors is \(-1\); at 2 they coincide and the mean is 1. This is \(c_d(2)\), including the parity factor. Since the series converges absolutely, \(\mathfrak S(Z)\to\mathfrak S_2\). The incomplete remainder after pairing each two terms is \(O(Z^4)\) per row including the sum over both denominators; apply partial summation for the two logs. The total is \(o(H)\). Only after periodic averaging, replace the two logs in the mean term by \(\log(X/p),\log(X/r)\) with relative error \(O(1/L)\). Also \(M=X/(pr)+O(1)\). By Mertens, and ignoring the null cut faces after first removing fixed neighborhoods, the normalized model sum tends to
\[
 \int_a^\beta \frac{w(t)}{t(1-t)}\,dt\cdot
 \int_\eta^\beta \frac{2u}{u(1-u)}\,du
      = (W_0-4\eta)\,2\ell_\eta .
\]
Indeed \(\sum_{p,r}1/(pr)=O_{\eta}(1)\); the omitted diagonal has weight \(o(1)\). The infimum in the lower weight converges uniformly on compact subintervals off the two cut faces and its total error there tends to zero.

In particular for the true sample
\[
 A_2^- = 2\ell_\eta(W_0-4\eta)
  + H^{-1}\sum_{p,r}\omega_{pr}\sum_i E(q_i)E(s_i)+o(1)
 = 2\ell_\eta(W_0-4\eta)+H^{-1}\sum_{s\ {\rm prime}}D(s)+o(1).         \tag{7}
\]
The last equality puts back just the one-leg term already known to be negligible. It is essential to sum over **every compatible r at the same s** before taking a norm. An estimate that gives a fresh s-label on each (p,r) row would not permit this step.

## 4. An off-diagonal criterion

For any occurring s let \(U=X/s\). Then \(U\gg X^\eta\), \(U<r\le3U\). There are at most seven possible p for fixed s,r because each divides the same \(rs-2\) and exceeds \(X^{1/7}\). Thus \(|\mathcal R_s|\ll U\). For any fixed first row at s the number of second rows omitted by the star is
\[
             O\left(\sqrt U+1+U X^{-a}\right).
\]
Indeed \(|r-r'|\le\sqrt U\) costs \(O(\sqrt U)\). For a repeated p require \(sr'\equiv2\bmod p\), with at most \(O(1+U/p)\) choices. The same argument applies to \(p'=r\), while \(r'=p\) fixes its r-label. If a modulus here divides s the corresponding class is empty. There is no hidden \(q=q'\) coincidence: that would give \(q\mid s(r-r')\). But \((q,s)\mid 2\) by the shift equation, and \(q/2>|r-r'|\) for large X. Thus equality of quotients forces \(r=r'\).

Since the summands are uniformly bounded, restoring the omitted terms, even in absolute value, costs
\[
     \ll X^{-\eta/2}\sum_s sU^2\ll X^{2-\eta/2}L=o(H^2).
\]
Consequently
\[
          \mathcal V_X+o(H^2)=\sum_{(s,6)=1}sD(s)^2.                 \tag{8}
\]
In particular every limiting value after normalization is nonnegative. Cauchy in (7) and the reciprocal prime sum over \(X^{1-\beta}<s\le 3X^{1-\eta}\), which tends to \(\ell_\eta\), prove (3). We used \((s,6)=1\) only to enlarge the true prime sum to a set defined without a prime test.

For the constant, [B33's integral certificate](../batch33/center_check.py) gives \(W_0<1.27574556220\). The ordinary mass lost at the cutoffs is at most
\[
       2W_0(\log 2-\ell_\eta)+8\eta\ell_\eta<.001319687.
\]
Under (4) the norm cost is at most \(\sqrt{.000046\,\ell_\eta}<.005645439\). Together they are below .006966, proving the B33 A-column condition **if (4) holds**. This does not pay the B33 T-column or the separate low piece.

## 5. A necessary cancellation on the actual rows

Replace each product in (2) by its absolute value, giving \(\mathcal V_X^{\rm abs}\). Then
\[
                       \mathcal V_X^{\rm abs}/H^2\gg_\eta L .        \tag{9}
\]
To prove this, first note that on all actual prime q in these rows
\[
        R(q)=\sum_{d\le Z}\mu^2(d)/\phi(d)\ll\log(2Z),
             \qquad |E(q)|\ge1/2
\]
for large X. The bound follows, for instance, by expanding \(d/\phi(d)=\sum_{j\mid d}\mu^2(j)/\phi(j)\) and summing reciprocals. On the q-prime hits, \((s,6)=1\) keeps exactly one of the two unit classes of q modulo 3, with odd parity forced by \(pq+2=rs\). In detail, \(p,r>3\) and precisely one unit q-class has \(pq+2=0\bmod 3\); primes q are larger than 3. Applying (5) to the surviving class along with the period computation after (6) gives
\[
 \sum_{(s,6)=1}\sum_{\mathcal R_s}\omega_{pr}1_{\mathbb P}(q)
 =\left(\tfrac12+o(1)\right)
       \sum_{p,r}\frac{\omega_{pr}X}{pr\log(X/p)}
 \gg_\eta X/L.
\]
The last inequality already follows by retaining p,r in two disjoint fixed interior exponent intervals. Thus \(\sum_{(s,6)=1}\sum_{\mathcal R_s}|C_{pr}(s)|\gg X/L\). Apply Cauchy with \(\sum_s1/s\ll L\) on this s range and then delete the same negligible star exceptions as in (8). This proves (9). There is no use of a conjectural positive density of four-prime hits in the argument.

The routine replacement by absolute values therefore fails by an unbounded factor on the **retained, separated pairs**, not only on sparse diagonal terms. The individual true progressions in (5) all pass; they do not estimate those crosses. The missing input is an upper bound with sign kept after coupling distinct r-labels to their **common unrestricted quotient** s, subject only to \((s,6)=1\). We have not proved it. A failure of (4) would rule out this particular second-moment route at the stated tolerance, not refute the target lower bound.

For the directed numerical checks and a small finite replay of the indexing, see [coupled_check.py](coupled_check.py). No finite replay implies (4).
