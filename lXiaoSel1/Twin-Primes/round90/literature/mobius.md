# R90a · Two dilation averages around one projective map

**Use.** This is a transfer lemma for the degree-two discriminant problem of the sieve seat. It is uniform in the middle map and gives power saving for the intersection of any two multiplicatively small-doubling sets of size about \(\sqrt p\), unless the projective map is \(x\mapsto cx\) or \(c/x\). No result on the actual shifted-prime sum follows without checking the reduction to such intersections. This is an application of known growth and flattening inputs, not a priority claim.

## 1. Statement

Let \(D_s x=sx\), \(s\in\mathbb F_p^\times\), p an odd prime, and \(M\in\operatorname{PGL}_2(\mathbb F_p)\). Suppose \(M\{0,\infty\}\ne\{0,\infty\}\). For nonnegative probabilities \(\alpha,\beta\) on \(\mathbb F_p^\times\) with maximum atom \(\le p^{-\eta}\), \(0<\eta<1\) fixed, and arbitrary \(|c_{s,t}|\le\alpha(s)\beta(t)\), one has
\[
 \left|\sum_{s,t} c_{s,t}\!\!\sum_{\substack{x\in\mathbb F_p^\times\\
                            t M(sx)\in\mathbb F_p^\times}}
             f(x)\overline{g(tM(sx))}\right|
 \ll_\eta \frac{\|f\|_1\|g\|_1}{p}
          +p^{-\gamma(\eta)}\|f\|_2\|g\|_2,                            \tag{1}
\]
for some \(\gamma(\eta)>0\), counting norms. For the all-four-entries-nonzero case the same assertion holds for the full projective line including the endpoints. The endpoint qualification is necessary for a map taking one endpoint to another.

For \(Y,Z\subset\mathbb F_p^\times\) of size \(\ge p^\eta\), take \(\alpha,\beta\) uniform on them and use \(f=1_{Y/Y},\ g=1_{ZZ}\) and positive \(c_{s,t}=\alpha(s)\beta(t)\). Each \(y\in Y\) with \(My\in Z\) contributes for **every** pair \((s,t)\): the input is \(x=y/s\) and the output \(t My\). Thus
\[
 |Z\cap MY|\ll_\eta |Y/Y|\,|ZZ|/p
       +p^{-\gamma}\sqrt{|Y/Y|\,|ZZ|}.                                  \tag{2}
\]
Using \( |Y/Y|\le |YY|^2/|Y|\) (Ruzsa triangle: each quotient with a fixed representation gives \(|Y|\) different pairs of products), if both set sizes are between \(p^{1/2-\epsilon},p^{1/2+\epsilon}\) and both product sets have size \(\le p^{1/2+\epsilon}\), the right side is \(O(p^{4\epsilon}+p^{1/2+2\epsilon-\gamma})\), with \(\eta=1/3\) for sufficiently small \(\epsilon\). This gives the requested power saving. In particular a nonidentity map fixing two specified finite nonzero points \(a,b\) with \(a\ne\pm b\) meets the hypothesis: a dilation fixing a is the identity and \(c/x\) would require \(a^2=b^2\).

## 2. Escape of all proper subgroups

Assume all four entries of M are nonzero. For the distribution \(\mu\) of \(D_t M D_s\) under \(\alpha\otimes\beta\), any proper subgroup \(K<\operatorname{PSL}_2(\mathbb F_p)\) and any \(g\in\operatorname{PGL}_2\) satisfy
\[
                          \mu(gK)\le 5p^{-\eta}.                        \tag{3}
\]
If not, the parameter pairs giving the coset include one fixed t with at least six distinct s, and one fixed s with at least six distinct t. In the first fibre, ratios \(g_1^{-1}g_2\in K\) give a subgroup of the dilation torus of order at least six, hence an element of order \(\ge6\) fixing \(0,\infty\). In the second, ratios give an element of order \(\ge6\) in the conjugate torus \(D_s^{-1}M^{-1}\{D_\xi\}MD_s\). Its two fixed points are disjoint from the first pair, by the entry hypothesis. Neither torus claim requires one sampled ratio itself to have large order: use the cyclic group they generate.

Here is the subgroup check. If \(p\mid |K|\), K contains a nonidentity unipotent by Cauchy's theorem, and hence all translations at its fixed point (the ground field is prime). Either K fixes that point or conjugation supplies the analogous group at a second point. Conjugating the pair to \(\infty,0\) gives the two elementary unipotent groups, generating \(\operatorname{PSL}_2\) by row reduction. The common-point alternative contradicts the two disjoint pairs above.

Otherwise work over the algebraic closure. Every nonidentity element has exactly two fixed points since its projective order is prime to p. List the finitely many orbits of points with nontrivial stabilizers and let \(e_i\) be the stabilizer orders. Counting fixed point incidences gives
\[
                \sum_i (1-1/e_i)=2-2/|K|.
\]
There are at most three orbits. With two, both have \(e_i=|K|\); one is impossible here since \(|K|\ge6\). With three ordered \(e_1\le e_2\le e_3\), \(\sum 1/e_i>1\) and \(e_3\ge6\) force \(e_1=e_2=2,\ e_3=|K|/2\). Hence the only points an element of order at least six can fix lie in one orbit of size two. This again contradicts disjointness. This proves (3) without a subgroup classification as an additional input.

## 3. Growth and the action

Use [Tao, 254B Notes 4, Lemma 1](https://terrytao.wordpress.com/2012/01/13/254b-notes-4-the-bourgain-gamburd-expansion-machine/) (weighted BSG for a symmetric finitely supported probability) and [Helfgott, *Growth and generation in SL₂(Z/pZ)*, Annals 167 (2008), p.602, Key Proposition (a), (1.4)](https://annals.math.princeton.edu/wp-content/uploads/annals-v167-n2-p06.pdf#page=2) (uniform tripling growth for a generating subset of size \(<p^{3-\delta}\), here \(\delta=1/4\)). Neither gives (2) without testing the cosets.

Split \(\mu\) by the two square classes of the determinant and treat the complex pushforward of \(c\) on each. A class of mass at most \(p^{-\eta/4}\) has operator norm at most that by the triangle inequality. Otherwise translate the class into \(G=\operatorname{PSL}_2\) on the left by a fixed projective element and divide by its probability mass. We obtain a probability \(\nu\), dominating the absolute value of a complex measure \(\sigma\), with every proper subgroup coset of mass at most \(5p^{-3\eta/4}\le p^{-\eta/2}\) by (3), for p large. This bound persists under inverses (cosets of conjugate subgroups) and convolution on either side by a probability.

Write \(\nu_j=(\nu^**\nu)^{*2^j}\), with star on one measure denoting reflected conjugate and convolution powers otherwise. For fixed sufficiently small \(\epsilon_0>0\) depending on \(\eta\), while \(\|\nu_j\|_2^2>p^{-5/2}\) we have
\(\|\nu_{j+1}\|_2\le p^{-\epsilon_0}\|\nu_j\|_2\).
Indeed failure gives, by weighted BSG with \(K_0=p^{\epsilon_0}\), an approximate group A in G and a translate with
\[
 |A|\ll K_0^{O(1)} p^{5/2},\quad |A^3|\ll K_0^{O(1)}|A|,\quad
 \nu_j(xA)\gg K_0^{-O(1)}.
\]
Coset escape forces A to generate G; the singleton bound also gives \(|A|\gg p^{\eta/2}K_0^{-O(1)}\). Its **full inverse image** in \(\operatorname{SL}_2\) contains the centre, so generates, and has the same tripling ratio. For \(\epsilon_0\) sufficiently small its size is between \(p^{\eta/3}\) and \(p^{11/4}\), contradicting the indicated Helfgott bound. This proves flattening to squared norm \(p^{-5/2}\) after a bounded number of steps.

On the mean-zero functions of \(\mathbb P^1(\mathbb F_p)\) the permutation representation \(\rho\) of G is irreducible of dimension p: transitivity and the translations fixing infinity give double transitivity, so the commuting algebra on all functions has dimension two (diagonal and off-diagonal). For any measure \(\xi\) on G, Schur orthogonality gives \(\|\rho(\xi)\|_{\rm op}\le (|G|/p)^{1/2}\|\xi\|_2\). Since \(|(\sigma^**\sigma)^{*2^j}|\le\nu_j\), this gives
\[
               \|\rho(\sigma)\|_{\rm op}^{2^{j+1}}\ll p^{-1/4}
\]
at the bounded stopping index. Undo left translation, restore the two masses and add the constant component, bounded by \(\|f\|_1\|g\|_1/(p+1)\). This proves (1) in this case.

## 4. One zero entry

A nonsingular projective matrix having two zero entries is excluded by the hypothesis. With exactly one, invert the input and/or the output coordinate using \(x\mapsto1/x\) to move that zero to the bottom left. These permutations preserve the two norms on the nonzero domain, and replace s and/or t by their inverses, preserving the probability conditions. We are left with \(x\mapsto a x+b,\ ab\ne0\). Extend f,g by zero to the additive field. For the affine map \(x\mapsto t(asx+b)\), any specified slope has mass at most \(p^{-\eta}\). For a specified \(x\mapsto y\), if \(y\ne0\) there is at most one t per s; if \(y=0\) there is at most one s. Thus both nonconcentration hypotheses in [R87d §1, Lemma A](../../round87/lead/affine.md) hold. On the mean-zero functions the permutation representation is, under additive Fourier transform, the nonzero-frequency affine representation used there (or its dual, with the same bound). This proves (1) after adding the constant component.

**Sanity boundaries.** One must exclude \(M(x)=cx,c/x\), since a subgroup or its reciprocal would give exact overlap for an appropriate coset. In §4 the projective mean-zero bound without endpoint removal would be false: for a map fixing infinity, the infinity atom minus its mean is fixed. Neither a varying M chosen separately for each tested x, nor estimates for arbitrary sets without the expansion cost in (2), are asserted.
