# R45 · Synchronized translates of an entire prime grid

**Statement relative to the analytic inputs.** This is a combinatorial strengthening of [R44 power-grid §§3–4](../../round44/lead/power-grid.md). It also applies unchanged to [the enlarged multiplier range](../repository/ratio-classes.md) and any later choice of scales satisfying the same density and disjointness assumptions. For \(k=3\) use [Kelley–Meka v6, Theorem 1.1](https://arxiv.org/pdf/2302.05537v6#page=1). For every other fixed \(k\ge3\) assume the stated external bound [OpenAI, pinned 0a7d702, theorem ap:main](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026/build/sections/00-introduction.tex#L7-L25); no independent validation or Lean verification of that extension is claimed. The case \(k=3\) below uses **only length three** for each of the inner and outer progressions.

## 1. What synchronizes

In one of the positive-density patterns extracted in R44 §3 there are m base intervals (there \(m=n+1\)) and two partner intervals. The following integers can be chosen: starts \(a_1,\ldots,a_m,b_+,b_-\), individual positive steps \(d_1,\ldots,d_m\), a positive partner step d, and a further **common translation step** \(D>0\). For every \(0\le j<k\), the entire translated grid
\[
 \begin{split}
      x_i(j,u_i)&=a_i+jD+u_i d_i,\qquad 0\le u_i<k,\\
      y_\pm(j,v_\pm)&=b_\pm+jD+v_\pm d,\qquad 0\le v_\pm<k
 \end{split}                                                        \tag{1}
\]
consists of primes in the original cells. All the following are prime, simultaneously in the **independent** internal indices and both signs:
\[
       \left(\prod_{i=1}^m x_i(j,u_i)\right)y_\pm(j,v_\pm)\ \pm 2.     \tag{2}
\]
For each individual coordinate even its \(k^2\) displayed primes can be made distinct. At any fixed j and any fixed internal base choices the two output progressions have the same step \(d\prod_i x_i(j,u_i)\). The earlier squarefreeness, size, and factor-count conclusions hold term by term.

The synchronization is additive on the prime **factors**, not on the products. We do not claim \(d_i=D\) or that choices from different j layers can be freely mixed. The two partner intervals may still have very different lengths and positions. Nor do we claim that the two opposite shifts of a single input are prime.

## 2. Count configurations before freezing steps

Put \(L=\log X,\ \ell=\log L\). Call a relative size ample if it is at least \(\exp(-\ell^C)\) for some fixed C, allowing C to increase at each of a fixed number of operations. Let \(I_1,\ldots,I_m,I_+,I_-\) be integer intervals of lengths \(N_i,N_+,N_-\), with \(N_*=\min N_i,N_+,N_-\) (minimum over all coordinates) and \(\log N_*\gg L^\alpha\) for fixed \(\alpha>0\). Let H be the set in R44 §3: an ample fraction of the integer box, with partner fibers Cartesian products at every base. Empty fibers are allowed. Only these two properties are used. Recall the one-dimensional counting fact of R44 §4: any ample subset of an interval of length N in this size range contains at least \(N^2\exp(-\ell^{C'})\) k-progressions of positive step. It follows by counting short progressions of length \(\lceil\exp(\ell^B)\rceil\) as in that note. It applies also if \(\log N\gg L^\alpha\) with a smaller implied constant.

First choose a full grid on the base axes while retaining an ample set of partner pairs. In contrast to picking only one grid, keep an ample fraction of all possible parameter pairs (start, step) on each axis. Specifically, for an ample set on the currently remaining coordinates let \(\theta\) be its density and take the first base axis of length N. At least a proportion \(\theta/2\) of tuples on the other axes have fiber density at least \(\theta/2\). The counting fact gives at least \(N^2\exp(-\ell^{C'})\) progressions on every such fiber, uniformly. There are at most \(N^2\) parameter pairs. Double-counting and discarding pairs supporting fewer than half the certified mean number of remaining tuples therefore leaves an ample multiple of \(N^2\) parameter pairs, **each** supporting an ample set on the remaining axes. Pass to the intersection over the k terms and repeat. This proves that at least
\[
                 \left(\prod_i N_i^2\right)\exp(-\ell^{C''})
\]
base grids support an ample set of partner pairs. For each such grid its surviving set is \(B_+\times B_-\), being an intersection of Cartesian fibers.

Write \(U=\min(N_+,N_-),\ V=\max(N_+,N_-)\). Suppose this last rectangle has density \(\rho\) in the two intervals. There are at most \(2V\) differences of partner values, each with at most U pairs. Therefore at least \(\rho V/2\) differences occur on \(\ge\rho U/4\) pairs, since the discarded differences account for at most \(\rho UV/2\) pairs. For any such difference one obtains, in the shorter partner interval, an ample set whose translate belongs to the other partner set. Counting k-progressions there gives an ample multiple of \(U^2\) pairs of partner progressions with equal positive step. Distinct differences or distinct shorter progressions give distinct choices. Overall the number of full grids with partner steps equal is at least
\[
      \exp(-\ell^{C_1})\,\left(\prod_i N_i^2\right) U^2 V .            \tag{3}
\]

## 3. A common translation direction

Freeze only the step vector \((d_1,\ldots,d_m,d)\). It takes at most \(U\prod_i N_i\) values, so by (3) some choice leaves a set J of start tuples of density \(\theta\ge\exp(-\ell^{C_1})\) in the full start box. Set
\[
                 B=\big\lfloor\theta N_*/(4(m+2))\big\rfloor.
\]
For each integer \(1\le t\le B\), among all start tuples z in the box at least a proportion \(3\theta/4\) satisfy \(z+t\mathbf1\in J\). Indeed at most \((m+2)B/N_*\) of the box can be lost through the lower boundary upon subtracting t in all coordinates. By averaging, there is one z for which the set of admissible t has density \(\ge3\theta/4\) in \([1,B]\). Since \(\log B\gg L^\alpha\), this gives at least \(B^2\exp(-\ell^{C_2})\) progressions \(t_0+jD\), with \(D>0\). Their first translated start tuples \(z+t_0\mathbf1\) supply the starts in (1).

To avoid collisions within a coordinate it suffices to exclude the finitely many values of D with \((j-j')D=(u'-u)d_i\), or the corresponding equality with d, for \(j\ne j'\). Every such D accounts for at most B choices of \(t_0\), negligible in the lower count. In fact one may keep at least \(N_*\exp(-\ell^{C_3})\) distinct translation steps, each supporting at least \(N_*\exp(-\ell^{C_3})\) origins, by the same half-mean deletion. Each layer is an actual grid in H, which proves (1)–(2). No higher-dimensional quantitative Szemerédi theorem is used.
