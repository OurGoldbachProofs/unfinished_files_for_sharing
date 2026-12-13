# A prime shift seen from a prescribed record

**Result.** For all but fewer than \(X/(\log X)^A\) integer records, with any fixed A and X sufficiently large, a two-list law is available even after prescribing the value of one additional record, **simultaneously for its possible labels**. It has a different mixing measure than in [batch 21](../batch21/moving-prime.md). We do not know the number of twin primes among the prescribed records, or even whether the good records always include a twin pair. We state separately the version on a nonvacuous sifted population.

## 1. Set-up and main statement

Fix \(u>0\), \(0<\xi<3/8\). Put \(L=\log X,\ P=u L\log L,\ {\cal P}=\{p\text{ prime}:P<p\le2P\},\ T=PX\); let \(X\to\infty\) through integers and \(X^{5/8+\xi}\le H\le X\). Use integer n satisfying
\[
          T<n\le5T,\qquad \ell\nmid n(n+2)\quad
                     \text{for every prime }\ell\le2P.                 \tag{1}
\]
In particular any true pair \(n,n+2\) in this range passes. For every \(p_0\in{\cal P}\) with
\[
                       p_0X+4H<n\le 2p_0X+2H                         \tag{2}
\]
take a uniform **prime** \(r\in(H,2H]\) with \(2r\equiv n\bmod p_0\); write q for the resulting odd integer \((n-2r)/p_0\in(X,2X]\). Define the counts **excluding** \(p_0\):
\[
             Z_i^*=\sum_{p\in{\cal P}\setminus\{p_0\}}
                     1_{\mathbb P}(pq+2r+2i),\qquad i=0,1.
\]
At each odd prime \(\ell\), put \(g=\ell/(\ell-1), s=1-1/(\ell-1)^2\), with subscripts suppressed. Draw independent local pairs across primes using this table:
\[
\begin{array}{c|ccc}
 (D_0,D_1)_\ell &(g,g)&(s,g)&(s,s)\\ \hline
 \text{probability}&1/(\ell-1)&1/(\ell-1)&1-2/(\ell-1).
\end{array}                                                           \tag{3}
\]
Let \(\Lambda_i^*=2u\prod_{\ell>2} D_{i,\ell}\). The law \(\Pi^*\) draws two independent Poisson counts **given this pair of means**, then averages over the table. The prime 3 has no third outcome and can be handled separately from [LP](finite-interfaces.md). 

For every fixed \(A>0\), the following holds outside a set of \(O_{u,\xi,A}(X L^{-A})\) integers n, allowed to depend on H, X. Uniformly for all remaining n satisfying (1) and every \(p_0\) as in (2),
\[
              d_{\rm TV}(\mathcal L_r(Z_0^*,Z_1^*),\Pi^*)=o(1).        \tag{4}
\]
The same holds for every fixed mixed factorial moment, against the corresponding moment of the model. The quantifier on the exceptional set does **not** assert a single set for every H. We can make its size \(o(X L^{-A})\) by using \(A+1\).

No assumption on the number of true pairs is needed. For example any fixed positive-length interval inside \((T,4T)\) in units of T contains
\[
   (1+o(1))\,\frac{\text{length}}2
                       \prod_{2<\ell\le2P}(1-2/\ell)
                   \asymp \frac{T}{(\log L)^2}
\]
admissible n. Indeed use adjacent Bonferroni orders near \(\log L\); the error in the independent model is smaller than every inverse power of L since \(\sum_{\ell\le2P}1/\ell=O(\log\log L)\). The CRT rounding errors total \((4P)^{O(\log L)}=X^{o(1)}\), and the product estimate follows from Mertens. This is a count of **sifted**, not prime, records.

## 2. Transfer to prescribed values without division by twin density

Fix \(p_0\) and t distinct labels \(p_j\ne p_0,\ 1\le j\le t\), each with a specified type \(i_j\in\{0,1\}\). Let \(n_j=p_jq+2r+2i_j\). In the unconstrained box of odd q and prime r, apply [quantitative-shifts §1 (b)](../batch21/quantitative-shifts.md) with \(c(p_0q+2r)\) chosen to align the signs of the inner errors **after summing along each prescribed integer n**. The odd population follows by combining the three odd classes modulo 6, with their exact weights. Use \(1/\log n_j\) and the prime-power observation there. For any requested \(B>0\) we may take \(w=L^D\) with D sufficiently large and fixed. With \(W(v)=\prod_{\ell\le w}(\ell/(\ell-1))1_{\ell\nmid v}\), this gives
\[
 \sum_n\left|
   \sum_{\substack{q,r\ {\rm in\ box}\\p_0q+2r=n}}
       \left(\prod_j1_{\mathbb P}(n_j)
                  -\prod_j W(n_j)/\log n_j\right)
        \right|\ll X|\mathcal R| L^{-B},                             \tag{5}
\]
where \(\mathcal R\) is the full set of primes in \((H,2H]\). In the second product every j contributes its own denominator.

On (1)–(2), the inner population is \((1+o(1))|\mathcal R|/(p_0-1)\) by Siegel–Walfisz, uniformly since \(P\le(\log H)^2\) eventually. Thus for any fixed A and any desired \(B'>0\), outside \(O(X L^{-A})\) integers n, the **conditional mean** discrepancy in (5) is at most \(L^{-B'}\) simultaneously for every \(p_0\) and ordered tuple, by Markov and a union bound. It suffices to take \(B>A+B'+t+5\) since \(|{\cal P}|\ll L\). In particular we can sum over t labels. This argument makes no lower-bound assumption on the number of n we might wish to keep.

## 3. The model calculation at a fixed n and a fixed anchor label

Fix n as in (1), \(p_0\) as in (2). For \(\ell\le w,\ell\ne2,p_0\) draw \(R\) uniformly among units modulo \(\ell\), and set
\(Q=(n-2R)/p_0\bmod\ell\). Put
\[
 \beta_\ell=g_\ell^t\Pr\{p_jQ+2(R+i_j)\not\equiv0\bmod\ell
                                     \text{ for every }j\}.
\]
At \(p_0\) instead take \(R=n/2\bmod p_0\) and Q uniform modulo \(p_0\), because the \(p_0\) equal-sized unit lifts of R modulo \(p_0^2\) give all Q exactly once. At 2 set \(\beta_2=2^t\). We claim uniformly
\[
                  \mathbb E_r\prod_j W(n_j)
                       =\prod_{\ell\le w}\beta_\ell+O(L^{-B'}).         \tag{6}
\]
Here and below r in this conditional experiment always satisfies the specified progression. At \(\ell\ne2,p_0\) each output prohibits at most one unit residue of r. A zero slope has \(\ell\mid p_j-p_0\) and then the constant is \(n+2i_j\), nonzero by (1). At \(p_0\) each label excludes a single Q residue. The forbidden classes at different primes combine by CRT, with base modulus \(p_0\). All used classes are units; a prime r exceeds w.

Take adjacent Bonferroni orders near \(\lceil\log L\rceil\). The independent gap costs at most
\(O_{t,D}((\log L)^t) (O_{t,D}(\log\log L))^s/s!\)
at order s, enough for any fixed power of L. At each squarefree d in the expansion we have at most \(t^{\omega(d)}\le L^{O_t(1)}\) classes modulo \(p_0d\), including the extra lift when \(p_0\mid d\). All moduli are distinct for fixed \(p_0\), and at most \(2P w^{s+1}=\exp(O_D((\log L)^2))\le H^{1/3}\). The classical maximal-residue Bombieri–Vinogradov estimate at H and 2H as used in [batch20 §3](../batch20/critical-rows.md) pays the errors to every log power. The loss \(\ll PL\) for dividing by \(|\mathcal R|/(p_0-1)\) rather than H, the normalizing factors and the class counts are polylogarithmic. The main count for r in one class relative to the window population is \(\varphi(p_0)/\varphi(p_0d)\), up to the common negligible denominator error. This proves (6).

For any fixed cutoff y, average \(\prod_{\ell\le y}\beta_\ell\) over the distinct labels, excluding \(p_0\). The slots become independent uniform units modulo \(\prod_{\ell\le y}\ell\), by the prime number theorem in fixed progressions. Uniformity in n and \(p_0\) follows because there are finitely many relevant residues. For an odd prime here, the events \(Q=0\) and \(R+1=0\) are **disjoint** unit events of probability \(1/(\ell-1)\) each: their respective values of R are \(n/2\) and \(-1\), distinct since \(n+2\) is a unit. Neither event involves the new label. Given Q and R, averaging a fresh unit label gives the two factors of table (3) in the order shown. This explains why the model is independent of n. In particular the two means are not exchangeable.

We justify removal of y. With \(\ell>y>2t+2,\ \ell\ne p_0\), unless one of
\[
 p_j-p_0,\qquad n p_j+2i_jp_0,\qquad
 (n+2i_k)p_j-(n+2i_j)p_k+2(i_j-i_k)p_0                            \tag{7}
\]
is divisible by \(\ell\) (the last expression takes \(j\ne k\)), the t unit roots are present and distinct. These are the slope, intercept and pairwise collision tests, as is seen from
\(p_0 n_j=n p_j+2i_jp_0+2(p_0-p_j)r\).
Thus \(\beta_\ell=1+O_t(\ell^{-2})\) away from these divisors and \(1+O_t(1/\ell)\) on them. There are no zeros for such \(\ell\); \(p_0\) costs \(1+O_t(1/P)\). Each integer in (7) is nonzero with log size \(O(L)\), since the labels are distinct and \(n\gg T\). Its prime divisors larger than \(2P\) contribute \(O(L/(P\log P))=o(1)\) to the reciprocal sum, uniformly in the entire tuple.

Up to \(2P\), fix all labels but \(p_j\) in each test of (7). The coefficient of \(p_j\) is a unit by (1); if the specified residue modulo \(\ell\) is zero, it can occur only at \(p_j=\ell\), costing \(O(1/P)\) in the total reciprocal sum. For the other residues and squarefree \(d\le P^{1/3}\) made out of these primes, CRT and Brun–Titchmarsh give probability \(O_t(1/\varphi(d))\) of simultaneous divisibility, even after excluding the other fixed labels. For larger d do **not** use the number of divisors of n. For each test the full reciprocal sum from \(P^{1/3}<\ell\le2P\) has expectation \(O_t(P^{-1/3}\log P)\) by counting the possible integers \(p_j\) and using Mertens. The same interval gives a bounded sum pointwise. On the primes \(y<\ell\le P^{1/3}\), expand the exponential moment of the reciprocal sum as a nonnegative squarefree divisor sum with coefficients at most \(C^{\omega(d)}/d\), where C may depend on the requested moment. For \(d>P^{1/3}\) composed of these primes the single residue still permits at most \(O((P/d+1)\log P/P)\) of the labels. The resulting contribution is bounded by
\[
          O\!\left(P^{-1/3}\log P\prod_{\ell\le P^{1/3}}(1+C/\ell)\right)=o(1).
\]
For smaller d, all nonconstant terms sum to
\(O_t(\prod_{\ell>y}(1+C/(\ell(\ell-1)))-1)=o_y(1)\).
This proves convergence of the upper products in all fixed finite moments uniformly, taking X first then increasing y. Hölder combines the tests and gives uniform integrability also in the presence of the initial factors. The omitted product tends to one in mean. The same conclusion for (3) follows directly by independence, since a g event has probability \(O(1/\ell)\) and \(s=1+O(\ell^{-2})\).

It follows from (5)–(7), after using \(\log n_j/L=1+O(\log L/L)\) in the nonnegative model and \(|{\cal P}|\sim uL\), that the conditional moments of orders \(k_0,k_1\), \(k_0+k_1=t\), restricted to disjoint labels across the lists, tend to
\(\mathbb E[(\Lambda_0^*)^{k_0}(\Lambda_1^*)^{k_1}]\)
outside the stated exceptional set. The restriction across lists still needs proof; it is not part of the transfer estimate.

## 4. A second double hit is negligible on a prescribed row

For every n satisfying (1) and every \(p_0\) as in (2), the probability that another label occurs on both lists is \(O_{u,\xi}((\log L)^C/L)\) with an absolute constant C. We prove this uniformly, **before** discarding exceptions. Fix \(p\ne p_0\). Parametrize the eligible values of r by
\(r=r_0+p_0j,\ 2r_0\equiv n\bmod p_0\), an interval of j of length \(N=H/p_0\). The three integer forms to be prime are
\[
     r,\quad n+(p-p_0)q,\quad n+2+(p-p_0)q,
          \qquad q=(n-2r_0)/p_0-2j .
\]
All values are \(\gg H\), and their slopes and pairwise determinants are nonzero. Specifically the determinants, up to signs, are
\(pn,\ pn+2p_0,\ 4(p-p_0)\).
All but the prime divisors of the product of slopes and determinants and 6 have three distinct roots. This exceptional product is a nonzero integer of log size \(O(L)\). For each fixed \(C_1\), the cost of exceptional primes is
\[
              \prod_{\ell\ \rm exceptional}(1+C_1/\ell)
                       \ll_{C_1}(\log L)^{O(C_1)}.                   \tag{8}
\]
Use Mertens through L and at most \(O(L/\log L)\) larger prime divisors.

Here are details of the elementary upper sieve used on this interval. Put \(R=N^{1/20}\), \(y=R^{1/12}\) and use only good primes \(5\le\ell\le y\). On their squarefree products write \(g(d)=3^{\omega(d)}/d,\ h(d)=\prod_{\ell\mid d}3/(\ell-3)\),
\(J=\sum_{d\le R}h(d)\), the sum including 1. The full product \(\prod(1+h(\ell))\gg L^3/(\log L)^C\) by (8) and \(\log y\asymp_\xi L\). Under the normalized product measure the mean log size of d is \(\sum_{\ell\ \rm good\le y}3\log\ell/\ell\le(1/4+o(1))\log R\), so Markov keeps at least half of the product in J.

For transparency, use weights \(\lambda_d\) supported on the same truncated products, solving
\[
            \sum_{d:\,a\mid d}g(d)\lambda_d=\mu(a)h(a)/J .
\]
Möbius inversion gives \(\lambda_1=1\) and
\(|\lambda_d|\le h(d)/g(d)\le d\). On survivors the sum of \(\lambda_d\) over d dividing the product of the three forms equals 1. Squaring and summing over j gives an upper bound \(N/J+O(R^6)\): the main quadratic form with entries \(g([d,e])\) diagonalizes using \(1/g((d,e))=\sum_{a\mid(d,e)}1/h(a)\), and the CRT error in each entry is at most \(3^{\omega([d,e])}\le de\). Divide this bound by the number of eligible prime r, \(\asymp N/L\), then sum over \(O_u(L)\) labels. This proves the probability bound.

Outside the exceptions of §2, every single-type factorial moment of any requested fixed order is bounded by §3; the corresponding ordinary moments follow by expansion. Thus for a mixed moment of order t the portion discarded by requiring disjoint label sets is bounded by
\[
  \big(\mathbb E_r(Z_0^*+Z_1^*)^{2t}\big)^{1/2}
  \Pr_r(\text{another double hit})^{1/2}=o(1).
\]
Only finitely many moments at a time are needed for any fixed accuracy. The table (3) converges almost surely and in all finite moments (the expected absolute log tails are summable), and \(\|\Lambda_i^*\|_d=O_u(\log(d+2))\) by Mertens through \(d+2\) and an expected d-th power \(1+O(d/\ell^2)\) afterwards. Hence total-degree Bonferroni as in [moving-prime §4](../batch21/moving-prime.md) yields (4). To be explicit about uniformity, at stage j require TV and the first j mixed orders within \(1/j\); first choose the finite Bonferroni orders and count cutoffs using the fixed model and first-moment tightness. Then apply (5) to the finitely many needed estimates with budget \(A+2\) and take X sufficiently large for the union to cost at most \(X L^{-A-1}\). Take stages with these increasing X thresholds. All bounds were uniform in H. This proves the claimed interpretation of the exceptional set.

## 5. Corollaries and the remaining distinction

Fix \(0<\epsilon<1\) and \((1+\epsilon)T\le n\le(4-\epsilon)T\) satisfying (1). Instead of fixing \(p_0\) one can choose a representation uniformly among **all** triples \(p_0,q,r\) in the original box satisfying \(p_0q+2r=n\). The interior interval
\(\max(P,n/(2X))<p_0<\min(2P,n/X)\)
has length \(\gg_\epsilon P\), so by the prime number theorem \(\gg_{\epsilon,u}L\) of these labels meet (2). Each has comparable representation count \(\asymp|\mathcal R|/P\). There are at most \(O(1+H/X)=O(1)\) boundary labels with a nonempty partial r interval, each giving at most this order of representations. Their total probability is \(O_\epsilon(1/L)\). By convexity of TV, (4) survives this change. This argument for the partial labels claims **only TV**, not uniform convergence of unbounded higher moments on those labels.

In particular for n and \(n+2\) prime the whole two-list vector under this sampling is the vector from (4) plus \((1,1)\). For a sifted but not necessarily prime n the two increments are instead the deterministic indicators of \(n,n+2\). At no point did we divide by the number of true pairs. For any fixed A and any family of true pairs in the interior with \(\gg X/L^A\) members the conclusion would apply to all but a vanishing fraction, by using \(A+1\). We do not assert that such a family exists.

A useful check on the predicted law: with \(j=\ell-1\), the averaged local means of the two columns are
\(1+j^{-3}\) and \(1+j^{-2}+2j^{-3}\), respectively. This follows from \(g-s=(j+1)/j^2\). The second column has the extra contribution from \(R=-1\bmod\ell\). The ratio \(\Lambda_1^*/\Lambda_0^*\) is almost surely greater than one: the second outcome of (3) occurs infinitely often by independence and divergence of the sum of reciprocal primes, and its positive log increments have summable expectations. This is not a claim of an almost sure inequality between the two Poisson counts.

**Remaining question.** Can one prove even the first-column mean for *every* admissible n in (1), at \(H=X\) and every \(p_0\) admitting (2)? The needed pointwise concentration is absent from (5). A worst-case pair of forms in the variable j is a genuine two-prime problem; averaging over the other p labels could help. This question makes sense on a proved positive-sized sifted population and would in particular control those anchored twins that exist, but does not demand or supply a single true twin anchor.
