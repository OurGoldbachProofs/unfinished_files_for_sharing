# Almost-all cancellation at the balanced semiprime cutoff

Let \(x=n-p\ge2\). Let \(P(n)\) count primes \(p\) for which \(x\) is prime, and \(Q_\eta(n)\) primes \(p\) for which \(x=rq\), \(r\le q\) prime, with \(r\ge x^\eta\). Fix \(0<\eta<1/2\), write \(L=\log X\), and use \(H_n=C_n n/\log^2 n\) with \(C_n=C_2\prod_{p\mid n,p>2}(p-1)/(p-2)\). For any \(A>0\), outside at most \(O_{A,\eta}(X/L^A)\) even integers \(X/2\le n\le X\), one has simultaneously
\[
 P(n)=2H_n\left(1+O_\eta\!\left(\frac{\log L}{L}\right)\right),\qquad
 Q_\eta(n)=2H_n\left(\log\frac{1-\eta}{\eta}
                     +O_\eta\!\left(\frac{\log L}{L}\right)\right).
\]
Consequently at \(\eta_*=(1+e)^{-1}\), the bound \(|Q_{\eta_*}-P|\le .013H_n\) holds outside such an exceptional set for all sufficiently large \(X\). The same applies if the physical cutoff is \(r\ge n^\eta\), or if only primes \(x\ge n^\eta\) are included in \(P\). Prime squares have their usual single contribution. This is a dyadic almost-all result, obtained from an earlier unconditional mean-square theorem; it does not give the corresponding estimate on every even integer.

## The mean-square theorem in the required normalization

Use Kaisa Matomäki, *The binary Goldbach problem with one prime of the form \(p=k^2+l^2+1\)*, J. Number Theory 128 (2008), 1195–1210, Lemma 3 on pages 3–4 of the author's version. The lemma sums squared errors over **all** \(n\le X\); the residue classes modulo 6 in the paper's main theorem are unnecessary in this application. Set \(k=1,\ Q_\ell=1,\ a_{1,\ell}=1\). Set \(L_{\rm mark}=\lfloor\sqrt X\rfloor<X^{3/4}\). The condition \(1\le(X/\ell)^{1/2}/(\log(X/\ell))^{A_0}\) holds for large \(X\) at every \(\ell\le L_{\rm mark}\). For any fixed-in-\(n\) coefficients \(|d_\ell|\le1\), the total squared error between the weighted counts of \(p_1\ell+p_2=n\) and
\[
 \sum_\ell d_\ell\,\frac{\mathfrak S_n(\ell,1,1)}{\ell}M_n(\ell),
 \qquad
 M_n(\ell)=\sum_{m=2\ell}^{n-2}\frac{1}{\log(m/\ell)\log(n-m)}
\]
is \(O_{D}(X^3/L^D)\) for any \(D>0\), with \(\beta=3/4\) fixed. The proof on pages 5–6 derives \(\log(m/\ell)\) by the change of variable \(m=\ell p_1\). The singular factor for even \(n\) satisfies \(\mathfrak S_n(1,1,1)=2C_n\). For an odd prime \(r\nmid n\), the extra ratio is \((r-1)/(r-2)\), by replacing its ordinary Euler factor \(1-1/(r-1)^2\) by \(1+1/(r-1)\). For \(r\mid n\) the singular series is zero. The lemma includes those summands; any exceptional actual representation must have \(p_2=r\). [Matomäki, Lemma 3 and its proof](https://users.utu.fi/ksmato/wp-content/uploads/sites/1432/2025/04/Goldbach_k2pl2p1.pdf#page=4)

Apply the lemma three times, to \(d_1=1\) alone and to the prime indicators of each interval below. With \(D=A+6\), Chebyshev's inequality gives at most \(O_A(X/L^A)\) exceptional rows where any of the three absolute errors exceeds \(X/L^3\). Since \(C_n\ge C_2>0\), this tolerance is \(O(H_n/L)\) throughout the dyadic range. The coefficient sequences depend on \(X\) and remain fixed for every row.

## Controlling ordering, the moving cutoff and the main term

Fix \(B=6\), \(Y=X/L^B\), and define the upper and lower mark intervals
\[
 I_+=[X^\eta/L^B,\sqrt X],\qquad
 I_-=[X^\eta,\sqrt X/L^B].
\]
Write \(T_\pm(n)\) for the counts of \(p_1 r+p_2=n\) summed over prime \(r\in I_\pm\). For products \(x\ge Y\) every genuine smaller factor \(r\ge x^\eta\) lies in \(I_+\), since \(x\le X\) and \(x^\eta\ge X^\eta/L^{B\eta}\). Conversely for \(r\in I_-\), \(r\le\sqrt Y\le\sqrt x\) and \(r\ge X^\eta\ge x^\eta\). Such a factor is a genuine smaller factor, uniquely determined including a square. For \(x<Y\) the number of possibilities for \(p\) is \(O(Y)\) on each row, with at most two orientations of any product in the two-prime counts. Thus
\[
 T_-(n)-O(Y)\le Q_\eta(n)\le T_+(n)+O(Y).
\]
These inequalities also hold for the \(n^\eta\) cutoff, because \(n\in[X/2,X]\) and its smaller factor is never below \((X/2)^\eta\). If the single prime complement is also cut at \(n^\eta\), at most \(X^\eta=o(H_n/L)\) choices are lost.

For each \(\ell=1\) or prime \(r\in I_+\), discard \(m<Y\) or \(n-m<Y\) from \(M_n(\ell)\). Their total is \(O(Y)\), uniformly, because both positive logarithms are at least \(\log2\). In the remaining interval \(\log m,\log(n-m)=L+O(\log L)\), \(m\ge2\ell\), and \(\log(m/\ell)=(1-u)L+O(\log L)\) with \(u=\log\ell/L\le1/2\). Hence uniformly
\[
 M_n(\ell)=\frac{n}{L^2(1-u)}\left(1+O\left(\frac{\log L}{L}\right)\right).
\]
For prime \(\ell=r\) the coefficient \(1/(1-u)\) must be retained throughout the prime sum. Dropping prime divisors of \(n\) from either interval costs \(o(1/L)\) in this bounded reciprocal-prime sum, as there are \(O_\eta(1)\) such factors and \(r\ge X^\eta/L^B\). The extra factor \((r-1)/(r-2)=1+O(1/r)\) likewise changes it by \(o(1/L)\). By the PNT and partial summation, on either interval
\[
 \sum_{r\in I_\pm\ {\rm prime}}\frac{1}{r(1-\log r/L)}
 =\int_\eta^{1/2}\frac{du}{u(1-u)}
     +O_\eta\left(\frac{\log L}{L}\right)
 =\log\frac{1-\eta}{\eta}+O_\eta\left(\frac{\log L}{L}\right).
\]
Indeed the prime-integral error is \(O_\eta(1/L)\) on the fixed compact exponent range, and moving either endpoint by at most \(B\log L/L\) costs \(O_\eta(\log L/L)\). Replacing \(L^2\) by \(\log^2 n\) in the scalar main term costs only relative \(O(1/L)\). Substitution into the two-sided count and the \(\ell=1\) estimate proves the assertion. At \(\eta_*\) the angular integral equals 1. This supplies a two-sided almost-all version of the one-sided interface identified in [the rough Chen count](astra-rough-chen-170.md).
