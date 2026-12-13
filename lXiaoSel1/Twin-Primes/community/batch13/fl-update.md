# FL update: absolute errors by polylogarithmic multiplier

**Local paper consequence, dependent on the modified-operator argument in R49.** Not a quotation of the scope of Hughes's stated theorem. This note supersedes the open classification of [FL](macro-flip.md) if the R49 extension and this parameter check are accepted. No assertion about a gap of two at the *same* input. The original text and finite tests are retained to show what changed.

## 1. Full bands rather than sparse normalization

Keep FL's \(\theta=.01\), two signs, \(L=\log X,\ Y_i=L^{m16^{i-1}}\) and the same uniform e,q. Let \(x=X\prod_{i\le m}Y_i,\ \mathcal L=\log x=L+O_m(\log L)\). Then, for each sufficiently large fixed m and either sign v,
\[
          {\bf E}_{e}|F_v(e)-D|=o_m(1),\qquad
          D=3\prod_{\ell>3,\ \ell\text{ prime}}(1-(\ell-1)^{-2}).        \tag{A}
\]
Here and throughout the subscript on o allows the threshold to depend on m; the limit inside is \(X\to\infty\).

Use the [Hughes v1 §2](https://arxiv.org/html/2612.15815v1#S2) **full** bands \((Y_i,Y_i^2]\), \(c=2,\ K=m,\ \vartheta=.002,\ \kappa=.001\), with start \(w_1=m\log L\) and \(\mathfrak f=e^{w_1}\). For fixed m and large X, \((m/2)\log\mathcal L\le w_1\le\mathcal L^\kappa\), even \(2\cdot16^{m-1}w_1\le\mathcal L^\vartheta\), and all m bands exist. The harmonic masses \(V_i\asymp 1\) are not those of FL's shorter cells. All restrictions to those cells and prime classes are imposed on the **active** products by the weight below.

Claim that for \(A=50\), some fixed \(B>0\), \(w=\mathcal L^B,\ \nu=\pm2\), the conclusion
\[
 \sum_{x<ah-\nu\le2x,\ a\in\mathcal A}
 \xi(a)\gamma(h)\,(\Lambda-\Lambda_w)(ah-\nu)
        \ll_m x\mathcal L^{-A},                                    \tag{B}
\]
holds on all full-band products \(\mathcal A\) with one prime per band and any separate complex 1-bounded \(\xi(a),\gamma(h)\), including a **nonmultiplicative** weight of a. Here \(\Lambda_w(N)=1_{P^-(N)>w}\prod_{\ell\le w}(1-1/\ell)^{-1}\). We indicate all changes from [§3](https://arxiv.org/html/2612.15815v1#S3) and [§8](https://arxiv.org/html/2612.15815v1#S8) of that argument; the result here uses only the original full-band inputs with the two alterations below, not the sparse exponent or bandwidth assumptions of R47.

* **Tensor contraction.** Use [R49 tensor-rows §§1–2](../../round49/repository/tensor-rows.md), its edge modification (2) and its major-arc averaging, on the full bands. In more detail, §3 Type I takes 1-bounded separate sequences (also after Perron and character twists). The centered Type II square at (8.1) carries \(\xi(a)\overline{\xi(b)}\). The changes at nonempty register support have absolute Schur bounds. For the empty change the *ordered* operator of §6 Lemma 26 keeping each first J-tuple is flanked by diagonal contractions on the products of the last entries. The estimate there bounds that ordered operator before compressing. All compatible orderings of a joined pair have the same unmatched products, so compression gives the required edge multiplier, with the same factorial ratio. This also holds in the transport of rooted path moments since the added weights depend only on the lists, not on the root or its slope. At (8.3) drop the multiplicative phase and place the conjugated coefficient on the edge inside the conjugated slot of the inner product. Harmonic normalization and shared-list collision discards are unchanged. For (8.15), freeze the product b' of the other \(m-1\) primes and take the first-band coefficients \(\overline{\xi(pb')}P/p\) on each \([P,2P)\). They are 1-bounded in Lemma 34. Minkowski averages the resulting norm bounds with absolute weights \(1/(b'\prod_{i>1}V_i)\) of total mass one; one never takes the union of the exceptional frequency sets over b'. These arguments use (U1)–(U5) of the original proof and do not use its later choices of exponents from R47.
* **The start need not cost \(20m\).** Choose the constants \(B,C,D_*,E_*,A_0,A_\dagger,A_s,A'\) independent of m in the order of [Remark 39](https://arxiv.org/html/2612.15815v1#S11) and the end of §8: \(E_*>2D_*+2C+8,\ A_0>E_*+1\), etc. Take m large **after** these choices. As in §8 let \(J=\lfloor\mathcal L^\kappa\rfloor,\ R=\lceil\mathcal L^{\vartheta+2\kappa}\rceil\). In [Theorem 24 (4.5)](https://arxiv.org/html/2612.15815v1#S4), the parameter controlling R is independent of the bound \(C\) on the bilinear coefficients. Take it to be \(C_{\rm path}=.0041\), not the convenient 1 used immediately after (8.7). Then \(R\le\mathcal L^{C_{\rm path}}\) for all large X. With \(C_\flat=m/2\) and \(m\ge(2E_*+2)/\kappa\), all of
\[
  C_\flat\ge 4C_{\rm path}m+1,\qquad
  C_\flat\ge30\kappa m+1,\qquad
  C_\flat\ge20(C_{\rm path}m+3A_0+E_*+2)
\]
hold for m sufficiently large, since \(20C_{\rm path}=.082<.5\). In particular \(R(J+1)^{-m}\le\mathcal L^{-2E_*-1}\) and
\(\mathcal L^{C_{\rm path}m+3A_0+1}\mathfrak f^{-1/20}\le\mathcal L^{-E_*-1}\).
The changed-register count in §7 has \((mR)^m\le m^m\mathcal L^{C_{\rm path}m}\), with \(m^m\) constant. The full bound (4.5) therefore gives at most \(\mathcal L^{-E_*}\) on the \(2R\)-th root. The remaining lower bounds on \(C_\flat\) in Remark 39 are fixed independently of m. This is the only adjustment to that parameter list: the \(20m\) sufficient condition as printed would *not* be available. The proof does not change \(C\) in Theorem 28, shrink the original moment order or assume estimates uniform in growing m.

These give (B) by the same Vaughan reduction for the second estimate of (2.2), with \(\mathfrak a=1\).

## 2. Read out the actual statistic

In (B) take \(\gamma\) the fixed q-cell indicator in FL for v. Let \(\xi\) vanish off the FL products and be the conjugate unit phase of the row sum for each retained e (zero on zero sums). Thus (B) bounds a sum of **absolute values**, with no loss from separately summing over m-tuples. The shifted lower boundary costs \(O(\mathcal L)\) in total by uniqueness of the factorization into the prescribed cells, and the upper bound follows from \((1+.01/m)^m1.1<2\). Proper powers cost \(O(\sqrt x\,\mathcal L^2)\). By fixed-modulus prime counting the number of tuples is
\[
            \asymp_m \frac{x}{L(\log L)^m}.
\]
Consequently the average absolute discrepancy of the row averages with log prime weights is \(O_m(L^{1-A}(\log L)^m)+o_m(1)\), tending to zero. For the model use the uniform q-cell calculation of [FL §2](macro-flip.md) with \(w=\mathcal L^B\): choose \(m>B+1\); no factor of e is \(\le w\). The ratio \(\log(eq-2v)/L=1+O_m(\log L/L)\) is uniform, so (A) follows by positivity. In particular \(\Pr_e(\min_v F_v(e)\ge\theta)=1-o_m(1)\) by Markov and \(D\ge9/4\). A flip requires that e not qualify for both signs; hence the actual inner limit of \(\Phi_{m,X}\) is zero for every sufficiently large fixed m. This is stronger than either FL threshold.

This deduction establishes only a **one-partner average for each sign**, with generally different q's. Each fixed sign gives the legal residue class of the corresponding q. We do not compare the two shifts at a common input. The binary stress test of FL §4 must fail the new arbitrary-product test; it does not obstruct this argument. The extension of Hughes's estimate is a project paper derivation awaiting independent verification, not an assertion of outside acceptance.
