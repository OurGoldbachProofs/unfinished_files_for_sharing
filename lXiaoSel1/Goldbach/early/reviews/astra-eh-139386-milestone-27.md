# Independent review of the exponent 1.39386

**PASS, paper theorem under L and E.** For every sufficiently large even \(N\),
\[
D_{1,1.39386}(N)>\frac{3001}{999000000}H_N>\frac{H_N}{10^6}.
\]
Here \(D_{1,a}\) counts distinct primes \(p\) with \(N=p+rq\), where \(q\) is prime, \(r=1\) or prime, and \(r\le q^{a-1}\). The normalization is \(H_N=C_NN/\log^2N\) with the singular factor of Review 23. **L** gives \(D_{1,1.4}(N)>(31/500)H_N\) eventually for all even \(N\). **E** is prime-count Elliott–Halberstam at the fixed endpoint \(x\), with \(\theta=999/1000\). For every \(A>0\), some fixed \(B=B(A)>0\) gives
\[
 \sum_{m\le x^\theta/\log^B x}\max_{(v,m)=1}
 \left|\pi(x;m,v)-\operatorname{Li}(x)/\varphi(m)\right|
 \ll_A x/\log^A x
\]
for all sufficiently large \(x\). [Previously reviewed assumptions and local estimate](astra-eh-139390-milestone-23.md)

### Witnesses and uniform row estimate

Set \(b=39386/100000,\ \delta=10^{-8},\ \beta=2/7\) and \(\alpha=(1-\delta)b/(1+b)=656433326769/2323100000000\). Select one source witness for each lost prime. It satisfies \(q^b<r\le q^{2/5}\), excluding \(r=1,\ q=2,\ r=q\). If \(r=2\), then \(q\ge7\) and \(7^{3/8}>2\), while \(b>3/8\). If \(r\mid N\), then \(p=r\), costing at most \(\omega(N)\) distinct primes. The single prime \(p=2\) also costs at most one. For \(r\le N^\alpha\), the product \(rq<r^{1+1/b}\le N^{1-\delta}\) determines \(p\), so this contributes \(o(H_N)\), uniformly since \(C_N\ge C_2>0\). The remaining \(r\) satisfy \(N^\alpha<r<N^\beta\) by \(N>rq\ge r^{7/2}\).

Fix \(Q=N^\theta/\log^{B(40)}N\), \(R=\lfloor\sqrt{Q/r}\rfloor\). The strict inequalities \(0<\alpha<\beta<\theta,\ 3\beta<\theta,\ 6\alpha>\theta\) give uniform growth of \(R,r\) and \(r\le R<q\). Also \(\theta+\beta<2\) keeps the full-row completion \(O(\sqrt{QN^\beta})=o(H_N)\). Review 23's comparison of deleted divisors of \(N\), special density at \(r\), and summed \(O(N/\log^4N)\) error therefore apply on this band. The least common multiple \(k=[d,e]\) is squarefree and has at most \(3^{\omega(k)}=\tau_3(k)\) ordered pairs. The checker's displayed equality for general prime powers requires this restriction. The modulus \(rk\) may contain \(r^2\), already covered by the divisor-convolution bound \(\tau_4(rk)\).

### Integral and certified margin

The exact row factor is \(r^{-1}(1+1/(r-2))\). Taking \(N^\alpha>1000000003\) bounds its relative correction by \(10^{-9}\). Dropping the coprimality restriction only increases the positive prime sum. Uniformly for \(t\in[\alpha,\beta]\), \(\sum_{p\le N^t}1/p=\log\log N+M+\log t+o(1)\). This follows from Mertens' product theorem and convergence of the quadratic remainder. Stieltjes integration with \(F(t)=1/(\theta-t)\) gives
\[
 I=\int_\alpha^\beta\frac{dt}{t(\theta-t)}
 =\theta^{-1}\log\frac{\beta(\theta-\alpha)}{\alpha(\theta-\beta)}.
\]
The uniform error is multiplied by at most \(2\|F\|_\infty+\int|F'|\). Endpoint inclusion costs \(O(N^{-\alpha})\). Thus the loss is at most \((4I+\kappa)H_N\) for every fixed \(\kappa>0\), choosing the row and relative-factor tolerances for that \(\kappa\) and including the summed distribution error. [Mertens' product theorem, equation (3)](https://terrytao.wordpress.com/2013/12/11/mertens-theorems/)

For \(u=\beta(\theta-\alpha)/[\alpha(\theta-\beta)]-1\), the cubic alternating upper bound gives \(\log(1+u)<30967/2000000\). Hence \(I<Y=30967/1998000\). Independent fraction arithmetic verified \((4+10^{-9})(1+10^{-9})(Y+10^{-10})-4Y<10^{-8}\). Fix these tolerances first, then take one threshold putting all remaining errors below \((10^{-6}-10^{-8})H_N\). The strict lower bound follows from \(31/500-4Y-10^{-6}=3001/999000000\). All eight input sizes and hashes matched manifest SHA-256 560876ac18d998564252774bf3e7604f0472fc828eaeeb86585ce3b9b0ac4494. The archived script also passed an independent rerun. Input manifest · Exact execution receipt

### Limit of this transfer

At \(\delta=0\), the logarithm argument \((1998/b-2)/4993\) decreases strictly. The equation \(4I=31/500\) gives \(b_* =1998/[2+4993\exp(30969/2000000)]\). The fourth alternating partial sum at \(0.39385\) and the third at \(0.39386\) certify \(0.39385<b_*<0.39386\). A fixed positive \(\delta\) increases the loss and is needed for the small-product estimate. The infimum is unattained by this argument. Recycling the same lower mass partitions the ideal integral at \(\delta=0\). Positive cutoffs introduce overlaps. Extending the transfer requires a sharper loss estimate or additional lower mass. An unconditional application still requires suitable unconditional inputs for L and E. Li–Liu's stated WEH lower-count implication retains the source qualifications in Review 23. No Lean verification was undertaken.
