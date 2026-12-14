# R97f · A forced negative two-mark block of the pure test

**Scope.** Fix either \(h=2\) or \(h=-2\) and use [R97e](pure.md), first row \((\alpha,t)=(2,.470)\), bare statistic \(T_0\). All brackets use the **actual** \(1_{\mathbb P}(n+h)\) and normalization H there. This is a one-sided bound for a signed subsum, not the required upper bound for the full statistic. The new residual must be kept with its new threshold.

## 1. The block and the result

Let \(z=.02,\ a=.03,\ \mathcal J=(X^z,X^a]\); letters p, q, r below denote primes, \(v_p=\log_Xp,\ \xi_p=\log_n p\). Let E be the following event on \(X<n\le2X\):
\[
 P^-(n)>X^z,\quad\mu^2(n)=1,\qquad \#\{r\mid n:r\in\mathcal J\}\ge2.
\]
Since \(2a<1\), E forces at least three prime factors. All the R97e small-label counts \(\nu_p(n/p)\) vanish on E. Hence the exact contribution to \(T_0\) is
\[
 C_E=[1_E(F(n)-D(n))],\qquad D(n)=\sum_{p\mid n,\ v_p\le t}4\xi_p(1-\xi_p).
\]
We obtain, using the prior true high-odd cap specified below,
\[
 \boxed{\limsup C_E< -2.27489154,\qquad
  \liminf(B_X+T_0^{\rm out})>5.69834212,\quad T_0^{\rm out}=T_0-C_E.} \tag{1}
\]
In particular \(T_0^{\rm out}\) reads only the genuine \(\Omega\ge3\) rows of R97e **outside E**. A strict upper bound \(\liminf T_0^{\rm out}<5.69834212\) would suffice for \(\limsup B_X>0\) by taking that same subsequence. This upper bound is open. Neither number in (1) means an improvement by 2.27 in a bound on the same residual, or a positive bound on twins. The incidence weight can count many primes on one integer.

## 2. Counting a distinguished label without assuming independence

Write \(W(l,b)=\int_l^b4(1-u)\,du\). Put \(g(s)=e^{-\gamma}f(s)\) for the ordinary dimension-one linear lower sieve in the notation of [R97d §1](marks.md). At \(s=i/10,\ i=21,\ldots,40\), take \(g_i=2\log(s-1)/s=g(s)\), and at \(i=70\) take \(g_{70}=.561<g(7)\). Indeed \(g(7)\ge e^{-\gamma}-2\rho(6)/7\), \(\rho(6)\le1/6!\), \(e^{-\gamma}>.5614\). This is an increasing list of lower multipliers. Use the differences \(\Delta_i=g_i-g_{\rm previous}\) with initial value zero.

For every distinguished p use the following disjoint descriptions for recovering its **other** labels:

* If \(z<v_p\le a\), write \(n=prk\) with \(r\in\mathcal J,\ r\ne p,\ P^-(k)>r\). This r is exactly the **least** factor of \(n/p\), not any other small factor. Each such marked squarefree row is in E and every small p on E is counted once.
* If \(a<v_p\le t\), write \(n=pqrk\) with \(q<r\) in \(\mathcal J\) and \(P^-(k)>r\). These are exactly the least two factors of \(n/p\). Again the description is unique. There can be further factors of k in the band.

For each chosen tuple use an ordinary lower sieve of k through r. Write \(b=\log_X r,\ u=\log_X q\) when present. In the first case level \(r^7\) works because \(v_p+8b\le.27\). In the second use the **largest** i from the list for which
\[
          v_p\le \tfrac12-(2+i/10)b-\eta.
\]
If none, use price zero; here \(\eta>0\) is fixed and can be arbitrarily small. The resulting moduli \(pqrj\), with sieve divisor \(j\le r^{i/10}\), have exponent at most \(v_p+u+(1+i/10)b\le .5-\eta\). The selected level for each tuple is used only once. Incremental summation below just integrates the resulting step function.

For clarity, apply Bombieri–Vinogradov at \(X+h,2X+h\) on the ordered true-prime progression modulo \(prj\) or \(pqrj\), residue h. All moduli are odd, since parity of n is forced, and the absolute remainder on each collapsed modulus occurs boundedly often: the two or three external labels exceed \(X^z\) and are chosen among its prime factors, and j is then fixed. Omit primes in the external product from the sieve list; their local corrections are \(1+O(X^{-z})\). After this omission, any unwanted actual row has a squared prime \(>X^z\), since primes of k up through r were otherwise removed. Its unweighted cost even with the bounded number of representations is \(O((X^{1-z}+\sqrt X)/H)=o(1)\). This also permits the explicit squarefree condition in E. The only local model used at other odd primes is the unit root \(1/(\ell-1)\). For external product d the lower price in H units is therefore
\[
                         \frac{g_i}{b\,\phi(d)}.
\]
The sieve product is \((1+o(1))\mathfrak S_2 e^{-\gamma}/(b\log X)\). Use the linear sieve with a fixed arbitrarily small tolerance, or work on fine fixed cells in the exponents, take common upper cutoff and lower level on each, then refine after X tends to infinity. The harmonic masses of all label tuples are bounded, and all limiting cut faces have zero measure. The change \(D_2(\xi_p)=4v_p(1-v_p)+O(1/\log X)\) costs \(o(1)\), since the whole \(X^z\)-rough sample has bounded mass by the ordinary upper sieve, and multiplicities there are bounded. No truth assertion is made for a single fixed p or a single fixed triple.

Mertens gives the p density \(dv_p/v_p\), cancelling the \(v_p\) in the weight. In the second description the q integral is \(\log(b/z)\). Thus, sending \(\eta\) to zero, the two nonoverlapping incidence sums give
\[
 \liminf [1_E D]\ \ge\
 \underbrace{.561\,W(z,a)(1/z-1/a)}_{=.36465}
 +\sum_{i=21,\ldots,40,70}\Delta_i
 \int_z^a W(a,\tfrac12-(2+i/10)b)\,\frac{\log(b/z)}{b^2}\,db.         \tag{2}
\]
Here all displayed upper endpoints lie in \((a,t)\), from .23 through .418. No charge was required from p above .418, but the full D is retained in (1). With \(k_i=2+i/10,\ l=\log(a/z)\) each integral equals
\[
 (3/2-4a+2a^2)(1/z-(1+l)/a)-k_i l^2-2k_i^2(a(l-1)+z).
\]
The sum after the first term of (2) exceeds 1.95817997296.

## 3. F on the same E and the residual

Use [LD12 §§3–4](../../round89/long-divisors/riesz.md). A triple on E has two smallest exponents \(x<y\) in \((z,a]\), so its third exceeds .94 and its limiting score is \(8xy\). By the real prime-axis cap \(K=3.24331\), its upper cost is
\[
 K\int_z^a\int_x^a \frac{8\,dy\,dx}{1-x-y}
       \le\frac{4K(a-z)^2}{1-2a}<.001380132.
\]
This is a positive-box estimate on true integers; converting exponent bases is justified by the same fixed compact box transfer or by bounded total mass and boundary exhaustion. The even layers of order at least four vanish, and the fifth is nonpositive. Bound **all** positive odd layers of order at least seven on the larger support \(x>z\) by .0465583, using [LD37 §3, V=50](../../round96/long-divisors/slice.md) with its cited earlier inputs. No claim of pointwise nonpositivity is being made there. These are the only debits in the upper price for \(C_E\). Subtract (2), and use [R97e (1)](pure.md)'s \(3.42345058\) **once**, to obtain (1). No use is made of a separate high-layer charge on that same test, or of an extra L1 receipt.

If the statistic instead uses
\((1-2\,1_{3\mid n})\sum_{3<p\le\sqrt X\exp(-(\log X)^{.25}),\ p\mid n}D_2(\xi_p)\)
in place of \(M_0\) and no rough cutoff, as in [R97-L4](../literature/three.md), then on E the multiplier is +1 and the set of incidences contains the above ones for large X. Hence its E contribution has the **same upper bound** (not a second deduction). This inclusion argument uses no assumption on the size of either full unpresieved term.

## 4. Countertable and ordinary diagnostics

* On the actual common Boolean constructions [wide](../repository/wide.md), [six](../repository/six.md), [four](../repository/four.md) the input E has **zero** hits, even after adding the last two pools. The wide active rows are semiprimes. The six-prime pool has least exponent \(>.387/9>.03\); the four-prime one has least exponent \(\le .02\). Fillers and the opposite neighbor have smaller factors. Thus (1)'s first inequality separates all those particular constructions, not all conceivable substitutes.
* To check that this deletion does not make the question vacuous on the usual reference, set \(\langle f\rangle=(\log X/X)\sum_{X<n\le2X}f(n)\), and use this instead of each bracket in \(T_0^{\rm out}\). Its limsup is **below 5.57070**. This is not a true-prime estimate.

Here are details of the second check. By [LD33 §2 (4)](../../round95/long-divisors/truncate.md), on this ordinary reference \(G_c\to3.92+O(10^{-20})\). The prime term tends to one and the upper semiprime edge to .12. In the ordinary analogue of the signed \(A_0\) in R97e, for fixed p the remaining integer is rough through \(X^c\), giving \(\omega((1-v_p)/c)/(cp)\), where \(\omega\) is Buchstab. With r marked the corresponding quantity is \(\omega((1-v_p-v_r)/c)/(cpr)\). These harmonic-density formulas follow by the prime-product convolution for rough integers (including an arbitrary number of factors up to \(1/c\)), uniformly since \(1-v_p-v_r\ge.51\). The replacement \(1/r\) by \(1/(r-1)\) is negligible after summation. Thus the centers cancel to an error at most \(4W(c,t)/(c\cdot51!)\) in the limit by LD33's factorial convergence of \(\omega\). Replacing \(\log_n p\) by \(v_p\) in this calculation is harmless since both component masses are bounded. The ordinary \(T_0\) has limsup below 2.800001.

For ordinary E use the same two exact label descriptions but take **all** \(v_p\le t\), now with density of k rough through r bounded by \(.562/b\) in the normalized units before external factors, since its Buchstab argument is at least \((1-t-2a)/a>15\). The resulting upper contribution of D is
\[
 .562\{W(z,a)(1/z-1/a)+W(a,t)(1/z-(1+\log(a/z))/a)\}<2.702959.
\]
For the negative part of F, triples cost nothing. On five factors, pairing the two marked primes x,y in its finite differences gives \(-F\le32xy+o(1)\): each second difference of \((1-2t)_+^2\) lies between zero and \(8xy\), and among the eight remaining subsets only four have the negative sign. Overcount by any pair of small marks; the remaining quotient has ordinary rough density at most \(.562/z\) after its harmonic external factors. This gives \(16(a-z)^2(.562/z)=.04496\). For the higher odd orders use the ordinary **absolute** total .022773 from [LD36, V=50](../../round96/long-divisors/curve.md), not the true positive-layer price. These figures give the stated comparison with ordinary slack \(>.12764\); nothing in this check identifies the two-bracket measures.

[block97.py](block97.py) encloses the prices using rational arithmetic, not floating-point integration. For (2) it uses lower rational step heights (and their successive differences) and a common upper enclosure of \(\log(a/z)\) in the integral formulas. The high-odd table inputs are taken as quoted, not regenerated. The same script verifies ten \(X=2^{100}\) rows with the exact E and p thresholds, both signs and orders 3–7, by full-order primality certificates and rational logarithm enclosures. It includes **positive** F on both seven-factor examples. Those rows test definitions, not the limiting inequality.
