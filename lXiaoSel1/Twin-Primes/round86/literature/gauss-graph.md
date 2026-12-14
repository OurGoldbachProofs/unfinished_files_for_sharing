# R86 · Adaptive sparse high-order graphs and an actual OpenAI Lean source path

**DIRECT on this deleted family only; standalone analytic deduction, pending a second reader.** Unlike [slanted-order](slanted-order.md), this permits arbitrary dependence of the edge mask on **both** observed vectors. It can be applied after all the old or slanted cuts. It does not discard the remaining dense matrix, or debit a numerical amount from R or W.

## 1. Reusable source input, not a new assertion about Lean

At [openai/math, 0a7d702b…/Ostmann/Characters/GaussFourier.lean:18–41](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Ostmann/Characters/GaussFourier.lean#L18-L41),
**OAI.Ostmann.gaussSum_norm_sq** takes any prime p, nonprincipal \(\rho:\operatorname{MulChar}(\mathbb Z/p,\mathbb C)\), and evaluates \(|\tau(\rho)|^2=p\) for the standard additive character. Its proof uses the primitive additive Gauss product, conjugation and the field cardinality (lines 21–25). **OAI.Ostmann.additiveFourier_mulChar_unit** takes any such character (including principal) and any unit a; the normalized coefficient is \(p^{-1}\rho^{-1}(-a)\tau(\rho)\). The proof uses the multiplicative shift of a Gauss sum at \(-a\), lines 31–41. They have bodies rather than an assumed bound or an axiom at those sites. The two declarations are classical finite identities. The independent restriction to the graph, the composite extension below and the prime-list deduction are **not** a theorem attributed to OpenAI.

Both identities are actually used, not merely imported. The second is invoked at line 66, then line 105, then [NormalizedMixedFourier:49,92](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Ostmann/Characters/NormalizedMixedFourier.lean#L44-L92) to reach **OAI.Ostmann.normalizedResidueTransform_nonprincipal**; the first is invoked there at [line 100](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Ostmann/Characters/NormalizedMixedFourier.lean#L86-L104). The shared suffix goes through a tail bias estimate, construction with a prime-sumset hypothesis, discharge of auxiliary inputs, and [Complete:16–17, OAI.Ostmann.twoInfiniteSummandsImpossible](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Ostmann/Complete.lean#L16-L17); see [every caller, line, name and pin](gauss-calls.tsv). I read these caller lines; trace_gauss.py `trace_gauss.py` checks the source identifiers and import reachability on the cached pinned git tree using the R10 index. This is source evidence, not elaboration or kernel verification. No claim that the terminal additive-decomposition theorem gives the twin conclusion.

## 2. Transfer with exact graph threshold

Keep [slanted-order §1](slanted-order.md)'s complete rows, LP and \(Lf'\), both directions, and counting norm. Write \(M=\phi(q)\). In normalized unit-character bases the matrix of the numerator multiplier has entries
\[
 D_{\xi\chi}=M^{-1}\sum_{u\in U_q}(\chi\bar\xi)(u)e(-hu/q),
 \qquad |D_{\xi\chi}|\le\sqrt{2q}/M.                              \tag{1}
\]
On an odd prime row substitute \(\rho=\chi\bar\xi\), \(a=h\bmod p\) above. The conversion from the Lean additive Fourier normalization is multiplication by \(p/(p-1)\); principal \(\rho\) contributes \(-1/(p-1)\), not 1. For arbitrary q the following short proof also covers \(2\mid q\). Extend \(\rho\) by zero on nonunits and denote its unnormalized additive transform by T. For any u in \(U_q\), \(|T(hu)|=|T(h)|\). Its orbit has \(\phi(q/(h,q))\) elements (CRT lifts units), which by Parseval gives \(|T(h)|^2\le q\phi(q)/\phi(q/(h,q))\le2q\) because \(h=\pm2\). The prime case in (1) admits \(\sqrt q/M\).

Let an edge set E and multipliers \(|w_{\xi\chi}|\le1\) on E be chosen measurably at each **fixed** \(q,\beta\); they may use both lists, their signs, individual characters, local orders or any previous masks, but not an individual additive numerator u after it has been summed out. With maximum row and column degrees r,s set \(b(E)=\min\{|E|,rs\}\). For **each** \(q,\beta\) demand
\[
               b(E)\le M^2/(q L^{2+\delta}),\qquad \delta>0\text{ fixed}. \tag{2}
\]
The Hilbert–Schmidt bound gives norm \(\le\sqrt{2q|E|}/M\); the Schur row/column bound gives \(\le\sqrt{2qrs}/M\). Thus even choosing phases to align each edge contributes \(\le\sqrt2\, L^{-1-\delta/2}\|A\|_2\|C\|_2\). Use the two R83 energies \(O(XL)\) and the R84 extra disjoint prime-row Plancherel bounds, as in [slanted-order §3](slanted-order.md). The whole signed block costs
\[
 O(XL^{-\delta/2})\quad\text{in log-weighted units},\qquad
 O(H L^{-\delta/2})=o(H)\quad\text{for true counts}.
\]
This uses a pointwise budget, not an unweighted average degree. An adaptive example: select the largest \(\lfloor M^2/(q L^{2+\delta})\rfloor\) absolute entries **after weighting both vectors**, or take that many edges per (2)'s tighter two-sided degree rule. For \(q\asymp\sqrt X\) prime, any union of \(\ll\sqrt q/L^{1+\delta/2}\) permutations obeys the norm estimate with an implied constant. No alignment or slope constraints remain. The estimate is not uniform in the number of graphs added independently; charge their union once.

## 3. Exact real pair outside the preceding low-order diagnostics

The [local replay](gauss_graph.py) uses [slanted_row.py](slanted_row.py)'s four true lists on \(X=2^{21}\), p=257. Take \(\chi_0(3)=\exp(2\pi i/256)\) and the two conjugate edges
\((\chi,\xi)=(\chi_0^4,\chi_0^2),(\chi_0^{-4},\chi_0^{-2})\). Both the relative and product orders are 128, and the order of \(\chi^2\bar\xi^3\) is 128 as well. They survive those three diagnostic cuts at 64. They do not claim to survive an arbitrary selection of other slanted cuts. Their degree product is 1; inequality (2) for \(\delta=1/20\) follows by the code's rational bound \(\log X<14.56\).

At \(\beta=0\), write A,C now for the centered residues **multiplied** by \(M,2M\) respectively, as in the earlier script; both L factors are omitted. At either h the exact contribution of one edge is
\[
 \frac{p}{2M^4}\chi(-1)(\bar\chi\xi)(-h)
 J(\bar\chi,\xi)\Big(\sum A_x\chi(x)\Big)\Big(\sum C_y\bar\xi(y)\Big).
\]
Indeed expand both unitary transforms, use
\(\overline{\tau(\bar\xi)}=\xi(-1)\tau(\xi)\) and
\(\tau(\bar\chi)\tau(\xi)=J(\bar\chi,\xi)\tau(\bar\chi\xi)\); multiply by the numerator Gauss sum and the product identity. These identities follow by changing variables in the finite sums (the frequency-zero terms vanish for the nontrivial characters in this example). The result belongs to \(\mathbb Z[\zeta_{128},1/(2M)]\). Reduce modulo 769 via \(\zeta_{128}\mapsto5\), checking \(5^{64}=-1\bmod769\). The two values are 639 and 244, sum **114 modulo 769** for each orientation. Their actual sum is therefore a nonzero real number; this does not infer its sign or asymptotic share. No float or statistical threshold was used. The dyadic integer check is not a positive lower bound for B.
