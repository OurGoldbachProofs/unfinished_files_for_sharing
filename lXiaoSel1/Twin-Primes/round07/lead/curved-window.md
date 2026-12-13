# R7 | A genuine signed high-frequency window at fixed shift +2

**Paper reduction.** This does not assume a conjectural parity estimate or the marked Type II preprint. It pays an entire low-frequency region, and arbitrary sparse pieces of the remaining region, for a deliberately *curved* Mellin coordinate. It does not pay the dense signed overlap that remains. These are not the additive arcs or marked tests of the other notes. Savings from different transforms cannot be counted twice.

## 1. Which true coefficients are covered

Use \(I=(X,2X]\), X a large integer, \(L=\log X,\ S=2\prod_{p>2}(1-(p-1)^{-2}),\ H=SX/L^2,\ M_0=X/L\). Write \(\theta(n)=\log(n)1_{\mathbb P}(n)\), \(w=\log L,\ Q=\prod_{\ell\le w,\ \ell\ \mathrm{prime}}\ell\le L^2\) for large X, and put
\[
 \Theta(m)=\theta(m+2)-\frac Q{\varphi(Q)}1_{(m+2,Q)=1}.
\]
All sequences below are on integer m in I; no endpoint smoothing or summation over the shift is imposed. Consider either of

* **P:** \(g(m)=1_{P^-(m)>X^{.265}}(\lambda(m)-.14)\) where \(\lambda=(-1)^\Omega\);
* **E:** \(g(m)=1_{m\in E_2\cup E_3}\xi_{P^-(m)}\) with the .175 cutoff of [R5](../../round05/lead/adaptive-debit.md), for arbitrary real \(|\xi_q|\le 4\), even depending on all the actual hits.

Use the normalized signed error
\[
 Z(g)=\frac1{SM_0}\sum_{m\in I}g(m)\Theta(m).
\]
A sufficient **open** test on unbounded scales is \(Z(g)\le .373\) in case P, or \(Z(g)\le.547\) in case E with \(\xi=1\), or \(Z(g)\le1.225\) for the exact [secant selector](../../round06/literature/third-integer-covariance.md) in case E. The three conditions need not hold together.

Indeed the model term for either choice is \(S\sum_mg(m)+o(M_0)\). For each shell use the ordered factorization, fixing all but the largest prime s. Then \(m=bs\), \(s\asymp X/b\gg X^{1/3}\) when the interval is nonempty, with a possibly shorter interval by ordering. The prescribed row weight is fixed, or the shell is the unweighted one-prime case. SW for the largest prime gives each unit class modulo Q its share, uniformly with arbitrary log savings against \(X/b\), after allowing for \(Q\le L^2\). All factors exceed w. Among the units of each odd prime modulus exactly one class is lost to \(bs=-2\); at 2 none are lost. After multiplying by \(Q/\varphi(Q)\) the Euler factor is \(S_w=2\prod_{2<p\le w}(1-(p-1)^{-2})\). The sum of the reciprocal b with multiplicities is bounded by the bounded prime harmonic sum on the fixed-power range, squared for three factors. Since \(\sum|g|\ll M_0\) and \(S_w\to S\), the model claim follows.

For P there are only one-, two- and three-prime products. The prime number theorem on the ordered simplex gives
\[
 \frac1{M_0}\sum g(m)=\mu+o(1),\qquad
 \mu=.86\log(147/53)-1.14(1+c_3(.265))<-.37383.
\]
Here \(c_3(.265)>.097509522606\) by the [rational replay](../../round06/lead/ratio-check.py); the same two-sided logarithm routine gives \(\log(147/53)<1.020141\). Replacing \(\theta\) by \(L1_{\mathbb P}\) costs \(o(M_0)\) by a two-linear-form upper sieve for all hits \(m,m+2\) rough at a fixed small power. Hence
\[
 (D_{.265}-.14 T_{.265})/H=\mu+Z(g)+o(1).
\]
The [best-axis gate](../../round06/sieve/r6-parity-axis.md) shows that \(.43 T_{.265}-C_{3,.265}\) already exceeds \(.0004H\) for large X. I checked the selection of the third exponent in that calculation: the omitted interval of losing choices is exactly where \(R(1-t-u)>R(t)\); the gaining boxes choose one winning axis without counting its permutations twice. The 512-cell outward replay passed. The criterion on Z would therefore give genuine twin hits; it has not been proved. For E, replacing \(\theta\) by \(\Lambda\) costs \(O(\sqrt X L^2)\), so \(Z(g)=D(\xi)+o(1)\) in the R6 notation, with [updated thresholds](marked-frequency-transfer.md).

## 2. Exact window and the new gap

Define
\[
 \widehat f(\tau)=\frac1X\sum_{m\in I} f(m) e^{i\tau\log((m+X)/X)}.
\]
Take an even real test \(\psi\in C_c^\infty(-1/4,1/4)\), \(\psi(0)=1\), with transform \(\widehat\psi(s)=\int\psi(y)e^{-isy}\,dy\). Fix \(0<\delta<1/30,\ 0<\eta<1/6\). Let
\[
 T=X^{13/15-\delta},\qquad
 \mathcal A=\{\tau:T<|\tau|\le X L\}.
\]
For **every** measurable set \(\mathcal B\subset\mathcal A\) with length at most \(X^{1/6-\eta}\), even chosen from the data,
\[
 \boxed{Z(g)=\frac{L}{2\pi S}\operatorname{Re}
     \int_{\mathcal A\setminus\mathcal B}
       \widehat\psi(\tau/X)\widehat g(\tau)
                    \overline{\widehat\Theta(\tau)}\,d\tau+o(1).}       \tag{1}
\]
A uniform upper estimate on this remaining **signed** integral after normalization, at any of the matching budgets above, would suffice. These thresholds are constants on the normalized scale, not claims of a vanishing error.

For the exact starting identity integrate over all real \(\tau\). Inversion gives the kernel \(\psi(X\log((m+X)/(n+X)))\); if \(m\ne n\) then the argument has absolute value at least \(1/3\), so the kernel is the Kronecker delta. This also fixes the factor L in (1).

For any real \(U\ge1\), a spacing estimate gives
\[
 \int_{|\tau|\le U}|\widehat f(\tau)|^2\,d\tau
    \ll \frac{X+U}{X^2}\sum_{m\in I}|f(m)|^2.                  \tag{2}
\]
For example dominate the cutoff by a constant times a Gaussian at scale U, expand, and bound each absolute row sum by \(\ll U\sum_{j\ge0}\exp(-c U^2 j^2/X^2)\ll U+X\). Thus the range above \(XL\) is negligible by dyadic summation and Schwartz decay, since \(g\ll1\) and \(\Theta\ll L\).

## 3. Payment of the whole low range via the output alone

For each fixed A,
\[
 \int_{|\tau|\le T}|\widehat\Theta(\tau)|^2\,d\tau\ll_{A,\delta} L^{-A}. \tag{3}
\]
Only the true prime **output** requires a short-interval theorem, not the rough Liouville sequence. Use [Guth--Maynard, Corollary 1.4](https://arxiv.org/pdf/2405.20552#page=3) on intervals of length \(\asymp X/T=X^{2/15+\delta}\). Their integer-start exception and relative error are smaller than every fixed inverse power of L. Passing to log weights changes a count times the left log by \(O((X/T)^2/X)\) using the trivial number of points. The model has its mean one on each complete Q-block, so every such interval has model error \(O(Q^2)\).

Here are details for the varying intervals. Write \(y_m=\log((m+X)/X)\), and convolve the measure \(X^{-1}\sum\Theta(m)\delta_{y_m}\) with the indicator of an interval of length \(1/T\). Its Fourier multiplier has magnitude \(\gg1/T\) on \([-T,T]\). By Plancherel the left side of (3) is
\[
 \ll (T/X)^2\int_{\mathbb R}
       \left|\sum_{u<y_m\le u+1/T}\Theta(m)\right|^2du.
\]
Except for an edge set of u of length \(O(1/T)\), the intervals contributing have untruncated integer-side length \(X e^u(e^{1/T}-1)\asymp X/T\). The two truncated edges cost \(O(L^2/T)\). Round the starting value \(X(e^u-1)+2\) down to an integer; the length changes by at most one. Cover all lengths by a fixed grid of \(O(L^{A+10})\) choices, spacing at most \((X/T)L^{-A-10}\), plus at most two units of rounding. For each grid length apply the cited result with exponent slack \(\delta/2\) and all needed dyadic starting ranges. Take the union of exceptional starts; \(du\ll dx/X\) transfers it to measure \(O(L^{-A-8})\) for large X. The grid discrepancy is \(O((X/T)L^{-A-9}+L)\) by the pointwise bound. These facts prove (3); by (2) and Cauchy it pays the claimed low portion of (1).

## 4. Curvature gives a power bound on both high-frequency factors

Uniformly on \(\mathcal A\),
\[
 \max(|\widehat g(\tau)|,|\widehat\Theta(\tau)|)\le X^{-1/12+o(1)}.    \tag{4}
\]
This is the reason for centering the logarithm at \(-X\) rather than zero: the product phase is not separable into arbitrary scalar coefficients.

First let \(M\ge N\), \(MN\asymp X\), \(N\gg X^{1/6}\). With scalar coefficients of magnitude \(X^{o(1)}\), sum
\[
 \sum_{m\asymp M,\ n\asymp N,\ mn\in I'}
   a_m b_n\exp(i\tau\log(mn+C)),
 \qquad C=X\ \text{or}\ X-2,
\]
on dyadic subintervals, \(I'\) an interval of scale X. This sum is \(\ll X^{11/12+o(1)}\). Apply Cauchy to remove \(a_m\), and the length-R differencing inequality in n, \(R=\lfloor X^{1/6}/10\rfloor\) or a smaller fixed multiple to have \(R\le N\). Outside the interval use zeros. For each \(1\le r\le R\) and n, the m variable after differencing is in an interval. Its phase has second derivative of modulus
\[
 |\tau|\left|\frac{(n+r)^2}{(m(n+r)+C)^2}
                 -\frac{n^2}{(mn+C)^2}\right|
 \asymp\frac{|\tau| r}{NM^2},
\]
since the derivative in n of \(n^2/(mn+C)^2\) is \(2nC/(mn+C)^3\). The second-derivative estimate bounds that m sum by
\(O(\sqrt{|\tau|r/N}+M\sqrt{N/(|\tau| r)})\).
Consequently the square of the original sum divided by \((MN)^2\) is
\[
 \ll X^{o(1)}
 \left(R^{-1}+\frac{\sqrt{|\tau|R/N}}{M}
                   +\sqrt{\frac{N}{|\tau|R}}\right)
 \le X^{-1/6+o(1)}.                                              \tag{5}
\]
Indeed \(N\ll X^{1/2}\), \(T>X^{5/6}\), \(|\tau|\le XL\). The interval cutoff survives Cauchy in the second-derivative test. The short shifts r are introduced **after** eliminating \(a_m\), not by summing absolute values of m terms first.

To apply (5) to a prime sum use the exact Vaughan identity, with \(U=V=X^{1/6}\),
\[
 \Lambda=\Lambda_{\le V}+\mu_{\le U}*\log
    -\mu_{\le U}*\Lambda_{\le V}*1+\mu_{>U}*(\Lambda_{>V}*1).
\]
On the relevant interval the first term vanishes. The last term is covered by (5), after dyadic partition and interchanging axes when necessary. The middle terms have a free (or log-weighted) variable s, with other factor \(d\le X^{1/3}\). For fixed d the second derivative of \(\tau\log(ds+C)\) is comparable in modulus to \(|\tau|d^2/X^2\); the bound after partial summation is
\(X^{o(1)}(\sqrt{|\tau|}+X/(d\sqrt{|\tau|}))\).
Summing d costs \(X^{5/6+o(1)}\) or less. Prime powers are negligible. This proves the theta estimate (use \(n=m+2,\ C=X-2\)) and also the prime part of P by partial summation with \(1/\log m\). The Q-periodic model costs at most \(X^{1/2+o(1)}\) before division by X, by the same second-derivative test on each residue class.

For the two- and three-prime shells write \(m=qh\) using the least prime q, and h a prime or an ordered product of two primes. The restriction \(q\le P^-(h)\) can be separated at a factor \(O(L)\): expand the indicator of the nonnegative interval in the difference \(P^-(h)-q\) on a cyclic group of size \(8X\), taking representatives of absolute value at most \(4X\). Its discrete Fourier coefficients have total absolute sum \(O(1+\sum_{j\le4X}1/j)\) by the geometric sum formula. Each resulting factor is a scalar function of q or h, preserving the bounded weights. Ordering within h is already a function of h. Both coordinates are above \(X^{.175}\) and \(qh\asymp X\), so (5) applies to each separated sum. This proves (4), including ties and adaptive q coefficients.

Finally \(\mathcal B\) costs at most \(O(L X^{1/6-\eta}X^{-1/6+o(1)})=o(1)\) by (4). There is no sum over competing choices of \(\mathcal B\). The complement can still have length \(\asymp XL\); taking absolute values with (4) on that whole set would not solve the signed problem.
