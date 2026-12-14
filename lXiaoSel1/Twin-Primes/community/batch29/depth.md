# Overlapping Gauss windows: a price for the *union*, not for an arbitrary subset

Internal candidate. No task number. No posting. The arithmetic application uses the paper interfaces [R87c §§1,3](../../round87/lead/six-cycle.md) and [R87d §2](../../round87/lead/affine.md), not just a finite-group analogy. The sharp-union test below is conditional on actual overlap data. Unlike [R87e](../../round87/lead/positive-cover.md), it neither adds a collar nor works for an arbitrary small list of target labels. A taper supplied as input keeps **its own** collar; its plateau is not the window.

## 1. The weighted six-step test

For an odd prime p, let \(m=p-1,\ \Gamma=\mathbb Z/m\); take a generator \(\chi\) of the multiplicative character group and \(c\ne0\bmod p\). Use counting norms and unnormalized convolution on \(\Gamma\). Write
\[
 D[w]_{ji}=m^{-1}w(i+j)\sum_{v\ne0}e_p(cv)\chi^{i-j}(v).
\]
If \(|w(s)|\le a(s)\), then
\[
 \|D[w]\|_{\rm op}^6\ll
 J(a):=p^{-2}\Big(\sum_s a(s)^2\Big)^3+
            p^{-5/2}\sum_x (a*a*a)(x)^2.                                      \tag{1}
\]
In particular one may use a large weight on an exceptional label without paying the largest weight on the whole support.

**Proof.** In the expansion of \(\operatorname{tr}((D[w]^* D[w])^3)\), put
\(s_l=i_l+j_l,\ t_l=i_{l+1}+j_l,\ d_l=\sum_{v<l}(t_v-s_v)\),
cyclically, and \(A_l=2d_l-s_l,\ B_l=A_l+t_l-s_l\).
Then \(\sum s_l=\sum t_l\). R87c §1, (3) (the complete Katz–Xi input after cancellations, including both lifts of the doubling map) bounds the inner sum over \(i_1\) by \(O(\sqrt p)\) except when the multisets of A and B agree. Its normalization is \(p^3/m^6\). The unrestricted sum of the absolute label majorants is \(\|a*a*a\|_2^2\).

The exceptional relation has degree at most eight from s to t by the six Smith determinants in R87c §1. It has the **same reverse bound**: reverse the cycle starting at the same \(i_1\), so that \(s'_l=t_{4-l},\ t'_l=s_{4-l}\), \(d'_l=d_{4-l}+t_{4-l}-s_{4-l}\); then \(A'_l=B_{4-l},\ B'_l=A_{4-l}\). Cauchy on the two endpoints therefore gives
\(\sum_{\rm exc}\prod_l a(s_l)a(t_l)\le8(\sum a^2)^3\).
Use the trivial m on those inner sums. This proves (1). No extra p-loss or amplitude normalization is used. ∎

On nonnegative real vectors J is coordinatewise increasing, and as a real functional it is strictly convex: by finite Fourier inversion its second term is \(p^{-5/2}m^{-1}\sum_z|\sum_s a(s)\chi^s(z)|^6\), and the first term is strictly convex. Its gradient on the nonnegative orthant is
\[
 \lambda_s=6p^{-2}\|a\|_2^4 a(s)+6p^{-5/2}(a*a*a*\widetilde a*\widetilde a)(s),
 \qquad \widetilde a(x)=a(-x).                                            \tag{2}
\]
This is a fivefold potential of the **residual**, not of the initial label set.

## 2. When can the two-window price be improved?

Take any \(n\ge2\) windows \(w_i:\Gamma\to[0,1]\).
At fixed s define an auxiliary random subset A by independently including i with probability \(w_i(s)\). This is just multilinear evaluation, also valid for deterministic hard windows. The actual union weight is
\(U(s)=1-\prod_i(1-w_i(s))\).
Let f be a degree-at-most-two set polynomial, i.e. a constant plus a linear combination of the individual and pair membership indicators, with \(f(\emptyset)=1\) and \(f(A)\ge0\) for all A. To make the class compact impose \(f(A)\le2\) on the first two nonempty layers only. Then
\[
 e_f(s)=\mathbb E_s f(A)-\Pr_s(A=\emptyset)\ge0,\qquad
 U(s)=1-\mathbb E_s f(A)+e_f(s).                                        \tag{3}
\]
If \(x_i=f(\{i\})\) and \(y_{ij}=f(\{i,j\})\), then
\[
 f(A)=\binom{|A|-1}{2}+(2-|A|)\sum_{i\in A}x_i+
                       \sum_{\{i,j\}\subseteq A}y_{ij},                 \tag{4}
\]
using the polynomial value 1 of the binomial at \(|A|=0\).
The base \(f_0(A)=(|A|-1)(|A|-2)/2\) is the order-two Bonferroni majorant. It pays **only multiplicities at least three** in (3). The first two terms of the union are \(\sum_iw_i-\sum_{i<j}w_iw_j\).

**Sharp criterion.** Evaluate (2) at \(a=e_{f_0}\). Then
\[
 f_0 \text{ minimizes }J(e_f)\quad\Longleftrightarrow\quad
 \sum_{s\in\Gamma}\lambda_s w_i(s)\Big(1-\sum_{j\ne i}w_j(s)\Big)\ge0
 \quad\text{for every }i.                                              \tag{5}
\]
The same equivalence holds without the upper cap on \(x_i,y_{ij}\).

Indeed the linear changes of \(e_f\) per unit \(x_i,y_{ij}\) are respectively
\(w_i(1-\sum_{j\ne i}w_j)\) and \(w_iw_j\). The latter prices are nonnegative by (2). All first-layer and second-layer values are nonnegative, so convexity proves sufficiency. Conversely every singleton direction is individually feasible at f₀ for a positive step up to 1: on a set of size \(k\ge3\) containing i, the base value minus \(k-2\) is \((k-2)(k-3)/2\). A negative derivative gives a strict improvement for small enough step. In fact the optimal **residual vector** is unique, by strict convexity, not necessarily the polynomial.

**Tool provenance.** The public one-law precursor is [WhenBlockBonferroniMinimizesEveryMajorantCost, pinned Lean source, lines 757–797](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/eb83616f8264f878ca7f3ef9354e797c99c694b9/lean/Conjectures/TwinPrimes/WhenBlockBonferroniMinimizesEveryMajorantCost.lean#L757-L797). Its proof actually calls Bon.univ_poly (778), base_ok (782), required (787,792), prices (789,795–796), sufficient (790,797). In one block at degree 2 its linear-cost condition is \(\sum_{j\ne i}w_j\le1\) for every i. It gives a sufficient test if imposed on each nondegenerate label separately, extending the minimization inequality to the closed cube by a limit when applicable. Here the nonlinear global price (5) is a different condition. It handles zero and unit probabilities directly, and negative local contributions can be compensated by other labels. Neither local independence across s nor random choices of the original arithmetic rows are assumed. This argument is on paper, not a new Lean run.

## 3. Depth alone, and the cost of ignoring identities

Restrict now to \(f(A)=Q(|A|)\), quadratic with \(Q(0)=1\). Put
\[
 P_t(k)=\frac{(k-t)(k-t-1)}{t(t+1)},\qquad 1\le t<n.
\]
The minimal value of J can be attained either at one \(P_t\) or on a segment between \(P_t\) and \(P_{t+1}\) (meaning **some** optimizer in this restricted class has this form). To see this write \(Q(k)=1+\alpha k+\beta k(k-1)\). At fixed \(\beta\), the smallest permitted \(\alpha\) is the upper envelope of the lines \(-1/k-(k-1)\beta\), \(1\le k\le n\); consecutive lines cross at \(1/(k(k+1))\). The upper envelope follows them in reverse k order as \(\beta\) increases. Beyond the two extreme crossings, move back toward the crossing on the active line \(k=1\) or \(k=n\): the value at every other integer weakly decreases. Reducing \(\alpha\) or making that move preserves any upper cap already imposed, and all the vertices have \(P_t(1),P_t(2)\le1\). Monotonicity proves the assertion. For \(n=2\) just use \(P_1\). On each segment the derivative is of degree at most five and monotone; an interior root or a suitable endpoint suffices. The exact residual is
\[
 e_{P_t}=U-\frac{2}{t+1}\sum_iw_i+
                      \frac{2}{t(t+1)}\sum_{i<j}w_iw_j.                 \tag{6}
\]
For deterministic hard sets a union at multiplicities \(0,t,t+1\) costs zero residual, however large the energy of its double or higher overlaps. If a rare tail instead meets (1), its cost is localized to that tail.

**Three diagnostics.**
* Use two copies of the indicator of an interval I of length \(\lfloor p^{1/2+\kappa}\rfloor\), and \(p^{-2\kappa}1_I\) as the third input. Here \(0<\kappa<1/12\). The base residual equals \(p^{-2\kappa}1_I\), with \(J\ll p^{-1/2-9\kappa}+p^{-7\kappa}\). Its **unweighted support** has \(E_3\ge |I|^5/3\) by Cauchy, far over the bare test. This example isolates the price distinction, not the difficulty of the union itself.
* With three disjoint progressions of length \(\lfloor\sqrt p\rfloor\) occupied at multiplicities 1,2,3, every depth polynomial has \(\max_{1\le k\le3}Q(k)\ge1/4\) since \(1=3Q(1)-3Q(2)+Q(3)\). Equality is attained by \((k-2)^2/4\). Thus even the best symmetric certificate can have \(J\gg1\). This is **not** a lower bound on the true operator.
* If the only nonempty patterns are \(\{1\}\) and \(\{1,2,3\}\), each on a disjoint progression of that length, every depth polynomial still has that obstruction. Yet in (4) taking \(x_2=1\) and other parameters zero removes the residual exactly. The labels of the windows, not only their multiplicities, can matter.

## 4. Same-sample meaning

Fix \(0<\delta<1\). At each eligible p take \(n\le p^\kappa\) genuine windows with
\(\|w_i\|_W=\sum|\widehat w_i|\le p^\kappa\) in the R87d normalized Fourier convention and \(m^{-1}\sum_s w_i(s)\le p^{-\delta}\).
Choose \(\kappa>0\) so small that \(5\kappa<\varepsilon(\delta/2)\) of R87d and \(3\kappa<\delta/2\). Suppose **for this row** some polynomial above gives \(J(e_f)\le p^{-\eta}\) with fixed \(\eta>0\). Then
\[
                     \|D[U]\|_{\rm op}\ll p^{-c_*}
\]
for some fixed \(c_*>0\). Indeed \(1-\mathbb E_s f\) has zero constant term as a polynomial in the windows, bounded coefficients (use (4) and the cap), Wiener norm \(O(p^{4\kappa})\) and every Fourier atom \(O(p^{2\kappa-\delta})\) by the mean-absolute bound. R87d applies to **this one aggregate**, not once per intersection. Apply (1) to the residual. For a sharp subset B instead of U this argument only works as stated when \(U=1_B\); alternatively the same two-term proof works with the signed residual \(1_B-(1-\mathbb E_s f)\) if (1) is checked on its **absolute value**, including every outside collar.

For the complete numerator rows of R87c §3 (shift \(h=\pm2\), weights \(LP,Lf'\), after the conductor and previous fixed slant cuts), take \(p\parallel q,\ p>\exp((\log\log X)^2)\). Measurable choices may depend on the actual row and frequency. An already paid power-saving low-energy set can be intersected with U by R87c (1), since \(0\le U\le1\). A single prior affine product window in \([0,1]\) can instead be included in the window list with the **joint** residual checked; a prior axis rectangle acts by two contractions. The pre-existing slants cost \(p^{o(1)}\) on each power saving. Forced diagonal contributions still cost \(8/(p-1)\) using the final mask U, never a truncated sum. CRT first-hit summation as in R87c §3 costs \(O((\log\log X)^{O(1)} L\exp(-c(\log\log X)^2))\) in operator norm, since there are \(O(L)\) possible primes and ordinary good factors have norm \(1+O(p^{-c})\). If the adaptive graph is present subtract its intersection once on \(1-\prod_p(1-U_p)\in[0,1]\). The integrated penalty is therefore \(o(X)\), or \(o(H)\) after removing log weights. Without the graph it is \(O_A(XL^{-A})\) for each A. This does **not** bound the arc complement or the signed scalar remaining on it.

**What to try next.** For a proposed deterministic family of full windows, record actual labels and their joint price J; compress multiplicity via (6), then test (5) before asserting that ordinary inclusion-exclusion is sharp. A positive result on the application must also show the chosen family covers an otherwise unpaid component without an uncontrolled signed collar. A large J only rules out that particular certificate. No universal sharp cut of every near-square-root subset is asserted.
