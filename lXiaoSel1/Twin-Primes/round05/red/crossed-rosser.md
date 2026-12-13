# R5 red: crossed two-way partitions beyond the project’s .60 upper-sieve level on an interior band

**Paper argument submitted for nonauthor audit.** This improves the upper-sieve *coefficient* on specified actual product rows if the proof checks. It is not a proof of the R2 target. No claim of literature priority or formal verification. The extra ingredient here is a bin construction for **every ordered tuple** in an ordinary upper Rosser support at certain levels strictly above .60. The analytic input is [Pascadi v2, Definition 4.3 and Proposition 4.4, (4.15)](https://arxiv.org/html/2505.00653v2#S4), not an assumed extension of its Proposition 5.2 to larger levels.

## 1. Statement and exponents

Let D be an **exponent**, not a modulus, and fix
\[
  \frac35<D<\frac{14}{23},\qquad
  2D-1 < u_-\le u\le u_+ < \frac{8-11D}{6}.              \tag{1}
\]
Write \(L=\log X,\ t=S/L,\ S=2\prod_{\ell>2}(1-(\ell-1)^{-2})\). On either or both of the [R2 shells](../../round02/lead/handoff.md) \(m\in E_2(.175)\cup E_3(.175)\), restrict the least prime \(q=P^-(m)\) by \(u_-<\log_X q\le u_+\); write \(\mathcal B\) for this population. Then
\[
 \#\{m\in\mathcal B:m+2\ {\rm prime}\}
 \ \le\ (2/D)t|\mathcal B|+o(X/L^2).                  \tag{2}
\]
More precisely, the same bound applies if primality is replaced by avoidance of primes strictly below \(X^{D/3}\) in \(m+2\). It is enough to prove the weighted variant with any multiplier \(0\le w(m/q)\le1\) on the complementary integer, summing w on both sides and using the same absolute error. The coefficient on q is **not** permitted an arbitrary sign.

For example \(D=.6079,\ u_-=.216,\ u_+=.218\) gives \(2/D=3.290014806\ldots\) up to rounding (strictly below 3.291); \(D=.602,\ u_-=.225,\ u_+=.227\) gives \(2/D<3.323\). These regions are internal to (1). For fixed \(u\in(.20,7/30)\), the limiting level is
\[
 \min\big((1+u)/2,(8-6u)/11\big),
\]
understood with compact subbands and positive slack first. Its peak is \(14/23\) at \(u=5/23\). Use the better upper bound on a common subband, not a sum of improvements from the same majorant. In particular a previous refund with output factors above \(X^{.20}\) is not automatically disjoint from this altered cutoff.

## 2. A combinatorial lemma

Write \(v_1\ge v_2\ge\cdots\ge v_r>0\) for prime exponents, \(S_j=\sum_{i\le j}v_i\), \(S_0=0\), and assume the upper Rosser constraints
\[
     S_{j-1}+3v_j\le D\qquad(j\ {\rm odd}).             \tag{3}
\]
Then \(S_{j-1}+2v_j\le D\) for **every** j: at an even index, use \(v_j\le v_{j-1}\) and the previous odd inequality. The latter weak condition permits a greedy two-way placement of the entire ordered list into any two nonnegative capacities summing to D. If both free capacities were smaller than the current item, their sum would be \(<2v_j\), impossible.

**Claim.** There is a partition of the indices into three groups of total exponents \(x,y,z\) such that
\[
 x<u,\qquad
 2u+y+2z<1,\qquad
 2u+5y+2z<2,                                         \tag{4}
\]
with positive margins uniform over all tuples and all u in (1) on the fixed closed band. Empty groups are allowed.

**Choice of cutoffs.** Set \(R=(5-8D)/3\). For the given band choose constants
\[
 u_+-R < l < (5D-2)/6,\qquad
 b<(2-2D)/3
\]
with b sufficiently close to its upper endpoint that
\[
 \tfrac32 l<b,\quad 3b-l>D,\quad 2l+b<D,\quad
 D/3<b,\quad u_+<b,\quad l<u_- .                    \tag{5}
\]
Indeed these hold strictly at the indicated upper endpoints apart from \(2l+b=D\), an equality there which is relaxed by shrinking the cutoffs. The first two strict slacks use \(23D<14\); the available lower interval for l is precisely \(u_+<(8-11D)/6\), and \((5D-2)/6<2D-1\) for \(D>3/5\). Also arrange \(l>0\). Choose a sufficiently small fixed \(\rho>0\), write \(u'=u-\rho\), and keep \(u'>\max(l,2D-1)\). It can be chosen uniformly by the strict gaps.

**A prefix with at most one omission.** If the whole list sums to at most l, take it all as x and we are done. Otherwise scan its prefixes until the first sum \(>l\). If that sum is \(\le b\), take this prefix of sum P. A jump to \(>b\) is possible only at index 2: the first item is \(\le D/3\), and at \(j\ge3\) a prefix passing l would span at most \((1+1/(j-1))l\le3l/2\). In the jump case \(v_1,v_2\le l\). Omit \(v_1\) and scan again from \(v_2\). If the entire new list has sum \(\le l\), put the list in x and \(v_1\) in y: then \(2u+y\le2u_++l<1\) and \(2u+5y\le2u_++5l<2\), with slack from \(u_+<7/30,\ l<4/23\).

Otherwise the only possible new jump would need \(v_2+v_3>b\). In that case \(v_1+v_3>b\) and \(v_3>b-l\), so
\[
 v_1+v_2+3v_3>3b-l>D,
\]
contrary to (3). We have found a sum \(l<P\le b\) of an initial segment, possibly omitting just the first entry.

**Residual binary property.** In the residual list after extracting P, with the remaining indices in their original order, each weak prefix inequality holds at level \(d=D-P\). For all indices beyond the extracted segment this follows by subtracting P. If the first entry was omitted, its own inequality is \(2v_1\le2l<D-b\le d\). Thus **every binary split of level d** is available.

**Case Y, \(P>u'\).** Place P in y. Split the residual at capacities \(u',d-u'\) for x and z, nonnegative since \(D-b>u_+\). Then
\[
 2u+y+2z\le 2D-P+2\rho,\qquad
 2u+5y+2z\le 2D+3P+2\rho.
\]
The first is below 1 with uniform slack since \(u_->2D-1\); the second is below 2 with uniform slack since \(3b<2-2D\), taking \(\rho\) small enough. In this and the next case \(x\le u'\).

**Case X, \(P\le u'\).** Set \(A=u'-P\), \(B=(1+A)/4\). The capacities A and B both lie in \([0,d]\): \(d\ge D-u_+> .36\), \(0\le A\le u_+-l<R<1/15\). Start with two *different* partitions of the same residual list:
* into two groups of capacities \(B,d-B\), provisionally y and z;
* into capacities \(A,d-A\), marking the items of the first group.

Remove the marked items from their provisional groups and join them to P in x. Then \(y\le B,\ z\le d-B,\ y+z\le d-A\), hence
\[
 \begin{aligned}
 2u+y+2z&\le2u+2d-A-B,\\
 2u+5y+2z&\le2u+2d-2A+3B.
 \end{aligned}
\]
By the choice of B the second right side is the first plus 1, and the first equals
\[
 2D-\tfrac14+\tfrac34(u-P)+\tfrac54\rho
 \le 2D-\tfrac14+\tfrac34(u_+-l)+\tfrac54\rho <1 ,
\]
since \(u_+-l<R=(5-8D)/3\). This completes (4). The argument concerns actual prime indices; it does not assert that two abstract well-factorable convolution representations can be intersected coefficientwise.

## 3. From the lemma to the signed arithmetic remainder

For clarity, here are the details needed to use the [R2 weight construction and separation](../../round02/repository/pascadi-upper.md) at this new level.

1. Let \(\mathscr D=X^D,\ Z=\mathscr D^{1/2},\ w_0=X^\eta\). Fix a small \(\sigma>0\) below a quarter of the guaranteed first-coordinate slack of (4), then \(0<\eta<\sigma/3\) fixed. On odd primes below \(w_0\) use an upper linear sieve at level \(X^\sigma\) with squarefree coefficients bounded by 1. On the primes in \([w_0,Z)\) use \(\mu(d)\) on the strictly ordered prime tuples satisfying (3) with strict inequality, including the empty tuple, zero elsewhere. The two divisor sums are nonnegative; their product is 1 on every integer not divisible by any prime \(<X^{D/3}\) (and nonnegative on the others), since the first odd test imposes \(p_1^3<\mathscr D\). The sieve prime 2 is irrelevant since m is odd. One can also view this as an upper majorant for the usual Z cutoff.
2. In the independent divisor main term \(g(p)=1/(p-1)\) on odd primes, \(V(v)=\prod_{2<p<v}(1-g(p))\). The small-prime factor has mean at most \(V(w_0)(F(\sigma/\eta)+o(1))\), by [Wu, Lemma 3.1](https://doi.org/10.1017/S144678871800023X). The large-prime factor has mean at most \(V(Z)(F(2)+o(1))/V(w_0)\). For the latter, [Motohashi, (3.1.10), (3.3.5) and immediately before Theorem 9](https://www.math.utoledo.edu/~codenth/Spring_13/3200/NT-books/Lectures_on_Sieve_Methods_and_Prime_Number_Theory-Motohashi.pdf#page=90) gives this estimate at \(w_*=\exp(\log\mathscr D/(\log\log\mathscr D)^2)\) in place of \(w_0\); condition on no selected primes in \([w_*,w_0)\) and use nonnegativity to obtain the claimed upper bound. The dimension-one assumptions follow from Mertens and convergence of \(\sum_p\log p/(p(p-1))\). This independence calculation prices only divisor coefficients, not actual primes.
3. On the input side take the prime q on the N axis, the actual complementary integer \(m/q\) on the M axis, including its allowed multiplier w. In \(E_2\) that integer is prime, in \(E_3\) semiprime with both factors at least q. Separate the prime axes using geometric cells of ratio \(1+L^{-K}\) in dyadic scales, large K. Outer covering by cells for the product interval and ordering is valid for this upper bound. Cells on either side of an equality of two prime factors add \(o(X/L)\) input mass, as do product-boundary cells, by the fixed-dimensional prime harmonic integral with boundary measure zero as in [R1 §2](../../round01/repository/two-shell.md). Repeated prime factors may instead be removed at the start at cost \(O(X^{1-.175})\) integers. Sorting the two complementary primes once (allowing equal cells and enforcing order internally) gives 1-bounded complementary coefficients. A boundary cell contributes its upper main term times its mass plus its signed discrepancy; there is no assumption of a prime asymptotic on its short length. The weight w depends only on the complementary integer. The prime q axis satisfies the Siegel–Walfisz condition in [Pascadi Definition 4.3](https://arxiv.org/html/2505.00653v2#S4) by Siegel–Walfisz at both endpoints for polylog moduli; removing any auxiliary divisors costs at most their divisor count. For larger moduli the trivial count in a progression and the corresponding principal term suffice. Its lower support \(P^-(q)=q>X^{.175}\) meets the required roughness.
4. Every occupied ordered large-prime tuple has length \(r\le D/\eta\). Subdivide each slot dyadically and choose one **fixed** witness ordered tuple per occupied cell, not per tested integer. For each pair of modulus cell and input cell use (4) on this witness at the exponent of its N axis, choosing an exponent in the original band if a boundary dyad differs by \(O(1/L)\). Freeze that assignment for the entire cell. Products change by at most \(2^{O_\eta(1)}\), including after dyadic subdivision of the three resulting group products. Append the small-prime modulus \(d_0\le X^\sigma\) to the first group. Then with a sufficiently small fixed \(\varepsilon>0\), (4) and the slack imply
\[
 Q_1\le NX^{-\varepsilon},\quad
 N^2Q_2Q_3^2\le X^{1-15\varepsilon},\quad
 N^2Q_2^5Q_3^2\le X^{2-40\varepsilon}.
\]
Bounded dyads include the empty product. These are precisely (4.15), not a claim of unsigned distribution at \(X^D\).
5. Impose the original tuple order and all prefix cutoffs after assigning slots. Within each group maintain strict descending order for its prime slots, so its product uniquely determines its local list; in group 1 it also uniquely identifies \(d_0\) through the small-prime cutoff. Across groups separate each comparison by an exact finite Fourier expansion as in [R2 §4](../../round02/repository/pascadi-upper.md). In detail replace strict integer order by a half-integer cut and the upper level by \(\lceil X^D\rceil-1/2\). The logarithmic distance from any compared integer product is \(\gg_\eta X^{-5}\), since products in these cells, including the extra squared factor, are \(\ll_\eta X^3\). Round individual logs to the nearest multiple of \(X^{-10}\), preserving every indicator. A comparison on this grid is a cyclic interval of a sum of group-local integers in a cyclic group of order \(O_\eta(X^{10}L)\) chosen to avoid wrap. Each normalized Fourier series has absolute coefficient sum \(O_\eta(L)\) by the geometric-series bound. There are \(O_\eta(1)\) comparisons. Thus the exact combination costs \(L^{O_\eta(1)}\), with each separate modulus coefficient 1-bounded. Repeated primes across separated groups are allowed by (4.15), and disappear upon exact recombination. The signs of \(\mu(d)\) are constant for each r.
6. Apply (4.15) in class \(-2\) to each such separate term. All three modulus axes are odd. Its arbitrary log saving absorbs the polylog cell count and Fourier norms, with all parameters fixed before X grows. Upon recombination the product coefficients are at most 1 in modulus, since the two prime supports are disjoint. Replacing the coprime principal count by total input mass costs \(O(X^{1-.175}L^{O(1)})\) in aggregate by summing over common prime divisors \(>X^{.175}\), as in [R1 §2](../../round01/repository/two-shell.md). The resulting main coefficient is bounded by \(V(Z)(F(2)+o(1))(F(\sigma/\eta)+o(1))\). Here \(V(Z)\sim S e^{-\gamma}/\log Z,\ F(2)=e^\gamma\). Take the limsup in X first, then \(\eta\downarrow0\), to obtain (2).

**Limit.** The bin construction does not establish a general exponent \(14/23\) for primes, all product rows, or even arbitrary coefficients on these same moduli. It is restricted by (1), the explicit ordered tuple support, prime-factor SW, and fixed shift. The upper coefficient remains far above what would close the twin-prime estimate.
