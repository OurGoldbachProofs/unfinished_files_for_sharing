# R44 · Power-sized common multipliers with simultaneous prime progressions

**Paper deduction.** We use [the two arbitrary-selector estimates](../repository/powered.md) and [the averaged rectangle lemma](../correlation/extra-prime.md) at its stretched small scales, hence in particular [Hughes v1, Theorems 12,36](https://arxiv.org/html/2612.15815v1#S10) for the averaged estimates. As in [R43](../../round43/lead/one-change.md), the external estimates are inputs. The power-multiplier proof uses the projected dispersion square and ordinary completion, not a variable-residue black box. The progression assertion for length three uses [Kelley–Meka, in Bloom–Sisask v3, Thm. 1](https://arxiv.org/pdf/2302.07211v3#page=1); the optional extension to every fixed length is isolated in §4.

## 1. Result

Fix any sufficiently large integer \(n\), and put \(L=\log X,\ \alpha=1/(100n),\ D=\exp(L^\alpha)\). For every sufficiently large X there are more than \(X^{.006}\) distinct squarefree odd integers
\[
              X^{.006}<a<X^{.66},\qquad \Omega(a)=n+1,\qquad P^-(a)>D,
\]
such that for each \(h=\pm2\) there are \(>D^{1/2}\) primes \(p>D,\ p\nmid a\), with \(ap+h\) prime, all the products \(ap\) lying in \((X^{.35},X^{1.01})\).

Moreover, there are \(n+1\) **three-term progressions of primes**, one for each factor of a, and two sets of primes \(B_+,B_-\), of size \(>D^{1/2}\) each, working **simultaneously for every product a** obtained by independently picking one element from each progression. That is, all \(ap+h\) with the appropriate partner \(p\in B_{\operatorname{sgn} h}\) are prime. The two partner sets in turn contain nonconstant three-term progressions with the **same positive common difference**. The steps of the multiplier progressions need not agree. Thus with any one a from the grid, the two resulting progressions of output primes also have equal step. All assertions about exponents and scales above apply to the grid.

This does not fix a in advance, or require the two partner sets to lie on comparable scales. In fact they are in opposite classes modulo 3. No count of twin primes is deduced.

## 2. A four-cell sum with an asymmetric loss

Use the notation of [extra-prime](../correlation/extra-prime.md), with \(\delta=.006,\ b=1\), and \(Y_i=\exp(16^{i-1}L^\alpha)\). The product e consists of one prime \(r\in(X^\delta,1.1X^\delta]\) in class b and all but one of the n small labels. Let i be the missing label, and take the three pools of vertex scales \(Y_i,X^{.35},X^{.65}\). Fix
\[
 \lambda=10^{-7},\quad \tau=10^{-6},\quad\zeta=10^{-5},
 \qquad 36/(R-1)\le10^{-7},\quad R\ge 10^9 .
\]
Choose \(n\ge K+1,\ n>100K/(\zeta\tau^2)\) as there. Recall \(W=\prod_{\ell\le R}\ell\) over primes, \(e\equiv\varepsilon=\pm1\bmod W\). For scales U,V from **different** pools and cells \(u,v=\pm1\bmod W\) use the sign \(h=-2\varepsilon uv\). The score of x into the specified partner cell is \(\log(UV)/S_W\) times the proportion of primes y in that partner cell yielding prime \(exy+h\), where \(S_W=(W/\varphi(W))\prod_{\ell>R}(1-(\ell-1)^{-2})\). Let \(d_h(x)\) be the maximum of the two possible scores of that sign. There is **no** e in the logarithm. Let \(C_0\ge1\) bound the second moments in extra-prime §3, and put \(c_0=\lambda^2/C_0\).

We show that with probability \(>1/4000\) over \(i,e\), some vertex cell has fraction \(>c_0\) satisfying
\[
                         \min_h d_h(x)\ge\lambda .                      \tag{1}
\]
Otherwise call such samples successes and suppose their probability is at most \(1/4000\). On each failure color each vertex by its larger sign score. As in R43 §3, discarding all edges not having the tested sign at **both** ends costs at most \(4\lambda\) in each normalized rectangle, by Cauchy on the exceptional vertices.

Let \(z=.35\) or \(.65\), and set \(\beta_z=z/(z+\delta)-10^{-5}\). Outside additional probability \(\zeta\), the four small-by-z rectangles each have normalized count at least \(z/(z+\delta)-\tau\). Thus on each such failure, by the arbitrary-selector upper bound (1) of extra-prime, the proportions of matching colors in the two cells of any of these rectangles have product at least \(\beta_z/4\) for large X. Indeed \(\tau+4\lambda+4\cdot36/(R-1)<10^{-5}\).

Write \(y_+,y_-\) for the proportions colored \(+2\) in the two z cells. For each fixed small cell the two tested signs alternate over the z cells. The two proportions on the small cell add to 1. Dividing the product bounds by the respective z proportions and summing therefore gives, in some order over the two small cells,
\[
 \frac1{y_+}+\frac1{1-y_-}\le\frac4{\beta_z},\qquad
 \frac1{y_-}+\frac1{1-y_+}\le\frac4{\beta_z}.
\]
The denominators are positive by the product bounds. Add these inequalities and use convexity of \(1/(y(1-y))=1/y+1/(1-y)\). For \(m_z=y_++y_--1\) one obtains
\[
                         |m_z|\le\sqrt{1-\beta_z}.                      \tag{2}
\]
It matters here to control the **sum**, not both deviations separately.

Average the four full power-by-power counts in the normalization \(L/S_W\), denoting the result by T. The sum of the four matching-color products equals \(1+m_{.35}m_{.65}\): after centering each fraction at \(1/2\), the linear terms cancel along either row and column, whichever the sign of \(\varepsilon\). Since \(e\le X^{.02}\), \(G(e)=1+o(1)\), [powered (7)](../repository/powered.md) and (2) give
\[
    T\le\frac{200}{51}
    \left(\frac{1+\sqrt{(1-\beta_{.35})(1-\beta_{.65})}}4
             +\frac1{R-2}\right)+4\lambda+o(1)<.9926 .                 \tag{3}
\]
For a rational check the square root is below .01244 by squaring. Everywhere \(T<4\) eventually by the unrestricted version of (7). Our supposition now implies
\[
             \mathbb ET\le .9926+4(.00025+.00001)<.994,
\]
whereas extra-prime (3) gives \(\mathbb ET=1/1.006+o(1)>.994\). This proves (1).

## 3. Passing to genuine tuples

For each success keep one qualifying vertex cell and split its successful vertices according to a maximizing partner cell for each sign. One of the four choices keeps at least a quarter of them. There are finitely many i, small residue vectors, vertex and partner cell choices for fixed n. Thus some pattern has, under its uniform prime probabilities, a fraction \(\gg_n1\) of base tuples
\[
                       (r,(p_j)_{j\ne i},x)
\]
with e as above, \(a=ex\), such that each of the two **specified** partner cells has a fraction \(\gg_n1/L\) of primes giving the required output. These are ordinary unweighted proportions within the cells. The hidden constants may depend on all the fixed parameters.

The prime intervals for the base coordinates are mutually disjoint, and also disjoint from the two partner cells. If the latter have equal scale their residue classes are different. The prime number theorem at fixed W gives \(\gg_n N/L\) primes in each coordinate interval of length N. Every length exceeds \(D^{.99}\) eventually, hence each count of acceptable partners exceeds \(D^{1/2}\). The different base tuples give different a by unique factorization. There are \(\gg_n X^{.006}(D^{.99})^n/L^{n+1}>X^{.006}\) such tuples. The multiplier and product bounds follow from the scales: the small products are \(X^{o(1)}\), the two largest axes total \(X^{1+o(1)}\), and any tested pair uses at least one power axis. Different tuples of primes for any one sign give distinct outputs by their separate intervals; the two signs give disjoint outputs as well since \(ap+h\equiv h/2\bmod W\) on the selected cells (here \(h/2=\pm1\) is an integer).

Form a set H of integer tuples in these \(n+3\) intervals. Require a successful base tuple in the pattern just found, and both partner primes giving their respective prime outputs. Its density relative to **all integers** in the product of the intervals is \(\gg_n L^{-n-5}\). For each fixed base tuple its partner fiber is a Cartesian product.

## 4. Progressions on every multiplier axis

Use the following quantitative property at a fixed length \(k\ge3\):
\[
 r_k(M)\le C_k M\exp(-c_k(\log M)^{\sigma_k}),\qquad c_k,\sigma_k>0,     \tag{4}
\]
where \(r_k\) is the largest size of a subset of \([1,M]\) without a nonconstant k-term arithmetic progression. For \(k=3\), the cited Kelley–Meka result suffices. For any other fixed k the following argument applies under (4), with **no change** to the analytic estimates in §2.

Let \(\ell=\log L\). In an interval of N integers with \(D^{.99}<N<X\), a set of density at least \(\theta\ge\exp(-\ell^A)\), A a fixed positive constant, has at least \(N^2\exp(-\ell^{A'})\) nonconstant k-term progressions with positive difference for some fixed \(A'=A'(A,k)\). Indeed choose \(M=\lceil\exp(\ell^B)\rceil\) with \(B\sigma_k>A+1\). Then \(r_k(M)<\theta M/8\). For each integer step \(1\le d\le\theta N/(8M)\), the total number of hits over all M-term progressions in the interval with step d is at least \(M(\theta N-2Md)\), by keeping only points far from the ends. At least \(\theta N/4\) starts therefore have \(\ge\theta M/4\) hits and each gives a k-progression. A k-progression so obtained has at most \(M^2\) parents by its first two positions. The lower count \(\gg\theta^2 N^2/M^3\) suffices; N dominates all fixed powers of M and \(1/\theta\).

Starting with H, freeze an entire k-progression on the first base coordinate: take fibers with density at least half the current overall density, which occupy at least half that overall density in the other coordinates. By the preceding count and averaging over at most \(N^2\) progressions, one k-progression has **all** its k terms working for a proportion \(\ge\exp(-\ell^{A''})\) of remaining tuples. Pass to that set of tuples. Repeat on every base coordinate. The exponent can enlarge at each of the fixed \(n+1\) steps; still \(L^\alpha\) eventually dominates any such fixed power of \(\ell\).

The remaining set of partner pairs is a Cartesian product \(B_+\times B_-\) because it is the intersection of the rectangular fibers for all chosen bases. It has density at least \(\exp(-\ell^C)\) for fixed C, so each partner set has size \(>D^{1/2}\). To get equal steps, cut the longer interval into intervals of length at most the shorter length N, padding the last interval. One such piece retains density at least half the original. Translate both to \([1,N]\); some further integer translate overlaps the two sets in at least \(|B'_+||B'_-|/(2N)\) points, by averaging the differences, where primes denote the sets after cutting. This intersection contains a k-progression by (4). Undoing the translations gives the two required progressions of identical step. Only the steps are coupled: the starting points need not be close.
