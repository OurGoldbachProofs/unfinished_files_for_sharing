# BI · When is a blockwise upper polynomial unbeatable?

## 1. Question and answer

Split finitely many independent Bernoulli coordinates into nonempty blocks of sizes \(n_i\); each coordinate has its own probability in \((0,1)\). In block i fix an even integer \(2\le r_i\le n_i\) and write \(t_i\) for the number of ones. Consider **all real multilinear polynomials** of degree at most \(r_i\) in each block separately. They must majorize the all-zero indicator at **every** Boolean vector. Among them, when does the upper polynomial
\[
        U=\prod_i \sum_{j=0}^{r_i}(-1)^j\binom{t_i}{j}
\]
minimize the expectation? When is it the unique minimizer? Neither the competitors nor their coefficients are required to be symmetric or to factor over the blocks.

**Answer.** In every block, add the largest \(n_i-r_i+1\) probabilities. Every such sum must be at most one. The minimizer is unique precisely when every such sum is strictly below one, provided U minimizes. Equivalently U is the unique minimizer exactly under the strict tests.

## 2. An odd truncation inequality

For an odd integer \(s\ge1\), let \(a_1,\ldots,a_{m+s-1}\) be numbers in \((0,1)\) whose largest m sum to at most one, \(m\ge1\). Write \(e_j\) for the elementary symmetric functions. We show that
\[
                 T_s=\sum_{j=0}^s(-1)^j e_j(a)\ge0,                    \tag{1}
\]
strict if the sum condition is strict. The s=1 case is the assumption. For \(m=1\) the sum is a complete product. For the rest order the numbers decreasingly, put \(b_j=a_j/(1-a_j)\), and \(t=s-1\ge2\) even. The binomial identity on a Boolean vector of positive size k is \(\sum_{j=0}^s(-1)^j\binom{k}{j}=-\binom{k-1}s\). Applying it to independent coordinates and dividing by their all-zero probability gives
\[
 \frac{T_s}{\prod(1-a_j)}=1-D_s,\qquad
 D_s=\sum_{|K|\ge s+1}\binom{|K|-1}{s}\prod_{j\in K} b_j.
\]
For \(m=2\) only the full set occurs. Pair its \(s+1\) entries arbitrarily; each paired product of odds is at most one, strictly so in the strict case.

For \(m\ge3\), sum the \(D_1\) formula over complements of t-element sets J with multipliers \(\prod_{j\in J}b_j\). Each such \(D_1\le1\) by the m-element hypothesis. A monomial of size \(k\ge s+1\) has coefficient
\(\binom{k}{s-1}(k-s)=\frac{k s}{k-s+1}\binom{k-1}{s}\ge s\binom{k-1}{s}\).
Consequently \(sD_s\le e_t(b)\).

Denote the largest m odds by B and put \(b_*=b_m\). We have \(b_*\le1/(m-1)\le1/2\) and
\[
 b_*e_1(B)\le \frac{1}{(m-1)(1-a_m)}\sum_{j\le m}a_j
           \le\frac{m}{(m-1)^2}\le\frac34 .
\]
Indeed \(1-a_j\ge(m-1)a_m\) for all \(j\le m\). Also \(b_i b_j\le b_i a_j+b_j a_i\) for different indices among the first m because \(a_i+a_j\le1\). Summing gives \(e_2(B)\le\sum_{i\le m} b_i(1-a_i)\le1\). For \(j\ge2\), specify the largest two odds of a j-subset first, with ties ordered by index. The others come from a tail of sum at most \(\sum_{i=2}^m b_i\le(1-a_1)/(1-a_2)\le1\), hence \(e_j(B)\le1/(j-2)!\).

There are just t further odds and each is at most \(b_*\). Thus
\[
 e_t(b)\le 2^{-t}\left(1+3t+\sum_{j=2}^t\binom tj\frac{2^j}{(j-2)!}\right)<t+1.
\]
For \(t=2,4,6\) the bounds are \(11/4,77/16,1181/192\). For \(t\ge8\) the binomial average is at most 8 since \(2^j/(j-2)!\le8\) for \(j\ge2\). This proves (1), strictly even in the non-strict m≥3, s≥3 case. No equal-probability replacement was used.

## 3. Optimality for arbitrary coefficients

On one block of size n write \(x_J=\prod_{j\in J}x_j\), \(a_J=\prod_{j\in J}a_j\), and use the nodes indexed by subsets J of size at most r. They determine the polynomial uniquely by triangular inversion on subsets. The cardinal polynomial at such a node is
\[
  L_J=x_J\sum_{K\subseteq J^c,\ |K|\le r-|J|}(-1)^{|K|}x_K,\quad
  \mathbb E L_J=a_J\sum_{k\le r-|J|}(-1)^k e_k(a_{J^c}).
\]
For even \(r-|J|\) the last sum is positive by the even upper bound, since all probabilities are less than one. For odd \(s=r-|J|\) its list has \(m+s-1\) elements with \(m=n-r+1\). Equation (1) proves nonnegativity under the proposed test, and positivity under its strict version.

For the entire array, products of cardinal polynomials interpolate at all tuples of nodes. Their expectations factor and are nonnegative under the test. U is equal to the desired indicator on all those nodes and nonnegative everywhere; any majorant has at least those node values, proving optimality. Strict tests force equality at every node for every minimizer, hence identity by interpolation.

Conversely, in a failing block take J to be the complement of the largest m probabilities, so \(|J|=r-1\). Then \(\mathbb E L_J<0\). Add a sufficiently small positive multiple of \(L_J\) to that block's upper polynomial: on the nodes only the value at J increases, and at every vector with more than r ones the old polynomial is strictly positive, so the perturbation preserves the majorization. Multiply by the unchanged upper polynomials in the other blocks. Their expectations are positive (the all-zero probability is positive), so the new expectation is smaller. When a largest-m sum equals one under the non-strict tests, the same perturbation preserves expectation and destroys uniqueness.

## 4. Why these hypotheses matter

In [the common-multiplier comparison §4](row-law.md), omit deterministic zero coordinates first. Short blocks with \(r_i\ge n_i\) are already exact. For large block endpoints the sum of the local probabilities through a band \((w,\ w^2]\) is at most \(\log 2+o(1)<1\); divide the remaining bounded bands into smaller groups or take them exactly. Hence even coefficients adapted to each row and cross terms across blocks cannot beat that upper expectation at those degree caps. This does **not** optimize over a single global product bound, a change of blocks, signed lower bounds or the true arithmetic measure.

Strict positivity of the individual probabilities cannot be silently dropped: for one block, \(n=3,r=2\) and probabilities \((3/5,3/5,0)\), the displayed polynomial is already exact almost surely but the proposed largest-two test fails. For \((3/5,3/5,1/100)\) the same test really does expose an improvement. When all three are \(1/2\) the minimizer is nonunique.
