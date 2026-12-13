# A two-power sample with every one-coordinate sign change forbidden

**Separate stress test for SV.** This is a different labelling from [binary-test](binary-test.md). We impose rigidity on **every** coordinate, at the cost of changing which separated-weight tests we preserve. This is a statement about selected tests on a fixed family of integer positions, **not** about actual primes. In particular it does not contradict any one-power construction.

## 1. Sample, distinction of the tests and conclusion

Use the [two-power sample](same-pool.md#1-sample-and-proposed-bound). Permit each of the m small primes in either class \(+1,-1\bmod W\). Whenever measuring an average fix each of the desired residue classes, and average uniformly over the corresponding prime cells. Write \(\varepsilon_i=\pm1\) for the residue of \(t_i\), let \(\varepsilon=\prod_i\varepsilon_i\), and continue using r,s for the power residues. **Every** sampled input uses the m small slots and **both** power slots. The output is
\[
                   N=epq+h,\quad e=\prod_i t_i,\quad h=-2\varepsilon rs .
\]
Use \(R,W,L,Z,c_W\) as before. Let \(B>0,\ m>\max(110,20B)\) be fixed, m integral, and \(w=L^B,\ T(N)=1_{P^-(N)>w}/V(w)\) as in [binary-test §1](binary-test.md). For sufficiently large X, one can put binary labels on these output integers such that:

1. Only w-rough positions receive 1. At any fixed choice of all but one coordinate, **no two hits have opposite h**, even when the free coordinate can be in either class.
2. Fix the values of every coordinate except any **three** comprising at least two small slots. With arbitrary complex 1-bounded functions \(u_j\) on the three respective cells,
\[
          \left|\mathbb E_{\rm three}\prod_j u_j\,
                        (\xi_N\log N-T(N))\right|\le L^{-50}.             \tag{6}
\]
For example with any two selected small slots, one can place the absolute value of the two-slot weighted average **inside an average over p**, holding q fixed. The two functions cannot depend on p in that example. This is stronger than merely taking the full expectation with constant weights. It is *not* (1) of binary-test at fixed p and q.
3. Count hits in any two varying cells, multiplying the hit fraction by \(Z=L\varphi(W)/W\), fixing all other values. Use full denominators even when restricting to arbitrary subsets of proportions u,v. Then the upper bounds are
\[
 \begin{array}{c|c}
  p,q\ \text{vary}& 2c_W(uv+1/(R-2))+o(1)\\
  t_i,\text{ one power vary}&4c_W(uv+1/(R-2))+o(1).
 \end{array}                                                          \tag{7}
\]
The second line, normalized instead by the log of the **two varying scales** divided by \(S_W=c_W W/\varphi(W)\), has coefficient \(4z\le2.60\) when the varying power is \(X^z\), precisely because the other power is present in N. Each unrestricted cell of the second line has value \(c_W+o(1)\) under Z normalization, uniformly in the fixed entries, not merely after averaging. Each single varying cell, with all others fixed, has bounded Z-normalized full hit count.
4. Every full \(p,q\) count averaged over e has value \(c_W+o(1)\) for every fixed residue vector. Yet on the original all-positive small classes,
\(\mathbb E_e[(A-B)^2]=4c_W^2+o(1)\) in the notation of SV.

These statements are simultaneous. They do not give one labelling across different X, and no rectangle or sign assertion is made after dropping either power from the **input**. A one-power sample has a different price in the second line of (7).

## 2. Independent random signs on coordinate deletions

Choose independent fair signs as follows, with independent entries within each family:
\[
 H(e), \qquad J_i((t_j)_{j\ne i},p,q),\quad 1\le i\le m .
\]
Use a fresh independent Bernoulli bit per output with parameter \(2^{m+1}T(N)/\log N\). This is at most 1 eventually, since m is fixed. Keep the bit only when **all** m+1 signs equal \(h/2\), else return zero. The output identifies its shift via \(N\equiv h/2\bmod W\), then its coordinates by factorization, so this is a single assignment on the sampled integers. Altering only a power coordinate leaves H fixed. Altering only \(t_i\) leaves \(J_i\) fixed. This proves the sign restriction.

Here is the needed concentration detail. In any specified set of free coordinates, each sign family is independent across entries of a slice on **any two coordinates it sees** after freezing all the rest. The bit family sees all coordinates. Write \(\xi_N\log N\) as a product of the bit times \(\log N\) and the m+1 sign indicators. Replace selected families one by one by their expectations. For one difference, condition on all other families: the coefficient of the centered variable is bounded by \(O_m(L)\). On two seen coordinates of sizes \(n_1,n_2\) the variables are independent, with no need for independence between slices. The real sign-vector bound from [binary-test §2](binary-test.md) at threshold \(L^{-50}/(4(m+2))\) has failure probability at most
\[
            2^{1+n_1+n_2}\exp(-c_m n_1 n_2/L^{102}).
\]
All cell sizes exceed \(C_{m,W}L^m/\log L\) for some positive constant. This absorbs all \(\exp(O_m(L))\) choices of other entries, classes, slices and replacements. Convexity and real/imaginary splitting apply as there. Any further free separately weighted coordinates can then be averaged trivially. In a three-coordinate test in (6), H sees at least two and each \(J_i\) sees at least two. Replacing all families gives exactly T. No product independence over all entries of a three-dimensional array was assumed.

For a **full**, unweighted average this argument also permits replacement of any family seeing just one varying coordinate, since no sign-vector union is needed: use \(2\exp(-c_m n_1/L^{102})\) and the same union over the remaining fixed data. In particular one can average any unweighted pair consisting of a small slot and a power slot back to T, because every family sees at least one of the two. This one-coordinate variant is **not** used for arbitrary subsets.

## 3. Conditional rectangles and singletons

On a \(p,q\) rectangle all but H see both coordinates; replace those families and obtain \(2T\,1_{H=h/2}\). On a \(t_i,\) power rectangle keep H and \(J_i\), replacing the rest, to get \(4T\,1_{H=h/2}1_{J_i=h/2}\). This is a statement about means over arbitrary rectangles with full denominators, not pointwise approximation. After dividing by \(\log N\) and multiplying by Z one may use the factor \(\varphi(W)/W\) in place of \(Z/\log N\): \(\log N=L+O_m(\log L)\), and the unweighted mean of \(\xi_N\log N\) on each such full rectangle is \(O_B(\log L)\) by these replacements and \(T\ll_B\log L\). All the indicator restrictions in these two replacements are nonnegative. We may drop them for an upper bound.

On a single varying power axis the same calculation retains just H; on a single small axis it retains just the corresponding \(J_i\). In either case the unrestricted mean after replacement is at most twice the T mean. For the power partner the full T mean is \(S_W+o(1)\) by [binary-test §3](binary-test.md), since the fixed factor is a unit outside W at all primes through w. For the small partner of scale \(Y_i\), a bounded T mean suffices. If its variable is t, write \(N=ct+h\). Bound the candidates by integers t in the interval with \(t(ct+h)\) free of primes \(\le w\). Indeed \(t>w\), and c has no prime factor through w. The ordinary dimension-two upper sieve gives
\[
                 O_m(Y_i/(\log w)^2)
\]
such integers: at every odd prime through w there are exactly two excluded classes, at 2 one class, and the remainder per squarefree d is \(O(2^{\omega(d)})\) by the Chinese remainder theorem. Use level \(w^{10}<Y_i^{1/2}\); the total of these remainders even with a fixed divisor-power weight is \(o(Y_i/(\log w)^2)\). Divide by the fixed-class prime count \(\gg_{m,W}Y_i/\log Y_i\) and by \(V(w)\gg1/\log w\). Since \(\log Y_i/\log w=m16^{i-1}/B\) is fixed, the result is bounded. The vertex bound follows.

## 4. Low and intermediate characters when the smaller slot is only polylogarithmic

The \(p,q\) deterministic model bound is [binary-test (5)](binary-test.md). For \(t_i\) and one power partner the same bound holds, by the following refinement. Truncate at \(J=\lceil100\log L\rceil\) as there; the Bonferroni estimate uses the **power** partner with the small partner fixed. It also gives the full value \(c_W+o(1)\) in the \(\varphi(W)/W\) normalization by prime BV on that power axis. For arbitrary subsets take the character expansion there through \(w^J=X^{o(1)}\).

Use the exact limiting coefficients of binary-test §3 up to \(T_1=(\log L)^{10}\). On both axes their Gram matrices are identity up to \(o(1)\) in operator norm: the modulus bound \(WT_1^2\) is a fixed power of \(\log Y_i\) up to a fixed constant. Thus the main term and the cost \(c_W/(R-2)\) are unchanged. For larger f use the elementary bound
\[
 |b_f|\ll_B(\log L)^3/f
\]
from \(\prod_{\ell\mid f}(1-1/\ell)^{-1}\le V(w)^{-1}\).

On a dyadic band \(F<f\le 2F\), the sum of squares of normalized small-cell character averages is \(O_{m,W}((1+F^2/Y_i)\log L)\) by the multiplicative large sieve. On the power axis through \(T_2=L^{10}\), Bessel gives \(O(1)\), by the same Gram argument now needed **only** on this axis. Thus for \(T_1<f\le T_2\) the dyadic cost by Cauchy is
\[
        \ll_{B,m,W}(\log L)^{7/2}(1/F+1/\sqrt{Y_i}).
\]
Above \(T_2\), the power axis costs \(O_W(L)\) for its sum of squares by the large sieve; multiply the last display by \(\sqrt L\) here. The \(1/F\) tails sum geometrically, starting at \(T_1\) and \(T_2\) respectively. The terms \(1/\sqrt{Y_i}\) have only \(O_B((\log L)^2)\) bands and \(Y_i\ge L^m\). The total is \(o(1)\). This proves the deterministic estimate for (7), including a small slot much shorter than the conductor cutoff.

Finally the four \(p,q\) full scores for fixed e are \(2c_W 1_{H(e)=h/2}+o(1)\). For each of the finitely many micro residue patterns the fair H coins are balanced to \(1/2+o(1)\) with probability tending to one by Chebyshev. Hence all assertions can be realized simultaneously. This construction blocks replacing one prime by another **from the same prescribed axis** by tests 2–4 alone. It does not block a proof using a genuinely joint observation, and is not an arithmetic counterexample.
