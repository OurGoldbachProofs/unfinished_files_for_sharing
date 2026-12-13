# A prime-distribution hypothesis at level 0.83 implies \(G_1(1.59)\)

**Conditional author derivation.** Assume Gaudin's Definition 2.1 at \(\theta=83/100\). Every sufficiently large even \(N\) has more than
\[
\frac{1}{100}\,\mathfrak S(N)\frac{N}{(\log N)^2}
\]
distinct prime summands \(p\) for which \(N-p\) is prime or \(N-p=rq\) with primes \(r\le q\) and \(r\le q^{59/100}\). Here \(\mathfrak S(N)=2C_2\prod_{\ell\mid N,\ell>2}(\ell-1)/(\ell-2)\), twice the \(C_N\) of Guo et al. The argument below extends Gaudin's two-step minorant across \(a=3/2\) by capping the smaller prime of the second subtraction at \(N^{1/3}\). Proposition 6.2 has a different parameter range.

**Hypothesis.** Put \(L=\log N\), \(X=N-N/L\), and \(\mathcal A^*=\{N-p:p\le X,\ p\ {\rm prime},\ (p,N)=1\}\). For every integer \(M\ge1\) and \(A>0\), assume there is \(B=B(M,A)\ge0\) such that, with \(Q=N^\theta/L^B\), every real \(\gamma_d\) supported on squarefree \(d\le Q\), \(|\gamma_d|\le\tau_M(d)\), satisfies
\[
\left|\sum_{(d,N)=1}\gamma_d\left(\#\{n\in\mathcal A^*:d\mid n\}-\frac{\operatorname{li}(X)}{\phi(d)}\right)\right|
\ll_{M,A} NL^{-A}
\]
uniformly in even \(N\ge16\). The proof only needs \(M=2\) and one fixed \(A>2\), for example \(A=4\). This is a distribution assumption for ordinary primes in the single residue \(p\equiv N\bmod d\) at the common endpoint \(X\). All three sieve applications below use this endpoint and residue.

**The minorant.** Fix \(\kappa=237/1000,\ \tau=371/1000,\ b=59/100\). Begin with the \(\mathcal A^*\)-count of \(P^-(n)\ge N^\kappa\); set \(P^-(1)=+\infty\). Subtract each occurrence of either of the following prime prefixes, with the displayed quotient test:

- \(r\mid n,\ N^\tau<r\le\sqrt N,\ P^-(n/r)\ge r\);
- \(rs\mid n,\ N^\kappa\le r\le N^{1/3},\ r<s\le(N/r)^{1/2},\ P^-(n/(rs))\ge s\).

Integers divisible by \(\ell^2\) with prime \(\ell\ge N^\kappa\) cost at most \(\sum_{j\ge\lceil N^\kappa\rceil}N/j^2=O(N^{1-\kappa})\), since the minorant has value at most one. On every other rough integer with at least three prime factors, the smallest two satisfy the second test and cancel the initial one. On a semiprime whose least prime exceeds \(N^\tau\), the first test cancels the initial one. For a remaining semiprime \(n=rq\), \(r\le N^\tau\) and \(q\ge N^{1-\tau}/L\). Since \(b(1-\tau)-\tau=11/100000>0\), this gives \(r<q^b\) for large \(N\). Prime remainders are admissible, nonrough remainders contribute at most zero, and \(n\ge N/L>1\) excludes the unit. Thus the corrected minorant bounds the desired count from below even if a subtraction removes a good remainder.

**Sieve on the three fiber families.** Write \(W_N=\mathfrak S(N)N/L^2\). The local density of an odd prime \(\ell\nmid N\) on \(\mathcal A^*\) is \(1/(\ell-1)\). On a squarefree prefix \(m\) coprime to \(N\) the extra density is \(1/\phi(m)\); use sieve primes \(\ell\nmid mN\). Ignoring primes of \(m\) in a quotient test only enlarges the subtracted upper bound. No prime of \(N\) divides \(n\in\mathcal A^*\). For every fiber use Rosser–Iwaniec weights of level \(D_m=Q/m\). The exact remainder involves \(m\delta\mid n\), with squarefree \(d=m\delta\le Q\) and \((\delta,mN)=1\). For a fixed \(d\), each divisor \(m\mid d\) gives at most one allowed ordered prime prefix. The merged coefficient is bounded by \(\tau_2(d)\) for each family, even though its sieve threshold and weights depend on \(m\). Gaudin's Lemma 4.1 applies to these three families (the ordinary root takes \(m=1\)); its Euler product formula is uniform since the original primes are all at least \(N^\kappa\), all actual thresholds are positive fixed powers of \(N\) or larger, and the prefix length is at most two. Its dimension-one sieve product bound is uniform in \(m,N\), since deleting local primes only reduces the inverse product over any interval. The dimension-one linear sieve therefore gives a uniform \(o(1)\) relative to the natural fiber main-term scale. The total \(1/\phi(m)\)-mass is bounded on these fixed prime exponent intervals.

For the ordinary root at \(z=N^\kappa\), the limiting ratio \(s=\theta/\kappa\) lies strictly between 2 and 4. The normalized lower envelope is \(s e^{-\gamma}f(s)=2\log(s-1)\) on this interval, using \(A(s-1)=2\) also for \(3<s<4\). Thus the root contributes at least \((L_0-o(1))W_N\), with \(L_0=(2/\theta)\log(\theta/\kappa-1)\).

For the upper fibers, write \(x=\log_N r,\ y=\log_N s\). In the first family \(x\in[\tau,1/2]\) and \(D_r\ge N^{\theta-1/2-o(1)}\). Its nominal ratio is at most \(\theta/\tau-1<3\). In the second family \(\kappa\le x\le1/3,\ x\le y\le(1-x)/2\), so \(x+y\le2/3\) and \(D_{rs}\ge N^{\theta-2/3-o(1)}\). The ratio is at most \(\theta/\kappa-2<3\). Use the requested threshold \(r\) or \(s\) whenever it is at most \(D_m\); otherwise lower the threshold to \(D_m\), as in Gaudin's Lemma 4.2. Both cases use the upper envelope \(u e^{-\gamma}F(u)=2\) for the actual ratio \(1\le u\le3\). After the Euler product evaluation the cost per prefix is \((2+o(1))W_N/[\phi(m)\log_N D_m]\). Here \(\log_N D_m=\theta-\log_N m-B\log L/L\), uniformly bounded away from zero. Replacing it by \(\theta-\log_N m\) costs \(o(W_N)\). Prime divisors of \(N\) are ineligible; for the resulting upper main terms extend the nonnegative prime sums to all primes.

The prime number theorem and partial summation give \(dx/x\) from \(1/(r-1)\) and \(dy/y\) from \(1/(s-1)\). The boundaries of the compact triangular region have measure zero and the densities are bounded, so rectangular inner and outer approximations justify these substitutions. The two upper costs in units of \(W_N\), up to \(o(1)\), are
\[
U_1=\int_\tau^{1/2}\frac{2\,dx}{x(\theta-x)}
=\frac{2}{\theta}\log\frac{\theta-\tau}{\tau(2\theta-1)},\qquad
U_2=\int_\kappa^{1/3}\int_x^{(1-x)/2}\frac{2\,dy\,dx}{xy(\theta-x-y)} .
\]
Integrating in \(y\) gives the integrand \(f_2(x)=2\log H(x)/[x(\theta-x)]\), where \(H(x)=(1-x)(\theta-2x)/[x(2\theta-1-x)]\). The count is at least \((L_0-U_1-U_2-o(1))W_N\).

**Directed numerical certificate.** The log derivative of \(H\) is
\[
-\frac1{1-x}-\frac1x-\frac2{\theta-2x}+\frac1{2\theta-1-x}<0
\]
because \(3\theta>2\). Since \(H(1/3)=1\) and \(x<\theta/2\), \(f_2\) is nonnegative and decreasing. For \(h=(1/3-\kappa)/1024,\ x_j=\kappa+jh\), use 1024 left rectangles. For each log argument \(v\ge1\), put \(w=(v-1)/(v+1)\), \(T_-(v)=2\sum_{i=0}^{23}w^{2i+1}/(2i+1)\), \(T_+(v)=T_-(v)+2w^{49}/[49(1-w^2)]\). These give rational lower and upper log bounds. Using \(T_-\) in \(L_0\) and \(T_+\) in \(U_1\) gives \(L_0>2.209962,\ U_1<1.514130\). For \(U_2\), the integer sum
\[
\sum_{j=0}^{1023}\left\lceil 10^{12}\frac{2T_+(H(x_j))}{x_j(\theta-x_j)}\right\rceil
=7282906407860774
\]
gives \(U_2\le h\cdot7282906407860774/10^{12}<0.68516\). Hence the limiting score exceeds \(0.010672>0.01\), absorbing both the sieve errors and the square discard for all sufficiently large even \(N\).

The remaining input is the ordinary-prime single-moving-residue estimate at level \(0.83\) above. The result supplies an eventual threshold under that hypothesis. Source of the sieve framework and notation: F. Gaudin, Definition 2.1 and Lemmas 4.1, 4.2 and 6.1. [Zenodo record 24416482](https://zenodo.org/records/24416482)
