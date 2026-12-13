# Nearly exact moments with strict logarithmic weights

This strengthens [the model](fourier-model.md). The model still uses **actual rough integers**, not just primes, on each dyad separately. It preserves all the tests proved there and [the arc tests](arc-tests.md). It does not prove or refute a prime-pair statement.

## 1. Which equality is impossible, and which can be made exact?

Let \(L=\log X,\ \ell=\log L,\ K=\lfloor\log_2(L/\ell^4)\rfloor\). Thus \(K\sim\log_2 L\), where the subscript denotes base two. Use the other notation of the model, including the supply \(N\ge3H\). The following two versions are available.

* **Strict support weights.** Each array has the form \(1_{A_i}(n)\log n\), \(A_i\subset Y\), with \(|A_i|=\#(\mathbb P\cap I)\) **exactly**. There are zero supported gap-two pairs for \(i=0\) and exactly \(\lfloor H\rfloor\) for \(i=1\). With the same T,D as the actual primes,
\[
                  |S_i(0)-T|+\left|\sum_n u_i(n)^2-D\right|<X^{-K+2}.       \tag{1}
\]
The whole-circle bounds, BV and the two signed arc tests persist. In this strict version **exact** equality at zero would already imply \(\prod_{n\in A_i}n=\prod_{X<p\le2X}p\). Every factor on the left would have to be a prime in the dyad, so \(A_i\) would be the actual prime set.
* **Exact mass and energy.** Keep the same two supports. Modify at most two occupied values in each array by \(O(L X^{-K+2})\) apiece. This makes both mass and energy exactly those of the actual primes and keeps all other conclusions. In particular a deviation on only two sites suffices where no deviations at all would force uniqueness.

Only isolated sites in the graph of potential gap-two edges are used for the extra corrections. The endpoints of the two arrays are not "close to primes" in the sense of classification. It is their test data that are close.

## 2. A common initial calibration

Write \(z_n=\log(n/X)\) and \(\mathbf v(n)=(1,z_n,z_n^2)\). By [the model (3)](fourier-model.md), partial summation and PNT, the error vector
\[
    \mathbf b=\sum_{n\in I}(1_{\mathbb P}(n)-\beta(n))\,\mathbf v(n)
\]
has size \(O_A(XL^{-A})\) for every fixed A. Choose three separated fixed interior subintervals of I, each of length a fixed positive multiple of X. In each take all **isolated** primes, i.e. primes in no available Y-pair. There are \(\gg X/L\) in each: discard at most \(O(X/L^2)\) nonisolated points by the elementary upper-bound sieve with the two roots \(0,-2\) up to a sufficiently small fixed power below \(X^{.265}\). Use the same argument anywhere below for fixed positive lengths. This upper bound is independent of the supply lower bound in §1.

The three column sums of \(\mathbf v\) over these pools form an invertible matrix with inverse \(O(L/X)\). Indeed its determinant sums positive Vandermonde determinants if the intervals are in increasing order. Add one constant to each pool's probabilities \(\beta(n)\) so their three total changes equal \(\mathbf b\). Each is \(O_A(L^{-A})\) for all A. The adjusted probabilities on Y are in \([.4,.5]\) eventually, and no endpoint of an edge was changed. This is an existence construction, allowed to know the exact three **one-site** totals of the actual primes.

Use [the model §4](fourier-model.md) with these new marginal probabilities, the same flags and PFQ choices. The expected vector of the halfway configuration before flag-count correction is the exact prime target. We may insist that the discrepancy in its three coordinates be \(O(\sqrt X L)\), by bounded independent blocks. Flag-count correction and signed rounding add at most \(O(\sqrt X)\) and \(O(1)\) respectively to these three errors; the latter uses bounded variation in each ordered endpoint list. In particular the two final support counts agree and their centered log moments differ by \(O(1)\). In addition to these events and the global Fourier event we impose the reservoir events below, all of probability tending to one before PFQ. Choose disjoint fixed positive-length windows for initial count adjustment, the final two occupied anchors, and the coarse and fine reservoirs. All have the same abundance of isolated primes; their Bernoulli variables are independent.

## 3. Building small reversible changes to moments

For \(h=0,1/4,2/4,\dots,K-1\) use cubes of order \(k=\lfloor h\rfloor+1\le K\). A cube in the integers has \(2^k\) distinct vertices
\[
         n+\sum_{i\in J}a_i,\qquad J\subseteq\{1,\dots,k\},\quad a_i>0 .
\]
It is reversible when exactly one parity of the vertices is selected. Switching to the other parity changes the count by zero. For the remaining two coordinates the change, up to sign, is
\[
 \mathbf d
  =\int_0^{a_1}\!\cdots\int_0^{a_k}
     (z^{(k)}(x), (z^2)^{(k)}(x))\,dt_1\cdots dt_k,\quad
 x=n+\sum t_i,\quad z(x)=\log(x/X).
\]
This follows by k forward differences. Here \(z^{(k)}(x)=(-1)^{k-1}(k-1)!x^{-k}\) never changes sign, and
\[
                 (z^2)^{(k)}(x)/z^{(k)}(x)=2(z(x)-H_{k-1}),
 \qquad H_j=\sum_{i=1}^j1/i .
\]
In particular the slope \(d_2/d_1\) lies between the two endpoint values of this ratio, even for very unequal steps.

For every h use distinct left and right pools (say inside \(1.03X\) to \(1.34X\), and \(1.66X\) to \(1.97X\)). They provide slopes separated by a fixed positive gap, in both orientations. At \(h=0\) reserve two separated fixed subintervals in each pool and pair disjoint isolated primes from the two subintervals. We get \(\gg X/L\) such pairs in either pool; each \(|d_1|\) is bounded below by a positive constant. Keep a fixed positive fraction of each orientation with probability tending to one by independent Bernoulli trials. These coarse windows have fixed length independent of K.

For the positive h in each of the two remaining fixed windows, greedily allocate disjoint groups of blocks as follows. First restrict to isolated primes; there are \(\gg X/L\). At scale h use blocks of integer length
\[
            T_h=\lfloor X^{1-h/k}\rfloor,\qquad
 X^{1/(4K)}/2\le T_h\le X^{7/8}.
\]
The lower bound holds because \(h\le k-1/4\); the upper bound follows already from \(h\ge1/4\) and the formula for k. Repartition the window at each h into these blocks and discard the last incomplete block. As long as at most half the original points have been used, blocks containing at least \(c T_h/L\) unused points in total supply \(\gg X/L\) points for sufficiently small absolute c. We will only need \(c' X/(KL)\) disjoint cubes at a scale if \(2^k\) is bounded; in general use \(\lfloor c' X/(2^k KL)\rfloor\) of them, with small absolute \(c'>0\). Thus all the required scales together consume less than half. It is enough to prove that a block with \(\ge c T_h/L\) available points contains one admissible cube; then repeat the greedy selection, not a random selection of overlapping blocks.

Embed such a block in the cyclic group of order \(8T_h\). For its available subset of density \(\rho\ge c/(8L)\), the number of labeled k-cubes allowing coincidences is at least
\(\rho^{2^k}(8T_h)^{k+1}\)
by iterated Cauchy or Jensen: pass to the intersection with a translate, then average the translate. Coincidences of different subset vertices cost at most \(4^k(8T_h)^k\), since a nonzero coefficient in a subset difference is a unit. Forbid also any step with circular magnitude below
\(T_h \exp(-10\cdot2^k\ell)\).
The number lost is at most \(k(2T_h\exp(-10\cdot2^k\ell)+1)(8T_h)^k\). Together these losses are smaller than the lower bound uniformly, since \(2^K\le L/\ell^4\) and \(\log T_h\gg L/K\). All vertices in the short block force the signed integer difference along each edge in a given direction to be the same, as two such differences cannot differ by a group period. Reverse negative directions. This yields the required honest integer cube.

The disjoint cubes are chosen **before** sampling. Each orientation has probability at least \(.4^{2^k}\), so independently accumulated counts in each pool, orientation and scale are at least \(X^{1-o(1)}\) simultaneously with probability tending to one, by a Chernoff bound and \(O(K)\) choices. In these fine pools the vector sizes satisfy uniformly
\[
 X^{-h-o(1)}\le |d_1|\le\|\mathbf d\|\le X^{-h+o(1)}.                 \tag{2}
\]
Indeed \(k\,2^k\ell=O(L/\ell^2)=o(L)\), and the factorial and slopes cost \(e^{O(K\log K)}\).

## 4. Using the reservoirs

Use the same activated or inactive isolated sites in both arrays to make the common cardinality exact, by at most \(O(\sqrt X L)\) changes in its dedicated window. Both statuses occur there \(\gg X/L\) times with probability tending to one. The remaining error in \((\sum z_n,\sum z_n^2)\) is \(O(\sqrt X L)\) for both, with difference \(O(1)\). Treat an error as the displacement still needed.

At a given scale, for any unit vector y one of the four pools (left or right, either sign of \(d_1\)) satisfies
\[
               y\cdot\mathbf d \ \ge\ \frac{c_1}{1+\log K}|d_1|
\]
for **every** vector of that pool. Indeed the two possible slope intervals are separated by a fixed gap and bounded in absolute value by \(O(1+\log K)\). If \(y_2\) is smaller in modulus than a sufficiently small constant over \(1+\log K\), \(y_1\) dominates; otherwise at least one of the two intervals stays uniformly far from the zero of \(y_1+y_2x\). At \(h=0\) a fixed constant suffices.

Let U be an upper bound on the vector norm and V a positive lower bound on this oriented scalar product. While the residual r has norm above \(2U^2/V\), choose an unused vector from the pool for \(y=r/\|r\|\) and subtract it. The norm drops by at least \(V/2\), by expanding the square. At \(h=0\) use the first model's residual and perform the **same** switches in the second one. After \(O(\sqrt X L)\) such operations, both errors are \(O(1)\). The fine scales can now proceed independently for the two models. At each h, use the **uniform** exponents \(U=X^{-h+\epsilon_X},\ V=X^{-h-\epsilon_X}\) for some one \(\epsilon_X\to0\) absorbing all constants and (2). The new error is at most \(2X^{-h+3\epsilon_X}\). Starting from the preceding scale therefore requires at most \(O(X^{1/4+4\epsilon_X})\) switches per scale, far fewer than the available number of either orientation. The same reserved cubes can be used separately in the two arrays. In total each array changes at most \(X^{1/4+o(1)}\) sites in the fine scales.

At \(h=K-1\) the residual is \(O(X^{-K+1+o(1)})\). Returning to \(\log n=L+z_n\), the common count is already exact, so the two raw-moment errors have combined size at most \(O((1+L)X^{-K+1+o(1)})\), giving (1). Only isolated points were switched. The smaller correction to pass from (1) to exact mass and energy can use any two occupied anchors at logarithmic values \(x,y\) with \(|x-y|\gg1\), reserved in two fixed separated subintervals as above. For mass and energy displacements \(d,e\), solve
\[
        (x,y)\longmapsto(x+t,y+d-t),\quad
        2(x-y)t+2yd+t^2+(d-t)^2=e .
\]
The derivative near zero is bounded away from zero; the small real solution is \(O(|e|+L|d|)\). Positivity is unchanged.

## 5. Compatibility with the spectral and progression tests

The initial tilt in §2 is pointwise \(O_A(L^{-A})\) in log weight for all A; it preserves the whole-circle approximation and the progression test by summing over at most \(X/d+1\) sites per class. It has squared integral cost \(O_A(XL^{-A})\) by Parseval. The independent-block rounding, flag correction and PFQ proof are unchanged. Extra count and cube corrections use \(O(\sqrt X L)\) sites in each array, with total sup cost \(O(\sqrt X L^2)\), so the Fourier and progression estimates and the small-arc replacements of [arc tests §1](arc-tests.md) persist. The common changes cancel in the **difference** of the two arrays; the extra independent changes have norm \(O(X^{1/4+o(1)})\) on the circle, too small to affect [the sharp-scale two-sided comparison (2)](fourier-model.md). The last two anchor changes are negligible. This argument works for both versions, without asserting any prime-pair model is unique from approximate data.

As an additional check, the same replacements preserve the entire energy in the strict version up to (1), not just in expectation. The moment-matching argument does not use any distribution of actual primes conditional on their having a prime neighbor.
