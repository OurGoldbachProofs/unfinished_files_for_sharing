# AD · Why an almost complete joint table can still have an empty diagonal

This is an obstruction to a specified **inference**, not a counterexample involving primes. It uses the cells, actual integer output locations, shifts and repeated representations of [AD](adjacent-rows.md). It does not impose any conditions on integers outside this sample. In particular it is not an obstruction to the full set of possible applications of Hughes-type input over other samples.

For all sufficiently large fixed m and then large X there are binary labels at those integer locations with simulated weights \(\widetilde\Phi(N)=(\log N)1_{\{\mathrm{label}(N)=1\}}\), supported on survival to \(w=L^{400}\). Write \(W=\Lambda_w\), \(N_1(a)=abh+2,\ N_2(a)=ab(h+2)-2\), suppressing b,h. They have all of the following properties:

1. For either i, uniformly for arbitrary separate complex unit-bounded functions \(\xi(a),\gamma(b,h)\),
\[
 \left|\mathbb E_{a,b,h}\xi(a)\gamma(b,h)
            [\widetilde\Phi(N_i(a))-W(N_i(a))]\right|\le L^{-250}.
\]
2. For **each** \(a\ne a'\),
\[
 \left|\mathbb E_{b,h}
 [\widetilde\Phi(N_1(a))\widetilde\Phi(N_2(a'))-W(N_1(a))W(N_2(a'))]\right|
       \le L^{-250}.
\]
The same holds with either simulated factor replaced by W for **all** \(a,a'\), including equality. The model averages are \(\mathfrak C(a,a')+O_m(L^{-400})\) by AD §§2–3. Thus this test even grants the individual conditional estimates in [the single-error calculation](single-errors.md), rather than their weaker average version.
3. The product of the two simulated weights is zero at **every** diagonal triple \(a,b,h\). The mean of the signed product in (2) of the single-error calculation is then \(-C_*+o_m(1)\), a full unit below the target.

## Construction

Make an independent block for each distinct \(z=N_2(a)\). The block contains z and all the \(N_1(a)\) from its representations \((a,b,h)\). The first and second outputs lie in disjoint classes modulo 3. Moreover \(N_1(a)\) determines the entire triple by factorization and the disjoint size intervals. Thus the blocks really partition integer locations. In each block choose a fair bit. On heads only z can receive label 1; on tails only the first outputs can. Each eligible location v independently receives label 1 with probability \(2W(v)/\log v\), at most one for large X. There is only one label at z even when there are many representations. Each simulated weight has expectation W, a diagonal pair never has two positive weights, and for an off-diagonal pair the blocks are distinct since \(ab(h+2)-2\ne a'b(h+2)-2\). This proves the required expectations, not yet the uniform estimates.

## Control of deviations

Let \(n_A,n_B,n_H\) be the cell sizes, \(N=n_A n_B n_H\asymp_m x/(L^2(\log L)^m)\), and \(d_z\) the number of triples in the block at z. We have \(d_z\le\tau_3(z+2)\),
\[
        \max d_z=x^{o(1)},\qquad \sum_z d_z^2\ll x L^8.
\]
The latter follows from \(\tau_3^2\le\tau_9\) (check on prime powers, or encode the two ordered exponent triples by a nonnegative integer transport matrix with those margins), and the elementary divisor sum bound.

For a fixed pair of real sign vectors in test 1 the independent blocks in the unnormalized sum have ranges \(O(Ld_z)\). Hoeffding at tolerance \(NL^{-250}/4\) thus has failure probability at most
\[
 2\exp\!\left(-c\,\frac{N^2L^{-500}}{xL^{10}}\right).
\]
The exponent in magnitude dominates \(n_A+n_B n_H\): one can use the lower bound \(\gg_m x/(L^{514}(\log L)^{2m})\) and \(x=A_0 BX,\ A_0=L^{m(16^m-1)/15}\). Union over all sign vectors succeeds. Real unit-bounded weights are convex combinations of signs and complex ones split into real and imaginary parts, accounting for the factor four.

For each test in 2, with a and \(a'\) fixed, each term depends on at most two blocks. Each block occurs in at most \(2d_z\) terms, so the variance of the unnormalized sum is at most \(O(L^4 n_B n_H\max_z d_z)\) by counting overlapping pairs. Chebyshev at scale \(n_B n_H L^{-250}\) costs \(x^{-1+o(1)}\), summable over the \(O(n_A^2)=L^{O_m(1)}\) tests in this finite union. This proves existence simultaneously with test 1.

The labels depend on X and m. They are not a proposed multiplicative function, a test of primality, or a law for all scales at once. The lesson is specific: neither the listed rectangular estimates on these cells nor even perfect control to this precision of all off-diagonal entries and mixed terms forces joint survival at the identical multiplier.
