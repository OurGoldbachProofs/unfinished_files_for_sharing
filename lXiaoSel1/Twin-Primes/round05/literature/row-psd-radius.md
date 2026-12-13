# R5 / which multiplicative exclusions really matter for the row objective?

**Result for independent checking.** A direct ratio-packing obstruction is too weak. In contrast, a rowwise positive-semidefinite condition with all shared-prime exclusions to near the square root determines the full moment up to \(o(M_0)\), without any cross-row constraints. This is a quantitative equivalence, **not** a bound by the conjectural 3.25. A separate construction below shows why positivity with only subpower exclusions is not enough. All estimates are dyadic.

## 1. Common units

Use [R3's actual rows](../../round03/lead/true-row-moment.md), \(X<m\le2X,\ n=m+2,\ Y=2X+2,\ L=\log X,\ M_0=X/L,\ H=S X/L^2\), with \(S=2\prod_{p>2}(1-(p-1)^{-2})\). Inputs \(m=qh\) have \(q=P^-(m)>X^{.175}\) prime, \(h\) prime or a product of two primes all \(\ge q\); there are \(M_q\) such inputs in each row **before** testing \(n\). Thus \(\sum M_q=(2.1548838\ldots+o(1))M_0\). The output universe \(\mathcal U\) keeps \(P^-(n)>w=\exp(L^{1/3})\). For \(i\in\mathcal U\) the index is the output integer itself. Write \(q_i=P^-(i-2)\), \(l_i=\log i\). The ordered, off-diagonal objective on pair labels is
\[
 {\cal F}(z)=\sum_{q:M_q>0}\frac1{M_q}
    \sum_{\substack{i\ne j\in\mathcal U\\q_i=q_j=q}}l_i l_j z_{ij}.
\]
Let \(\mathcal F_{\rm P}\) be the value for \(z_{ij}=1_{i,j\ {\rm prime}}\). Its distance from the actual von Mangoldt objective is \(O(\sqrt X L^3)=o(M_0)\) by the single-vertex estimate in [R4 §1](../../round04/literature/multiplicative-sidon-row-bridge.md). The first-moment scale \(H\) is **not** the second-moment scale \(S^2 M_0\).

## 2. Merely enforcing unique ratios on the contributing pairs costs almost nothing

For any pair weights in \([0,1]\), setting \(z_{ij}=0\) for **all** pairs with \((i,j)>1\) changes \(\mathcal F\) by at most
\[
 O\left(\frac{X L^3}{w\log w}\right)=o(M_0).                         \tag{1}
\]
For fixed \(i=qh+2\), each \(p\mid i\) is \(>w\) and \(p\ne q\). A second output \(j=qh'+2\) divisible by \(p\) requires \(h'\equiv h\bmod p\). In the interval of length \(X/q\), excluding \(h\) itself, there are at most \(X/(qp)\) such positions, by summing the two integer floors of the distances to the endpoints divided by \(p\). There are at most \(\log Y/\log w\) prime divisors of \(i\). Sum this bound over at most \(M_q\) choices for \(i\), divide by \(M_q\), and use \(\sum_{X^{.175}<q\le\sqrt{2X}}1/q=O(1)\) over primes by Mertens. This proves (1).

Every remaining ordered pair already has a distinct rational ratio throughout the union of rows, since its numerator and denominator are reduced. Even the global linear constraints \(\sum_{i/j=r} z_{ij}\le1\) for each nonunit rational ratio hold after this deletion (take any nontarget pairs zero if absent). Thus just charging ratio collisions **among pair variables**, without coupling their probabilities to first moments by sufficient positivity, cannot discard significant weighted mass. This is not a feasible construction for all PSD constraints. Product equality \(ij=kl\) is also not the same as equality of the two ratios \(i/j,k/l\).

## 3. Which PSD constraints change that answer?

Set \(P_*=\sqrt X/L^2\). Use \(0\le x_i\le1,\ 0\le z_{ij}=z_{ji}\le\min(x_i,x_j)\) in each row, with \(z_{ii}=x_i\) and
\[
 Z_q-x_q x_q^T\succeq0,\quad Z_q=(z_{ij})_{q_i=q_j=q},\quad
 z_{ij}=0\text{ when }i\ne j,\ p\mid i,j\text{ for some prime }p\le P_*.
\]
Here \(x_q\) denotes the vector of entries in row \(q\), not a new scalar. These conditions are valid for the deterministic true labels. In fact only nonnegative variance of each clique sum is needed. If \(C_{p,q}=\{i\in\mathcal U:q_i=q,\ p\mid i\}\), then
\[
 \left(\sum_{i\in C_{p,q}}x_i\right)^2\le\sum_{i\in C_{p,q}}x_i,
 \qquad\text{so}\quad \sum_{i\in C_{p,q}}x_i\le1.
\]
**No interaction between different q's is required.** We claim
\[
 \mathcal F_{\rm P}\le\sup\mathcal F(z)
 \le \mathcal F_{\rm P}+O(X\log L/L^2).                             \tag{2}
\]
The upper bound is uniform over the relaxation. Three effects must be controlled.

* **Small shared factors.** The sum of \(x_i\) over all candidates with a prime factor \(\le P_*\) is at most \(\pi(P_*)\pi(\sqrt{2X})=O(X/L^4)\) by the clique constraints and PNT upper bound. Every ordered pair involving one such candidate costs altogether at most \(2(\log Y)^2\) times this sum, because \(z_{ij}\le x_i\) and the number of partners in a row is \(\le M_q\). The cost is \(O(X/L^2)\).
* **Number of remaining composites.** A surviving composite \(n\) has two prime factors \(p\le r\) with \(P_*<p\le\sqrt Y,\ r\asymp X/p\). Three cannot occur since \(P_*^3>Y\). Necessarily \(pr-2\) is \(X^{.175}\)-rough. For each such \(p\) the elementary estimate below applied to \(r,pr-2\) bounds their number by \(O(X/(p L^2))\). The harmonic prime sum in this range is \(O(\log L/L)\) by splitting into \(O(\log L)\) dyadic intervals and applying the PNT upper bound. Thus there are only \(O(X\log L/L^3)\) remaining composite candidates in total. A loss \(\log^2 Y\) per vertex would **not** suffice here.
* **Sparsity of each remaining row.** Let \(K_q\) count all candidates with \(P^-(n)>P_*\) in the row, including primes. For \(q\le\sqrt X\) put \(V=X/q\). The prime slopes contain all primes of \((V,2V]\), giving \(M_q\gg V/L\). Those surviving satisfy the simultaneous small-prime exclusions on \(h,qh+2\), hence are \(\ll V/L^2\). For a semiprime \(h=rt,\ q\le r\le t\), one has \(r\le\sqrt{2V}\). Given \(r\), sieve \(t,qrt+2\) on the enlarged interval \((V/r,2V/r]\), of length \(\gg X^{1/4}\). The bound \(\ll V/(rL^2)\) sums to \(O(V/L^2)\) since \(\sum_{X^{.175}\le r\le\sqrt{2V}}1/r\ll1\) over primes. For \(q>\sqrt X\) there is only the prime-slope interval \([q,2X/q]\). If its length \(T_q=2X/q-q\) is at least \(V/L^5\), the usual PNT with arbitrary log savings at the two endpoints gives \(M_q\gg T_q/L\), and the two-form bound gives \(K_q\ll T_q/L^2\). Otherwise \(M_q\le V/L^5+1\), so the total objective there is \(O(L^2\sum M_q)=O(X/L^4+\sqrt X L^2)\) by the prime count in \((\sqrt X,\sqrt{2X}]\). Thus \(K_q/M_q\ll1/L\) off an already negligible range. Every additional composite costs \(O(L^2 K_q/M_q)=O(L)\) in pairs with remaining labels, since there are at most \(K_q\) partners on either side.

Combining the three estimates bounds the contribution not supported on two actual primes by \(O(X\log L/L^2)\). All prime-prime pair labels are \(\le1\), so (2) follows. These are upper bounds for the **entire** relaxation; actual prime labels need not be supplied to its constraints. At the unrestricted cross-row PSD level with exclusions to \(\sqrt Y\), there is an easier bound: total composite first-moment mass is \(\le\pi(\sqrt Y)\), losing at most \(O(\sqrt X L)\) in the objective. That stronger requirement is unnecessary for (2).

### Elementary two-linear-form upper bound used here

In each use, we require on an interval of length \(T\ge X^{.20}\) that \(t,bt\pm 2\) have no prime factor \(\le D=X^{.01}\), where \(b\) has no prime factor \(\le D\). Ignore 2. For squarefree odd \(d\) supported on primes \(\le D\), CRT gives \(2^{\omega(d)}\) forbidden simultaneous root classes of \(d\mid t(bt\pm2)\). Write \(g(d)=\prod_{p\mid d}2/p,\ h(d)=\prod_{p\mid d}2/(p-2)\). All sums below are over odd squarefree numbers. Put \(G=\sum_{d\le D}h(d)\), and choose weights \(\lambda_d=0\) for \(d>D\) by the triangular system
\[
 \sum_{d\le D,\ r\mid d}\lambda_d g(d)=\mu(r)h(r)/G\qquad(r\le D).
\]
Finite Möbius inversion gives \(\lambda_1=1\) and
\[
 |\lambda_d|=\frac{h(d)}{g(d)G}\sum_{e\le D/d,\ (e,d)=1}h(e)\le1
\]
because \(h(d)/g(d)=\prod_{p\mid d}(1+h(p))\) and all the terms so generated occur in \(G\). Summing the majorant \((\sum_{d\mid t(bt\pm2)}\lambda_d)^2\) over the interval costs
\[
 T\sum_{d,e}\lambda_d\lambda_e g([d,e])+O(D^4)=T/G+O(D^4).
\]
Indeed \(g([d,e])=g(d)g(e)\sum_{r\mid(d,e)}1/h(r)\), and \(2^{\omega([d,e])}\le D^2\) bounds the error per pair. Finally the product over odd \(p\le D^{1/8}\) of \(1+h(p)\) is \(\gg(\log D)^2\). Under the associated probability proportional to \(h(d)\), the mean \(\log d=\sum_{2<p\le D^{1/8}}(2/p)\log p\le(.25+o(1))\log D\). Markov leaves at least half the mass at \(d\le D\). Hence \(G\gg L^2\) and \(D^4=o(T/L^2)\), proving the required upper bound \(O(T/L^2)\) uniformly. Fixed endpoint conventions change the trivial CRT errors by at most a constant factor.

## 4. Lower end: PSD with subpower exclusions still admits the obstruction

Take \(Z=\exp(L/(\log L)^3)\). The [R4 hybrid edit](../../round04/literature/localized-parity-models.md) can use \(w_{\rm edit}=Z\) inside the switched region \(R=\{P^-(m)>Z\}\) instead of the smaller \(w\); this is a construction choice, not a change to the true row universe. Every changed positive label then has \(P^-(m+2)>Z\), and true prime labels outside the region have this property too. A single deterministic realization satisfies **global PSD at every degree**, and all shared-factor zero constraints through \(Z\). It nevertheless gives the same \(>4.463 S^2 M_0\) value on our row objective. Here are the details needed for the change of scale.

* \(W_Z\ll\log Z=o(L)\), so probabilities are valid. In the R3 proof the only needed facts on the cutoff are \(\sum_{p\le Z}1/p=O(\log L)\), the normalizer \(O(L)\), and \(Z^{O_A(\log L)}=X^{o(1)}\). These all hold. Every BV use after peeling a last prime of fixed-power size, or in the Liouville proof on progressions with a fixed power margin, still has the same slack. Thus the R3 shell formula and the R4 proof of (3) for the switched part hold with \(W_Z\).
* In R4 §2, the two-form Bonferroni bound with \(z=Z\) covers both the true and switched mass; the weighted cost remains \(O_C(X(\log L)^{3(C+1)}/L)\). The edit keeps **all true labels** when \(m\) has any prime factor \(\le Z\), and preserves the stated Hughes-scale tolerances relative to the actual labels if those true estimates hold. No comparison theorem with a published cutoff beyond its permitted range is being invoked. The earlier R4 full-table net argument is not needed here.
* The proof of the signed, fixed-slack BFI/Pascadi preservation in R4 §4 uses the same rough/smooth split and only an \(O(XL^2/w_{\rm edit})\) Euler error, negligible to arbitrary log precision. It therefore survives too. This does not assert preservation of arbitrary product statistics or all possible constraints introduced by other approaches.

Thus the specified short-divisor/marked information, even combined with global positivity and shared-factor exclusions to this subpower scale, cannot prove the target on its own. By contrast (2) gives a stable near-square-root formulation. The gap in these inputs is **not** a proof that the transition occurs at either endpoint: intermediate fixed powers are unclassified by this argument.

**Research consequence.** A ratio-only relaxation loses essentially no mass by (1). At high exclusion radius the informative part is the marginal capacity on vertices that survive the factor tests, not the cross-row coupling itself. Equation (2) eliminates the need for cross-row inequalities merely to identify the true optimum; it does not compute that optimum below \(3.25 S^2 M_0\). Any use of a positive-semidefinite certificate to give such a number must still exploit arithmetic on the remaining genuine prime outputs.
