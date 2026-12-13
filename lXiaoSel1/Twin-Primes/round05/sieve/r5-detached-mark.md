# R5: a detached marked prime in the middle modulus slot

**Paper result for review.** Applicable to actual shifted prime hits, not a model. We gain an adaptive **lower** bound for marked inputs near \(X^{1/4}\). At \(a=.175\) this is information on the rough population; it does not by itself prove occupancy of the desired two/three-factor shell. At the separately declared \(a=.156\), the same method does give two/three-factor occupancy and real simultaneous hits. Neither statement proves the twin-prime conjecture. For the independent audit of the supporting prime-distribution argument and the R4 projection's local/global comparison see [the audit](r5-audit-and-budget.md).

## 1. Formulation and level

Use \(I=(X,2X], L=\log X,S=\mathfrak S_2,M_0=X/L,H=SM_0/L\). Choose a fixed band \(\mathcal Q\) of primes \(X^l<q\le X^u\), \(.24\le l<u\le.26\), and arbitrary \(0\le\xi_q\le1\). For \(a\in\{.175,.156\}\), count marked events
\[
 C_a(\xi)=\sum_{q\in\mathcal Q}\xi_q
  \sum_{\substack{qh\in I\\P^-(h)>X^a}}1_{\mathbb P}(qh+2),
 \qquad J(\xi)=\sum_{q\in\mathcal Q}\xi_q/(q-1).
\]
The mark q is **not required to be least**. Put
\[
 \kappa_*(u)=\min((1-u)/2,1-5u/2).
\]
If \(\kappa_*(u)>2a\), then uniformly
\[
 C_a(\xi)/H\ \ge\
 b_a(\kappa_*(u))J(\xi)-o(1),\quad
 b_a(\kappa)=\frac2\kappa\log\left(\frac{\kappa-a}{a}\right). \tag{1}
\]
On the band \((.24,.25]\) this gives \(b_{.175}(.375)>.712\) and \(b_{.156}(.375)>1.809\). The modulus depth including q at \(u=.25\) approaches .625, rather than .6. The inequality is a limit with fixed slack; no theorem is used at an endpoint without slack.

## 2. Why the marked position is available

Fix \(2a<\kappa<\kappa_*(u)\) close to its upper endpoint, so \(\kappa>1/3\). Let \(D'=X^\kappa\), \(z=\lfloor X^a\rfloor+1\). As in [the repository seat's transfer §§2–3](../repository/prime-support-transfer.md), fix a very small positive \(\delta\), much smaller than \(1-u-2\kappa,\ 2-5u-2\kappa,\ \kappa-1/3\); take \(D_0=X^{\delta/10},v=X^\eta,\eta\ll\delta\). In \(p-2=qh\) for prime p, use on h the lower divisor sum \(U_0 L_1+L_0-U_0\) at small depth \(D_0\) for primes below v and ordinary negative Rosser depth \(D'\) on \([v,z)\). Use only odd primes throughout. Its signed remainders are at modulus \(q d_0 d\), where \(d\) is an unmarked large-prime tuple; **do not** insert the large mark q into the positive prefix tests. In this band \(q^3\) would be too large.

The needed change to the prime transfer is solely its medium-axis factorization. In decreasing order \(p_1>\dots>p_k\) of the unmarked d, every prefix satisfies
\[
 p_1\cdots p_{j-1}p_j^2\le D'. \tag{2}
\]
For \(j=1\), \(p_1^2\le X^{2a}<D'\). At even j use the negative Rosser cubic constraint; at odd \(j>1\), use the preceding even constraint and \(p_j\le p_{j-1}\). For any medium-axis scale \(X^{2\delta}\le N\le X^{1/3+\delta}\), split d between two bins of capacities \(N X^{-\delta}\) and \(D' X^\delta/N\). Both capacities exceed one. Greedy placement in decreasing order cannot fail because before each placement the product of remaining capacities is at least \(p_j^2\). Put
\[
 d_1=d_0\cdot(\text{first bin}),\qquad d_2=q,\qquad d_3=(\text{second bin}).
\]
For the \(L_0-U_0\) correction take both bins empty. Therefore
\[
 d_1\le N X^{-.9\delta},\quad
 N^2d_2d_3^2\le X^{u+2\kappa+2\delta},\quad
 N^2d_2^5d_3^2\le X^{5u+2\kappa+2\delta}.
\]
These satisfy [Pascadi, (4.15), Prop. 4.4](https://arxiv.org/html/2505.00653v2#S4) with strict margins, e.g. \(\epsilon=\delta/100\). The factor q is a **modulus** coefficient and takes the arbitrary weight \(\xi_q\), not a variable requiring SW. The residual is at \(+2\). The unmarked primes are smaller than q so no collision or extra \(\varphi\) correction occurs. Within each occupied tuple of dyads freeze the factor placement using one witness. The resulting constant-scale losses are absorbed by the slack. Impose the exact prefix and order comparisons by the finite Fourier separation of [R2 §4](../../round02/repository/pascadi-upper.md); inside each group the product determines the sorted prime list after extracting the uniquely determined small part. Recombinations are exact and the original modulus weights are uniformly bounded.

The other pieces of [the prime transfer](../repository/prime-support-transfer.md) continue to hold. In the threefold Heath–Brown identity impose roughness on every factor. A medium coordinate gets the SW check of §2.3 there; all complementary multiplicities are bounded by fixed divisor powers. If there is one long coordinate and no medium one, then all the other variables together have size \(O(X^{10\delta})\); the Bonferroni rounding cost is \(O(X^{10\delta+u+\kappa+\delta/10+o(1)})\), negligible. For two long coordinates the remaining product is \(O(X^{8\delta})\), and \(q d_0d\le X^{u+\kappa+\delta/10}\le X^{.626}\) for small enough \(\delta\); [Maynard II, Prop. 5.2](https://arxiv.org/pdf/2006.07088v1#page=7) still applies with \(\epsilon=.001\), since \((1-8\delta)(2/3-.003)>.626\). The sum is absolute at that step. The prime progression main term is therefore evaluated with any fixed power-log saving.

Since \(q>z\), the main term factors with denominator \(\varphi(q)\). For fixed \(\delta\) let \(X\to\infty\) then \(\eta\downarrow0\). The large-prime lower contribution normalized by \(H J(\xi)\) has coefficient at least \(e^{-\gamma} f(\kappa/a)/a=b_a(\kappa)\), because \(2<\kappa/a<4\); the small-factor subtraction costs \(O((a/\eta)(F-f)(\delta/(10\eta)))=o_{\eta\to0}(1)\). This is a coefficient computation before multiplying by \(J(\xi)\), not division by a possibly vanishing adaptive mass. Finally take \(\kappa\uparrow\kappa_*(u)\), choosing its auxiliary parameters afresh each time. Since \(J(\xi)=O(1)\), the estimate holds uniformly in additive units as in (1).

## 3. The marked tail and the distinction between the two cutoffs

On this band \(m=qh\) cannot have six factors at either cutoff since \(.24+5(.156)>1\). To count the marked tail \(\Omega(m)\ge4\), use the unmarked smallest prime of h as the SW coordinate: its exponent is between a and \((1-.24)/3+o(1)<.254\). The remaining product carries the arbitrary mark, with bounded multiplicity because \(q>X^{.24}\). Apply the [three-bin positive Rosser transfer, R4 §3](../../round04/repository/adaptive-double-hit.md) at all levels \(<.6\) and then approach .6. Sorted product cells give the required factorizations, and equal or same-cell factors are negligible even with the bounded marking. Thus the marked tail's upper coefficient multiplying \(J(\xi)\) is at most
\[
 \sup_{l\le t\le u}\frac{10}{3(1-t)}\left[
 c_3\!\left(\frac a{1-t}\right)+c_4\!\left(\frac a{1-t}\right)\right], \tag{3}
\]
where \(c_j(v)\) is the normalized count of \(j\)-prime products with least factor above a v-power of their own scale. This uses the ordinary shell mass on \((X/q,2X/q]\), with its \(\log(X/q)=(1-t)L\) denominator. The PNT-based shell asymptotics are uniform here by monotonicity in the cut, continuous limiting integrals and a finite mesh. Replacing \(1/q\) by \(1/(q-1)\) costs \(o(1)\). Explicitly
\[
 c_3(v)=\frac12\int_v^{1-2v}\log((1-v-x)/v)\frac{dx}x,\qquad
 c_4(v)\le\frac{(1-4v)_+^3}{36 v^3}
\]
by the simplex formula of [R1](../../round01/repository/two-shell.md). Both are nonincreasing.

For \(a=.175\), even the **pointwise budget** in (3) exceeds \((10/3)\cdot.20/.76>.877\) on \([.24,.26]\), by \(c_3(.175/.74)>.20\). The lower coefficient in (1) is at most \(b_{.175}(.38)<.833\) there (differentiate b on this interval). Hence subtracting this tail bound cannot certify positive \(E_2\cup E_3\) occupancy. This says nothing about the actual size of that tail.

For **\(a=.156\) only**, restrict to \((.24,.25]\). Then \(c_3(.156/.76)<.372,\ c_4(.156/.76)<.019\), so the upper coefficient is \(<(10/3)(.372+.019)/.75<1.738\). Put
\[
 H'_q=\#\{h:qh\in I,\ P^-(h)>X^{.156},\ \Omega(h)=1,2\},
 \quad N'_q=\#\{h\text{ as above}:qh+2\in\mathbb P\}.
\]
Subtracting the two bounds gives, uniformly over the marks,
\[
 \sum_{q\in\mathcal Q}\xi_q N'_q\ \ge\ .06H J(\xi)-o(H). \tag{4}
\]
Every counted m has at most two such distinct marks, since three primes in this band alone give a product \(\le X^{.75}<X\). Thus the number of **distinct** successful inputs in these shells is eventually \(>.0012H\). Further, \(H'_q\le3.2M_0/q\) eventually by the same shell count with \(c_1=1,\ c_2(v)=\log((1-v)/v)\). Applying Cauchy with all marks, and bounding the normalized diagonal by \(L^2\#\mathcal Q=o(M_0)\), yields the genuine ordered pair lower bound
\[
 \liminf_{X\to\infty}\frac{L^2}{S^2M_0}
 \sum_{q\in\mathcal Q}\frac{N'_q(N'_q-1)}{H'_q}
 \ge \frac{.06^2}{3.2}\log(25/24)>.000045 .
\]
This is neither the required **upper** bound nor the same least-factor grouping. Some h may be semiprime even though both shifted outputs in a pair are actual primes. Do not carry these numbers into the .175 gate. The elementary numerical inequalities are checked by [check_marked.py](check_marked.py) via rational Darboux bounds and the atanh log series.
