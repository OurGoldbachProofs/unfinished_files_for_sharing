# R2. Fixed residue of Omega on rough shifted primes: what precision is needed?

Use \(a=6/25=.24,\ I=(X,2X],\ L=\log X,\ H=\mathfrak S_2 X/L^2\). Set \(H_j=\sum_{m\in R_a,\,\Omega(m)=j}1_{\mathbb P}(m+2)\), \(T=\sum H_j\), \(\omega=e^{2\pi i/3}\). Multiplicity matters; \(X^{5a}>2X\) eventually, so \(\Omega\le4\). Write 
\[
 \Psi=\sum_{m\in R_a}1_{\mathbb P}(m+2)\Re(\omega^{\Omega(m)-1}),\qquad
 \Gamma=\#\{m\in R_a:m+2\text{ prime},\ \Omega(m)\equiv1\pmod3\}.
\]
Then exactly \(\Gamma=H_1+H_4=(T+2\Psi)/3\). Thus a proportion \(\Gamma/T\ge.0015\) suffices given \(T>.320H\) and \(H_4<.000456H\), since \(.0015\cdot.320-.000456=.000024\). This proportion is a target, not a result. The trivial \(\Psi\ge -T/2\) misses it.

## Independent constants

Use the proof of [R1 product-shell mass/BV](../../round01/repository/two-shell.md) or [R2](vaughan-reduction.md) with upper linear sieve at \(D=X^{1/2}/L^B,\ z=D^{1/2}\). For \(j\ge2\), \(H_j\le (4c_j+o(1))H\), where
\[
 c_j=\frac{1}{(j-1)!}\int_{u_i\ge a,\,\sum_{i<j}u_i\le1-a}\prod_{i<j}du_i/u_i.
\]
Substituting \(u_i=a(1+s_i)\) at \(j=4\) gives \(\sum s_i\le1/6\). Write \(s=\sum s_i\), \(t_i=s_i/s\). With uniform t on the two-dimensional simplex (three coordinates summing to 1),
\[
 c_4=\frac1{12}\int_0^{1/6}s^2\,\mathbb E\prod_{i=1}^3(1+s t_i)^{-1}\,ds.
\]
The series is alternating with absolute coefficients \(h_k(t)=\sum_{i+j+\ell=k}t_1^i t_2^j t_3^\ell\), nonincreasing because \(h_{k+1}\le(t_1+t_2+t_3)h_k\). Integrating its fourth-order upper truncation by the elementary simplex monomial formula gives
\[
 c_4\le\sum_{k=0}^4 \frac{(-1)^k}{12(k+3)6^{k+3}}
 \sum_{i+j+\ell=k}\frac{2i!j!\ell!}{(k+2)!}
 =\frac{359}{3149280}<.000114.
\]
Similarly \(c_2=\log(19/6)<1.154\) and, since \((1+s_1)(1+s_2)\ge1+s_1+s_2\),
\(c_3\le\frac12\int_0^{7/6}s/(1+s)\,ds=(7/6-\log(13/6))/2<.198\).
The logarithmic inequalities follow, for instance, from 12 terms of the atanh series with its geometric tail. The [ordinary shifted-prime lower sieve](../../round01/repository/two-shell.md) gives \(T/H\ge4\log(13/12)+o(1)>.320\) eventually. Separately, if using [the sieve seat's signed BFI lower bound](../sieve/r2-bfi.md) with the same a, \(\theta=.5714\), then \(2<\theta/a<4\) and \(T/H\ge (2/\theta)\log(\theta/a-1)+o(1)>1.129\).

## Center on actual rough support, not all shifted primes

Take \(w=\exp(L^{1/3})\), \(\Lambda_w(n)=1_{P^-(n)>w}\prod_{p\le w}(1-1/p)^{-1}\). On each composite shell the model sum is \((\mathfrak S_2+o(1))c_j X/L\) by §4 of [the reduction](vaughan-reduction.md). On the m-prime shell ordinary BV with reduced residue −2 and the same truncated inclusion–exclusion gives this formula with \(c_1=1\); moduli divisible by 2 are omitted. Hence
\[
 \frac{\sum_{m\in R_a}\Re(\omega^{\Omega(m)-1})\Lambda_w(m+2)}{\mathfrak S_2 X/L}
 =1+c_4-(c_2+c_3)/2+o(1)>.324
\]
eventually. In particular one **sufficient but unproved** estimate on unbounded X is
\[
 \sum_{m\in R_a}\Re(\omega^{\Omega(m)-1})(\Lambda_w-\Lambda)(m+2)
 \le .48\mathfrak S_2 X/L.
\]
After the \(o(H)\) prime-power and logarithm correction, this gives \(\Psi/H\ge-.156+o(1)\), enough even with the ordinary .320 lower bound. With the signed BFI input, the .48 may instead be .88 since \((1.129+2(.324-.88))/3>.000456\). This is a scalar comparison centering a multiplicative phase. It does not prove an arithmetic estimate: the phase still equals \(1\) on every sought prime m.

## Source check and scope

[Hughes, arXiv:2612.15815v1, Thm 3](https://arxiv.org/html/2612.15815v1#S1) permits the multiplicative complex function \(f(m)=\omega^{\Omega(m)}1_{P^-(m)>X^{.24}}\) with \(\nu=-2\) and the stated w on both endpoints. Apply first, then multiply by the constant \(\omega^{-1}\) and take real parts, not vice versa. The error \(O_\eta(XL^{-1/2+\eta})\) is larger than \(X/L\). The uniform-subpower sieve of Corollary 10 does not reach the fixed exponent .24, and the Sathe–Selberg clause of Corollary 11 requires \((k-1)/\log\log X\) bounded away from zero, failing for k=1 and 4. The marked estimate is exactly unsupported here (see [R1](../../round01/correlation/zero-band-substitution.md)). Even exact equidistribution modulo 3 up to \(o(\pi(X))\) on **all** shifted primes would be insensitive to changing \(O(X/L^2)\) points in this rough shell. The cited sources do not supply this step; no claim of exhaustive impossibility is intended.
