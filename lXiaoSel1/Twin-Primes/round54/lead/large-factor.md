# R54 · A short-interval tail for the largest prime factor of a shifted prime

This is a paper deduction from [R53, in particular (6) and (7)](../../round53/lead/reverse.md). Thus it uses the **printed** [Hughes v1 Theorem 36](https://arxiv.org/html/2612.15815v1#S10) rather than the project modifications in R49–52. Neither of the high-moment extensions of R53 is needed here.

## 1. Cofactor law

Let h be any fixed nonzero integer, \(X\to\infty,\ L=\log X,\ \ell=\log L\). Let \(b,\beta,\tau\ge0,\ 0<\delta<1\) be fixed. Take
\[
 X/L^\beta\le H\le X,\qquad I\subset(T,2T],\quad |I|\ge T/L^b,\qquad
 \log T/\ell\to\infty,\quad T\le X^{1-\delta}.
\]
Write \(p=dq+h\) with p and q primes, \(X<p\le X+H,\ d\in I\). For every \(m\le L^\tau\), and independently prescribed **unit** classes \(p\equiv a,\ q\equiv s\bmod m\), the number of representations is
\[
 (1+o(1))\frac{H}{\varphi(m)^2 L}\int_I \frac{dt}{t\log(X/t)}.            \tag{1}
\]
The assertion is uniform along all such choices, including intervals and classes depending on X. For \(2T<\sqrt{X-h}\) there is no multiplicity: \(q=P^+(p-h)\), the largest prime factor. In particular in the subpower range, summing over all classes and taking \(I=(T,2T]\) gives \((\log 2+o(1))H/L^2\), however slowly \(\log T/\ell\) diverges. Nothing here counts the singleton \(d=1\).

**Proof.** Write \(r=(a-h)\bar s\bmod m,\ Y=X/T\). Only \(q\in(Y/3,3Y]\) occur. Apply R53 on a bounded number of fixed dyads covering these q, with \(D=T\), fixed upper-power allowance \(B>2/\delta\), test exponents increased by fixed amounts, and exceptional exponent \(A>20(1+b+\beta+\tau)\). In particular \(\log Y\asymp L\). For a fixed small \(\eta>0\), get the weight W of R53 on each dyad. These weights may differ from one dyad to another. The growth of T eventually meets every fixed lower cutoff. For prime \(q\equiv s\bmod m\) we have \((qr+h,m)=1,\ (q,h)=1\).

Use (7) there on the interval
\[
 J_q=I\cap((X-h)/q,(X+H-h)/q].
\]
Its common exceptional set per dyad is essential: the interval depends on q. Replace its log-prime denominator by L at relative cost \(O(1/L)\). For lengths below \(T L^{-B_0}\), \(B_0=10(1+b+\beta+\tau)\), use instead the trivial bound \(T L^{-B_0}+1\), choosing the R53 interval exponent \(B_0+1\) and, if needed, increasing A. The total cost of short remainders and of the exceptions (at most \(2T\) integers per exceptional q) is \(o(XL^{-2-b-\beta-2\tau})\); here \(Y=X/T\) and \(T/L^C\to\infty\) for every fixed C. Also \(q/\varphi(qm)=(1+O(1/Y))/\varphi(m)\). The resulting weighted count is, up to relative \(O(\eta)+o(1)\),
\[
 \frac1{\varphi(m)L}
 \int_I\#\{q\text{ prime},\ q\equiv s\bmod m,\
                 (X-h)/t<q\le(X+H-h)/t\}\,dt .
\]
This equals the expression in (1), to the stated accuracy, by the prime number theorem in log-power progressions with arbitrary fixed log savings. The interval for q has length \(H/t\gg Y/L^\beta\).

For clarity the missing weight cannot be discarded just from the ordinary density of the omitted d. For each d in the class r, sieve \(q=s+mn\) on its actual interval, length \(H/(md)\) in n. If \((d,h)>1\) there are no successes for large X. Otherwise R53 (4), with fixed relative tolerance \(1/4\) and cutoff a sufficiently small fixed power of Y, gives the upper bound
\[
 \ll_{\delta,h}\frac{H}{mT L^2}\,G(m)^2\,G_{\bar m}(d),\qquad
 G(m)=m/\varphi(m),\qquad
 G_{\bar m}(d)=\prod_{\substack{p'\mid d\\p'\nmid m}}(1-1/p')^{-1}.       \tag{2}
\]
Indeed primes of m lose both generic roots; primes dividing d outside m lose one. The fixed primes of \(2h\) cost only a constant or make the progression impossible. The bound is independent of the tolerance \(\eta\) defining W. By R53 (6), \(O(\eta |I|/m)\) values of d are affected, even after uniting the bounded number of dyads. The square moment of \(G_{\bar m}(d)\) on this progression is \(O(|I|/m)\) by R53 §5. Cauchy and (2) therefore cost \(O_{\delta,h}(\sqrt\eta)\) relative to (1). Take the upper and lower limits first, then \(\eta\downarrow0\). This proves (1).

## 2. Moving tail

Suppose
\[
           \log D/\ell\to\infty,\qquad D\le X^{1/2}/4 .
\]
Among primes \(X<p\le X+H\), count those with
\[
             q=P^+(p-h),\qquad (p-h)/q\le D .
\]
Then the unrestricted count is
\[
              (1+o(1))\,\frac H L\log\frac{L}{\log(X/D)} .              \tag{3}
\]
In particular it is \((1+o(1))H\log D/L^2\) when \(\log D=o(L)\). The same result holds with \(q>X/D\) instead, and with \(q>p/D\) instead. This is a shrinking, not merely fixed-exponent, tail.

More precisely, set \(r_*\in[1,m]\) to the least positive representative of \((a-h)\bar s\bmod m\). With the two classes of §1 prescribed, (3) divided by \(\varphi(m)^2\) holds whenever
\[
               (m/r_*)G_{\bar m}(r_*)=o(\log D).                       \tag{4}
\]
In particular the assertion is uniform for all unit pairs when \(m=o(\log D)\) and \(m\le L^\tau\), since \(G_{\bar m}(r_*)\le r_*\). Without (4), prescribing **only p** or **only q** in a unit class still gives (3) divided by \(\varphi(m)\) for every \(m\le L^\tau\). One should not silently discard the first admissible cofactor for two large prescribed moduli.

**Proof.** Put \(T_0=\exp(\sqrt{\ell\log D})\), so \(\ell=o(\log T_0)\) but \(\log T_0=o(\log D)\). Partition \((1,D]\) downwards into dyads starting from D and apply (1) to the complete dyads with lower endpoint at least \(T_0\). The error is uniformly relative \(o(1)\) (otherwise take a sequence of failing dyads). The omitted integral is \(O((\log T_0)/L)=o((\log D)/L)\), and the full integral is the logarithm in (3).

For \(1\le d\le 2T_0\) use (2) with T replaced by d and \(Y=X/d\); that elementary sieve did not require d large. On the progression \(d\equiv r_*\bmod m\),
\[
 m\sum_{\substack{d\le 2T_0\\d\equiv r_*\ (m)}}\frac{G_{\bar m}(d)}d
 \ll \log(2T_0)+\log(2m)+(m/r_*)G_{\bar m}(r_*).                      \tag{5}
\]
Indeed separate \(d\le m\). On each dyad \((V,2V]\) with \(V\ge m\), expanding \(G_{\bar m}\) by the squarefree divisors f coprime to m with coefficient \(1/\varphi(f)\) gives a sum \(\ll V/m+\log(2V)\) before the factor \(m/d\). This follows from \(\sum_{f\le 2V}\mu^2(f)/\varphi(f)\ll\log(2V)\) by the Euler product. Summing the geometric endpoint errors gives (5). Hence the omitted integers cost \(o(1)\) relatively under (4). Exchanging the cut at D for either stated threshold only affects \(D/2<d\le 3D\) and costs \(O(H/(\varphi(m)^2 L^2))\) by (1). Throughout this enlarged range \(d<\sqrt{X-h}\) for large X and q is the genuine largest factor.

For fixed a, average (5) over unit s. Put \(g=(a-h,m),\ m'=m/g\). Then \(r_*=g j\) with j uniform among the units in \([1,m']\), including \(j=1\) when \(m'=1\). The average last term is at most
\[
 \frac{m'}{\varphi(m')}\sum_{\substack{j\le m'\\(j,m')=1}}\frac{G(j)}j
 \ll\log(2m')
\]
by the Euler product \(\prod_{\ell'\le m',\,\ell'\nmid m'}(1+\ell'/(\ell'-1)^2)\). This is \(o(\log D)\).

For fixed s, the average over unit a equals
\[
 G(m)\sum_{\substack{j\le m\\(sj+h,m)=1}}\frac{G_{\bar m}(j)}j .
\]
This too is \(\ll_h\log(2m)\). Here is a verification. For bounded m it is immediate. Up to \(V_0=\exp(\sqrt{\log m})\), omit the coprimality test and use \(\sum_{j\le V_0}G(j)/j\ll\log(2V_0)\) and \(G(m)\ll\log\log(3m)\). On a dyad \(V\ge V_0\), expand \(G_{\bar m}\) as before. For \(f\le\sqrt V\) sieve the variable \(j/f\) using (4) of R53 at a sufficiently small fixed power of V, forbidding the one residue for each prime divisor of m up to the cutoff. Since \((sf,m)=1\), this gives \(\ll V/(fG(m))\) integers: the larger prime divisors change the density by \(1+o(1)\) uniformly as \(\log m\le(\log V)^2\). For \(f>\sqrt V\), trivial counting costs \(\ll V^{3/4}+\log(2V)\) before division by V using \(1/\varphi(f)\ll f^{-1/2}\). The desired bound follows by summing the dyads. This completes the proof, including (3) by taking \(m=1\).

These assertions concern a prime **factor** of \(p-h\), not its primality. The total contribution of very small d was bounded, not evaluated. In particular no individual fixed d, and no twin-prime asymptotic, follows.
