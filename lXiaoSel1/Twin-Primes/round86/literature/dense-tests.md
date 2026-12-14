# R86 dense tests · local projection plus full energy does not suffice

The negative tests here concern two proposed uses of a tool, not a refutation of those tools or of cancellation on the actual prime vectors. Positions and weights are those of [the common ledger](applicability.md); direct and reverse shifts stay separate. [Script](trial_signed.py) uses only the standard library. Numerical examples below are actual finite substitutions, not bounds as X grows.

## 1. The **kernel** fails a low-degree positive concentration test

[QSSXHH 13:81–109, lem:conc](https://github.com/QSSXHH/new-paper-drafts/blob/dd2038c428226add4750f14f8ba83c4c72c4d658/新论文成稿/13_自动序列的Goldbach问题IV：两侧条件的陈氏定理/研究记录/primitive_balanced_crt_spectral_concentration.tex#L81-L109) starts with a Thue–Morse Fourier polynomial and its intensity autocorrelation. After dividing by the mean, the claimed positive concentration is on a mask F of integral \(O(J^{-a})\), with residual \(O(J^{-a})\), for a fixed \(a>0\). This is not a conclusion about a general residue-class transform. The question is whether the analogous concentration on the multiplicative **Gauss row itself** could serve here.

For prime \(p>2,\ m=p-1\), generator g, \(h=\pm2\), the actual operator in [the graph calculation](gauss-graph.md) has circulant entries \(D_{ji}=d_{i-j}\), where
\[
 d_i=m^{-1}\sum_{s=0}^{m-1} e(is/m)e_p(-hg^s),\qquad
 T(x)=\sum_{i=0}^{m-1}d_i e(ix).
\]
Thus \(|T(k/m)|=1\) for every k, since \(s=-k\bmod m\) is the unique surviving term. The grid autocorrelation of the intensity is identically 1 at all grid shifts. Even for the continuous polynomial, Dirichlet interpolation gives
\[
 T(x)=m^{-1}\sum_{k<m}T(k/m)\sum_{i<m} e(i(x-k/m)),\qquad
 \|T\|_\infty\ll 1+\log m.
\]
Indeed the geometric kernel has absolute value at most \(\min(m,1/(2\|x-k/m\|))\), and the other grid distances, in increasing order after the nearest, are \(\gg j/m\). Parseval gives \(\int|T|^2=1\). Hence
\[
 K(y)=\int_{\mathbb T}|T(x+y)|^2|T(x)|^2\,dx,\qquad
 \int K=1,\quad \|K\|_\infty\ll(1+\log m)^2.
\]
For **every** \(0\le F\le1,\ \int F\ll m^{-a}\), one has \(\int KF=o(1)\), not \(1-o(1)\). This failure is independent of the degree bound. It does not apply to arbitrary data-dependent polynomials formed with genuine prime coefficients.

## 2. A dense obstruction stable under the tested deletions

Delete the two principal legs and a bounded set of low-order quotient/product tests \({\rm ord}(\chi_i^a\chi_j^{-b}\bar\psi)\le p^{1-\delta}\) with the gcd conditions of [R86](slanted-order.md), fixed \(\delta>0\). For each i the number of forbidden j for a given test is at most
\[
 (b,m)\sum_{\substack{t\mid m\\t\le p^{1-\delta}}}\phi(t)
 \le p^{1-3\delta/4}\tau(m).
\]
The same holds by columns. A further [R86 sparse graph](gauss-graph.md) of maximum degrees r,s and edge count e with \(\min(e,rs)\le m^2/p\) has \(o(m^2)\) edges: either the first bound applies directly, or \(e\le m\min(r,s)\le m\sqrt{rs}\). On all retained nondiagonal entries \(|D_{ji}|=\sqrt p/m\). This is the standard prime Gauss identity; see [actual proof-body references](gauss-calls.tsv). Thus the masked matrix \(D'\) has
\[
 \|D'\|_{\rm HS}^2/m=1-o(1),\qquad \|D'\|_{\rm op}\ge1-o(1).
\]
More strongly, \(\|D-D'\|_{\rm HS}^2=o(m)\); since D is unitary, for every fixed \(\epsilon>0\) all but \(o_\epsilon(m)\) singular values of \(D'\) are within \(\epsilon\) of 1. To see this directly, diagonalize \((D-D')^*(D-D')\); on the complement of its \(o_\epsilon(m)\) eigendirections above \(\epsilon^2\), \(D'\) distorts every unit vector by at most \(\epsilon\) in norm. Apply min–max. If one wants the lower bound with both legs nonprincipal even before padding, deletion of the principal row and column already suffices.

This is an obstruction to an operator-only replacement: R83 gives total norm-product \(O(XL)\) while we need \(o(X)\) for the two-L weighted sum. The missing factor cannot come from a uniform \(o(1/L)\) norm for this masked matrix on prime moduli. It does **not** show what share of global energy occurs on such moduli, or preclude a saving on the actual coefficient pairs.

Finite check: \(X=131072,\ p=257,\ \beta=0\). Build the two lists \(P(n),2f'(n)\) on \(X<n\le2X\) (no L's). Strip the principal components by centering the nonzero residue counts. Retain both quotient and product orders \(>64\), using the four-element subgroup twice; subtract their two complements and add their intersection once. Of \(255^2\) nonprincipal pairs, 40,576 remain. The retained complete-numerator scalars are \(31097/16\) at \(+2\) and \(-3605453/256\) at \(-2\), obtained by integer arithmetic. This was a single row before integrating, not a sample estimate for R or an extra price. The sign difference is one reason not to silently use the even projection for a directed test.

## 3. Trying a true-axis rotation estimate and a two-prime Type II bound

[QSSXHH 12:69–94, prop:chen-windowed-minor-primes](https://github.com/QSSXHH/new-paper-drafts/blob/dd2038c428226add4750f14f8ba83c4c72c4d658/新论文成稿/12_Ostrowski进位谱隙与共振/研究记录/chen_windowed_bilinear_prime_transfer_section.tex#L69-L94) concerns \((\log p)e(p\alpha)\). Use its paper statement as a test, not a verified distribution theorem. Take \(D=1\), a fixed finite-type rotation (e.g. \(\sqrt2\)), only harmonic 0 with weight 1, and height \(P_0=\lfloor x^{1/3}\rfloor\) for \(X\le x\le2X\). For \(q\asymp\sqrt X\) any reduced \(u/q\) is outside the stated arcs, since its distance to a reduced denominator \(q'\le P_0\) is at least \(1/(qq')>2P_0/(q'x)\) for large X. This survives \(O(1/X)\) perturbations. The resulting bound \(O(X^{5/6+o(1)})\) holds on common endpoints, hence by partial summation on the genuine \(L1_{\mathbb P}\) leg of the dyad. In the sample above \(P_0=50\) at X, q=257, the observed maximum over the 256 reduced numerators of the dyadic log-prime transform is about 2003.11, not a certification of the asymptotic constant. Replacing the rotation increment by \(1/q\) to capture all those numerators simultaneously does **not** meet the irrational finite-type hypothesis.

The genuine semiprime term \(F_I\) can be tested against [community TypeIiSpacingBound:301–302](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b7915e0f7172b5a939700f953cc5a8b577d6841e/lean/Conjectures/Goldbach/TypeIiSpacingBound.lean#L301-L302). Take a small true-prime dyad \(K\asymp X^{.3}\), a large true-prime dyad of length \(M\asymp X^{.7}\) with endpoint product at \(X,2X\) separately, both coefficients prime indicators. At \(u/q\), for intersecting dyads at most \(O(K)\) primes occur; the off-diagonal geometric sum for each fixed k over l is \(O(q\log q)\) since \(2K<q\), while its diagonal is M. Thus the true rectangle is \(O(M\sqrt K)=O(X^{.85})\), up to logs; the same spacing up to a constant survives \(O(1/X)\) perturbations. This estimate loses sign at the frequency. Even using the first pointwise bound for the entire prime leg, Cauchy with the other leg's \(O(XL)\) energy gives only \(O(X^{4/3+o(1)})\) on a region of bounded measure, weaker than the \(O(XL)\) energy-only bound. One would need width \(o(X^{-2/3-o(1)})\), or actual cancellation across the densely populated frequencies, to use this argument alone. Neither estimate can be added to a previously claimed amount of R.

## 4. Reproduction and limits of the arithmetic experiment

Run **py -3 -B trial_signed.py** in this directory. \(D=316,\ J=\lfloor D/L\rfloor=26\) are finite diagnostic cutoffs, not effective BV constants. The full true dyad has respectively 10,749 and 10,750 hits at the two orientations and 1,153 actual prime pairs in either. Before any limiting approximation, in doubled units [smooth-bridge](smooth-bridge.md) gives \(2T-2S+2\cdot\mathrm{transition}=2\sum f'(n)P(n+h)\). At +2 it is \(4000-4778+420=-358\), or \(211-1919+1350=-358\) with the guard. At −2 the two identities are \(4008-4759+444=-307\) and \(217-1880+1356=-307\). For the logarithmic version (3) is checked **pointwise** to \(10^{-12}\) in floating arithmetic; the prime/prime-power transition is not set to zero. The same code checks the seven-atom sign filter in its real moment form, the actual RCI one-sided equality-bound identity, and the fifth-root positive-weight numerator. No external code, Lean process or posting is involved.
