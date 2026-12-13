# MT · Moving every coordinate while keeping the entire multiset

**Question.** Let k≥1 and J≥1 be integers. On words of length k over \(\{0,\ldots,J-1\}\) use a partial permutation: an injection on any subset. Each image must preserve the multiset of letters, and **every** coordinate must change by at least a in absolute value, with \(0\le a\le J\) integral. Determine the largest possible domain and construct an attaining transport, allowing repeated letters.

For independent uniform input letters let the resulting optimal fraction be \(p(k,J,a)\). Give an exact finite count and find the transition profile when \(k\to\infty,\ J/k^2\to\infty,\ \sqrt k(1/2-a/J)\to c\) is finite. Also obtain the first nonzero asymptotic on and **above** the half-width threshold for even k, in the iterated order J first, k second, \(a=\lfloor\lambda J\rfloor+1,\ 1/2\le\lambda<1\). Here \(\lambda\) may depend on k but is fixed as J grows.

## 1. Feasible words and a common injection

Write \(r=\lfloor k/2\rfloor\). A word is feasible precisely when no block of a consecutive letters of the alphabet contains more than r of its entries, counted with repetitions. For a=0 this means all words. Necessity for a>0 follows by comparing the input positions in the block with the equally numerous output positions in the block. They must be disjoint.

For sufficiency sort the k positions by letter and rotate the **list of letters** by r places, writing them at those positions. For k≥2, every two sorted entries at rank distance at least r are separated by at least a: otherwise they and the intervening entries would violate the block condition (extend to an a-block if necessary). The cyclic rotation has rank distances r or \(k-r\). For k=1 and a>0 no word is feasible.

The sorting construction need not itself supply an injection with ties. In each feasible multiset class take two copies of its orbit of words, and join all allowed pairs. Simultaneous permutations of coordinates act transitively on either copy, so the graph is regular of positive degree. It has a perfect matching by the edge count form of Hall's theorem. Equivalently first choose a uniformly random allowed neighbor: the transition matrix has all row **and column** sums one. Either the matching or this averaged transport preserves the uniform law on the orbit. All feasible words are therefore necessary and sufficient as a largest domain.

An exact count, with \(n_j\) ranging over nonnegative integers, is
\[
 J^k p(k,J,a)=\sum_{\sum n_j=k,\ \max_{0\le u\le J-a}\sum_{j=u}^{u+a-1}n_j\le r}
                  \frac{k!}{\prod_{j=0}^{J-1}n_j!}.                    \tag{1}
\]
At \(a\ge J/2,\ a>0\), k must be even. All letters must lie either in the first or in the last \(q=J-a\) slots, with r in each. Pair the lower symbols with the upper symbols after subtracting a from the latter. A pairing with sufficient difference exists exactly when every prefix of the q slots contains at least as many lower as upper symbols; this is ordered matching by rank. Use each matched pair in both directions. In particular q=0 is impossible. A smaller counting formula is \(k![z^k] (T(z)^q)_{00}\), using indices \(i,j=0,\ldots,r\) and
\[
             T_{ij}(z)=\sum_{u,v\ge0:\ i+u-v=j}\frac{z^{u+v}}{u!v!}.   \tag{2}
\]
Indeed i,j are the surpluses before and after one slot, u,v the two counts placed there, and a path ending at zero with total k has exactly r increments of each kind (counting multiplicity). Simultaneous ties are processed together, not in a random order. The formula counts words, not their matchings.

## 2. Reduction to intervals of uniform real numbers

Draw k independent uniform points on \([0,1]\), take the letters to be their integer parts after multiplication by J, and put \(w=a/J\). Apart from endpoints of measure zero, the discrete test is the maximum occupancy test of width w on the J-grid, starting at \(0,1/J,\ldots,1-w\). Its probability differs from the test allowing all real starts by \(O(k^2/J)\): if the latter fails and the former succeeds, some pair of points has distance within \(2/J\) of w. Indeed round the leftmost point of the offending group down to the grid (or use \(1-w\)); a loss requires that distance. At k=1 use the immediate criterion. We use this approximation only for the absolute transition probability, or with k fixed before J.

For \(w\ge1/2\), the continuous test has probability zero for odd k, and
\[
                  {\rm Cat}_r(1-w)^{2r},\qquad
          {\rm Cat}_r=\frac1{r+1}\binom{2r}r,\qquad k=2r.             \tag{3}
\]
Indeed r points each must lie in the two intervals of length \(1-w\) at the ends. Conditional on these counts, after translating the upper points down by w the ordered list of their two colors is uniform among the balanced words. Only \(1/(r+1)\) satisfy the prefix condition, by reflecting through the first visit to −1. Thus at \(a=\lfloor\lambda J\rfloor+1\) with \(\lambda\ge1/2\) the requested iterated asymptotic is
\[
        \lim_{J\to\infty}p(2r,J,a)
            ={\rm Cat}_r(1-\lambda)^{2r}
          \sim\frac{[\,2(1-\lambda)\,]^{2r}}{\sqrt{\pi}\,r^{3/2}}.   \tag{4}
\]
This relative estimate is not asserted when k and J increase together.

## 3. Exact critical window

For width \(w=1/2-c/\sqrt k\) with fixed \(c>0\), first test only starts \(t\in[0,w]\). Let T count points in the remaining interval \((2w,1]\), and \(n=k-T\). Conditional on T, the n points in \([0,2w]\) are uniform. For each point write its position modulo w and label it by which half of this region it came from. Ordered by these reduced positions, the labels are independent fair signs: the interval count decreases by one at a lower mark and increases by one at an upper mark. Its initial value x is the number of lower marks and its final value is \(n-x\).

For \(T/\sqrt k\to2c\), the probability of passing this partial test, conditional on T, equals for all sufficiently large k
\[
 2^{-n}\left(\sum_{x=n-r}^{r}\binom{n}{x}
           -(2r-n+1)\binom n{r+1}\right).                            \tag{5}
\]
For each possible x in the sum, reflect the path after the first hit of \(r+1\); the reflected endpoint is \(2(r+1)-(n-x)\), requiring exactly \(r+1\) upward steps. It lies strictly above r, so every reflected path hits the level. The count subtracted is independent of x. By the central limit theorem and Stirling's formula (5) tends to
\[
       F(c)=2\Phi(2c)-1-2c\sqrt{2/\pi}\,e^{-2c^2},                     \tag{6}
\]
where \(\Phi\) is the standard normal distribution function. Indeed the two standardized endpoints tend to \(\pm2c\) and \(2r-n+1\sim2c\sqrt k\). Since T is binomial of mean \(2c\sqrt k\) and variance at most that, the same limit holds before conditioning.

It remains to allow \(t\in[w,1-w]\). The change from the count at w is the difference of counts in two intervals of common length \(0\le v\le2c/\sqrt k\) starting at \(2w,w\). Uniformly in v this is \(o_{\Pr}(\sqrt k)\). For instance divide the length range into N equal parts. At each grid point both counts have variance \(O_c(\sqrt k)\); use Chebyshev at these finitely many points, then monotonicity between grid points where the means change by \(2c\sqrt k/N\), and finally take N large. The count at w itself is binomial \((k,w)\), so the chance of lying within \(\eta\sqrt k\) of r is \(O(\eta)+o(1)\). Let \(\eta\downarrow0\). Thus the extra starts do not alter (6).

For varying w as in the question, sandwich between fixed c values using monotonicity and continuity. For \(c\le0\) the limit is zero by (6) from above. The grid error in §2 tends to zero. This proves the entire transition; in particular with \(J/k^2\to\infty\) the fraction tends to one **exactly when** \(\sqrt k(1/2-a/J)\to+\infty\), by monotonicity and \(F(c)<1\) for each finite c.

## 4. Consequence for active prime positions

The uniform counting result alone is not a theorem about prime labels. In the application one must check that the true starting sample sees the right bin distribution, that transporting an orbit preserves its weight, and that even the small fraction in (4) is large enough relative to the error. Those issues are treated separately in [the transfer](mobile-centers.md).
