# Physical prime and semiprime support in the 190-row sieve

For \(b=5999/10000\), the optimal normalized score before finite charges in the marker-free, 190-row family with amplitude sum at most 708 is in
\[
[-1.0262056627,\,-1.0262055924]
\]
when the entire excluded pair integral is charged at \(K_{\rm bad}=6.633776680679\). An exact affine upper certificate also gives \(-1.0230889981\) if the amplitude limit is relaxed to 1000. These statements quantify this fixed-price construction. The true count, the case of variable markers, and different row families or prices remain open. The certificates use the authors' row and angular tables as data; their arithmetic needs no distribution assumption.

**Variables and support.** The nonnegative amplitudes multiply the 190 published signed directions. Use the after-prices of all eight improved positive double rows, the fixed ordinary root \(18\rho\), the net-root condition \(a_{2001}\le18\), and zero values for the twenty marker deductions. For \(n>N^{.824}\), a prime remainder is in band 24, and a semiprime has larger factor \(q>N^{.412}>N^{.41175}\). On the resulting 26 patterns \((24)\), \((j,24)\) the weight is at most 18 automatically: the only possible nonconstant contributions are the negative fine singles and the subtraction for band 0. Both good and bad pairs are covered. The deleted integers can be bounded in absolute weight by \((18+330\sum a_j)N^{.824}\) on the rough support, since an integer has at most eleven rough positions, giving at most \(\binom{11}{4}=330\) occurrences of any single feature. This is negligible in \(H_N\) for large \(N\).

On the angular plane the excluded pair has smaller exponent between \(b/(1+b)\in(.36,.375)\) and \(1/2\). All corresponding labels 20 through 24 have weight exactly 18 paired with label 24 in this family. Thus the modeled bad deduction is independent of every optimized amplitude. We compute the favorable price over the whole sector as a benchmark; at the scalar price 8 on the additional sector between this \(b\) and the paper's \(349999/500000\), and with the \(1/25000\) fee, the rounded primal scores at least \(-1.2370737356\) in that alternate ledger. The negative upper bound in the more favorable tariff already excludes this construction at the target, so an analytic extension of the sharper tariff is unnecessary for the family-level failure verdict.

**Positive-part costs.** All 32,044 rank-three-and-higher cells of the author's archive are included. For cell \(i\), compute its mass \(m_i\), feature vector \(h_i\), and unit cost \(c_i\) from the zero-marker specialization of advance-replay.py. This gives \(c_i=K m_i-\max(d_i,\mathrm{local}_i)\) with \(K=6.633834718896\), using \(d_i\) from the raw rank-specific, singleton, triangle and angle-histogram credits after the original base-price adjustment. Every \(c_i\) is nonnegative under exact fraction arithmetic. Cells with \(18+h_i a\le0\) at the published seed are re-evaluated for every candidate. The positive count is 15,629 at the seed and 16,287 at the rounded optimizer.

**Numerical optimization and exact bounds.** The before-bad score is
\[
P(a)=\rho+\bigl(\pi\cdot a-\sum_i c_i(18+h_i a)_+\bigr)/18.
\]
SciPy HiGHS solved successively two trust boxes and the full simplex. Scores before fees at \(b=.5999\) are \(-1.02914623\) for the zero-marker seed, \(-1.02869731\) for the first box, \(-1.02652586\) for the second, and \(-1.02620566\) for the full solve. The last LP included 32,024 epigraph variables and 20 provably positive affine cells. Rounding the primal amplitudes to multiples of \(10^{-8}\) toward zero gives 182 nonzero amplitudes with sum 707.99999915; the moment and all positive costs are recomputed exactly.

For an upper bound allow \(y_i=c_i t_i\) for any \(t_i\in[0,1]\). Then \(c_i(18+h_i a)_+\ge y_i(18+h_i a)\). The solver's ratios were clipped and rounded to a grid of width \(10^{-8}\); every dual inequality used in verification follows from \(0\le t_i\le1\). Let \(d=\pi-\sum_i y_ih_i\) and \(g=\max(0,\max_{j\ne2001}d_j)\). For amplitude cap \(M\) and root cap 18 this gives
\[
P(a)\le\rho-\sum_i y_i+\{Mg+18(d_{2001}-g)_+\}/18.
\]
At \(M=708\) the exact prelog optimum lies in \([2.3636031697,2.3636032400]\). The log in the final subtraction is enclosed with 24 terms of the odd power series and a geometric tail. The resulting objective interval above is an enclosure of the model optimum, independent of HiGHS tolerances.

Run physical-lp.py with --verify full to recompute the rational certificate from the pinned sieve-170.zip archive and the saved physical-lp-full.json and physical-lp-full-dual.npz. The directed integer endpoints are in physical-lp-certificate.json. This run established a restriction of the existing construction and produced no new unconditional Goldbach exponent.
