# From the optimal ordered prices to a true two-ended sieve debit

**Paper estimate.** This replaces the maximum-mark bound in [R25, ordered overlap](../../round25/repository/ordered-overlap.md), using its two-label upper distribution lemma with an arbitrary input mark larger than the two output labels. It is not an independent addition to that bound. Neither parity nor a twin-prime count is inferred from it.

## 1. A family of ordered tests

Take a fixed nonnegative smooth V of integral one supported in a compact subset of \((1,2)\), positive integers X tending to infinity, \(L=\log X\), \(H=2\prod_{p>2}(1-(p-1)^{-2})X/L^2\), product over primes. Use
\[
        [F,G]=H^{-1}\sum_m V(m/X) F(m)G(m+2),
        \qquad m_X(F)=\frac LX\sum_m V(m/X)F(m).
\]
For either \((a,b)=(.154,.260),(.144,.266)\), put \(T(n)=1_{P^-(n)>X^a}\). A mark is a distinct prime divisor with exponent \(\log_X p\in(a,b]\). Denote the increasing list of marked exponents by \(u_1<\cdots<u_k\), and put
\[
 E=T A_k,\qquad A_k=(k-2)_+/2,\qquad B(j)=j(j-1)/12 .
\]
We obtain
\[
 \limsup [E,E] <
 \begin{cases}
 .007629,&(a,b)=(.154,.260),\\
 .016473,&(a,b)=(.144,.266).
 \end{cases}                                                            \tag{1}
\]
No model for simultaneous primality is assumed.

Use \(w_{k,i}\) from [PC (2)](prefix-cover.md). At an actual pair the two increasing mark lists can be merged strictly since an odd prime cannot divide both ends. Apply the finite cover and multiply by both T's. Exactly two sums result, upper bounding the desired product: for each choice of input endpoint M and opposite endpoint N take
\[
       \frac16\,T(M)T(N)\sum_{i=1}^{k(M)} w_{k(M),i}
                       \sum_{x<y<u_i(M)}1 ,                           \tag{2}
\]
where x,y are distinct marks in N in their own increasing order. In particular, the output need not have three marks. No condition that its unselected marks are below u is required. The choice of weight on M uses only its own factorization. Repetitions of a prime need not be listed twice; repeated-factor integers within T have total count \(O(X^{1-a})\) in this range and can instead be removed at negligible cost.

## 2. Arithmetic upper and its monotonicity

For the input mark \(u_i\) use that true prime as the SW axis on each product box. Its price depends only on k and i. The transfer in [R25 §2](../../round25/repository/ordered-overlap.md#2-two-label-distribution-with-an-input-axis-above-both-labels) bounds the two output marks in (2) by the limiting cost
\[
 c(u)=\int_{a<x<y<u}\frac{2\,dx\,dy}{xy(t(y)-x)},\qquad
 t(y)=\max(.6-y,\min((1-y)/2,1-5y/2)).
\]
This cost is nondecreasing. In the lower range \(y<.2\) prefix the upper list by y,x. In the upper range put y in slot 2 and x directly in slot 1, leaving \(u_i-x,t(y)-u_i\) for the rest, with \(t(y)\ge .335>b\). The strict strip for \(u_i-x\) and the switch at .2 are handled by the one-mark estimate of the same lemma. It does not require \(u_i\) to be the final mark. Fix the input prime-product boxes, then choose the axis. There are at most six choices and each weighted box is bounded. The finite sums over ranks and over the two shift signs incur no new limiting uniformity. Reversing the shift changes the smooth weight by \(O_V(1/X)\), negligible before any distribution argument. The order of the small-presieve, slack and mesh limits is as in that lemma.

Write \(j(n,y)=\#\{i:u_i(n)\le y\}\). At each y the exact total remaining price on the input row is
\[
       A_{k(n)}-\min(A_{k(n)},B(j(n,y)))=(A_{k(n)}-B(j(n,y)))_+.
\]
Define the ordinary one-variable mass
\[
       M(y)=\lim_X m_X\big(T(A_k-B(j(\cdot,y)))_+\big).
\]
It is nonincreasing. One may interchange the bounded rank sums and limiting integrals by the ordinary product formula below, or by finite upper cells and monotonicity. Integrating \(1/(x(t-x))\) in (2) and summing **both** orientations now gives
\[
 \limsup[E,E]\le \frac23\int_a^b\frac{M(y)}{y t(y)}
         \left(\log\frac ya+\log\frac{t(y)-a}{t(y)-y}\right)dy .           \tag{3}
\]
This coefficient is \(2\) orientations times price \(1/6\) times the numerator 2. If all mass is placed at the maximum instead, then \(M\) is replaced by the mass of \(T A_k1_{j<k}\). The difference from the prefix cap is strictly positive on a positive-volume region: take two marks near .17, one near .23 and the remaining prime near .43 when \(y=.20\). Then k=3, j=2, and the removed mass on this region is one sixth times its ordinary product mass. This comparison concerns the upper integrals, not a claim of a corresponding strict difference between integer counts.

## 3. Three-colour recurrence and directed replay

At each cutoff y split exponents into the three intervals \((a,y],(y,b],(b,1]\). Let \(f_J(z)\) be the density of total z obtained by integrating each labelled exponent v with \(dv/v\) over its interval and dividing by the product of the three multiplicity factorials, where \(J=(j,k-j,l)\). An empty band contributes nothing if it is required. At size one the density is \(1/v\) on the requisite interval. At size at least two, with \(I_r\) the rth band,
\[
 z f_J(z)=\sum_{r:J_r>0}\int_{I_r} f_{J-e_r}(z-v)\,dv .
\]
This follows by writing z as the sum of its coordinates, then cancelling one factor at a time, including its multiplicity from the factorial. In particular by the ordinary PNT/Mertens simplex formula as in [R21 §1](../../round21/correlation/e-mass.md),
\[
 M(y)=\sum_{k\ge3,\ k+l\le6,\ l\le2}\ \sum_{j=0}^k
           \frac{(6(k-2)-j(j-1))_+}{12}\ f_{j,k-j,l}(1).                 \tag{4}
\]
The bands genuinely restrict only one integer before applying (3). The bounds \(7a>1,\ 3b<1,\ 3a+3b>1\) give the indicated ranges on relevant inputs, and all predecessor counts for (4) also have \(l\le2\). A zero-width top slice of a simplex has zero mass here. No prime progression estimate is obtained by multiplying two instances of (4).

The script, Python 3 and NumPy, assertions enabled, has output. It stores upper cell values of the three-band recurrence in units \(1/Q\), \(Q=10^{10}\), on intervals of length \(1/N,\ N=10000\). All band endpoints lie on the mesh. On cell i the preimage of a band of integer endpoints low,high is contained, modulo endpoints, in the union of cells with indices from \(\max(0,i-\mathrm{high})\) through \(i-\mathrm{low}\) inclusive. The factor \(1/z\) is at most \(N/i\) on every occupied cell. At \(z=1\) the integration indices run from \(N-\mathrm{high}\) through \(N-\mathrm{low}-1\) exactly. The check \(f\le90\) at each stored step and \(300NQ<2^{63}\) bound every cumulative sum, the addition of up to three predecessors and the rounding offset before division. The last weighted sums use Python integers. At a= .144 the mass at y=a in this coarser certificate may exceed the separate finer value used in the main single-coordinate estimate. It is an upper in (3), not a replacement for that input.

For (3) use M at the left endpoint of each interval of length .001. Subdivide each of these into 250 equal parts. The reciprocal y is taken at the left; \(1/t\) and both logarithms are taken at the right. Indeed \(t\) decreases, and \((t-a)/(t-y)=1+(y-a)/(t-y)\) increases. The positive odd logarithm series uses repeated doubling to reduce the ratio to \([1,2]\), so its argument q is at most \(1/3\); through degree 41, the omitted positive tail is bounded by \(2(9/8)q^{43}/43\). All decisions are rounded upwards, including the final output to twelve decimal places. The first column in each row is the prefix policy, the second the maximum-only policy **on the same mesh**:

| (a,b) | prefix | maximum only |
|:--|--:|--:|
| (.154,.260) | .007628160223 | .009482759903 |
| (.144,.266) | .016472681805 | .020699304654 |

These numbers prove (1). Use only the first column in place of the adverse single occurrence of \([E,E]\) in [R24 §2, (4)](../../round24/lead/rough-pairs.md), with the correctly matched new first-moment bound if the cutoff is changed. No other term receives this same rebate.
