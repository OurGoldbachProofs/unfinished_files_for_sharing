# R49 · Arbitrary product weights and absolute rows with two long prime factors

**Scope.** Paper derivation via the proof of [Hughes v1, arXiv:2612.15815](https://arxiv.org/html/2612.15815v1), **not** a quotation of its theorem for arbitrary product weights, nor a claim about any Lean development. Use [R47 sparse-operator](../../round47/lead/sparse-operator.md) and [R47 thin-transfer](../../round47/correlation/thin-transfer.md). No long path extension of R48, no spectral sieve beyond half level and no ANOVA are needed here. We establish a row estimate, not a conclusion about prime pairs at one input.

## 1. Weight on the entire product

Retain exactly the hypotheses and parameters of R47 thin-transfer §1, in particular
\(K>10000\) fixed, \(L=\log x\), \(J=\lfloor L^{.32}\rfloor,\ R=\lceil L^{.47}\rceil,\ V_i\ge L^{-.005}\), \(\nu=\pm2\), \(A_*=.06K+60\), \(w=L^{B_0}\) sufficiently large after K, \(\mathcal A=\{\prod_i p_i:p_i\in\mathcal P_i\}\). Every product has a unique tuple of prime factors because the bands are disjoint. For **arbitrary** independent 1-bounded functions \(\xi:\mathcal A\to\mathbb C,\ \gamma:\mathbb N\to\mathbb C\),
\[
 \sum_{\substack{a\in\mathcal A,\ h\ge1\\x<ah-\nu\le2x}}
 \xi(a)\gamma(h)(\Lambda-\Lambda_w)(ah-\nu)
         \ll_K x L^{-A_*},\qquad
 \Lambda_w(n)=\prod_{\ell\le w}(1-1/\ell)^{-1}1_{P^-(n)>w},             \tag{1}
\]
where products over \(\ell\) here and below are over primes. In particular the sum of the **absolute row discrepancies** (absolute value outside each h-sum, sum over a) has the same bound for any common choice of \(\gamma\). One must not choose an arbitrary different \(\gamma\) for each a.

Here and in the next section all locators using line numbers refer to text extraction of Hughes v1, with equation numbers for reference. Type I is unchanged: [§3, (3.1), Lemmas 21–22](https://arxiv.org/html/2612.15815v1#S3), lines 493–522, use the 1-bounded sequences indexed by a and h, including twists on them, not a factorization of \(\xi\) into prime weights. The rough Vaughan decomposition, Perron and the Cauchy step of R47 are unchanged. In [§8, (8.1)](https://arxiv.org/html/2612.15815v1#S8), lines 810–825, the discarded non-coprime pairs are estimated absolutely. In place of the randomization at lines 826–827 and the endpoint phase in (8.3), we use the following tensor multiplier on the **edge itself**.

## 2. Proof of the altered Type II estimate

### 2.1. Ordered lists inside each fixed shared block

Use [§4, (4.1)–(4.4)](https://arxiv.org/html/2612.15815v1#S4), [§5, (5.2)–(5.6)](https://arxiv.org/html/2612.15815v1#S5). For joined states \((z,G),(z',G')\), every band i has exactly J shared entries; \(b_i\) is the unique member of \(G_i\setminus G'_i\), \(a_i\) that of \(G'_i\setminus G_i\). Write \(D=\prod (G\cap G')\), \(b=\prod b_i\), \(a=\prod a_i\). Multiply the model edge (4.4), row \((z,G)\), column \((z',G')\), by
\[
                         c(G,G')=\xi(b)\overline{\xi(a)}.             \tag{2}
\]
The choice of conjugation is for the inner product linear in its **first** argument below. This does not depend on the projective random variables or the slope. The block in Lemma 25 and each term in (5.5) are multiplied by this same scalar; the line-register identities and the change of at most K registers are unaffected. Both Schur estimates for nonempty changes in [§7, (7.2)](https://arxiv.org/html/2612.15815v1#S7) are estimates of absolute sums, so both parts of the kernel separately obey the R47 prices.

For the part with both changing sets empty the norm estimate is not an absolute sum; the following detail is essential. In [§6, Lemma 26](https://arxiv.org/html/2612.15815v1#S6), lines 687–693, restrict first to a fixed excitation set E. The registers there are unchanged. The scalar on the remaining states equals the compression avoiding E of the scalar on all lists. On **ordered** lists the operator \(\mathsf T\) keeps the first J entries of every list in their specified order, and replaces its last member in **every band**. It requires \(a_i\ne b_i\). The simultaneous last entries of the row are exactly \((b_i)\), of the column \((a_i)\). Let \(\mathsf D_\xi\) be diagonal, valued at \(\xi(\prod_i \text{last entry}_i)\), a contraction. The altered ordered operator is
\[
                    \mathsf D_\xi\,\mathsf T\,\mathsf D_\xi^* .
\]
The norm of \(\mathsf T\) itself is controlled by the proof of Lemma 26: it is block diagonal in the first J entries, the enlarged blocks use (6.1) and the Fourier estimate, and the coincidences are removed by the Schur estimate, as in R47 sparse-operator §2. This is **before** pulling back to unordered lists. In that pullback the isometry U gives weight \(((J+1)!)^{-K/2}\) to each ordering. Every joined pair has exactly \((J!)^K\) compatible ordered pairs, all giving (2); hence the factor is \((J+1)^{-K}\) as required. A non-joined pair never occurs. Thus the new unordered operator is the compression by U of the displayed contraction, with the same norm bound. We did not assume that the last entry can be determined from a single unordered list, or that (2) is a diagonal conjugation on unordered states.

Consequently (5.4) is available with the same constants for this modified operator, also with **the same list on both ends**. As in R47, the diagonal root moments summed over G are at most \(L^{-2R E_*}\) with \(E_*=.12K+150\).

### 2.2. Transport back to arithmetic

Multiply both terms of \(\mathcal K\) of §8 (lines 848–851) by (2), and keep the same good-state tests. The map in Lemma 31(v) preserves these factors since it preserves the lists. Every path in (8.8) and (8.9) simply acquires their product with adjoints on the transposed steps. These factors are independent of the real coordinates and of the arithmetic root. Absolute path costs only decrease, including in (8.7); no positivity of individual paths was used. The positive moment matrix is still \((\mathcal A_{\rm good}\mathcal A_{\rm good}^*)^R\). Use the endpoint
\[
                  f(P,G)=\alpha_{P_1/\prod G}\overline{\beta_{P_2}}
\]
instead of (8.3); here \(\alpha,\beta\) are the bilinear coefficients. Bound (8.4) is unchanged. On \(P=(Dbm,s)^t,\ Q=(Dar,k)^t\),
\[
 f(P,G)\,\overline{c(G,G') f(Q,G')}
    =\xi(a)\overline{\xi(b)}\alpha_m\overline{\alpha_r}\beta_k\overline{\beta_s}.
\]
The bare kernels are real by symmetry of the major arcs and the real cutoffs (or conjugate the bare arithmetic kernel and its real-root counterpart in the pairing convention). In the localized estimate (8.11) and the recovery after (8.12), the ordered harmonic draws of J shared primes in each band leave **exactly** this desired weight on the two active products, independently of D. Collision probabilities and the \(V^{-2}\) normalization remain as in R47. Thus (8.1) minus its major term has the identical estimate. This argument does not need any factorization involving \(\xi(Da)\) or \(\xi(Db)\), which need not even be defined.

### 2.3. Major arcs: a convex average, not a common exceptional set

At lines 944–959 of §8 the polynomial \(B_\lambda\) is still \(O(1)\) by the harmonic normalization. Write \(b=pB\) where p is in the first band. In the Mellin formula of line 958 replace the product there by the following expression (\(v=t+u\)):
\[
 \sum_B \frac{\chi_b(B)B^{iv}}{B\prod_{i>1}V_i}
 \left(\frac1{V_1}\sum_{p\in\mathcal P_1}
       \frac{\overline{\xi(pB)}\chi_b(p)p^{iv}}p\right).
\]
The other product B ranges over all choices in bands \(2,\ldots,K\); the absolute outer weights sum to 1. Apply Minkowski in (8.15) first for the Mellin integral, then for this **normalized average**, since the outer phases have modulus 1 on t. For each **fixed** B the dyadic prime polynomial in [Lemma 34](https://arxiv.org/html/2612.15815v1#S9) now has coefficients \(\overline{\xi(pB)}P/p\) for \(P\le p<2P\), still 1-bounded. Its exceptional intervals may depend on B; one proves the mean-square bound separately before averaging, without taking their union. The other factor in (8.13) is identical with conjugations changed. The only extraction loss besides the Mellin kernel and dyadic split is \(V_1^{-1}\le L^{.005}\), as before. This proves (8.15) at arbitrary fixed precision by the same Lemmas 30 and 34. All exponent margins in R47 thin-transfer are preserved, proving (1).

## 3. Consequence for almost every actual short product

Fix any \(\beta>0\), integer \(K>10000\) with \(\beta\le .02K\), and \(\alpha=.0005\). Let \(Z\to\infty\) and define \(X,Y_i,A_0'\) by
\[
 x=Z(1+(\log Z)^{-\beta}/3)=X A_0',\quad
 A_0'=\prod_{i=1}^K Y_i,\qquad Y_i=\exp(16^{i-1}(\log X)^\alpha).
\]
This equation is strictly increasing in X, with \(\log X\sim L=\log x\). Fix \(W=\prod_{\ell\le R_0}\ell\) with \(R_0\ge5\) fixed and put
\[
 S_W=\frac W{\varphi(W)}\prod_{\ell>R_0}\left(1-\frac1{(\ell-1)^2}\right).
\]
Let \(\mathcal A\) be all products A of one prime in each \((Y_i,2Y_i]\), each restricted to a fixed class \(+1\) or \(-1\bmod W\), so \(A\equiv\epsilon=\pm1\pmod W\). All are distinct and squarefree. The band hypotheses of §1 hold with \(w_i=\log Y_i\) and the prescribed sparse subsets of \((e^{w_i},e^{2w_i}]\). In fact \(V_i\asymp_{K,W}L^{-\alpha}\) and
\[
                       |\mathcal A|\asymp_{K,W} A_0' L^{-\alpha K}.
\]
Set \(\Delta=(\log X)^{-\beta}/100\) and group A by
\(A/A_0'\in(c,c(1+\Delta)]\), with \(c=(1+\Delta)^j,\ j\ge0\) integral. There are \(O_K(L^\beta)\) such groups, \(1\le c\le 2^K\) on the nonempty ones.

Take any fixed \(u\in(0,1/2)\), and let \(p,q\) be independent uniform primes in the cells
\[
 (X^u,(1+\Delta)X^u],\qquad (X^{1-u}/c,(1+\Delta)X^{1-u}/c],
 \qquad p\equiv s,\ q\equiv t\bmod W,\quad s,t\in\{+1,-1\}.
\]
For all but \(o(|\mathcal A|)\) products A, **simultaneously** for all four choices of \(s,t\),
\[
 \frac{\log X}{S_W}\Pr_{p,q}\big(Apq-2\epsilon st\ {\rm prime}\big)
                                =1+o(1).                              \tag{3}
\]
Here c is the group of A. The left-hand logarithm may also be the log of the product of the two lower endpoints, which is \(\log X+O_K(1)\). All products \(Apq\) and their shifts by \(\pm2\) are in \(I=(Z,Z(1+(\log Z)^{-\beta}))\) for large Z. Indeed \(x<Apq\le x(1+\Delta)^3\). Constants may depend on any fixed parameters and need not be uniform in K, u, W or \(\beta\).

To prove (3), for fixed \(s,t,c\) set \(\nu=2\epsilon st\), \(\gamma(h)\) the indicator of \(h=pq\) in the two chosen cells. Both cells are disjoint from each other and from the short bands, so the products have no representation multiplicity. In (1) take \(\xi\) equal to zero off this group and to the conjugate phase of the h-sum on it, obtaining the sum over A of **absolute values**. Sum over the groups. Changing the shifted lower endpoint costs \(O(L)\) over the entire family since just \(O(1)\) integers can be lost and every product is recovered uniquely. Removing proper prime powers costs \(O(\sqrt x L^2)\). Each row has
\(\asymp_{K,u,W} X L^{-2-2\beta}\) possible \((p,q)\)'s by fixed-modulus prime counting at both endpoints. Thus the total error in the mean of the absolute normalized row discrepancies between the prime log weights and the model is
\[
             O(L^{2+3\beta+\alpha K-A_*})+o(1).
\]
With the plain (1) this exponent at \(\beta=.02K\) would be \(-58+\alpha K\), not negative for every K. Here we **retain the V gain** of R47 thin-transfer §4: in line 810 the exact inequality is \(|T_Y|^2\ll(x/Y)V^2 Q_Y^\xi\), with \(V=\prod_i V_i\). The two altered weighted steps in §2 above had no additional cost. All Type I exponents can be increased externally by \(.005K+2\), so (1) holds with \(x V L^{-A_*}\) instead. Since \(V\asymp L^{-\alpha K}\), the resulting exponent is \(2+3\beta-A_*\le-58\). This is the only group loss, and is independent of the number of possible vectors of individual short cells.

For the model, fix A and p. Modulo W the shifted product is \(-\epsilon st\), so all W primes are avoided. For each \(R_0<\ell\le w\), neither \(A\) nor p is divisible by \(\ell\); excluding the shift costs one reduced q class. Every combination has one simultaneous reduced class when combined with \(q\equiv t\bmod W\). Use Bonferroni bounds at two adjacent orders around \(100\log L\) for the primes outside W. All moduli are \(W w^{O(\log L)}=X^{o(1)}\), so prime Bombieri–Vinogradov at both ends of the q interval compares each truncated sum with the corresponding main term with arbitrarily small log-power error after normalization: each modulus occurs once, the maximum over classes is permitted, and q has fixed positive power scale. The discrepancy between the two model truncations is bounded by the factorial tail with first moment \(\sum_{R_0<\ell\le w}1/(\ell-1)=O(\log\log L)\), negligible even after the model multiplier \(O(\log w)\). The conditional mean is consequently
\[
 \frac W{\varphi(W)}
 \prod_{R_0<\ell\le w}\frac{1-1/(\ell-1)}{1-1/\ell}
                         +o(1)=S_W+o(1)
\]
uniformly in A,p. Since the true logarithm is \((1+o(1))\log X\) uniformly, the normalized row errors in (3) have mean absolute value \(o(1)\). Markov with a vanishing tolerance and a finite union prove (3). We did not apply the absolute-row test with a nonseparable weight in A and h: one fixed h-set is used per c.

As a separate, simpler variant, omit p, take the cell for q at lower endpoint \(X/c\), and set \(\nu=2\epsilon t\). The proof is identical, the exponent \(2+3\beta-A_*\) improving to \(1+2\beta-A_*\). Almost every A itself has both signs with an asymptotic count of true prime partners **in the two distinct legal q classes**. This variant has only a subpower multiplier A. To make a multiplier of true power size using (3) requires a further independent rectangle bound and combinatorial argument. Neither statement tests two primes at the same input.

## 4. No prescribed classes: full Hardy–Littlewood row asymptotic on every log-short subinterval

Here remove **all** congruence restrictions on the K short primes and on q. Retain the same X, Z, \(Y_i,\alpha,K,\beta\) of §3. Allowing all the primes of \((Y_i,2Y_i]\) still meets the hypotheses of (1); denote this new product family by \(\mathcal A_{\rm all}\). Define
\[
 \mathfrak S(A)=2\prod_{\ell>2}\left(1-\frac1{(\ell-1)^2}\right)
                         \prod_{\ell\mid A}\frac{\ell-1}{\ell-2}.
\]
For all but \(o(|\mathcal A_{\rm all}|)\) of the **individual products** A, the following holds **simultaneously** for both \(h=\pm2\) and all real intervals \((U,V]\subset(Z,2Z]\) with \(V-U\ge Z(\log Z)^{-\beta}\):
\[
 \#\{q\ {\rm prime}: U<Aq\le V,\ Aq+h\ {\rm prime}\}
   = (1+o(1))\mathfrak S(A)\int_{U/A}^{V/A}
                      \frac{dt}{\log t\ \log(At+h)} .                 \tag{4}
\]
Requiring \(Aq+h\in(U,V]\) as well changes only \(O(1)\) terms. This is the singular product for \(q,Aq+h\): the local root count is one at 2 and at primes dividing A, two at every other prime. No statement is made for arbitrary A outside the product family or for all A inside it.

**Endpoints.** Put \(L_0=\log Z,\ X_0=Z/A_0'\asymp X,\ Q_0=3X_0\) and \(\gamma(q)=1_{q\le Q_0,\ q\ {\rm prime}}\). For \(z\in[Z,2Z]\) estimate the sum with \(z<Aq+h\) and this common cutoff. Split it exactly into the \(K+3\) intervals
\((x_j,2x_j]\), \(x_j=2^j z,\ 0\le j\le K+2\): the largest possible \(Aq+h\) is at most \(3\cdot2^K Z+2\). The sizes \(x_j\asymp_K Z\) give the same band hypotheses with the *unchanged* prime sets, and all constants below are uniform in this range. Use (1) with shift \(\nu=-h\) and with the phase selected **afresh at each endpoint and each j**, uniformly in its choice. Thus the total absolute error over A for this endpoint is \(O_K(ZL_0^{-A_*})\). As before, proper powers cost \(O_K(\sqrt Z L_0^2)\), since the factor q is on a separate fixed power scale for any nonempty summand, so each product is recovered uniquely.

For each individual A and j the sieve-model sum over q is
\[
 \mathfrak S(A)\!
 \int_{\{t\le Q_0:\ x_j<At+h\le2x_j\}}\frac{dt}{\log t}
                  +O_{K,B}(X_0L_0^{-B})                              \tag{5}
\]
for any prescribed fixed B, choosing \(B_0\) in (1) sufficiently large after B. Indeed every nonempty integration interval lies at scale \(X_0\) up to constants depending on K; use the maximum-over-classes prime BV estimate at both endpoints and the same Bonferroni orders as in §3. This gives an **absolute** error, also for an empty or very short intersection. The prime 2 is avoided, giving factor 2, and for every other prime \(\ell\le(\log x_j)^{B_0}\) one unit class is forbidden; all primes dividing A exceed this cutoff. Extending the product costs \(O((\log x_j)^{-B_0})\) and inserting the A-correction costs \(O_K(1/Y_1)\), sufficient for (5). The individual model cutoffs may vary with j. The **integrals** share the same singular factor and telescope after summation and subtraction at the two endpoints. Since \(2Z/A<Q_0\), the upper cutoff never removes anything in the final interval. Moving an endpoint between \(Aq+h\) and \(Aq\) costs \(O(L_0)\) in the weighted count and \(O(1)\) in the main term per A. Write
\[
 D_A(z,h)=
 \sum_{q\le Q_0,\ q\ {\rm prime}}1_{Aq>z}1_{\mathbb P}(Aq+h)\log(Aq+h)
                 -\mathfrak S(A)\int_{z/A}^{Q_0}\frac{dt}{\log t}.
\]
Dividing the total absolute error by
\(|\mathcal A_{\rm all}|\asymp_K A_0' L_0^{-\alpha K}\)
gives \(\mathbb E_A |D_A(z,h)|\ll_K X_0 L_0^{-A_*+\alpha K}\), taking \(B>A_*+2\). This uses only the **plain** (1).

**Uniformity in the interval.** Take an equally spaced grid of \(\lceil L_0^{\beta+2}\rceil\) subdivisions in \([Z,2Z]\), including both endpoints. The expected maximum error over this grid and both shifts, divided by \(X_0 L_0^{-\beta-1}\), is at most
\[
                     O_K(L_0^{-A_*+\alpha K+2\beta+3})=o(1).
\]
Between adjacent grid points the two tails in \(D_A\) are nonincreasing, and the integral changes by \(O_K(X_0L_0^{-\beta-3})\). Hence the same vanishing upper bound in normalized mean holds for the supremum, up to this mesh error. Markov gives one common exceptional subset of density tending to zero. Off it, subtract the tails at U and V; the weighted main term has size \(\gg_K X_0 L_0^{-\beta-1}\). Finally \(\log(Aq+h)=L_0+O(1)\) throughout the counting interval, so the unweighted formula is (4). In particular both signs have many partners but need not, and for large A cannot, have the same partner (the three integers \(Aq-2,Aq,Aq+2\) cover the classes modulo 3 and \(3\nmid Aq\)).
