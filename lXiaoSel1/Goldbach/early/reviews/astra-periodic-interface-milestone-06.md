# Independent review of the prime-periodic column and its approximation cost

**Single column — CONDITIONAL PASS on the supplied uniform character explicit formula. Atomic lower bound — PASS for the stated unweighted approximation problem.** The actual signed Vaughan Type II estimate remains open. Neither result establishes a new Goldbach exponent.

## One prime-periodic column

Use \(x=N/2,\ I=(x/2,x],\ Q=(\log x)^L,\ w_h^*=\Lambda(N-h)-b_h^*\), with
\[
 b_h^*=\frac N{\phi(N)}{\bf1}_{(h,N)=1}
 \sum_{\substack{d\le Q\\(d,N)=1}}\frac{\mu(d)c_d(N-h)}{\phi(d)} .
\]
Fix \(u\ge .24,\lambda>0,\delta>0\) with \(u+\lambda/2\le .5-\delta\). For \(M\asymp x^u\), prime \(\ell\asymp x^\lambda\) coprime to \(N\), \(|K|\le1\), and \(|\xi_m|\le\tau(m)^B\), the sum of \(\xi_m K(n\bmod\ell)w_{mn}^*\) over \(m\in(M,2M]\cap((x/2)^{.24},x^{.76}],\ n\in J,\ mn\in I\) is \(O(x/\log^A x)\), uniformly over intervals \(J\) and sufficiently large even \(N\). The constants or threshold may depend on fixed exponents and the comparability windows for \(M,\ell\). The assumed input is \(\psi(y,\chi)={\bf1}_{\chi\ {\rm principal}}y+O(\sqrt y\log^2(qy))\) uniformly for \(y\ge q\ge3\).

For \((m,N\ell)=1\), the reflected character weight is supported on **at most \(\ell-1\)** units modulo \(m\ell\), since its residue modulo \(m\) is fixed. Normalized Parseval and Cauchy give Fourier \(\ell^1\)-norm at most \(\sqrt{\ell-1}\). Transforming both interval ends and applying the assumed explicit formula, including imprimitive characters, costs \(O(\sqrt{x\ell}\log^2 x)\) per row. Here \(m\ell<x\) eventually. Nonunit reflected arguments can only be powers of \(\ell\), at most one in \([x,3x/2)\). The prime principal mean per unit of interval length is
\[
\frac m{\phi(m)}\frac{\ell\bar K-K(a_m)}{\ell-1},\qquad a_m=Nm^{-1}\bmod\ell\ne0 .
\]
Thus \(K(0)\) is included. The summed missing-class defect is \(O_B(x\log^{C(B)}x/\ell)=o(x/\log^A x)\) for fixed \(\lambda>0\).

After expanding the mask over \(r\mid\operatorname{rad}N\), the joint period divides \(\ell d/(m,d)\). CRT leaves the mean \(\mu(d)\bar K\) precisely when \(d\mid m\), with zero mean otherwise. The density \(\sum\mu(r)/r=\phi(N)/N\) cancels the normalization. Incomplete periods cost \(O((N/\phi(N))2^{\omega(N)}\ell Q^2)\) per row, giving \(x^{u+\lambda+o(1)}\) in total. The character error sums to \(x^{1/2+u+\lambda/2}\log^{O_B(1)}x\). Rows with \((m,N)>1,\ell\nmid m\) cost \(x^{u+o(1)}\) by prime-power counting. Multiples of \(\ell\) cost \(x^{o(1)}(x/\ell+x/M)\).

For the divisor tail retain the interval factor \(x/m\). With \(k=\lceil B\rceil\), the inner harmonic divisor moment costs \((\log x)^{2^k}\) and the tail costs \(O_B((\log(2Q))^{2^{k+1}-1}/Q)\). At fixed \(L\), the second logarithmic numerator is absorbed into another \((\log x)^{2^k}\). Thus \(C(B)=2^{k+1}\) and one \(L>A+C(B)+1\) suffice. The judgement concerns the implication from the uniform formula, independently of hosted GRH evidence or local kernel replay.

## Approximation of the physical Vaughan column

Take \(N=2^j,\ M=x^{.35},\ P=x^{.16},\ V=x^{.24}\). For each odd squarefree \(M\le m\le1.05M\) take the odd points \(J\) of \([.64x/M,.80x/M]\), of size \(H=.08x^{.65}+O(1)\). All products lie in \([.64x,.84x]\). On the same interval even \(n\) give \(w^*_{mn}=0\), since the mask vanishes and \(N-mn\) lies strictly between consecutive powers of two. This permits maximal-interval Type I summation of the smooth logarithm and of \(d\le Y_m=x^{.49}/m\). At a repeated row \(a=md\), the summed absolute coefficient is at most \(\sum_{d\mid a}\Lambda(d)/\log x\le .49\), including when the intervals vary.

For the remaining \(R_m(n)=\sum_{Y_m<d\le V,\ d\mid n}\Lambda(d)/\log x\), center the indicators of \(p\mid n\), \(P<p\le2P\), by their exact means on \(J\) and sum them to form \(D\). Then \(\|D\|_\infty=O(1)\). The diagonal covariance is \(\gg1/\log x\) by the prime number theorem. Since \(P^2>V\), all other contributing prime powers are coprime to \(p\). Odd progression counts give their total error \(O(PV/H)=O(x^{-.25})\).

For one atom \({\bf1}_{J_i}K_i(n\bmod q)\), with arbitrary interval, \(|K_i|\le1\) and prime \(q\le x^{.30}\), reindexing odd multiples of \(p\ne q\) gives floor error \(O(q)\) before division by \(H\). The case \(q=2\) costs \(O(1)\) per prime and the possible resonance \(q=p\) costs \(O(1/P)\) after normalization. The total response is \(O(1/P+Pq/H)=O(x^{-.16})\). The coarser \(P^2q/H\) estimate would only rule out a polylogarithmic charge. Exact centering kills a free constant. Thus unweighted mean absolute error \(\le\log^{-3}x\) forces \(\sum_i|a_i|\gg x^{.16}/\log x\), even with row-specific choices and repeated periods. The auxiliary general-\(N\) cleanup correctly absorbs the previously omitted \(Wx^{.86}\) into \(O(Wx^{.93})\) for the stated polylogarithmic envelope \(W\).

This excludes the proposed polylogarithmic triangle budget. It gives no lower bound for the signed bilinear sum and leaves \(w^*\)-weighted fits and cancellation between periods or rows open.

## Reviewed input SHA-256

| Input | SHA-256 |
|---|---|
| Single-column question | 0BECBBFBA6E1E23354B9C1E4BA788C363DB23D6333F7A2FACF3E6198A6B5A8B3 |
| [Single-column proof](../workers/check-grh-periodic-repair-05/parent-answer.md) | 133D2072ED054AAD19DF632147FEC1A92D72DD91779E628D71AB37351B3CD6CA |
| Atomic-norm question | A164D51433D7D53381A078C29E767EEA3C8933A5E0592928891E65F40718827D |
| [Atomic-norm proof](../workers/check-periodic-atomic-norm-06/parent-answer.md) | 3E8152507138933FA6DD24BB31E60C1A0FD3EAD722D1C380724BBAACA21FC698 |
