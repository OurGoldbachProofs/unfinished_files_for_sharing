# R88a · Sparse positive completion beyond the square-root matching range

**Paper candidate, not a claim of priority.** [R87e](../../round87/lead/positive-cover.md) paid for an arbitrary prescribed \(\sqrt p\) times a small logarithmic power of product labels, together with a positive collar. Its old collar was constant on each matching and worked for all vectors. Here we cross to \(p^{1/2+\kappa}\), **an absolute positive power**, by allowing a sparse edge-dependent collar chosen for the actual pair of vectors. Its entries can even be binary. This does not bound the signed sum on the prescribed set alone. It is not a norm estimate on a single erased matrix simultaneously for all pairs, nor a claim to have lowered the full twin-prime residual.

The new combination uses the **complete** Kloosterman sublemma of the shared #879 (not its integer-rectangle conclusion), elementary restricted-sumset extraction, the affine result in R87d and **positive** rectangle mixtures for the earlier order masks. The two parts of the construction address different geometries. In one, an angular second moment lets us pay exactly for a complex target by a small amount of its outside. In the other we must erase entire structured rectangles. No price is obtained by adding gains from two separately altered samples.

## 1. Statement

Write \(M=\phi(q)\), \(U_q=(\mathbb Z/q)^\times\), and
\[
 D^{(q)}_{\xi\chi}=\frac1M\sum_{v\in U_q}
                \chi(v)\overline{\xi(v)}e_q(-hv),\qquad h=\pm2.
\]
This is a unitary operator. Fix any \(\Delta>0\); choose **one** odd \(p\parallel q,\ p\ge q^\Delta\), and put \(t=q/p\). Index the characters at p by \(i,j\in\Gamma=\mathbb Z/(p-1)\), and their other coordinates by \(i',j'\). The target consists of every retained entry for which \(i+j\in S\). The set S may depend arbitrarily on the two vectors and on the complete row.

Let B be the binary mask retaining the [R83 joint cutoffs](../../round83/lead/conductors.md) and the complementary sides of the [R86 slant cutoffs](../../round86/literature/slanted-order.md), with a bounded number of slants per prime. More generally allow all masks in §2. On its support require
\[
            k=q/\operatorname{cond}(\chi\bar\xi)\le q^{o(1)}.
\]
Zero entries of D are irrelevant. Single-axis projections are allowed. The parity projection onto even relative character is used only where permitted, for example in the mean of orientations.

**Positive completion theorem.** There are absolute \(\kappa,\eta>0\) such that for all sufficiently large q as above, \(|S|\le p^{1/2+\kappa}\), and all complex coefficient vectors a,b there exists a set \(\mathcal E\) of retained edges with
\[
 \begin{split}
 &\{(\xi,\chi): B_{\xi\chi}=1,\ i+j\in S\}\ \subseteq\ \mathcal E,\qquad
 |\mathcal E|\le M^2 p^{-\eta},\\
 &\left|\sum_{(\xi,\chi)\in\mathcal E}D^{(q)}_{\xi\chi} a_\chi\bar b_\xi\right|
       \le p^{-\eta}\|a\|_2\|b\|_2 .
 \end{split}                                                       \tag{1}
\]
The extra edges, not their negatives, are included. The smallness is simultaneous for both real components of this **one** scalar. It need not hold for the same choice at the opposite h. The start of the asymptotic range can depend on \(\Delta\), the mask budgets and all fixed exponents. If an arbitrary sparse graph was previously removed, §5 gives the precise extra cost, not a power saving for every such graph.

## 2. A complete-sum input, and why the previous cuts can be kept

Use \(D=D^{(q)}\). Every entry satisfies \(|D_{\xi\chi}|\le q^{-1/2+o(1)}\), and on the nonzero retained entries
\[
                       |D_{\xi\chi}|=q^{-1/2+o(1)}                  \tag{2}
\]
in both directions. Indeed let \(d=\operatorname{cond}(\chi\bar\xi)\) and \(q=kd\). Induction from the primitive character, summing over units by inclusion-exclusion on primes of k not dividing d, gives the unnormalized Gauss sum as \(\sqrt d\) times a sum of unit phases with integer weights \(\mu(k/l)l\), over \(l\mid(k,h)\) satisfying \((k/l,d)=1\) and \((h/l,d)=1\). Only \(l=1,2\) can occur. If both occur, the magnitudes of their nonzero terms are 1 and 2. Thus nonzero sums have modulus between \(\sqrt d\) and \(3\sqrt d\). This also follows prime by prime from the odd prime-power and 2-adic cases in R83. The zero condition is a function of d alone.

The second estimate, where the square is **entrywise and not absolute**, is
\[
             \|D^{\circ 2}\|_{\rm op}
             =\frac1M\max_{z\in U_q}
                   \left|\sum_{v\in U_q}e_q(-hv-hz/v)\right|
             \le \frac{\tau(q)\sqrt{2q}}M=q^{-1/2+o(1)}.            \tag{3}
\]
To see the equality, combine the two summation variables by their product z and use character orthogonality. For the inequality we use the usual all-modulus Weil bound. In the shared repository the precise interface is **MathlibNt.AnalyticNumberTheory.LargeSieve.LiLiuPrereqFouvry.completeKloosterman_weil_zmod**, [#879 at b7915e0f, definitions 44–48](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b7915e0f7172b5a939700f953cc5a8b577d6841e/lean/Conjectures/Goldbach/FareyHyperbolaRectangles.lean#L44-L48), [theorem and prime-power call 5735–5751](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b7915e0f7172b5a939700f953cc5a8b577d6841e/lean/Conjectures/Goldbach/FareyHyperbolaRectangles.lean#L5735-L5751). Substitute the two signed frequencies \((-h,-hz)\); the joint gcd with q divides 2. This is a paper use of the bound, not a Lean replay. The last theorem about ordinary axes in that file was insufficient in R83. Here the arbitrary prime weights are **outside** the complete sum.

**Positive rectangle conversion.** We call a disjoint list of rectangles synchronized if both the row sets and the column sets are pairwise disjoint within that list. Include single rectangles. A mask is allowed if it is a nonnegative mixture of synchronized lists, with total mixture coefficient \(q^{o(1)}\); we require (2) wherever the lists are used. Below, entries on which D is zero may first be omitted and the targeted zeros restored at the end.

For clarity the previous binary masks have this property:
1. The three conductor values for the two characters and their quotient have \(\le\tau(q)^3\) patterns. At every prime power, factoring through a submodulus of that power is triviality on a fixed kernel, and the same test for a quotient is equality of the two restrictions. Exact levels use this test and at most one disequality. The joint R83 tests are functions of the pattern. Local slants ask for the order of a product of a function of the first index and a function of the second, in a cyclic group of order \(l-1\) at \(l\parallel q\). Split by exact order. At each prime power dividing \(l-1\) this is again an equality and at most one disequality of two functions, by divisibility of the exponent. The same applies to relative parity.
2. A simultaneous list of equalities partitions into synchronized rectangles by the common tuple of values. For a disequality \(f(x)\ne g(y)\), use an independent fair bit for each possible value and require the bits at \(f(x),g(y)\) to be 0 and 1 respectively. This gives a subrectangle; multiplying its expectation by 4 gives the exact indicator. Use independent bits between tests. This is an exact finite nonnegative sum, **not** a sign expansion or an independence assumption on the input.
3. With a fixed bound on the number of slants per prime, both the number of patterns and the product of 4-factors are \(q^{o(1)}\). Use \(\tau(q)\), a constant to the power \(\omega(q)\), and products of fixed powers of \(\tau(l-1)\) over \(l\mid q\): split at a sufficiently large fixed l for any requested small exponent. No negative coefficient occurs.

It now suffices to prove a fractional version of (1) for one rectangle on which (2) holds, with weight in \([0,1]\) equal to 1 at all target entries. Sum its scalar costs across a synchronized list by Cauchy, then over the positive mixture. The weights of the resulting matrix stay in \([0,1]\), since the same sum of unaltered rectangles equals B pointwise. The number budget is initially an \(\ell^1\) budget on the weights. We prove it for synchronized lists, not by bounding the number of their rectangles.

## 3. The dense-fibre test

Within one rectangle normalize both vectors in that rectangle to norm 1. If either vanishes, just take the target entries. Discard coordinates of magnitude below \(q^{-5}\) from the estimates, retaining weight 1 on their targets: the scalar error even by absolute values is \(O(q^{-3})\). Partition each side by dyadic coefficient magnitudes, and within each such class partition by dyadic multiplicity of the p-coordinate. There are \(O(\log^2 q)\) parts per side. In each pair of parts let I and J be the sets of p-indices, with \(a=|I|, b=|J|\). On the two sides respectively each p-index has between \(\mu\) and \(2\mu\), and between \(\nu\) and \(2\nu\), full indices. The full sizes are \(A\asymp a\mu,\ B'\asymp b\nu\). Put \(r=p^{1/2+\kappa}\). Quantities \(q^{o(1)}\) are \(p^{o(1)}\).

On the p-table a set of z cells has operator cost at most \(O(\sqrt{z/p})\), by Hilbert–Schmidt, for the matrix restricted to those cells. The product-label condition alone has cost \(O(r/\sqrt p)\) by Schur. Either estimate also bounds the full block: in CRT the other factor is unitary, and taking a submatrix is a contraction. The CRT frequency at p is nonzero.

Assume first \(ab>p^{1+16\kappa}\). If \(\mu\nu\le t p^{-6\kappa}\), erase just the target: the absolute cost divided by the two block norms is
\[
 \ll q^{-1/2+o(1)}\frac{r\sqrt{ab}\,\mu\nu}{\sqrt{AB'}}
 \ll p^{-2\kappa+o(1)}
\]
since there are at most \(r\min(a,b)\) targeted p-cells. Otherwise \(AB'\ge q p^{10\kappa}\), up to absolute constants. In this case the next argument gives exact cancellation within this block.

Let \(z_e=D_{\xi\chi}a_\chi\bar b_\xi\) for its edges e. Identify complex numbers with real two-vectors; let \(M_0=\max_e|z_e|\), \(N_0=AB'\). By (2) and dyadic equality of magnitudes, \(|z_e|\ge M_0 p^{-o(1)}\) throughout. By unitarity and (3), respectively,
\[
       \left|\sum z_e\right|\le N_0 M_0 p^{-5\kappa+o(1)},\qquad
       \left|\sum z_e^2\right|\le N_0 M_0^2 p^{-5\kappa+o(1)}.       \tag{4}
\]
For the second inequality use the vectors of squared entries, of norms bounded by \(\sqrt A,\sqrt{B'}\) times the squares of the respective largest coefficient magnitudes. The same calculation without squaring uses \(\|D\|=1\). At most \(O(p^{-7\kappa})\) of the edges are targeted. Let \(\mathcal T\) be the targeted edges, \(\mathcal O\) their complement in the block. Then
\[
 \lambda_{\min}\left(\sum_{\mathcal O}z_e z_e^{\mathsf t}/M_0\right)
   =\frac{\sum_{\mathcal O}|z_e|^2-|\sum_{\mathcal O}z_e^2|}{2M_0}
   \ge N_0 M_0 p^{-o(1)} .                                            \tag{5}
\]
This is why replacing (3) by absolute squares would not work.

Put \(\theta=p^{-5\kappa}\). Give all targets weight 1, and the other edges weights
\[
          w_e=\frac\theta2(1+\langle z_e/M_0,u\rangle),\qquad
 \left(\sum_{\mathcal O} z_e z_e^{\mathsf t}/M_0\right)u
            =-\frac2\theta\sum_{\mathcal T}z_e-\sum_{\mathcal O}z_e .
                                                                        \tag{6}
\]
Equations (4)–(5) imply \(|u|\ll p^{-2\kappa+o(1)}<1\). These weights are in \([0,\theta]\) and their signed sum including the targets is zero. This is not obtained by multiplying a sparse graph bound by an inverse sampling density.

## 4. The middle geometry: extract both axes, not a union of collars

We give all exponents with slack. [R87d §2](../../round87/lead/affine.md) supplies constants \(\epsilon_*,\sigma_*>0\) for two independent axis filters with normalized Fourier maximum \(\le p^{-1/4}\) and Wiener norms \(\le p^{\epsilon_*}\). Choose
\[
      0<2000\kappa<\min(1/10,\epsilon_*,\sigma_*).
\]
If \(ab\le p^{1-8\kappa}\), erase only the targets at cost \(O(p^{-4\kappa})\) in norm by the p-cell bound above. It remains to treat
\[
                     p^{1-8\kappa}<ab\le p^{1+16\kappa}.
\]
Run the following extraction on the graph of target p-cells. While at least \(p^{1-16\kappa}\) cells remain, there is a subset \(T_1\) of the first axis satisfying
\[
              |T_1|\ge p^{1/2-53\kappa},\qquad
              |T_1-T_1|\le p^{1/2+498\kappa}.                          \tag{7}
\]
To prove this, the current sizes of the two sides lie between \(p^{1/2-17\kappa}\) and \(p^{1/2+33\kappa}\) by the degree bound r and the product bound. Write E for the number of remaining cells. Among pairs of first-axis vertices call a pair bad if it has fewer than \(p^{1/2-220\kappa}\) common neighbours. In all the neighbourhoods of the second axis the total bad ordered-pair count is at most \(p^{3/2-154\kappa}\). But their total squared size is at least \(E^2/b\ge p^{3/2-65\kappa}\). Those neighbourhoods of size less than \(p^{1/2-52\kappa}\) contribute at most \(E p^{1/2-52\kappa}\le p^{-3\kappa}E^2/b\). Hence some neighbourhood N of at least that size contains at most \(|N|^2/100\) bad pairs. Keep in \(T_1\) its vertices with at most \(|N|/10\) bad partners in N. For any \(x,y\in T_1\) there are at least \(|N|/2\) choices of \(z\in N\) good for both. For each such z use common neighbours j of x,z and k of z,y. The difference
\[
                x-y=(x+j)-(z+j)+(z+k)-(y+k)
\]
has at least \(p^{3/2-494\kappa}\) representations by S; all are distinct for the fixed x,y since the displayed four labels recover j,z,k. Different differences use disjoint quadruples, and \(|S|^4\le p^{2+4\kappa}\). This proves (7).

Remove the whole set \(T_1\) of first-axis vertices and iterate; at most \(p^{86\kappa}\) pieces result, disjoint **on that side**. Independently restart from the original graph and do the same on the second side. All targets not covered by the cross-product of the two extracted unions are among at most \(2p^{1-16\kappa}\) cells, so erase them at cost \(O(p^{-8\kappa})\). Erase every edge in the indicated cross-product, **not just the target edges**.

Indeed for any extracted T put
\[
               w_T(x)=|T|^{-1}\sum_{y\in T}1_{T-T}(x-y).
\]
This is 1 on T and between 0 and 1 everywhere. Its Wiener norm is \(\le\sqrt{|T-T|/|T|}\) by Cauchy–Parseval, and its normalized Fourier maximum is \(\le |T-T|/(p-1)\). By (7) both are admissible. The axis-filter estimate, followed by exact row and column restrictions, bounds the norm of the p-matrix on any pair of extracted sets by \(O(p^{-\sigma_*})\). This **exact** restriction is available for two axes even though it would be invalid for one product mask. Tensor with the passive unitary factor and restrict to the actual block. By Cauchy over the two disjoint families the norm cost of their product is \(O(p^{86\kappa-\sigma_*})\). No disjointness between the two independent extraction algorithms is needed.

## 5. Restoring the masks, rounding, and application to the signed lists

Within a rectangle, the costs of §§3–4 sum by Cauchy over the two dyadic partitions to \(p^{-2\kappa+o(1)}\) times the original two norms in that rectangle. For one synchronized list the same norm estimate holds by Cauchy in its rectangles. The total weight for that list is bounded as follows. There are at most \(r\phi(t)\) targets per row, so at most \(M^2 p^{-1/2+\kappa+o(1)}\) overall. Dense-fibre additions cost at most \(\theta M^2\). In §4, adding a structured rectangle requires an active second side of p-size \(\le p^{1/2+33\kappa}\); hence, for any fixed full row, at most
\[
             O((\log q)^2)\,p^{1/2+33\kappa}\phi(t)
\]
full column entries are added (interchange the axes if needed). Each row belongs to only one rectangle of a synchronized list. This gives total added weight \(\le M^2 p^{-5\kappa+o(1)}\). The positive summation in §2 therefore preserves both estimates with at most a further \(p^{o(1)}\) factor. Restoring targeted zeros costs no scalar and at most the same target count.

For the binary assertion fix the complex sum achieved by the combined fractional weights. Keep their values fixed at 1 on targets and 0 on prohibited edges. Minimize the sum of the remaining weights in \([0,1]\) subject to these two real linear equations. At an extreme point at most two coordinates are fractional (otherwise a nontrivial perturbation preserves both equations in both directions). Round these down. By (2) the change in the scalar is \(O(q^{-1/2+o(1)})\|a\|_2\|b\|_2\). This proves (1), for instance with \(\eta=\kappa\). Equivalently one can, among all binary supersets within the stated size budget, choose the one minimizing the scalar modulus and break ties lexicographically. This ensures measurability when the data vary. No efficient procedure for that minimization is asserted.

**Application.** Use exactly the complete rows, two true log-weighted lists and normalization in [R87c §3](../../round87/lead/six-cycle.md):
\[
 L=\log X,\quad H=\mathfrak S_2 X/L^2,\quad
 LP,\quad Lf',\qquad
 f'=-P+\tfrac12 F_{(.161,.170]}+\tfrac12 F_{(.206,.46]}+F_{(.46,\infty)}.
\]
Here \(P=1_{\mathbb P}\), \(F_I\) selects products of distinct primes whose smaller prime has base-X logarithm in I. Work on the high–high rows left by R83 and the fixed-slope high orders of R84b/R86. All relevant \(q\ge X^{.24}\), and \(k<\exp(2(\log L)^2/\log\log L)=q^{o(1)}\) by R83. (Keep the original high cutoffs on each leg.) Choose one eligible \(p\parallel q,\ p\ge q^\Delta\) and S per \(q,\beta\) measurably, wherever available. The complete scalar also has the factor \(e(-h\beta)\), of absolute value 1. The two integrated energies are \(O(XL)\); thus (1) costs
\[
                    O(X^{1-.24\Delta\kappa} L)=o(X)
\]
summed absolutely after each complete numerator sum and integrated in \(\beta\). If the [R86 adaptive graph](../../round86/literature/gauss-graph.md) has been deleted, intersect \(\mathcal E\) with the remaining edges: the change costs \(o(X)\) by the same entrywise graph budget, once. The saving thereby reduces to \(o(X)\) without the displayed power. Divide by \(L^2\) for \(o(H)\). A common mask for the two orientations is available for the **mean** by using the even projection, not automatically for both scalars separately.

**Restrictions.** We used no R87c–e deletion in the input table. The new cover is an alternative to those cuts and is much less rigid than a product mask. The proposition applies at one chosen prime per row, not iteratively after arbitrary edge deletions. The surviving high–high matrix still has almost all of its possible edge **count**, and (1) estimates the entire erased sum, not the target contribution by itself. Nothing here establishes the outstanding \(\liminf R_{f'}\le .71512\) or pays for the arc complement.
