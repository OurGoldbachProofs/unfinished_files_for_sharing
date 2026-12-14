# A refund on the four-prime part of the signed comparison

**Local paper calculation.** Use the same true positive shift, normalization, sharp endpoints and weights as [B34](../batch34/quarter.md) and [B33](../batch33/center.md). The only arithmetic assumptions used below are the previously stated paper inputs for the upper and lower sieves. There is no assumption of either open B33 lower bound.

## 1. Statement and sign

Let \(X\to\infty\) through integers, \(L=\log X\), \(H=\mathfrak S_2 X/L^2\), \(\mathfrak S_2=2\prod_{\ell>2\ {\rm prime}}(1-(\ell-1)^{-2})\). Put \(a=1/7\), \(b=2/7\),
\[
 w(t)=4t(1-t)-1_{a<t\le b}\min(4t^2,13/50),\qquad
 W_0=\int_a^{1/2}w(t)\frac{dt}{t(1-t)}.
\]
At \(X<n\le 2X\), \(G(n)=w(\log_n p)\) if \(n=pq,\ X^a<p<q\) with p,q prime, and zero otherwise. Set **\(m=n+2\)**. Use only squarefree \(m=r_1r_2r_3r_4\) with four primes \(r_1<r_2<r_3<r_4\), \(x_j=\log_m r_j\), satisfying
\[
   B:\quad .02<x_1\le7/32,\qquad x_4<1/2.
\]
Write \(D(x)=4\min(x_1,1/2-x_4)\), the **negative** of B33's central ramp on B. Define
\[
 I=\int_B D\,d\nu,\qquad d\nu=\frac{dx_1\,dx_2\,dx_3}{x_1x_2x_3x_4},
 \quad x_4=1-\sum_{j\le3}x_j
\]
on the **ordered** simplex, and \(\langle f\rangle=H^{-1}\sum_{X<n\le2X,\ m\in B}D(x) f(n)\), where \(m\in B\) includes the stated prime-factor conditions. Thus \(T_4(B)=-\langle G\rangle\). We obtain
\[
 \boxed{\displaystyle
 \liminf_X\big(T_4(B)+W_0 I\big)
  \ \ge\ -(3.569899-W_0)\,I+.00146594.}                              \tag{1}
\]
This lowers the upper bound on the **same** ordinary-reference deficit by more than .0027696 compared to the direct use of [B34 tail (1)](../batch34/tail.md) with 3.57326. Of that change, more than .00146594 is an integrated, signed credit from actual first and second prime divisors of \(n\), **after** the extra width of the initial sieve has been paid for. The rest comes from integrating the original step majorant. This is not the assertion that the actual discrepancy is positive, or that two summands within \(T_4(B)\) have opposite signs: all its summands are nonpositive.

## 2. A signed upper function and the standard price

Write \(z=1/8\), \(c=1/5\), \(e=5/24\), \(h(v)=4v-8v^2\) and \(\alpha=h(c)=12/25\). For n put \(Y_t=1_{P^-(n)>X^t}\) and \(v=\log_X P^-(n)\). Set
\[
 g(v)=\begin{cases}
 \alpha& z<v\le a,\\
 \alpha-h(v)& a<v\le c,\\
 1-h(v)& c<v\le e,\\
 0&\text{otherwise}.
 \end{cases}
\]
Let E say that \(n=prk\) with two **first** prime factors \(p<r,\ P^-(k)>r\), and
\[
       a<v=\log_Xp<y=\log_Xr,\qquad v+3y<.6.
\]
In particular \(y<(.6-a)/3<.153\) and \(k>1\); no row in E is a semiprime. We have
\[
 \langle G\rangle\le
 \alpha\langle Y_z\rangle+(1-\alpha)\langle Y_c\rangle
      -\langle g(v)\rangle-\langle h(v)1_E\rangle+o(1).               \tag{2}
\]
For \(z<v\le a\) the payment is zero after the first subtraction; for \(a<v\le e\) it is \(h(v)\), by the two different definitions of g. With E it becomes zero, not negative. Every other row above e has payment 1. On an eligible semiprime with \(a<\log_n p\le v\le e\) use monotonicity and \(4e^2<13/50\). The sole exceptional jump \(X^a<p\le(2X)^a\) has cost \(o(1)\) by the two-root sieve of [B34 §2](../batch34/quarter.md): q and \(pq+2\) both avoid primes through \((X/p)^{1/1024}\), as all opposed factors exceed \(X^{.02}\). The per-p bound is \(O(X/(pL^2))\) before dividing by H, and the reciprocal strip shrinks. No comparison between two sieve polynomials is being used in (2).

In m product boxes the usual prices per unit \(\int D\,d\nu\) are
\[
 U(t)=\tfrac{10}3\left(1+\int_1^{.6/t-2}\frac{\log s}{1+s}\,ds\right)
        \quad(z\le t\le c), \qquad K=3.243310.
\]
Use \(U(z)\) for \(Y_z\) and the improved K for \(Y_c\) as in B34. The first upper construction is unchanged down to z: \(3t<.6\) at \(t<c\) and \(.6/t\le4.8<5\). For a real least prime with exponent \(v\in(z,c)\), use the standard residual level \(d_0=.6-v\), giving **lower** price per \(dv/v\)
\[
 L(d_0,v),\qquad L(d,v)=\frac2d\log(d/v-1)\quad (2v\le d\le4v).
\]
At \(v>c\) put \(d_0=2v\) and charge zero at this stage. To see the ordinary placement below c, prefix v to the lower Rosser list with its even cubic tests. The full list has the odd cubic tests of the original upper support, including \(3v<.6\). Use [R5 §§2,5](../../round05/repository/prime-support-transfer.md) on the genuine product-axis input as in B34, not a prime-input conclusion of R5. One may use a fixed interval for v with a slightly smaller v-dependent common residual level, then refine; to impose leastness it suffices in the lower bound to sieve the cofactor through the **upper** cell endpoint. In that case sort the full list for placement as in R5 §5 or first use the exact moving cutoff r=p with the tests separated. The order of auxiliary limits is specified in §3 below.

The cost before new credits equals
\[
 \begin{split}
 C_* &= \alpha U(z)+(1-\alpha)K-\int_z^c g(v)L(.6-v,v)\,\frac{dv}{v}\\
     &= h(a)U(a)+\int_a^c h'(v)U(v)\,dv+(1-\alpha)K
       <3.569899.                                                   \tag{3}
 \end{split}
\]
Indeed \(U'(v)=-L(.6-v,v)/v\); the jump of g at a is essential. This identity pays for opening the range below a, which itself produces **no** target hits. We use no old clipped gain on the first term of (2).

## 3. Recovering more from the same least-prime subtractions

Let u be the exponent of **any one** of the four genuine m axes in \([.10,.30]\). Ignore unavailable choices. Use the two extra offers
\[
 d_1=.625-u\qquad(v<u),\qquad
 d_3=\min(1-u-2v,\ .4+.6u-.4v).
\]
Take \(d(v,u)=\max(d_0,d_1,d_3)\); if no available axis, use \(d_0\). Every active improvement has \(2v<d\le.625-v\le4v\). Hence L is increasing in d. Its derivative is
\[
 \partial_d L=\frac{2}{d^2}\left(\frac d{d-v}-\log\frac{d-v}{v}\right)>0.    \tag{4}
\]
For each \(J=(z,a],(a,c],(c,e]\) keep only
\[
         F_J(x)=\max_{u\in\{x_j\}\cap[.10,.30]}
       \int_J g(v)\big\{L(d(v,u),v)-L(d_0,v)\big\}\frac{dv}v.         \tag{5}
\]
The empty maximum here is zero. This is a maximum, not a sum over possible axes.

For verification take the modulus slot exponents \((A,M,R)\) with tests
\[
 A\le u,\qquad 2u+M+2R\le1,\qquad 2u+5M+2R\le2                       \tag{6}
\]
as in [R82c (3)](../../round82/lead/band.md), [R84c §2](../../round84/lead/joint.md). Fix the marked p in slot 1 with loads bounded by \((v,.25,.375-u)\) or in slot 3 with \((u,d_3-u,v)\). Both sets satisfy (6) and the two free slots have sum \(d_1,d_3\), respectively. In the active slot-3 case \(d_3-u>0\): below c, \(d_3>.6-v\ge.4\), and above c it exceeds \(2v>.4\). In the lower-sieve suffix \(w_1\ge w_2\ge\cdots\), the even cube tests \(\sum_{i<j}w_i+3w_j\le d\) and \(2v<d\) imply **every** square test \(\sum_{i<j}w_i+2w_j\le d\). For odd \(j\ge3\) use the previous even test. Thus the suffix fits greedily in any two bins of combined capacity d: a failure contradicts the corresponding square.

Here and in §4, on each fixed m-box we have an actual SW prime axis with known exponent u and a bounded-multiplicity complement. If no axis is needed for a special choice, take the smallest m prime (limiting exponent in \([.02,7/32]\)). Use the prime-product transfer of [B34 §2](../batch34/quarter.md), with ordinary mass from PNT and Mertens; discard or majorize neighborhoods of order ties and cut faces before passing to the limit. No individual n selector or weight on a prime not represented by a separated interval is used. Split first into m-boxes and fixed boxes for the **opposed** labels, then choose one admissible offer on each. For §3 work on compact strict interiors \(d>2v,\ v<u\) when needed. Reduce both free capacities by large fixed multiples of a small \(\sigma\), the residual level slightly more, and use slot 1 for the small presieve modulus of exponent at most \(\sigma/10\). At a fixed margin subdivide into boxes much finer than the margin. This preserves the strict tests with room for dyadic endpoints. In the original upper support and its prefixed lower case use R5's level reduction \(.6-50\sigma\) and original placement.

For each ordered dyadic tuple fix its packing on a witness, separating the actual prefix and order comparisons by [R5 §§2–3](../../round05/repository/prime-support-transfer.md). The resulting estimates use the stated convolution theorem there, with **shift −2** from m to n and the local density \(1/(\ell-1)\) at odd primes. The actual modulus is odd, and the omitted principal terms from nonunits per input are \(O(L^{C'}X^{-.019})\) by B34. Keep the exact small-prime indicator by its unsigned approximation error before taking auxiliary limits. In any lower term here or in §4 one can exclude the external marks from the sieve primes. Their missing local factors are \(1+O(X^{-a}+X^{-z})\), and spurious repetitions of an external prime are negligible by square counting. More generally the rough hits with a repeated prime cost \(O(X^{1-z}+\sqrt X)\) before normalization, with boundedly many offered mark tuples since all marks exceed \(X^z\). At fixed slacks take \(X\to\infty\), remove the presieve error as in R5, then pass through arbitrarily small margins and refine the fixed boxes. The usual local one-dimensional lower function gives \(L(d,v)\) per \(dv/v\), by Mertens on p and the same sieve normalization as [B34](../batch34/quarter.md). All integrals here are bounded on compact intervals with null cut faces. The use of \(u=\log_m r_i\) instead of \(\log_X r_i\) in the limiting calculation affects only vanishing boundary neighborhoods. We obtain
\[
 \liminf_X\langle g(v)\rangle\ \ge\
 I\int_z^c g(v)L(.6-v,v)\,\frac{dv}v+\int_B D\sum_J F_J\,d\nu.
\]

## 4. A genuine second hit, not inferred from the first moment

Use the cells with some \(u=x_j\in(.153,.247)\); put \(P(x)=1\) there and zero elsewhere. The two prime marks in E need not fit into a single slot. Instead place \(v\) in slot 1 and \(y\) in slot 3. The residual level for the lower sieve of k through r is
\[
        d=.6-v-y>2y,\qquad d<4y .
\]
Denote its decreasing list by \(w_i\le y\). We prove the limiting placement in (6) directly.

* Use the square tests to split the suffix into two bins of capacities \(u-v\) and \(.6-u-y\), both positive. The second capacity exceeds .2. In this bin take its subsequence in the original order until first reaching .2. Let M equal the selected total, padded to .2 if exhausted below that. The rest of this bin, together with y, will go into slot 3.
* We claim \(M\le4/15\). One entry cannot cross, as \(y<.153\). The sum of the first two entries, when they exist, is at most \((d+2y)/3<4/15\) by \(w_1+3w_2\le d\). If crossing at position three in the subsequence by an entry \(>1/15\), the total is at most \(w_1+w_2+w_3\le d-w_2<.6-2/7-1/15<4/15\). Every fourth or later entry is at most \(d/6<1/15\) by the fourth cube test. In all other crossing cases the overshoot is at most \(1/15\).
* Thus the loads are at most \(u,M,.6-u-M\), meeting (6) by \(.2\le M\le4/15\). The padding is lawful since \(.6-u-y>.2\). For actual margins use \(\lambda=1-100\sigma,\ u'=u-\sigma\) as the **unscaled** design u, divide the marks and list by \(\lambda\), and take residual level below \(.6\lambda-v-y\). Work on compact interiors before shrinking slacks. The strict hypotheses \(v+3y<.6\) and the u interval persist for the design. On multiplying bin capacities back by \(\lambda\), slot 1 has slack at least \(\sigma\); the last two tests have upper bounds \(1-(1-\lambda)(1-2u')+2\sigma\) and \(2-(1-\lambda)(2-2u')+2\sigma\). These suffice for the same presieve and endpoint conventions.

Each external pair in E has a unique order. Sieve only the cofactor k for the lower count; on a small fixed cell one can sieve through its upper y endpoint and reduce the level by its diameter plus margin, losing no limiting price. A collapsed product has boundedly many choices of its two marks. The local price of \(pr\) is \(1/\phi(pr)\). With §3 this proves
\[
 \liminf_X\langle h(v)1_E\rangle\ge J_2\int_B DP\,d\nu,\qquad
 J_2=\int_{\substack{a<v<y\\ v+3y<.6}}
 h(v)L(.6-v-y,y)\,\frac{dv\,dy}{vy}>.00025943.                     \tag{7}
\]
This \(J_2\) is a scalar here, **not** the B32 half-prime functional. On \(E\), (2) has already returned \(\alpha-h(v)\), so (7) uses only the remaining \(h(v)\), never the full original \(\alpha\). No multiplier \(1/2\) for unordered *actual* marks is needed. Taking both charges from a single lower bound for the first mark without proving (7) would not work.

## 5. Directed computation

[rebate.py](rebate.py) uses integer floors with scale \(S=10^{18}\). An upper certificate for (3) uses the left prices \(U(t_j)\) and increments of h on 2,048 equal cells, including \(h(a)\) in the first cell. It uses the same convergent log series as [B34 §3](../batch34/quarter.md), ceiling each contribution in units of \(1/S\).

For (5) use grids \(N=480\) for u and \(R=13440\) for v. At \(u\in[i/N,(i+1)/N],\ v\in[j/R,(j+1)/R]\) take the larger of the two **lower** ends of \(d_1,d_3\), rounding d down to a multiple of \(1/R\), allowing slot 1 only if the upper v endpoint is at most the lower u endpoint. Ignore cells not entirely inside the allowed u range. Write \(d_*\) for this rounded level and \(d^0\) for the upper endpoint of \(d_0\) on the v cell. Only \(d_*>d^0\) is used. The positive derivative in (4) decreases in d and increases in v throughout the range. Therefore
\[
 L(d(v,u),v)-L(d_0,v)\ge (d_*-d^0)\partial_d L(d_*,j/R).
\]
For \(q=1-2j/(R d_*)\le1/2\), use \(\log(Rd_*/j-1)\le2q+2q^3/(3(1-q^2))\). The minimum of g is the value at the upper v endpoint on each of its three pieces. Use \(1/(j+1)\) for the harmonic width. Take the maximum of the resulting **integrals** over the four possible u axes on each m cell, separately for each J.

For (7) use the same R grid in v and y. Use the lower h, upper v and y and lower residual \(d_{\min}\). Keep \(d_{\min}>2y_{\max}\); the lower sieve price is at least \(4(d_{\min}-2y_{\max})/d_{\min}^2\) by \(\log t\ge2(t-1)/(t+1)\) for \(t\ge1\). When both marks occupy the same cell, retain half the area. This halves the area, not the vote on a real ordered pair.

On B, take all four exponents in N-grid cells with nondecreasing lower indices \(i,j,k,l\). If \(s=N-i-j-k-l=1,2,3\), the coordinate volume before ordering is \(1,4,1\), respectively, in units of \(1/(6N^3)\), by slicing the unit four-cube or inclusion-exclusion. Divide by the product of the factorials of the equal-index multiplicities. Use the lower D and upper \(\prod x_i\), omitting cells crossing cutoffs. Each computed mass or mass times a credit is rounded down. The sums over 1,006,339 cells are as follows:

| integral | lower numerator at S |
|---|---:|
| \(I\) | 387877925171093575 |
| \(\int_B D F_{(z,a]}\,d\nu\) | 663256130921152 |
| \(\int_B D F_{(a,c]}\,d\nu\) | 269119581775739 |
| \(\int_B D F_{(c,e]}\,d\nu\) | 471293327423867 |
| \(J_2\int_B DP\,d\nu\) | 62280342373600 |

The last four rows sum to \(>.00146594\). Inserting (3), (5), (7) into (2) yields (1). Compared to 3.57326, the three interval returns plus the two-label return and the interpolation of the upper staircase together improve the same deficit bound by more than .0027696. The ordinary mass used for this last comparison is **lower** bounded because the difference of prices is positive.

## 6. Stop test and boundary of the method

Keep the credit only for this part of the actual four-prime layer. It is neither a credit against the negative terms of another statistic nor a second deduction from the B34 strip above \(7/32\). To see the size obstacle even for these *particular* offers, \(d(v,u)-d_0\le.025\) on their support and \(d_0\ge.4\). By (4), \(\partial_d L\le 4/.4^2=25\). Hence \(\sum F_J\le .625\log(5/3)<.32\). Moreover \(J_2\le(2/.285)\log(.153/a)^2/2<.017\), using \(d>2a,\ \log(d/y-1)<1\) here. Even evaluating these credits exactly, \(C_*\ge K\), so the resulting upper *budget* for the deficit remains greater than \((K-W_0-.337)I>.63\). This is not a lower bound on the actual deficit. It explains why refining the same integration alone cannot certify a near-ordinary four-prime comparison. Resolving the remaining signed discrepancy needs another input, for example one distinguishing an actual prime cofactor from a rough composite on the n side. Neither a lower estimate for \(A_2\) nor a twin-prime estimate has been obtained.
