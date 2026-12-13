# Mean signs in two Liouville-weighted reflected prime rows

Fix \(1/3\le T<1/2\). For \(n\ge2\), write \(\lambda(n)=(-1)^{\Omega(n)}\), counting prime factors with multiplicity. Put \(M_T(n)=\sum_{\ell^e\parallel n,\;\ell\le n^T}e\). Define two separate weights
\[
 f_0(n)=\lambda(n)1_{\Omega(n)\le2},\qquad
 f_T(n)=\lambda(n)(1_{M_T(n)=0}-1_{M_T(n)=1}).
\]
Let \(S_i(N)=\sum_{p\ {\rm prime},\,p\le N-2} f_i(N-p)\). The full-row projector identity is \(2D_{T/(1-T)}=A_T-S_T\) with \(A_T=\sum_{p\le N-2}1_{M_T(N-p)\le1}\). All means below are unconditional. They use the ordinary prime number theorem and partial summation only. [Full-row identity](small-factor-projector-163.md) · [Unconditional prime-counting estimates of Dusart](https://arxiv.org/abs/1002.0442)

**Theorem.** Write \(L=\log X\) and \(c_T=\log((1-T)/T)\). Then
\[
\begin{aligned}
 \sum_{\substack{N\le X\\2\mid N}}S_0(N)
   &=\frac12\,\frac{X^2\log L}{L^2}+O(X^2/L^2),\\
 \sum_{\substack{N\le X\\2\mid N}}S_T(N)
   &=\frac{c_T-1}{2}\,\frac{X^2\log L}{L^2}+O_T(X^2/L^2).
\end{aligned}
\]
In particular the proposal \(S_0(N)=o(N/\log^2N)\) on all even integers is false. Even \(O(N/\log^2N)\) is false. The second mean is negative throughout the stated range, since \(c_T\le\log2<1\). Its sign is compatible with the desired *upper* bound on \(S_T\) for each even integer. The mean by itself cannot establish such a pointwise upper bound.

## The balanced product count with a fixed lower cutoff

For \(0<a<1/2\), let \(B(Z,a)\) count products of two primes \(q\le s\), \(qs\le Z\), \(q>Z^a\), with multiplicity counted through the factorization of the product. Uniformly for \(a\) in a fixed compact subinterval of \((0,1/2)\),
\[
 B(Z,a)=\frac{Z}{\log Z}\log\frac{1-a}{a}
       +O\!\left(\frac Z{\log^2Z}\right).
\]
Indeed, sum \(\pi(Z/q)-\pi(q)+1\) over \(Z^a<q\le\sqrt Z\). The term involving \(\pi(q)\) is at most \(\pi(\sqrt Z)^2\ll Z/\log^2Z\). The ordinary estimate \(\pi(u)=u/\log u+O(u/\log^2u)\) gives total error \(O(Z/\log^2Z)\) on replacing the other prime count by its leading term, since \(\sum_{Z^a<q\le\sqrt Z}1/q=O(1)\). Partial summation in the \(q\) variable now replaces
\(\sum_q [q\log(Z/q)]^{-1}\) by the integral of \([v\log v\log(Z/v)]^{-1}\) with an error \(O(1/\log^2 Z)\), using \(\pi(v)=\operatorname{li}(v)+O(v/\log^2v)\). Set \(t=\log v/\log Z\); the dimensionless integral is \(\int_a^{1/2}dt/[t(1-t)]=\log((1-a)/a)\). Including either endpoint changes the result by \(O_a(Z^{1-a})\) at most. Equal large factors are included.

## Prime, balanced-pair and skew-pair contributions on the odd integers

In this section \(L=\log Y\). The total number of odd semiprimes up to \(Y\), including prime squares, is
\[
 \frac YL\log L+O(Y/L).
\]
For completeness, take the smaller prime \(r\le Y^{1/8}\) first and keep \(r\) odd. The inner count is \(\pi(Y/r)-\pi(r)+1\), with an immaterial unit correction for \(r\) when necessary. The dominance correction costs \(O(Y^{1/4})\). Write \(v=\log r/L\). The leading term per \(r\) is \(Y/[rL(1-v)]\); summed PNT errors are \(O(Y\log L/L^2)\). Replacing \(1/(1-v)\) by 1 costs \(O(Y/L)\), by \(\sum_{r\le Y^{1/8}}(\log r)/r\ll L\). The remaining reciprocal prime sum equals \(\log L+O(1)\). For \(Y^{1/8}<r\le\sqrt Y\), the same upper prime bound and the bounded reciprocal-prime mass on this exponent interval give \(O(Y/L)\).

The number of semiprimes with both factors above their own product's threshold \(n^T\) is \(O_T(Y/L)\). Discard \(n<Y/L^2\) at cost \(Y/L^2\), and majorize the remaining count by \(B(Y,T(1-2\log L/L))\). Hence skew semiprimes, whose smaller prime is at most \(n^T\), have count \(Y\log L/L+O_T(Y/L)\). Primes have count \(O(Y/L)\). For \(f_0\) the semi­primes all have sign \(+1\) and the primes have sign \(-1\).

## Triples with precisely one prime factor at most their own product's \(T\)-power

Let \(C_T(Y)\) count odd \(n\le Y\) with \(n=rqs\), \(r\le n^T<q\le s\), all prime. We claim
\[
 C_T(Y)=c_T\,\frac{Y\log L}{L}+O_T(Y/L).
\]
Take \(\delta=(1-2T)/4\), so \(0<\delta<T\) and \(T/(1-\delta)<1/2\). Discard all \(n<Y/L^2\), at cost \(Y/L^2\). For the portion \(r>Y^\delta\) we must have \(r\le Y^{1/3}\), with \(q>(Y/L^2)^T\) and \(q\le\sqrt{Y/r}\). The count of \(s\) is at most \(O(Y/(rqL))\) since \(Y/(rq)\ge\sqrt{Y/r}\ge Y^{1/3}\). Both prime reciprocal sums, over \(Y^\delta<r\le Y^{1/3}\) and \((Y/L^2)^T<q\le\sqrt Y\), are \(O_T(1)\). Thus this entire part costs \(O_T(Y/L)\).

For each odd \(r\le Y^\delta\), set \(Z=Y/r\) and \(v=\log r/L\). On the retained range this \(r\) is necessarily below \(n^T\), while the large-factor requirement is bounded below and above in the count by imposing \(q>Y^T\) and \(q>(Y/L^2)^T\), respectively. When forming these comparisons with *all* products \(qs\le Z\), the two accumulated low-product end errors together are \(O(Y/L^2)\): under either cutoff both large primes exceed \(Y^\delta\), so each counted \(n=rqs\) has a unique small \(r\). Only odd products occur. Apply the balanced product formula with
\[
 a=\frac{T}{1-v}\quad\text{or}\quad
 a'=\frac{T(1-2\log L/L)}{1-v}.
\]
Both lie in a fixed compact subinterval of \((0,1/2)\) once \(Y\) is large enough depending on \(T\). Replacing \(a'\) by \(a\) in the smooth logarithmic coefficient costs \(O_T(\log L/L)\) per unit \(Z/\log Z\). Summing over \(r\) gives \(O_T(Y(\log L)^2/L^2)=O_T(Y/L)\). The resulting main term is
\[
 \frac{Y}{L}\sum_{\substack{r\le Y^\delta\\r\ {\rm odd\ prime}}}
       \frac{F_T(v)}r,\qquad
 F_T(v)=\frac{1}{1-v}\log\frac{1-v-T}{T}.
\]
Here \(F_T(0)=c_T\) and \(F_T(v)=c_T+O_T(v)\) for \(0\le v\le\delta\). Use \(\sum1/r=\log L+O_T(1)\) and \(\sum(\log r)/r=O(L)\) to obtain the claim, including the stated error term.

Three factors strictly above \(n^T\) have product greater than \(n\). Thus on \(M_T=0\) the weight \(f_T\) is \(-1\) on primes, \(+1\) on balanced pairs. On \(M_T=1\) it is \(-1\) on skew semiprimes and \(+1\) on exactly the counted triples. Higher ranks give zero. Repeated prime factors obey the same identities: a prime square is a balanced pair, a repeated small factor is excluded from the one-small-factor class, \(q=s\) was allowed in \(C_T\), and prime cubes at \(T=1/3\) have three small factors by the closed threshold. A rough separate estimate on the retained range for triples with \(q=s\) is \(Y\sum_{k>(Y/L^2)^T}1/k^2\ll Y^{1-T}L^{2T}\). All endpoint inclusions have therefore been accounted for. Combining the counts, for either weight
\[
 F_i^{\rm odd}(Y):=\sum_{\substack{2\le n\le Y\\n\ {\rm odd}}}f_i(n)
   =a_i\,Y\log\log Y/\log Y+O_T(Y/\log Y),\qquad
 a_0=1,\quad a_T=c_T-1 .
\]

## Summing the reflected rows and the half singular series

For \(p\) odd, the parity condition on \(p+n\) requires exactly \(n\) odd. The single prime \(p=2\) contributes \(O(X)\) in absolute value, since \(|f_i|\le1\). Sum \(F_i^{\rm odd}(X-p)\) over odd primes \(p\le X-2\). The end \(0\le X-p<X/(\log X)^3\) costs \(O(X^2/(\log X)^3)\) even by the trivial bound on each summand. Elsewhere, putting \(L=\log X\) again, \(\log(X-p)=L+O(\log L)\) uniformly. Replacing the slowly varying main quotient by \(\log L/L\) incurs \(O((\log L)^2/L^2)\) per unit \(X-p\); the explicit error term in \(F_i^{\rm odd}\) is \(O_T((X-p)/L)\). Finally
\[
 \sum_{p\le X}(X-p)=\int_2^X\pi(t)\,dt
  =\frac{X^2}{2L}+O(X^2/L^2).
\]
These estimates prove both assertions of the theorem, with the coefficient \(1/2\) coming from the triangular summation range. Subtracting the results at \(X/2\) gives dyadic sums with factors \(3a_i/8\) in front of \(X^2\log L/L^2\).

For the paper's normalization \(H_N=C_NN/\log^2N\) on even \(N\),
\[
 C_N=C_2\prod_{\ell\mid N,\ell>2}
 \left(1+\frac1{\ell-2}\right),\qquad
 C_2=\prod_{\ell>2}\left(1-\frac1{(\ell-1)^2}\right).
\]
The mean of \(C_N\) **over even integers** is 1. Indeed put \(g(d)=\prod_{\ell\mid d}(\ell-2)^{-1}\) for odd squarefree \(d\), zero otherwise, and \(g(1)=1\). Expand \(C_N=C_2\sum_{d\mid N}g(d)\). For each fixed odd \(d\), the fraction of even integers divisible by \(d\) tends to \(1/d\) and is bounded by \(2/d\) when averaging integers up to \(X\). The series \(\sum g(d)/d=\prod_{\ell>2}(1+1/(\ell(\ell-2)))=1/C_2\) converges. Dominated convergence proves the mean claim. Partial summation or dyadic integration gives
\[
 \sum_{\substack{X/2<N\le X\\2\mid N}}H_N\log\log N
  \sim\frac{3}{16}\,\frac{X^2\log\log X}{\log^2 X}.
\]
The quotient of the respective dyadic sums tends to \(2\) for \(S_0\) and \(2(c_T-1)\) for \(S_T\). Because this quotient is a positive-weighted average of \(S_i(N)/(H_N\log\log N)\), in every sufficiently large dyadic interval some even integer has the first ratio at least \(2-o(1)\), and some (possibly different) even integer has the second ratio at most \(2(c_T-1)+o(1)\). The same comparison with \(N\log\log N/\log^2N\) gives identical mean constants without any singular series. Thus the proposed uniform \(S_0=o(N/\log^2N)\) contradicts a leading term larger by \(\log\log N\); uniform two-sided \(S_T=o(H_N)\) would also be false. No fixed-\(N\) Goldbach or distribution conjecture entered this argument.
