# One true extension and the whole small-prime pattern of its partner

**Paper deduction for audit, using the proof-level estimates in [R25a](../../round25/correlation/original-rows.md).** For one prime on the extended side this uses its Hughes v1 input. For two or three factors it additionally uses the project’s [coefficient extraction](../../round24/correlation/shift-two-coefficient.md) and [short first-axis proxy](../../round24/correlation/one-window-tail.md), not a statement quoted as a theorem of Hughes. No assertion is made that both extensions survive to a fixed power.

## 1. Measurements on the original rows

Take the same X, b, z, y, W, \(\pi_b\), L and \(\ell\) as [batch 06, §1](../batch06/common-multiplier.md). Thus \(L=\log X,\ \ell=\log L,\ \log z=L^{1/8},\ \log y=L^{1/4}\), b has all factors in \((z,y]\), \(1<b\le\exp(L^{1/4}\ell^2)\) and \(\pi_b=16^{-\Omega(b)}/(bW)\). Here \(W\sim L^{1/128}\). Write
\[
 a=.265,\quad S=2\prod_{p>2}(1-(p-1)^{-2}),\quad H=SX/L^2,\quad
 \mathcal C=\{X<h\le 2X:P^-(h(h+2))>X^a\}.
\]
Put \(n_1=bh+2,\ n_2=(h+2)b-2,\ Y_k(n)=1_{\{P^-(n)>X^a,\ \Omega(n)=k\}}\) for \(k=1,2,3\), and \(c_1=1,\ c_2=\log(147/53),\ c_3=\int_1^{1/a-2}\frac{\log t}{1+t}\,dt\). For each h use the positive, not necessarily normalized, measure
\[
      \mu_h(G)=\frac{L}{S c_k}\sum_b\pi_b Y_k(n_1) G(h,b).
\]
Let \(3\le v\le L^A\) with A an arbitrary fixed positive constant. Observe
\[
  D_v=\prod_{5\le p\le v,\ p\mid n_2}p,\quad
  \alpha_p(h)=\frac{1_{p\nmid h+1}}{p-2},\qquad Q_v(h)=\prod_{5\le p\le v}(1-\alpha_p(h)).
\]
Products with p as index are over primes. Write \(\mathbb P_h\) for the law of a product of independent p's with inclusion probabilities \(\alpha_p(h)\). Then, uniformly in this range of v,
\[
 \sum_{h\in\mathcal C}\sum_d|\mu_h(1_{D_v=d})-\mathbb P_h(d)|=o(H),\qquad
 \sum_{h\in\mathcal C}\left|\frac{\mu_h(1_{P^-(n_2)>v})}{Q_v(h)}-1\right|=o(H).        \tag{1}
\]
The second conclusion is not obtained by dividing the first error by a shrinking probability. Both statements hold simultaneously on the same real rows, for each k; arbitrary one-bounded tests on h and the whole small-prime pattern are allowed in the first. The uniformity is of the error bound, not a rowwise maximum over v. For h in these rows h is odd and \(h\equiv-1\bmod3\); true \(Y_k(n_1)=1\) forces \(b\equiv1\bmod3\) so \(n_2\) is automatically prime to 6.

## 2. A logarithmic-cost oracle for the heavy population

Use R25a §§2–3 with \(F(r)=16^{-r}\), full interval and \(\nu=\eta=2\). The supporting parameter choices are possible, for instance \(\vartheta=1/3,\ \kappa=1/20\). Retain the nonnegative labeled test \(J\): \(\Lambda(n_1)/L\) if \(k=1\), otherwise the label sum \(\sum_{p t=n_1,\ X^a<p\le P_k}J_k(t)\) of [R24b §2](../../round24/correlation/one-window-two-parities.md) with \(P_2=\sqrt X e^{-\sqrt L}, P_3=X^{.37}\). Its nonnegative proxy \(M\) is respectively the normalized Cramér weight through \(w\asymp L^{C_2}\) divided by L, or the sum with \(U_k(t)=d_k(\log_X t)1_{P^-(t)>w_*}/(L\prod_{p\le w_*}(1-1/p))\) and \(w_*=\exp(\ell^2)\). Choose \(C_2\) as large as needed after all fixed logarithmic budgets below.

Write \(\mu^J,\mu^M\) for \(\mu\) with those tests substituted; subscripts Hvy and Lgt denote the first-heavy-color region and its complement, with the exact same fixed band choices as in R25a. The normalization in all cases includes \(L/(S c_k)\) and \(1/W\). By the real upper sieve and truncation costs of R25a §§2–3,
\[
 \sum_{h\in\mathcal C}\left(\|\mu_h-\mu_h^J\|_1+
       \mu_{h,\rm Lgt}^J(1)+\mu_{h,\rm Lgt}^M(1)\right)
       \ll H(1+\ell)^C/W=o(H/(1+\ell)^T)                                \tag{2}
\]
for each fixed T. Here the first norm sums absolute differences of b weights. Balanced misses cost \(O(H L^{1/8-1/2}(1+\ell)^C/W)\); repeated powers and the log-prime replacement are covered there. The constants and even C may depend on fixed precision. No expansion of a mask is charged to the light population.

For **fixed** D and any bounded-coefficient sum of tests on \((h,b\bmod d)\), \(d\le L^D\), with at most \(L^D\) tests, replace \(\mu^J_{\rm Hvy}\) by \(\mu^M_{\rm Hvy}\) in the sum over h at aggregate cost \(O_N(XL^{-N})\), N arbitrarily large and fixed. To see this, expand each b residue indicator into Dirichlet characters (b is a unit). A character of b equals \(\chi(a')\chi(b/a')\), where \(a'\) is the product chosen by the heavy-color argument. The first factor is a product of one-bounded weights on its K primes. The second, the original h, \(F(\Omega(b))\), the interval cutoff as in R25a and the h-dependent residue test are all available to the unrestricted cofactor coefficient or its Perron integral since \(hb/a'\) determines h. No factor \(d^K\) occurs. Dyadic, character and direct multiplicity losses are fixed powers of L; choose target precision **before** K. This is an application of the heavy proof in R25a, not its final light-inclusive error multiplied by a large number of tests.

## 3. The all-b proxy on prescribed divisibility

Fix \(d\le L^D\) squarefree supported on \([5,v]\). On h rows the condition \(d\mid n_2\) fixes \(b=2/(h+2)\bmod d\). For either proxy \(n_1\) has to be a unit there; if a p dividing d divides \(h+1\), the mandated b therefore gives zero. Otherwise one of the \(p-2\) units permitted by \(n_1\) is prescribed at each p. Uniformly for \(|u_h|\le1\),
\[
 \sum_{h\in\mathcal C}u_h\,\mu_h^M(1_{d\mid n_2})
  =m_k(X)\sum_{h\in\mathcal C}u_h\prod_{p\mid d}\alpha_p(h)+O_N(XL^{-N}),            \tag{3}
\]
with a factor \(m_k(X)=1+o(1)\) **common to d**. For \(k=2,3\) this formula is used after freezing \(d_k(\log_X t)\) to \(d_k(1-\log_Xp)\). The unfrozen proxy is bounded between \((1\pm o(1))\) times that frozen one, pointwise: the arguments differ by \(O((1+\log B_*)/L)\), and the bounded Lipschitz functions are bounded below by a positive constant on the label range (\(1-.37>.530\) for \(k=3\)). Only apply this comparison to positive exact events or the nonnegative width of a sandwich, **not** separately to signed terms.

Here is the distribution check. Fix h and b residue classes modulo d in the summed axes (at most \(d^2\) choices), and expand the proxy small sieve only on primes outside d. In R25a (3) the relevant moduli are then \(q=e\) or \(q=p e\), e squarefree with \((e,d)=1,\ e\le\exp(C_4\ell^3)\), and p the large label. All are coprime to d. The proof applies with these extra restrictions: for a small nonprincipal primitive character modulo f dividing q, the progression condition on b is expanded in characters modulo d, so the character on its largest prime remains nonprincipal and of fixed logarithmic conductor by \((f,d)=1\). Its harmonic Siegel–Walfisz saving absorbs every fixed log loss. The large sieve step, and the error on \(p\mid h\) from passage to primitive characters, are only restricted, with the original norms as upper bounds. The principal b mass in its assigned class is \(W/\varphi(d)+O_N(L^{-N})\) by the same largest-prime argument. The absolute Bonferroni remainder on the other primes is estimated exactly as in R25a §5, with depth \(\lceil C_6\ell\rceil\) large after D and N. Removing factors from its symmetric sum only helps.

The full principal product from the small sieve, including 2 and 3, is S times \(1+o(1)\); at \(p\mid d\) replace the prior factor \(1-1/(p-1)\) by \(1/(p-1)\) or zero. This gives (3), taking the actual truncated product into \(m_k\). For \(k=2,3\) also include in it the exact frozen label sum divided by \(c_k\), tending to one by R25a §5. Thus the finite product and label approximations are **not** errors paid once per d. In what follows, (3) denotes the frozen formula, writing \(\mu^{M_0}\) for that proxy.

## 4. A mask at fixed logarithmic cost

For a set of primes in \([5,v]\), partition it into the blocks
\(v^{2^{-j-1}}<p\le v^{2^{-j}}\), \(j=0,1,\ldots\), ignoring empty blocks. For the counts \(t_j\) of actual divisors of \(n_2\) in these blocks take a fixed integer \(s\ge1\), \(r_j=2s+2j\), and
\[
 U_j=\sum_{i=0}^{r_j}(-1)^i\binom{t_j}{i},\quad
 \Delta_j=\binom{t_j}{r_j},\quad U=\prod_j U_j,\quad
 V=U-\sum_j\Delta_j\prod_{i\ne j}U_i.
\]
Then \(V\le1_{\forall j:\,t_j=0}\le U\). Indeed \(U_j\ge0\), equals one at zero, and is at most \(\Delta_j\) at every positive input. In the divisibility expansion every modulus is at most \(v^{\sum r_j2^{-j}}=v^{4s+4}\); coefficients have magnitude at most one plus the block count. A further mandatory product \(d_0\le v^B\) disjoint from the tested set is allowed by multiplying both sides by \(1_{d_0\mid n_2}\). For fixed A,s,B the costs in §2 are therefore fixed powers of L.

Under the independent law of §1, the block means are bounded by an absolute constant T by Mertens (the endpoints are successive squares and \(\alpha_p\le 1/(p-2)\)). The zero probability in each block is at least \(e^{-3T/2}\), since each probability is at most \(1/3\), and \(\mathbb E\Delta_j\le T^{r_j}/r_j!\). By independence, the width of the expected sandwich is bounded by \(\epsilon_s\) times the true model probability of that exact event, with
\[
 b_j=e^{3T/2}T^{r_j}/r_j!,\qquad
 \epsilon_s=\exp\left(\sum_{j\ge0} b_j\right)\sum_{j\ge0}b_j\ \longrightarrow\ 0 .
\]
This remains true for a mandatory disjoint product, including when its probability is zero.

## 5. From local tests to simultaneous row statements

For the second claim of (1) use all primes, \(d_0=1\), dividing by \(Q_v(h)\). Mertens gives \(Q_v(h)^{-1}\ll1+\log v\ll_A1+\ell\). The mask may be written \(1_{D_v=1}\) on the true test. For the first claim first restrict to patterns \(d_0\le v^B\); demand \(d_0\mid n_2\) and use the blocks on the complement of its prime factors. All resulting exact events are disjoint on each row.

Here are details of the passage through the sandwich, to avoid charging a polynomial loss to a light exceptional set. For either claim, write E for the exact event, \(U_E,V_E\) for its two polynomials including mandatory factors, and \(w_h\) for the deterministic normalization (1 or \(1/Q_v(h)\)). For any subcollection of the indicated (h,E) pairs, compare sums with nonnegative weights \(w_h\). The omitted true and modeled light terms on **exact events** cost \(o(H)\) by (2) and disjointness. For the heavy terms the summed upper comparison is
\[
  \mu_{\rm Hvy}^J(E)
     \ \le\ \mu_{\rm Hvy}^J(U_E)
     \ \simeq\ \mu_{\rm Hvy}^M(U_E)
     \ \le\ \mu^M(E)+\mu^M(U_E-V_E).
\]
Here and in the lower comparison the weights and sums are implicit, and \(\simeq\) costs \(o(H)\) by §2 for this **whole** expression. For the lower comparison, replace U by V at the first two steps and use
\[
  \mu_{\rm Hvy}^M(V_E)
     \ge \mu^M(E)-\mu_{\rm Lgt}^M(E)-\mu^M(U_E-V_E).
\]
Thus only exact events and nonnegative widths remain on full M. Freeze the proxy on those two positive quantities as in §3. For the frozen width use (3) and §4 directly. For the frozen exact event use the two polynomials, (3) and §4 to obtain an error bounded by the same expected width. Therefore the summed error, for any of the indicated subcollections, is \(O(\epsilon_s H)+o_{A,s,B}(H)\): the total weighted model probabilities per row are at most one, \(m_k=1+o(1)\), and \(|\mathcal C|\ll H\). In particular select the subcollections with positive and negative discrepancies separately. Send X to infinity first, then s to infinity. This proves the second claim and the first claim restricted to \(d_0\le v^B\).

Finally \(\mathbb E_h\log d=\sum_{p\le v}\alpha_p(h)\log p\ll\log v\) (sum starts at 5), so the model tail is \(O(1/B)\) uniformly. The total true mass differs from \(|\mathcal C|\) by \(o(H)\) by R25a (1) divided by W. Subtracting the already compared low patterns shows that the actual high patterns have summed mass \(O(H/B)+o_{A,B}(H)\). Send B to infinity. This proves (1).

## 6. What is and is not paid

This includes the case where the test set of patterns is chosen **after** inspecting each h. The second relative assertion further implies, off \(o(H)\) rows, a true one-sided extension and survival of its same-b partner through \((\log X)^A\) in each k. It does not pay for survival through \(X^a\). In fact the short-sieve survival probability is at least of order \(1/\log v\); the expected final scale is of order \(1/L\) on the opposite side. Replacing the former by the latter from this proof alone would lose a factor of order \(L/\ell\) even at the largest fixed logarithmic cutoff. The argument also does not include \(b=1\).
