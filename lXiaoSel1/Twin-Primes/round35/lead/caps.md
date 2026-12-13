# R35 · A single fixed rough cutoff on each side, no selected product past the four-sevenths power

**Scope.** A sufficient condition on an unknown signed discrepancy, not an estimate proving that condition. We use the actual \(Y_a,P,C_a,m,[\cdot,\cdot],V,H\) of [R34 §1](../../round34/lead/short.md) for either one fixed orientation, with \(a=1/5,\ b=1/12\). The logarithms of the selected primes have **one common cutoff**, also used on their whole multiple. The opposite input is the actual composite \(C_b\).

## 1. The statistic

For \(1/2<\theta\le3/5\), count N distinct prime divisors of m with exponent \(x=\log_X p\) in \((1/5,1/2]\). Price the pairs of distinct such divisors by their total exponent alone:
\[
 B_\theta(m)=Y_a(m)\left(N-
 \sum_{x<y}\big(1_{x+y<1/2}+2\cdot1_{1/2<x+y<\theta}\big)\right).
\]
Set
\[
 \mathcal T_\theta(X)=[B_\theta,C_b]-m(B_\theta)c_b.
\]
None of the single and double labels used here has any prime above \(\sqrt X\). Singles can occur at exponents in \((.2,.5]\) and pairs only at \((.4,\theta)\). **The whole multiple must still be \(X^{.2}\)-rough.** In particular, a level of distribution for the plain progression without this restriction is not an estimate of this statistic.

We obtain for the following three choices
\[
 \begin{array}{c|r}
 \theta&\liminf_{X\to\infty}(PP-\mathcal T_\theta)\text{ exceeds}\\\hline
 4/7& .00247\\
 .58 & .03527\\
 .60 & .13385
 \end{array}                                                     \tag{1}
\]
Thus a limsup of at least \(-.0024\) for the first discrepancy would suffice to give infinitely many twins. No row of (1) supplies the missing limsup.

## 2. Loss by sign, paid on distinct supports

Off null faces of the harmonic simplex let \(G_\theta\) consist of true three-part lists above a with maximum \(<1-\theta\), and let \(K_\theta\) be the number of unordered pairs of sum in \((1/2,\theta)\) on a four-part list above a, zero otherwise. With the usual \(o(1)\) boundary convention in all brackets,
\[
             B_\theta=C_a+2G_\theta-2K_\theta.                   \tag{2}
\]
Indeed the giant and two-part rules are as in [R34](../../round34/repository/two-label.md). Three parts with no giant use three singletons. A pair of sum below \(\theta\) then omits an exponent \(>1-\theta\ge.4\); as the third part must exceed .2, at most one such large exponent exists. Exactly the triples missed by this choice contribute the excess 2. Four parts have no giant and exactly three short pairs by complementation. The other charged pairs give the stated negative term, with their **full multiplicity**. A fifth part is possible only in a vanishing boundary. All equality and repeated-factor errors are removed by thin boxes first, using the ordinary upper sieve on the opposite input, as in R34 §2. The tests are bounded, with nonnegative majorants for each error.

Let \(g=m(G_\theta),\,k=m(K_\theta)\). Use \(\liminf[Y_a,P]>L=2.33175\), from [R34 (1),(2)](../../round34/correlation/rough-prices.md) with \(a=.2\), retaining only first exponents below .18 for the improvements. Explicitly
\((7/2)\log3-4\log(3/2)+.10847357958622>2.33175\).
For any of the nonnegative first-side box weights in (2), the unmodified ordinary sieve at level \(1/2\) gives lower V' and upper U prices for \(Y_b\). In addition \(\limsup [K_\theta,P]\le3.269k\) by [R32, box comparison](../../round32/lead/centered.md) using [test A with its fourth term](../../round20/correlation/fourth.md). Only its four-prime case is needed: the smallest prime is a medium SW axis of exponent between .2 and .25, and the other factors and the selected pair are specified by fixed exponent comparisons. No HB expansion for a balanced input is needed here.

Put \(u=U-c_b,\ v=c_b-V'+3.269\). Substituting (2) into the exact identity of R34 gives
\[
 \liminf(PP-\mathcal T_\theta)
 \ge L-u(c_a+2g)-2vk.                                        \tag{3}
\]
The three costs use \([C_a,Y_b]\le Uc_a+o(1)\), \([G_\theta,C_b]\le Ug+o(1)\) and \([K_\theta,C_b]\ge(V'-3.269)k-o(1)\), respectively. In particular the positive triple excess is **not** charged at the much higher rate used for a lost four-part pair. No independence between labels is used.

## 3. Constants and directed replay

At level \(1/2\), \(s=6\). From the delay equations,
\(F(s)+f(s)=2e^\gamma\omega(s)\) and \(s(F(s)-f(s))=2e^\gamma\rho(s-1)\)
for \(s\ge2\), with Buchstab \(\omega\) and Dickman \(\rho\); the difference identity follows first on \([2,3]\) and then by induction. Therefore
\[
 U=2(1+c_{1/6})+2\rho(5),\qquad V'=2(1+c_{1/6})-2\rho(5).
\]
To evaluate \(\rho(5)\), take the alternating sum of the ordinary k-factor masses at \(1/6\), starting with \(+1\). Indeed, on scaling by six the functions \(T_j(t)=t g_j(t)\) of [R34](../../round34/correlation/rough-prices.md) have \(T_1=1\) for \(t\ge1\), \(T_{j+1}(t)=\int_1^{t-1}T_j(v)\,dv/v\) (zero if \(t\le2\)). Their alternating sum equals 1 up to t=2 and has derivative minus its value at \(t-1\) divided by \(t-1\) thereafter, so it is \(\rho(t-1)\) on this range.

Write \(R=1-\theta,\ t(x)=\max(a,\theta-x)\). Harmonic integration gives
\[
 g=\frac13\int_a^R\frac{\log^+((1-x-t(x))/t(x))}{x(1-x)}\,dx,\qquad
 k=\int_{1/2}^{\theta}
 \frac{\log((s-a)/a)\log((1-s-a)/a)}{s(1-s)}\,ds .
\]
For g the two remaining parts must both be between \(t(x)\) and \(1-x-t(x)\), and their integral contributes twice the log divided by \(1-x\), cancelling a factor 2 in \(3!\). For k distinguish the unordered pair and its unordered complement, giving \(1/(2!)^2\); a given charged pair has only the high-sum orientation.

Run **py -3 -B caps.py**. For ordinary masses use the R34 directed recurrence with denominator 300000. For g and k use denominator 210000, \(10^{14}\) precision, and 24 positive atanh terms with the same 128-unit upper allowance. All ratios are checked to lie between 1 and 3 off the zero pieces. On the cell starting at \(i/N\), use \(i(N-i-1)/N^2\) as a lower denominator, the lower t and upper \(1-x\) for g, and the first log at the right and the second at the left for k. The code obtains \(c_a<1.8072864,\ u<1.000914,\ v<2.26991\) and, at \(4/7\), \(g<.17035902,\ k<.03949691\). The comparisons (1) are rational and use the unrounded endpoints.
