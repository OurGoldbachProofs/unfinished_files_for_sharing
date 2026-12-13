# R21 · Pay the high prime price with the opposite true triple

**Paper estimate, on the original two integers.** This strengthens the triple statement of [R18c](../../round18/repository/undilated.md); the old statement must not be added. It uses [Pascadi v2, Prop. 4.4](https://arxiv.org/html/2505.00653v2#S4) with a single prime as the Siegel–Walfisz (SW) axis on either orientation. It does not require a conjecture about signed prime correlations, a varying shift, or a small extra multiplier. It does **not** separate the prime and double outputs.

## 1. Same cuts on both sides

Let \(X<h\le2X,\ L=\log X,\ S=2\prod_{p>2}(1-(p-1)^{-2}),\ H=SX/L^2\). Let \(P\) denote primality, \(E_i\) the condition \(P^->X^{.265}\) and \(\Omega=i\) (counted with multiplicity), and \(G\subset E_3\) require the largest prime of h to have exponent \(u=\log_X r\in(l,U]\). Our constants are
\[
 a=.265,\quad l=.368,\qquad U=.378,\qquad b=.403,\qquad
 d(x)=\min\{1-x,(2+3x)/5\},\quad
 g(x)=\frac{1}{1-x}\log\frac{1-x-a}{a}.
\]
For a fixed sign let \([F,G]_\pm=H^{-1}\sum_{X<h\le2X}F(h)G(h\pm2)\) with ordinary indicator notation. Then
\[
              \liminf [G,P+E_2]_\pm >.00027510.                       \tag{1}
\]
Each sign has this bound separately. There is no inference of simultaneous hits for both shifts at the same h. Transposing a bracket changes the sign and incurs \(O(1/H)\) endpoint error. The same proof works with a common smooth nonnegative cutoff of integral one supported in \((1,2)\), by partial summation or fixed outer partitions followed by refinement.

**Use in a signed estimate.** Let \(\langle F,G\rangle=([F,G]_++[G,F]_+)/2\). If the actual budget contains both \(t\langle E_3,P\rangle\) and \(s\langle E_2,E_3\rangle\) as available nonnegative debits, where \(s=.73654,\ t=1.26346\), they jointly pay at least
\[
 \liminf\{t\langle E_3,P\rangle+s\langle E_2,E_3\rangle\}
 \ \ge\ s\liminf\langle G,P+E_2\rangle>.00020262.                   \tag{2}
\]
One may equally replace the second occurrence of \(E_3\) by a larger nonnegative weight majorizing it. This use **requires** that the \(E_2\) input cover the balanced part as well, and that the prime cap has not already charged the same surviving triples as refunds. Formula (2) is not a saving in a single orientation if the two debits there are both oriented the same way. No upper estimate on a signed ratio below 1 follows from (1) alone. If \([E_3,P]_\pm=o(1)\), it does force the corresponding genuine \(G\)-to-\(E_2\) count at the scale in (1); the absence of twins alone is not that hypothesis.

## 2. Three terms, and the actual direction of transfer

On \(n=h\pm2\) use \(Y(n)=1_{P^-(n)>X^a}\) and write \(v=\log_X p\) for any prime divisor of n. Give it price \(w(v)=(b-v)_+/(3b-1)\). On a squarefree triple with \(Y=1\), total price is at least \(1-O(1/L)\). As in R18c one can divide all prices by \(1-\log_X(2+2/X)/(3b-1)\), a factor tending to 1, to ensure exact coverage. On that support no fourth prime is possible; repeated large primes on either side cost \(O(X^{1-a})=o(H)\). We lower-bound (1) by:
1. the G input surviving Y;
2. minus the prices on all such rows for \(a<v\le u\);
3. minus prices for \(u<v\le b\) **only** if n is a true \(E_3\).

These tests overpay for some semiprimes, which is harmless. Because \(2l+a>1\), both the marked r in G and the marked p in the last term are unique whenever present, and are largest. The mass of true triples having their marked largest exponent x in a subinterval of \((l,b]\), in units \(X/L\), is asymptotically \(g(x)\,dx/x\), by integrating their smaller pair as in [R18b §2](../../round18/repository/shared-factor-switch.md). There is no factor 2 from ordering.

The first two estimates are as in [R18c §2](../../round18/repository/undilated.md), now with level varying by u. Use r as the SW coordinate, and its two companion primes as the other input. For any \(\rho\in[l,b]\) the applicable two slots have limiting capacities \(\rho,d(\rho)-\rho\) and slot three is empty. Indeed
\[
             d(\rho)+\rho\le1,\qquad 5d(\rho)-3\rho\le2.
\]
To make these strict introduce level slack \(50\delta\) on compact cells, reducing slot one by \(\delta\), absorbing the small label of exponent at most \(\delta/10\), and choosing the mesh much smaller than \(\delta\). For the first term a lower sieve through a is admissible because \(2a<d(u)\) and all later square-prefix tests follow from the even cubic constraints. For a marked v strictly less than u insert p into slot one. Apply an upper sieve at remaining level \(d(u)-v\), with cutoff slightly below half that residual level: this is below a and v, so every target survives. The odd cubic tests imply all square-prefix tests and the remaining tuple fits the two slackened slots greedily. Thus the first two coefficients per unit G mass are bounded below and above, respectively, by the following limiting expressions:
\[
 Y_-(u)=\frac2{d(u)}\log\frac{d(u)-a}{a},\qquad
 A(u)=\int_a^u\frac{2w(v)}{v(d(u)-v)}\,dv
 =\frac{2\{b\log(u/a)-(d(u)-b)\log((d(u)-a)/(d(u)-u))\}}{d(u)(3b-1)}.
\]
The first formula uses \(2<d(u)/a<3\). The positive-mark residual upper uses exactly the range \(1<s<3\) of the upper linear sieve by the cutoff choice.

The key saving is in the last term. Reverse the orientation **only there**: use n, now a true product of three primes, with its large prime at exponent \(v>u\) as the SW coordinate. On \(h=n\mp2\) only require the prime r at exponent u and absence of small primes, dropping all further information about h. Insert r in slot one and use an upper sieve with half-residual cutoff as before. This is admissible because \(u<v\), and the remaining level \(d(v)-u\) is positive and its half is below a. It costs at most \(2/(d(v)-u)\) with mark density \(du/u\). Thus we pay the high-price integral
\[
        R(u)=\int_u^b\frac{2w(v)g(v)}{v(d(v)-u)}\,dv
\]
per \(du/u\); there is **no** additional \(g(u)\) on this term. Compared with ordinary product BV at level .5, this uses the larger retained label as the distribution input instead of paying 16 throughout.

For both directions the usual details of [R2 §§2–5](../../round02/repository/pascadi-upper.md) and [R5 §§2–3](../../round05/repository/prime-support-transfer.md) apply: use prime-product rectangles and freeze the assignments on occupied dyadic tuples before finite Fourier separation of the order and cubic tests. A marked prime exceeds every prime in its upper tail, so its position is determined. The principal coprimality replacement costs \(O(X^{1-a}L^{O(1)})\), since only divisors at least \(X^a\) can share a prime with the true input. Use the joint minorant of R18c for the lower sieve and take the small split to zero after X at fixed slack. To avoid a hidden margin on the diagonal, cover \(|u-v|<\epsilon\) for either mark by the **forward** ordinary product BV upper with mark v and remaining exponent \(.5-v-o(1)\), i.e. fix a small level slack before removing it. This residual is uniformly positive since \(b<.5\); the mark exceeds every remaining sieve prime and is determined by the modulus. The resulting normalized absolute cost is \(O(\epsilon)\) by the harmonic densities and bounded price. Off the strip use fixed compact rectangles as above, take X first and refine / remove the slack before sending \(\epsilon\) to zero. There is no claim of level d for arbitrary modulus weights.

## 3. Directed lower calculation

Combining the terms gives the lower integral
\[
      \int_l^U \{g(u)(Y_-(u)-A(u))-R(u)\}\,\frac{du}{u}.
\]
[paired_price.py](paired_price.py) uses exact rationals and directed integer rounding. On each interval \([x,y]\) of length \(1/20000\), take \(D=\min(d(x),d(y))\). The lower formula increases with d in this range (differentiate, using \(d/a<3\)); the upper integral is enlarged by using D and endpoint y. Their difference is checked positive. Use the smaller \(g(y)\) by differentiation. For the high cost, enlarge the strip down to x, upper-bound w, g and \(1/v\) at each left endpoint, use the lesser of each pair of d endpoints and subtract y in the denominator. Each resulting signed lower amount is checked positive and uses \(du/y\). The logs use the 22-term positive atanh series with geometric tail. The resulting lower sum is \(.00027510401137\) and the scaled value exceeds \(.00020262\).
