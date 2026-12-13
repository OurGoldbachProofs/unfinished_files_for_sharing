# R18c · Genuine gap two: a prescribed triple or double on the left, a prime or double on the right

**Paper result for review, without dilation or exceptional shift.** This uses the product-sequence distribution input of [Pascadi v2, Prop. 4.4](https://arxiv.org/html/2505.00653v2#S4), as in R2, and ordinary product BV at the reverse end. It does not use Hughes or any average over small multipliers. The idea is related to the [critical-pair calculation](../correlation/critical-pair.md), but **no factor is removed from either endpoint**. A linearly decreasing price replaces the two-label price, and a reverse upper is used only on the missing, high-priced-coordinate interval.

## 1. Count and pointwise test

Let \(L=\log X,\ S=2\prod_{p>2}(1-1/(p-1)^2),\ H=SX/L^2\). Write \(n=h+2,\ X<h\le2X\), and set
\[
 a=.265,\qquad l=.374,\quad U=.375,\quad c=.3739,\quad b=.390,\qquad d=.62435.
\]
The chosen axis r is a prime factor of h with \(l<u=\log_X r\le U\). For \(j=2,3\), let \(J_j\) count h satisfying
\[
 \begin{gathered}
 P^-(h)>X^a,\qquad\Omega(h)=j,\qquad r\mid h\text{ for such an r},\\
 P^-(n)>X^a,\qquad\Omega(n)\in\{1,2\}.
 \end{gathered}
\]
There is at most one such r: for triples \(2l+a>1\), for doubles \(2U<1\). Our conclusion is
\[
             \liminf J_3/H>.0000093,\qquad
             \liminf J_2/H>.000127.                              \tag{1}
\]
These counts refer to **two different** populations. Neither proves any lower bound for the prime-only part of its second endpoint. In particular, \(J_3\) with prime n is a subpopulation of the original \(C_3\), not of the twin count. If \(C_3=o(H)\), (1) forces the corresponding triple–double pairs instead. Assuming just that there are no twins would not justify this inference.

Write \(R_j\) for the population with the first line of cuts only and \(Y(n)=1_{P^-(n)>X^a}\). Use the label price
\[
                  w(v)=\frac{(b-v)_+}{3b-1}.
\]
For a squarefree n with \(Y(n)=1\), at most three prime factors are possible. If it has three, the sum of their prices is at least \(1-O(1/L)\), by \(\log_X n=1+O(1/L)\). A version avoiding any error from this endpoint is to divide **all prices** by \(1-\log_X(2+2/X)/(3b-1)>0\); this tends to one and is suppressed below. We have the lower bound on \(J_j\) consisting of
* the number of h in \(R_j\) with \(Y(n)=1\);
* minus the sum of \(w(v)\) on that population over prime \(p\mid n\) with \(a<v=\log_X p\le c\);
* minus the sum of \(w(v)\) **only on the three-factor n** on that population for \(c<v\le b\).

For a one- or two-factor n the subtractions are nonnegative. For a triple they pay the entire count. Repeated large factors on either axis occur on \(O(X^{1-a})=o(H)\) integers by the square-divisor bound, and the number of possible labels on actual rough inputs is bounded. The first two terms may include these again at negligible cost. The last term need not contain any repeated factor. Note that for a triple with one exponent \(>c\) the other two cannot both be that large; indeed \(2c+a>1\).

## 2. The forward two-slot transfer

For \(j=2,3\) the mass of \(R_j\), in \(X/L\) units, is
\[
 \int_l^U g_j(u)\,\frac{du}{u}+o(1),\quad
 g_2(u)=\frac1{1-u},\qquad
 g_3(u)=\frac1{1-u}\log\frac{1-u-a}{a}.
\]
For each r use the PNT on a single prime, or the two-prime mass from [the shared-factor calculation §2](shared-factor-switch.md), with its full interval instead of one short cell. The sorting factor is in the smaller-prime integral, so there is no extra multiplicity here.

On each sorted prime-product box in \(R_j\) take r as SW input \(N=X^{u+o(1)}\) and the product of the remaining factors as the other input. The shifted residue is \(-2\). In [Pascadi's (4.15)](https://arxiv.org/html/2505.00653v2#S4) we can use a total level d, putting the large moduli in slots 1,2 and leaving slot 3 empty: the first capacity is just below u and the second just below \(d-u\). The available fixed margins are
\[
              d+U<1,\qquad 5d-3l<2.
\]
The first term in §1 uses a lower linear sieve through exponent a. For clarity one may reduce the large level by \(50\delta\) and reserve a presieve \(X^{\delta/10}\) for primes below \(X^\xi\) with \(\xi\ll\delta\), and use upper and lower small weights \(U_0,L_0\). The joint lower sum is \(U_0 A^- +L_0-U_0\), with \(A^-\) the descending negative Rosser tuple using the even cubic tests. This combination is a minorant: if the large-prime survival is zero then \(A^-\le0\), and if it is one then \(A^-\le1\). Its first large factor has square below the level because \(2a<d\); all other square-prefix inequalities follow from the current or preceding even cubic tests. Thus the tuple splits greedily between the two stated capacities.

In the second term place p itself in slot 1, which has enough room since \(c<l\). Then sieve the remaining part of n from above at level \(d-v\) in exponent units. It suffices to sieve through exponent \((d-v)/2<a\), decreasing this slightly with the levels if necessary. This is **an enlargement only in the upper estimate**: every original n survives. The residual cutoff is strictly below \(v\), so no repeated p is inserted. Its upper Rosser tuple has all the square-prefix tests by the odd cubic constraints; use capacities just below \(u-v\) and \(d-u\). The common elementary packing rule is that before a factor of exponent t, remaining capacities have sum at least \(2t\), so at least one slot fits it.

For example on a u-cell \([u_-,u_+]\), use exponent capacities \(u_--\delta,\ d-u_- -49\delta\) for the lower tuple. For the upper tuple subtract the cell maximum \(v_+\) in the first slot and from the residual level. Mesh may be chosen much smaller than \(\delta\); choose \(\delta\) small enough relative to the fixed margins, including \(l-c\). The preweight goes in the first slot. Then the second and third inequalities in (4.15) have upper exponents \(2u_++d-u_- -49\delta\) and \(2u_++5d-5u_- -245\delta\), respectively. This works also for the small correction alone. The initially prescribed label and its weight can be imposed in intervals with upper sums before refining. No estimate for arbitrary modulus weights at level .62435 is assumed.

For the remaining details use the [R2 §§2–5 prime-product procedure](../../round02/repository/pascadi-upper.md) with the actual two-slot placement above and [R5's lower combination](../../round05/repository/prime-support-transfer.md). The SW factor is one actual prime in an interval, so SW with the auxiliary coprimality deletion follows at the two endpoints; thin boxes of the other factors have bounded multiplicity. Freeze admissible placement on each occupied dyadic tuple cell. Separate the inequalities on the ordered prime factors and the cubic tests by finite Fourier cutoffs, including separation of the first mark from the upper tuple. At fixed \(\delta,\xi\) there are only boundedly many primes in a tuple and at most logarithmic-power total separation cost. After recombination remove the principal coprimality correction at cost \(O(X^{1-a}L^{O(1)})\) as in R2. The distinguished p is sorted first, the rest lie below it, and no multiplicity occurs from its position. Endpoint and equal-axis product boxes have negligible cost by refining at fixed inverse-log mesh as in [R6 §2](../../round06/sieve/r6-parity-axis.md). For the lower main term the standard small correction costs \(o(1)\) in normalized units as \(\xi\to0\) at fixed \(\delta\), by the usual linear sieve decay; see R5 and [R13 §5](../../round13/sieve/rosser-sign.md). First take \(X\to\infty\), then \(\xi\to0\), remove slack and refine the fixed exponent cells. Odd-prime densities are \(1/(p-1)\); the factor 2 is in S.

Consequently the first term per unit mass in H has lower coefficient
\[
 F_-=\frac2d\log\frac{d-a}{a}
\]
since \(2<d/a<3\). The low-mark term has upper coefficient
\[
 F_+=\int_a^c \frac{2 w(v)}{v(d-v)}\,dv
  =\frac{2}{d(3b-1)}
       \left(b\log\frac ca-(d-b)\log\frac{d-a}{d-c}\right).
\]
The upper coefficient on the remaining prime-output test is the ordinary \(2/(d-v)\), with the harmonic density \(dv/v\) for the selected p. In particular \(F_- -F_+>.040035\).

## 3. High prices paid only on actual triples, from the opposite endpoint

In the last subtraction of §1 reverse the roles. The input n is now a product of three actual primes, all exponents above a and one designated exponent \(v\in(c,b]\). Its weighted mass in \(X/L\) units is
\[
            \int_c^b w(v)g_3(v)\,\frac{dv}{v}+o(1).
\]
The only requirements retained on \(h=n-2\) are divisibility by a prime \(r\) of exponent in \((l,U]\) and absence of small prime factors. Use product BV at level \(X^{1/2-\epsilon}\) as in [R17 §2](../../round17/lead/polylog-dilations.md), now in residue \(+2\) modulo \(re\), for sieve divisors \(e\le X^{1/2-U-\epsilon}\). This reverse input is an **upper** bound and need not recognize the exact remaining number of factors of h.

For clarity the sieve cutoff on \(h/r\) may be \(X^{.05}\), not \(X^{.125}\) or \(X^a\). For small fixed \(\epsilon>0\) the sieve ratio is then strictly between 2 and 3. The modulus \(re\) determines r uniquely since \(e<r\); hence the absolute sum over the large marks and small moduli is covered by the single BV budget. The coprime main term differs from full box mass only when \(r\mid n\), because all e-primes are below \(X^a\). Summed against \(1/\varphi(re)\), this costs at most \(O(X^{1-l}L^{O(1)})\) by bounding the number of prime divisors r in any n and using the reciprocal-totient sum on e. Thus the residual upper coefficient tends to \(2/(1/2-U)=16\) as \(\epsilon\downarrow0\). The r density is \(du/u\). As usual weighted exponent intervals are imposed by a fixed upper partition; the tiny shift of the interval by 2 has negligible endpoint cost.

The cost per \(\log(U/l)\) in H units is therefore bounded by
\[
 E_+\;=\; 16\,\frac{\log((1-c-a)/a)}{c(1-c)}
               \frac{(b-c)^2}{2(3b-1)}
   \ <\ .016124.
\]
We used monotone decrease of \(\log((1-v-a)/a)/(v(1-v))\) here. A high mark was charged on **all** possible eligible triples, but not on primes or doubles. This distinction makes the estimate positive.

## 4. Margins

The minimum of \(g_2\) is \(1/(1-l)\); that of \(g_3\) here is \(g_3(U)\), by differentiation. Thus
\[
 \liminf J_j/H\ \ge\
   \log(U/l)\left((F_--F_+)\min_{[l,U]}g_j-E_+\right).
\]
Run the rational [undilated_check.py](undilated_check.py) with assertions enabled. The one-sided inputs are \(F_->.975629,\ F_+<.935594,\ g_3(U)>.490198\). For \(j=3\) the first two terms give more than .0196256 before the high charge of less than .01612313, leaving more than .0035025 inside the parentheses. The directed final bounds exceed .00000935 and .00012772 respectively, yielding (1). These are lower bounds on specific unions of real prime-factor patterns, not bounds on the ratio \(D/T\).
