# R23 appendix · Below the H scale on a dense tail of the actual prime sample

Use [outer-matching.md](outer-matching.md), including its dependence on Hughes v1 and the same adaptive cells. Assume \(M\to\infty\). The idea of cutting away the lower end of b to price the light lists separately is due to the lead. The bound here is on **large b** and cannot be carried over to \(b=1\).

## 1. Tail statement

Write \(R\to\infty,\ R\le C_0\log M/\log\log M\) with \(C_0>0\) fixed. Restrict the same prime sample to
\[
                          b>y^R .
\]
Let \(T_j(R)\) and \(U_j(R)\) be its actual count and optimal unmatched count, for each fixed \(j=1,2,3\). Define \(A_R=\sum_{b>y^R}1/b\), **over integers supported on \((z,y]\) only**. For K the fixed band count of [outer matching §2](outer-matching.md), we obtain
\[
\begin{split}
 U_j(R)+\left|T_j(R)-c_j H A_R\right|
   &\ll H(1+\log M)^{4K}\exp\{-R\log R+O(R)\},                         \tag{1}\\
 M\exp\{-R\log R-R\log\log R-O(R)\}
   &\ll A_R\ll M\exp\{-R\log R+O(R)\}.                                \tag{2}
\end{split}
\]
All products, true primes and intervals refer to the original dyad. The constants may depend on \(C_0\) and the fixed parameters of the parent result.

Two consequences:
* \(R=\sqrt{\log M}\): \(U_j(R)=o(H)\), yet \(T_j(R)=HM^{1-o(1)}\).
* \(R=\xi\log M/\log\log M\), any fixed \(0<\xi<1\): \(U_j(R)\le H M^{-\xi+o(1)}\), yet \(T_j(R)=H M^{1-\xi+o(1)}\).

In both cases both true signs have asymptotic half the indicated mass, and \(U_j(R)/T_j(R)\le M^{-1+o(1)}\). A lower cutoff \(R=100K\log\log M\) already gives the first pair of conclusions. No assertion of uniformity in K is needed. The unrestricted parent sample still contains unmatched original fixed-power singletons; none is in this tail.

## 2. Price of the tail and of the light bands

As before we may truncate \(b\le B_*=\exp(Y(\log L)^2)\) with error \(O_A(XL^{-A})\) for any fixed A. Write \(s=\log R\). For primes \(p\le y\),
\[
        0\le p^{s/Y}-1\le (R-1)\frac{\log p}Y ,
\]
by convexity. The harmonic logarithm over all window primes is \(\log M+O(1)\); if only \(4(K-1)\) retained bands and two end fragments are allowed it is \(O_K(1)\). Rankin at \(s/Y\), Mertens for \(\sum(\log p)/p\), and \(\sum_{p>z}p^{-2+2s/Y}=o(1)\) thus give, for any such prime set \(\mathcal A\),
\[
 \sum_{\substack{b>y^R\\p\mid b\Rightarrow p\in\mathcal A}}\frac1b
 \le e^{-sR}\prod_{p\in\mathcal A}(1-p^{-1+s/Y})^{-1}
 \ll e^{-R\log R+O(R)}
      \begin{cases} M &\text{full window},\\1&\text{one light list}.\end{cases}       \tag{3}
\]
For the lower bound put \(\eta=1/\log R\), \(J=\lceil R/(1-\eta)\rceil\). Take exactly J primes with multiplicity in \((y^{1-\eta},y]\), and arbitrary primes in \((z,y^{1-\eta}]\). The top harmonic contribution is at least \((\eta/2)^J/J!\) by Mertens and the ordered expansion, since each unordered multiset has at most \(J!\) orders. The lower primes contribute \(\gg M\) independently. These b exceed \(y^R\), and \(J=R+O(R/\log R)\) yields (2).

For fixed \(b\le B_*\), upper-sieve \(X/b<h\le2X/b\), \(P^-(h)>X^{.265}\) and \(hb+\nu\) prime, or the normalized model \(\Lambda_w(hb+\nu)\). The same two-root square estimate as [outer matching §2](outer-matching.md), now on length \(X/b=X^{1-o(1)}\), costs respectively \(O(X/(bL^2))\) prime counts and \(O(X/(bL))\) model weight. At odd \(p\mid b\) there is no second root, but their entire correction is \(\le\exp(O(\Omega(b)/z))=O(1)\); they all exceed w. The Selberg-square endpoint errors \(O(X^{.4+o(1)})\) per b are harmless. We may discard the condition on j for this upper estimate.

Sum these bounds on each light list using (3). This gives the first term on the right of (1) after log normalization, even with arbitrary cell signs. On heavy lists \(b>y^R\) is one more interval per h, so the full transfer still saves sufficiently many powers of L. The higher-power error is negligible. Replacing the log prime weight by L and dividing by L now costs at most
\[
 O\big(H(M/L)e^{-R\log R+O(R)}\big)
\]
by the same fixed-b upper bound on the full window, not merely \(O(H)\). Here and below \(e^{-R\log R}=L^{-O_{C_0}(1)}\); for large \(C_0\) choose Hughes precision in the parent §2 to be \(100+10D+10C_0\) **before** fixing K, and increase w as needed. For \(C_0\le1\) no increase is necessary.

## 3. Continuous signed tail

In the radial formula of [outer matching §4](outer-matching.md), set \(t=v/Y\), \(f(t)=M(-\rho'(Mt))\); this is a probability density. Then
\[
                 Yg(Yt)=-f(t)+\omega(t)-(f*\omega)(t).
\]
By the factorial bounds on \(\rho\) and \(\omega'\) proved there, for \(s=\log R\ge1\),
\[
 \int_0^\infty e^{su} f(u)du\le \exp(O(R)),\qquad
 \int_{\mathbb R} e^{su}\,d|\mathrm D\omega|(u)\le\exp(O(R)).
\]
Indeed the first is bounded by \(\sum_{n\ge0} e^{s(n+1)/M}/n!\), since the f-mass from \(n/M\) onward is at most \(1/n!\); the second includes the unit jump at 1 and is bounded by \(e^s+\sum_{n\ge1}e^{s(n+1)}/n!\). Here \(|\mathrm D\omega|\) denotes the variation measure on the full real line after zero extension. For a translation \(u\ge0\), integration of that variation gives
\[
 \int_R^\infty|\omega(t)-\omega(t-u)|\,dt
 \le e^{-sR}\frac{e^{su}-1}{s}\int e^{sv}\,d|\mathrm D\omega|(v).
\]
Thus \(\int_{RY}^\infty|g(v)|\,dv\ll e^{-R\log R+O(R)}\). The interval discrepancy and class normalizations of the parent §§3–5 are unchanged. Summing this last estimate over h as there bounds the signed model by \(O((X/L)e^{-R\log R+O(R)})\). No atom at zero occurs.

For the unsigned model the same prime-product count gives the leading term \(c_j H A_R\) and, after dividing the log weight, an error
\[
       O\big(H A_R ((1+\log B_*)/L+1/w)\big)+O_A(X L^{-A}).
\]
By (2) and \(M(1+\log B_*)/L=o(1)\) this fits (1). Combining the signed and unsigned estimates with §2 proves the claims.
