# R79b · Realising the calibrated comparison with two sets, not multisets

**Second-round addendum.** This uses [R79 (1)](calibrated.md) with the same \(X,n\mapsto n+2\), and tolerance \(\epsilon\) chosen as small as necessary. It removes the weights on the reference, not the unknown signed comparison. All statements below are for integer X. The construction is deterministic given one seed, and holds for almost every seed; there is no claim about a specific named seed. Sampling is not evidence for either antecedent.

## 1. The record and the claims

Fix all the sieve choices. Take a fixed integer \(J>4(1+\sup R)\), possible uniformly in X by the bounded number of eligible prime factors. For each X put \(N=\lfloor cM/J\rfloor\), with c the ordinary limiting composite mass in R79. Give n in the dyad two inclusion probabilities
\[
       p_C(n)=\frac{N C(n)}{\sum C},\qquad
       p_D(n)=\frac{N R(n)}{\sum R} .
\]
Both are in \([0,1]\) for large X. They have disjoint supports and identical totals N. The denominators are **one-variable** sums, not shifted hits. The R denominator even equals \(\sum Y-M\); it does not use primality at the shifted argument.

With a single fixed \(\alpha\in[0,1)^8\) retain n in its designated set whenever
\[
          \left\{\sum_{i=0}^7\alpha_i n^i\right\}<p(n).
\]
Use the same seed at every X. Trim both resulting sets to the smaller observed cardinality by removing the largest excess elements. Write U and D for the resulting ordinary sets, also denoting their indicators. No evaluation of A is needed for the selection. U and D are disjoint, and consist only of composites. For almost every seed, as \(X\to\infty\),
\[
 \begin{split}
 |U|=|D|&=(c/J+o(1))M,\\
 (\Pr_U A-\Pr_D A)/\delta_0&=(\Pr_C A-\Pr_R A)/\delta_0+o(1),\\
 J^2[U-D,U-D]&=[C-R,C-R]+o(1).
 \end{split}                                                            \tag{1}
\]
Thus the same two gates of R79 apply with entirely unweighted sets, replacing the pair gate by \(J^2[U-D,U-D]\ge-.9999\) in the limsup. Alternatively keep **all** of C and compare to D, dispensing with equal cardinalities. Then the same probability difference in (1) holds with U replaced by C. This is the literal comparison of two 0/1 populations in [11, ConservationBridge](https://github.com/OurGoldbachProofs/anon-manuscript/blob/66d7489e5d813a3902999a437c9fa6b7950aa173/conditional-reductions/11-rci-hardness-implies-goldbach-and-hl/lean/ConservationBridge.lean#L32-L64), not its weighted extension. The greater convenience of two sets says nothing about the difficulty of the one true arithmetic test.

Indeed for U in place of C, the threshold in the absolute-advantage wrapper is the following **actual** difference of rates in units \(\delta_0\):
\[
   \frac{[P+U,P]}{m(U)}-\frac{[D,P]}{m(D)}
   =\frac{[W,P]+(J-1)B}{c}+o(1)\ \ge\frac{1-\epsilon}{c}+o(1).             \tag{2}
\]
Use \([W,P]\ge1-\epsilon\) from the chosen transfer and \(B\ge0\). All rates are bounded at fixed choices by the two-root upper sieve. With all C retained the same identity holds without \((J-1)B\), even though the two denominators differ. One need not assume the absolute bound: the signed criterion follows from (1) and R79. With a tolerance as there strictly below \(10^{-5}\), its stated strict margins are unchanged.

## 2. Why a single seed works

Take \(\alpha\) uniform on the eight-torus. At any \(j\le8\) distinct integer inputs, the unthresholded fractional parts are independent uniform variables. The integer matrix with rows \(1,n,\ldots,n^7\) has row rank j by Vandermonde; consequently every nontrivial integer Fourier character on the target has integral zero on the source. In particular, for two distinct inputs the expected product after thresholding is the product of the corresponding probabilities.

Before trimming, take the two counts, their hits against A, and the four ordered shifted pair counts of the two sets. Treat a shifted endpoint outside the dyad as zero, costing at most two terms in any comparison. Each count is a sum of bounded functions of at most the two coordinates \(n,n+2\). After centering the summands, a product of four of them has zero mean when one index has its coordinates disjoint from the other three, by eight-point independence. Among quadruples without such an index, the graph of overlaps has at most two components and an overlap requires index difference 0 or \(\pm2\). There are \(O(X^2)\) such quadruples. Thus each fourth central moment is \(O(X^2)\). The probability of any discrepancy exceeding \(X^{9/10}\) is \(O(X^{-8/5})\), summable over **all integer X**, without independence across scales. Borel–Cantelli gives the estimates simultaneously, eventually. This assertion also permits a countable collection of fixed tolerance choices by intersection.

As both expected sizes are N, trimming changes \(O(X^{9/10})\) entries. It changes a shifted count by at most twice as much, still \(o(H)\). Hence for \(F,G\in\{U,D\}\), writing \(F^*,G^*\) for the corresponding C or R and \(t_F=N/\sum F^*=1/J+o(1)\),
\[
    [F,P]=t_F[F^*,P]+o(1),\qquad
    [F,G]=t_Ft_G[F^*,G^*]+o(1).
\]
These are exactly (1)–(2). Eight-point independence was used solely for implementing the change of weights by honest set membership. The unknown test is not randomized, averaged over shifts or replaced by a model of the primes.
