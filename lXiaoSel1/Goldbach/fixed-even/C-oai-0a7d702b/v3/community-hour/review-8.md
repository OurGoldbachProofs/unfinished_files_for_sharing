# Audit 103 · Family 8 route review

**Verdict.** The written conditional implications pass within the scope below. The parent and all four open estimates remain open. The machine table by itself cannot certify completion. This is an independent check of the connections, using the prior paper and finite reviews without a proof build or new numerical certification.

I matched all five SHA-256 digests in audit-103. The frozen inputs [8.json](8.json) and [8.zh.md](8.zh.md) agree on all 23 ordered IDs, titles, types, grades, check labels and direct prerequisite lists. All source paths and prior task numbers resolve. A topological sort found 28 edges, no cycles and no dangling references. The 23 entries comprise 8 tools, 5 combinations, 5 reuse entries, 4 open inputs and the parent.

## How to read the graph

Treat each nonempty `need` list as a conjunction. The parent has an empty list and specifies **alternatives in prose**. Following its edges alone reaches only the parent. A consumer must select a branch explicitly and register the additional missing estimate if using 8.6. This matters even if all local reviews report success.

| Start | Reachable nodes including start | Missing arithmetic input |
|---|---:|---|
| 8.3 | 14 | 8.3.1 |
| 8.4 | 15 | 8.4.1 and 8.4.3 together |
| 8.5 | 15 | 8.5.2 |
| 8.6 | 1 | Same-weight upper on \(T_9\), outside the table |

## Node checks

* **8 · Conditional.** For integral \(x\to\infty,\ N=2x,\ I=(x/2,x],\ \Pi=x/(2\log x)\), a miss means \(a_n=0\) at every prime index in \(I\), with \(a_n=1_{\mathbb P}(2x-n)\log(2x-n)/S(2x)\). Excluding all infinite sequences of these misses suffices for eventual Goldbach. It does not settle small even numbers. Throughout, \(T_K\) uses the signed factor \(1-a_n\) on squarefree \(3\le\Omega(n)\le K\) with the chosen \(G\). Nonnegativity of \(G\) there gives no sign for \(T_K\).
* **8.1 · Pass.** With all four children, the prime contribution on misses is \(+1\), the balanced debit is \((c-1)\log((1-b)/b)\), and the omitted nonnegative layers cost at most the model tail \(D_K\). These give the stated liminf for fixed parameters. A claim about unweighted counts does not suffice.
* **8.1.1 · Finite interface.** f78 covers the cubic alternating sums on distinct labels with total in \((2b,1]\), automatic eventually for the squarefree application. The single sign is \(-1\), the pair sign is \(-1\) exactly when both reach \(b\), and the higher signs are nonnegative. The marked union costs at most \(e\). Repeated factors and variable powers need separate justification.
* **8.1.2 · Pass.** The full signed comparison precedes truncation in factor count. The radius increment \(0<\delta<10^{-5}\) preserves the level \(e+2\delta<1/2\) with \(e=.4999\), \(U_0=(e-\alpha)/2,\ U_i=(e-r_i)/2,\ \alpha=1/6\). Keep the smooth kernels equal to 1 at zero.
* **8.1.2.1 · Clarification.** Three placements apply per prime of the union of the two divisors. If the final modulus \(h\) includes a separate marker, that prime may also occur in neither divisor. The bound \(\tau(h)^2(1+\omega(h))\le\tau(h)^3\) covers that case, overlap and \(h=1\). The original separate coprime and noncoprime estimates remain necessary.
* **8.1.2.2 · Pass with inherited inputs.** Take \(x\to\infty\) at fixed smoothing and small-prime cutoff, then remove the cutoff and finally smoothing. The \(z=2\) norm applied to differences uses polarization. The fixed-depth derivative control also needs the prior tiny-prime, repeated-factor and high-moment bounds from [jordan-kernel](../round2/jordan-kernel.md). The norm identity alone does not replace them.
* **8.1.3 · Pass.** Ordering the smaller factor once gives the model integral \(\int_b^{1/2}dv/(v(1-v))=\log((1-b)/b)\). The fixed-floor cap \(c=4\) gives debit multiplier 3. No moving-floor uniformity follows.
* **8.1.4 · Pass.** The base starts at \(k=K+1\) with factor \(k-1\). A marked label \(v\ge\alpha>U_i\) drops out of the kernel. The \(k\) choices turn \(1/k!\) into \(1/(k-1)!\), leaving depth \(j\ge K\).
* **8.2 · Certified computation reused.** For \(K=8,b=.45,J=68\) and cubics, the rational margin exceeds .160694745 by [the staged audit](../round2/audit-jordan-staged.md) and check 3. Summing the rounded displayed debits loses precision.
* **8.2.1 · Pass.** Keep \(1\le z\le m\) integral for the weak-derivative identity and the factor \(1/y\) at \(k=1\).
* **8.2.2 · Pass.** The large-label recurrence needs \(l\ge1\), scaling \(1/U\), and a common supremum after adding the nonnegative terms. The small-label coefficients use the inherited kernel formula (7).
* **8.2.3 · Pass.** The all-small case vanishes for \(hU<y\). Otherwise the cost is \(2\sqrt{hB_h(3,3)C_{h-1}}/y\), with \(C_0=9/5\), again using the inherited coefficient identity.
* **8.2.4 · Pass.** From depth 30 inclusive the base and residual multipliers against the respective second moments are \(29/2^{30}\) and \(1/2^{30}\).
* **8.3 · Conditional.** The lower bound from 8.1 and 8.2 exceeds .1606 on every hypothetical sequence of misses. Only the implication using 8.3.1 has been reviewed.
* **8.3.1 · Open.** The required \(\limsup T_8\le.1606\) is along every such sequence with exactly those six layers and weights. A density-one estimate leaves exceptional sequences untreated. This formulation is vacuous if misses are finite.
* **8.4 · Conditional.** The new cap and the genuine seven-layer upper must both hold for their common parameters. The negative .45 trial invalidates only that cost certificate.
* **8.4.1 · Open.** f8open binds the corrected statement. Every \(\epsilon>0\) must work eventually for all integral \(x\), with \(p<q,\ p^{50}\ge x^{21}\) and reflected log mass bounded by \(((12/5)\log(29/21)+\epsilon)S(2x)\Pi\). The \(O(1/x)\) relative Euler correction is harmless. A ratio restriction \((2x)^{.02}\) misses the possible \(x^{.16}\) range. Refutation needs fixed excess infinitely often.
* **8.4.2 · Arithmetic only.** At \(b=.42,J=68\) the two costs bounded by .202641202 and .329491141 leave more than .01598 after \(1.4\log(29/21)\). Here 2.4495 would be the total cap \(c\), giving debit multiplier 1.4495 and a smaller positive margin.
* **8.4.3 · Open.** The matching \(\limsup T_7\le.01598\) is required along every missed sequence. Signed summands prevent discarding layers merely because \(G\ge0\).
* **8.5 · Conditional.** The full integer mass gives \(T_8\le B_{\rm int}-\mathbb EY\) exactly, since omitted \(Ga\) is nonnegative. The missed-sequence lower bound separates the mean from the high threshold by a fixed gap. Chebyshev then gives \(O_{\eta,\epsilon}(L^{-4})\), incompatible with 8.5.2. This sufficient test need not be equivalent in difficulty to 8.3.1.
* **8.5.1 · Pass for the specified law.** Follow [the finite review §4](../scout/review-internal-proof-finite.md) and [the experiment §5](../scout/internal-proof-finite.md). Fix \(0<\eta<1/16,\ W=L^4\). Use eligible \(q=P^-(n)\in[x^\eta,x^{1/3}]\) with \(q\nmid2x\). For each dyad take \(2x/Q<p<4x/Q\), independent uniform intercept modulo \(p\) and uniform slope in \([0,\lceil pL^2W/(SQ)\rceil)\), common within the dyad and independent across dyads. At \(k=[Aq+c]_p\) valid slots carry \(pGa/\Pi\). Others vanish. The retained mean and variance bound refer to this law.
* **8.5.2 · Open.** One fixed positive \(\epsilon\) and that same experiment must give probability at least \(L^{-3}\) for every sufficiently large even number. Existence of a seed or an average over \(x\) falls short.
* **8.6 · Lower bound only.** The reused .095130290 certificate has \(b=.45,J=170,m_0=5\), with 112 quartic and 58 cubic bins. It needs its own missed-sequence \(\limsup T_9\le.095\). The other two choices of \(G\) cannot supply this input.

All old evidence retains its original scope. No new fixed-even arithmetic estimate, parent proof, formal acceptance or publication is claimed.
