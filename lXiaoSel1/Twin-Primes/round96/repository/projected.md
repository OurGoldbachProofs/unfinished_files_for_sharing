# R96r-B · Retaining the short-row constant up to subpower complexity, and a fixed-power case

This is a paper adaptation of the **inner** two large-sieve calls in [R95r-C §1](../../round95/repository/permutation.md), not of the Möbius or centered outer assertions, plus classical prime BV. No Lean build. It interpolates in the sense of *two different budgets*, not by adding the gains of [R96r-A](critical.md) and R95r-C.

## 1. Statement and parameters

Use \(X,\beta,h,\mathfrak S,H,L,m,q,{\cal Q}_m,E_m,J_m\) of [A §1](critical.md), with one common order per dyadic m-band as there. **Here** let \(j=\log J,\ b=\log j\) with \(J\ge L\). Let
\[
 S=\sum_m|E_m|=O(X/(Lb)),\qquad
 \sum_m J_m/m=O(J),\qquad
 D=\sum_m\sum_{q\in E_m}1_{\mathbb P}(mq+h).
\]
Each of the following gives
\[
                   D\le (4e^\gamma C+o(1))\,\frac bL S+o(H).             \tag{1}
\]
* If \(\log J=o(L)\), take \(C=1\) for any fixed \(0<\beta<1/2\).
* If \(J\le X^{1/100}\), take \(C=(.9796\cdot.9756)^{-1}\) for any fixed \(.30<\beta<1/2\).

Indeed we may restrict to \(j\ge\sqrt L\). For \(j\le\sqrt L\) use [R95r-C (3)–(5)](../../round95/repository/permutation.md) directly with its \(J^2\) bins in each common core; the overcover has size \(O(X/(JL))\) by the new weighted interval hypothesis. If the resulting total selected size is T and the total number of pairs in the cores before selection is P, the summed Hölder bound there is
\[
 \frac{(1+o(1)) e^\gamma b}{(1/4-\zeta)L}\,P^{1/s}T^{1-1/s}
     +o(H),\qquad s=\lfloor j^{1/4}\rfloor,\quad P\ll X/L .
\]
Since \(b^{1/s}=1+o(1)\) and \(x^{1-1/s}\to x\) uniformly on bounded nonnegative x (use \(x=T L b/X\)), this is the desired estimate on the cores after \(\zeta\downarrow0\). The endpoint treatment is the same in both cases below.

For \(j\ge\sqrt L\) set
\[
 z=jb^{10},\quad w=J^{1.01},\quad Z=X^{1/4-\zeta},\quad
 A=X^a .
\]
For the subpower case take any fixed \(0<\zeta<.01,\ a=\beta/9\). In the fixed-power case take \(\zeta=.0051,\ a=.0375\). In both cases \(A^4\le X^{\beta/2-\epsilon_\beta}\), \(z<w<X^\beta/2\), and \(w<Z\), eventually.

## 2. One coupled Selberg square, not a product of separate level caps

For \(z<p\le Z\) let \(g_p=1/(p-1)\) and \(I_p=1_{p\mid mq+h}\). The independent model has Bernoulli variables of these means. Use
\[
 {\cal D}=\{d\le Z:\ d\text{ squarefree},\ P^-(d)>z,\
               \prod_{p\mid d,\ p\le w}p\le A\}
\]
including 1. Define
\[
 T_d=\prod_{p\mid d}\frac{g_p-I_p}{1-g_p},\quad
 H_0=\sum_{d\in{\cal D}}\prod_{p\mid d}\frac{g_p}{1-g_p},\quad
 B=\left(H_0^{-1}\sum_{d\in{\cal D}} T_d\right)^2,\quad
 U= H_0\,\mathbb E_{*,\,p>w} B .
\]
Then \(1_{\mathbb P}(mq+h)\le B\), \(\mathbb E_* B=1/H_0\), and \(\mathbb E_* U=1\), by orthogonality. U is a function only of the variables with \(z<p\le w\). The expansion \(B=\sum_{r}\lambda_r I_r\) has \(r\le Z^2\), small part \(\prod_{p\mid r,p\le w}p\le A^2\), and \(|\lambda_r|\le8^{\omega(r)}\) as in R95r-C §2, because \({\cal D}\) is divisor-closed.

A lower bound on \(H_0\) is particularly simple. Give integers \(1\le n\le Z\) probability proportional to \(1/n\). For every d, \(\Pr(d\mid n)\le1/d\). Call n bad if the product of distinct prime divisors in \((z,w]\) exceeds A. With \(r=2\) the exponential moment and Mertens give
\[
 \Pr(\mathrm{bad})\le
  \exp\left(-r\frac{\log A}{\log w}
       +\sum_{z<p\le w}\frac{e^{r\log p/\log w}-1}p\right),\quad
 \sum_{z<p\le w}\frac{e^{r\log p/\log w}-1}p
 \le\sum_{i\ge1}\frac{r^i}{i\,i!}+o(1).
\]
The first inequality expands only nonnegative terms. For the second, use partial summation for each fixed power, and dominate the tail by \(\sum_{p\le w}(\log p)/(p\log w)=O(1)\) times the tail of the exponential series. Thus the probability is \(o(1)\) in the first case and below .0244 in the second for large X, since \(.0375/.0101>3.7\) and \(\sum2^i/(i\,i!)<3.684\).

For a good n put \(d=\prod_{p\mid n,\ p>z}p\in{\cal D}\). Summing \(1/n\) over the unrestricted valuations at these primes, and freely at all primes \(\le z\), gives an upper bound
\[
 \prod_{p\le z}(1-1/p)^{-1}\prod_{p\mid d}1/(p-1)
 \le \prod_{p\le z}(1-1/p)^{-1}\prod_{p\mid d}g_p/(1-g_p).
\]
Consequently
\[
 H_0^{-1}\le (1+o(1))\frac{e^\gamma b}{(1/4-\zeta)L}
 \begin{cases}
 1&\text{subpower},\\
 1/.9756&\text{fixed power}.
 \end{cases}                                                     \tag{2}
\]
Here \(\log z=b+10\log b\sim b\). The small-part restriction was on each **term** inside a single square: using a separate Selberg level \(Z/A\) for the long part would have lost a fixed proportion.

Use intervals and uniform prime measures at scales \(M,Q\) as in [A §2](critical.md), with \(M\ll\sqrt X,\ MQ\asymp X\), and arbitrary weights \(0\le\alpha(m),\nu(q)\le1\). Then uniformly
\[
           \mathbb E_{m,q}\alpha\nu B
       = H_0^{-1}\mathbb E_{m,q}\alpha\nu U+ O(J^{-1.005}).           \tag{3}
\]
Here are the error details for this greater range of J. Write \(r=de\) with d supported up to w and e above w. First discard the terms with \(8^{\omega(r)}>J^{.002}\) in both sides. Their true and projected means without coefficients are \(\ll L/\phi(r)\) by fixing m and counting integers q (for the projection use \(I_d/\phi(e)\)); \(r\le Z^2\ll Q\). Hence the total is
\[
 \ll L J^{-.002\cdot1023}
   \sum_{r\le X}^{\flat}8^{1024\omega(r)}/\phi(r)
       \ll J^{-2.046} L^{1+8^{1024}}=o(J^{-2})
\]
uniformly for \(j\ge\sqrt L\). No effective starting value is asserted.

Expand the congruence by characters. The terms principal on e give the projection exactly except for \(1_{(mq,e)=1}\). Dropping this costs \(O(X^{2a-\beta+o(1)})\) as in R95r-C §2: at most \(A^2\) d, \(8^{\omega(d)}=X^{o(1)}\), and \(\sum_{e:m\mid e}^{\flat}8^{\omega(e)}/\phi(e)\ll L^8/m\) with \(e\le X\), likewise for q. All remaining primitive conductors exceed w. With fixed imprimitive cofactor \(u\), conductor in \((T,2T]\), the two calls to [sharp_large_sieve_Ioc, lines 78–94](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b7915e0f7172b5a939700f953cc5a8b577d6841e/lean/Conjectures/SieveParity/Z9UnconditionalType1Clearance/LargeSieveCore.lean#L78-L94) or equivalently the classical large sieve with arbitrary complex coefficients give as in R95r-C
\[
 \ll\frac{J^{.002}}{T\phi(u)}
 \sqrt{\frac{(M+T^2)(Q+T^2)}{\#\{m\}\#\{q\}}}.
\]
The coefficients retain coprimality to u. Summing gives \(O(J^{.002} L^3(w^{-1}+X^{-\beta/2}+X^{-2\zeta}))\), which suffices in both cases; in particular \(2\zeta/.01=1.02\) in the fixed-power case. The lower bound on j is used in this large-conductor argument, not a restriction on the final theorem.

## 3. The projected square has small two-copy covariance

For every set \(\mathcal B\) of q primes in the interval of relative size \(\rho\ge J^{-2}\),
\[
       \mathbb E_m\left|\mathbb E_{q\in\mathcal B} U(m,q)-1\right|^2
                      \ll_{\beta,\zeta} b^{-3}.                       \tag{4}
\]
For any fixed pair \(q,q'\), possibly identical, replace the average over **all prime m** of \(U(m,q),U(m,q)U(m,q')\) by the uniform unit residue model as in [A §2](critical.md), to error \(O(L^{-10})\). Indeed the coefficients of U on \(d\le A^2\) are bounded by
\(H_0\,8^{\omega(d)}\sum_{e\le X}^{\flat}8^{\omega(e)}/\phi(e)\ll L^{O(1)}8^{\omega(d)}\);
\(H_0\ll L^{O(1)}\) by the same Euler bound. For a least common multiple r of two d's the absolute combined weight is \(\ll L^{O(1)}192^{\omega(r)}\), so weighted BV applies since \(r\le A^4\). For each consistent pair of congruences there is a single unit class. This step acts on the unselected row variable m; it does **not** insert an arbitrary selector into BV.

Expand U on its independent Bernoulli variables in the orthonormal basis
\(\prod_{p\in E}(I_p-g_p)/\sqrt{g_p(1-g_p)}\), for subsets E of the primes in \((z,w]\). Its constant term is 1. The other coefficients satisfy
\[
     |\widehat U(E)|\le 8^{|E|}\prod_{p\in E}\sqrt{g_p}.              \tag{5}
\]
In fact condition on **any** assignment of the \(I_p\) in E. In \(\sum T_d\) the same monomial on outside primes can arise from at most \(2^{|E|}\) terms, each multiplying it by a number of modulus at most one. The outside monomials remain orthogonal; the sum of their variance weights, including the constant monomial, is at most \(H_0\) by divisor closure. Therefore \(\mathbb E_*[U\mid I_E]\le 4^{|E|}\). Use nonnegativity and \(\mathbb E_*|I_p-g_p|/\sqrt{g_p(1-g_p)}=2\sqrt{g_p(1-g_p)}\) to deduce (5). In particular this bound does **not** cost any power of \(\log w\).

In the unit model for \(q,q'\), the two p variables have correlation \(\kappa_p=1\) if \(p\mid q-q'\) and \(-g_p/(1-g_p)\) otherwise. Different coordinates p are independent. Orthogonality across distinct supports then yields
\[
 \begin{split}
 |\mathbb E_* U(m,q)U(m,q')-1|
 &\le \prod_{z<p\le w}(1+64g_p|\kappa_p|)-1\\
 &\le e^{O(1/z)}D(q,q')-1,\qquad
 D(q,q')=\prod_{\substack{z<p\le w\\p\mid q-q'}}(1+64g_p).
 \end{split}                                                       \tag{6}
\]
For \(j\ge L/(\log L)^5\) and \(q\ne q'\), the integer difference gives \(\log D\ll L/(z\log z)\ll b^{-6}\). Exact repeats have \(D\ll L^{O(1)}\) and relative mass \(\ll L J^2/Q\), negligible. For \(j<L/(\log L)^5\) put \(t=\lceil jb^3\rceil\) and fix \(q'\). On the **full q interval**, expand \(D^t\) as a sum over divisors of the difference. Each p contributes weight \(O(t/p)\) since \(t/z=o(1)\). Counting integers in one residue mod each such divisor gives
\[
 \mathbb E_q D(q,q')^t
  \ll L\left\{\exp(O(t/z))+Q^{-1}\exp(O(tb))\right\}\ll L.
\]
The full second product, even for divisors larger than the interval, costs \(e^{O(tb)}=X^{o(1)}\) by the upper bound on j. By Hölder,
\(\mathbb E_{\mathcal B} D\le\rho^{-1/t}\|D\|_t\le1+O(b^{-3})\).
This treatment includes zero differences. Averaging (6) proves (4).

## 4. Assembly and numbers

As in [A §3](critical.md), use fixed relative m cells and q cores with the common induced order. The lost endpoint strips cost \(O_\beta(\eta H)+o_\eta(H)\) by A (5). In each core cut \(\lceil J^{1.003}\rceil\) consecutive bins of nearly equal prime count. Each has relative size at least \(J^{-2}\) eventually. Select all bins intersecting the row choice. The total number T of selected pairs in the cores satisfies
\[
 T\le S+O\left(\frac{X}{L J^{1.003}}\sum_m\frac{J_m}m\right)
   \le S+o(X/(Lb)).
\]
Use (3) on each bin with its m selector, summing the errors over bins at cost \(O(J^{-.002})\) in probability per cell. This is \(o(1/L)\). In the main term use (4), Cauchy across all cells and bins and \(P\ll X/L\) for the full unselected product size as in A:
\[
 D\le H_0^{-1}\{T+O_{\beta,\eta,\zeta}(\sqrt{PT}\ b^{-3/2})\}
            +O_\beta(\eta H)+o_{\eta,\zeta}(H).
\]
The square-root term inside braces is \(O(X/(Lb^2))\). Apply (2), let \(\eta\downarrow0\) and, only in the first case, \(\zeta\downarrow0\), proving (1).

For the pointwise budgets \(J_m\le J,\ |E_m|\le (1/5000) X/(b m\log(X/m))\), at \(\beta=.305\), the deletion cost in H units is at most \(.00088992C\) in limsup, by PNT and R95r-C §5. Subtract from its unrounded [R95r-B](../../round95/repository/late.md) base. The residual lower coefficient for the actual union of **primes and retained semiprimes** on each sign separately is \(>.00004666\) throughout the subpower range and \(>.0000054\) throughout \(J\le X^{.01}\). These are replacements, never stacked across different erasures. The underlying target is not just the twins.

[project96.py](project96.py) checks the rational constants and the conditional orthogonality argument by finite sums. It compares an exact coupled square to its high-prime projection and independently evaluates the covariance on a two-shift CRT table. No asymptotic conclusion follows from the toy sizes. The original six-blob source inspection is reproducible via **py -3 -B ../../round95/repository/permutation95.py --source** from this folder.
