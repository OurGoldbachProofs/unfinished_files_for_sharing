# Independent review of the conditional exponent 1.39390

**PASS, paper proof under L and E.** For every sufficiently large even \(N\),
\[
D_{1,1.39390}(N)\ \ge\
\frac{5673724635575998142012272466081}
     {44856337870570080605132547079551000}\,H_N
\ >\ H_N/10000 .
\]
Here \(D_{1,a}\) counts primes \(p\) admitting \(N=p+rq\), with \(q\) prime, \(r=1\) or prime and \(r\le q^{a-1}\). Write \(H_N=C_NN/\log^2N\), \(C_N=C_2\prod_{s\mid N,\,s>2}(s-1)/(s-2)\) over primes and \(C_2=\prod_{s>2}(1-(s-1)^{-2})\).

The hypotheses are the eventual lower bound **L**, \(D_{1,1.4}(N)>(31/500)H_N\) for all even \(N\) sufficiently large, and **E**, the following prime-distribution assertion with \(\theta=999/1000\). For every \(A>0\), some fixed \(B(A)>0\) gives, for every sufficiently large real \(x\),
\[
\sum_{m\le x^\theta/\log^{B(A)}x}
\max_{(v,m)=1}|\pi(x;m,v)-\operatorname{Li}(x)/\varphi(m)|
\ll_A x/\log^A x .
\]

## Local sieve

Fix \(A=40\), \(B=B(40)\), \(Q=N^\theta/\log^B N\), \(b=3939/10000\), \(\delta=1/100000\), \(\alpha=(1-\delta)b/(1+b)\), and \(\beta=2/7\). For each prime \(N^\alpha<r\le N^\beta\) coprime to \(N\), take \(R=\lfloor\sqrt{Q/r}\rfloor\). On the actual prime row \(p\le N,\ p\equiv N\bmod r\), \((N-p)/r\) is positive. Its divisibility by an allowed squarefree \(k\) is exactly \(p\equiv N\bmod rk\), also when \(r\mid k\). Thus the base mass is \(\operatorname{Li}(N)/(r-1)\), \(g(s)=1/(s-1)\) for ordinary allowed primes and \(g(r)=1/r\). Odd primes dividing \(N\) and the prime 2 are omitted. The strict inequality \(3\beta<\theta\) puts \(r\le R\) uniformly.

With \(h=g/(1-g)\), Selberg inversion gives \(|w_d|=\prod_{s\mid d}(1+h(s))J_d(R/d)/J(R)\). The numerator sums a subset of \(J(R)\) through the injective map \((a,m)\mapsto am\), where \(a\mid d,\ (m,d)=1,\ m\le R/d\). This proves the bound 1 on the actual weights and the bound \(\tau_3(k)\) on the coefficient grouped by least common multiple.

For the fixed odd-prime model, dividing its Dirichlet series by \(\zeta(1+s)\) gives coefficients with finite absolute logarithmic moment and sum \(1/(2C_2)\). Harmonic summation gives \(J_0(R)=\log R/(2C_2)+O(1)\). Writing \(J=A_0+h(s)B_0\), \(0\le B_0\le A_0\), bounds the increase of \(1/J\) by \((s-1)/(s-2)\) per deleted odd divisor and by \((r-1)^2/[r(r-2)]\) at \(r\). This finite comparison is uniform in the prime factors of \(N\). Uniformly on the band, \(2\log R=(\theta-\log_N r)\log N-B\log\log N+O(1)\). The resulting main term per row is at most \((4+\varepsilon)H_N(r-1)/[r(r-2)(\theta-\log_N r)]\) for each fixed \(\varepsilon>0\).

## Aggregate error and count

Each modulus \(m=rk\le Q\) is coprime to \(N\). Its total error multiplicity is at most \(\sum_{r\mid m,\ r\ {\rm prime}}\tau_3(m/r)\le\tau_4(m)\), including repeated prime factors. For the maximum class error \(E_m\) at the common endpoint \(N\), \(E_m\ll N\tau(m)/m\). The Euler factors of \(\tau_4^2\tau\) at exponent 1 are \(1+32/p+O(p^{-2})\). Mertens' product bound gives \(\sum_{m\le Q}\tau_4(m)^2\tau(m)/m\ll\log^{32}Q\). Weighted Cauchy and E therefore give \(\sum_{m\le Q}\tau_4(m)E_m\ll N/\log^4N=o(H_N)\). Every prime \(q>R\) survives the row sieve. All smaller \(q\) together cost \(O(\sqrt{QN^\beta})=o(H_N)\), completing the full prime-pair upper bound. [Mertens' product theorem, equation (3)](https://terrytao.wordpress.com/2013/12/11/mertens-theorems/)

Charge each lost \(p\) once. Its witness satisfies \(q^b<r\le q^{2/5}\). The cases \(r=1,\,q=2,\,r=q\) cannot be lost. If \(r=2\), the upper inequality forces \(q\ge7\), and \(7^b>2\). Products \(rq\le N^{1-\delta}\) cost \(O(N^{1-\delta})\). If \(r\mid N\), then \(p=r\), giving at most one such \(p\) per prime divisor. The remaining rows lie in the stated band and \(q\ge r^{5/2}>R\) since \(6\alpha>\theta\). All discarded counts are \(o(H_N)\), uniformly since \(C_N\ge C_2\).

Mertens' theorem on the two fixed power endpoints bounds the sum of row weights by \((\log(\beta/\alpha)+o(1))/(\theta-\beta)\). Put \(u=\beta/\alpha-1\) and \(P=u-u^2/2+u^3/3\ge\log(1+u)\). Independent rational arithmetic gives \(M=31/500-4P/(\theta-\beta)\) equal to twice the displayed coefficient. Choosing \(\varepsilon=M(\theta-\beta)/(4P)\) spends exactly \(M/4\) in this majorant. One subsequent threshold makes the combined remaining errors at most \(MH_N/4\).

**Provenance.** All 12 frozen hashes matched, including the executed arithmetic record. Manifest SHA-256 is `21a03cb1bae76ba8053344023aaed297893759c2655a5d153df00495ea2d7494`. The first printed Li–Liu v2 WEH inequality gives E by taking its multiplier exponent \(1\), \(f(1)=1\), and \(y=x\). Theorem 1.3 states L under full WEH. Its lower-count derivation retains the previously recorded range issues. The independently reviewed implication here uses both L and E. The L-only result remains \(G(1.39900)\). No unconditional, GRH-only or Lean conclusion follows from this review. [Li–Liu v2, §1](https://arxiv.org/pdf/2606.05224v2#page=4) · Frozen proof and arithmetic inputs
