# R54 · One exceptional set at super-logarithmic quotients

This is a consequence of the **stated** second estimate in [Hughes v1, Theorems 12 and 36](https://arxiv.org/html/2612.15815v1#S10) and elementary sieve bounds. See [R53 reverse](../../round53/lead/reverse.md) and [R54 reverse-moment](../correlation/reverse-moment.md) for the multiplicative test and its four starts. No growing K, tensor modification, conjectural prime distribution or Lean verification is used.

## 1. Claim and parameters

Write \(L=\log Y,\ \ell=\log L\), fix \(B>0\), a nonzero integer h, \(b,\tau,A\ge0\) and \(0<\epsilon\le1\). Apart from \(O(Y L^{-A})\) integers \(Y<q\le2Y\), **simultaneously** for all
\[
 \ell^{2+\epsilon}\le\log D\le B L,\qquad I\subset(D,2D],\quad
 |I|\ge D L^{-b},\quad m\le L^\tau,\quad r\bmod m
\]
with \(m\ge1,\ (q,h)=(qr+h,m)=1\), we have
\[
 \#\{d\in I:d\equiv r\bmod m,\ dq+h\in\mathbb P\}
  = \left(1+O(\ell^{-\epsilon/10})\right)
    \frac q{\varphi(qm)}\int_I\frac{dt}{\log(qt+h)} .              \tag{1}
\]
This is a uniform absolute exceptional count, also when restricted to prime q. All implied constants may depend on the fixed parameters. The exponent \(2+\epsilon\) applies to **log D**, not D. In particular we do not assert (1) for a bounded power of \(\log Y\). 

Use dyadic slabs \(D_0<d\le2D_0\), \(\log D_0\ge\ell^{2+\epsilon}-\log2\), \(D_0\le2Y^B\); put \(J=\lceil b+6\rceil\). A test in the proof is a nonempty interval \(I_0\) consisting of whole consecutive cells of the \(\lceil L^J\rceil\)-mesh of a slab together with \(m,r\). There are \(O_B(L^{1+2J+2\tau})\) tests. Put \(T=|I_0|/m\gg D_0L^{-J-\tau}\) and \(G(v)=v/\varphi(v)\).

## 2. Missing d and weighted error

Take the constants and four starts in reverse-moment §1 with \(\theta=1/4,\ \kappa=1/10,\ P=100(1+A+b+\tau+J)\); \(\theta\) is now only an upper bound on the bands, independent of D. In that notation \(w=L^{B_2}\) and the consecutive microbands have starting logarithms \(2^i F\ell\). End them at \(z=\exp(2^N F\ell)\), where N is the largest integer with
\[
 2^N F\ell\le
 \begin{cases}
    \ell^{2+\epsilon/2}, &\log D_0\le\ell^5,\\
    \ell^4,& \log D_0>\ell^5 .
 \end{cases}                                                     \tag{2}
\]
The starts \(2^j F\ell,\ 0\le j<4\) obey the restrictions in Hughes v1 at all four output heights of reverse §2. In particular \(\log z\ll\ell^4=o(L^{1/4})\); the four distinct starts cover the progression of bands in (2) because every fourth start index multiplies the starting logarithm by 16. All quantities in Hughes, including K, are **fixed** before Y tends to infinity.

Form \(W(d)\) as in reverse-moment §1, selecting the first color with K occupied bands and its first K occupied bands, using weights \(\prod_i(1+k_i(u))^{-1}\) when the selected prime product a has been removed and \(d=au\). Then \(0\le W\le1\); prior-color failures and skipped indices are tests on u alone. Equation (2) there is unchanged:
\[
 \sum_{Y<q\le2Y}\left|\sum_{d\in I_0,\ d\equiv r(m)}
 W(d)(\Lambda-\Lambda_w)(dq+h)\right|\ll YD_0L^{-P/2}.
\]
Indeed the proof uses no fixed lower power of L for \(\log z\); here there are only \(O_K((1+\log\ell)^K)\) index choices. The q phase, aggregated with u in the variable uq, contributes a divisor-bounded coefficient. Only multiplicative coefficients on a are needed by Perron and unit characters. As in reverse-moment §4, remove prime powers and apply Markov at \(T L^{-2}\) to obtain simultaneous errors \(O(TL^{-2})\) outside \(O(YL^{-A-1})\) exceptions. That removal uses \(O((YD_0)^{1/2+o(1)})\) total log weight per slab, still sufficient here.

The deterministic set \(\mathcal E=\{d\in I_0:d\equiv r(m),\,W(d)<1\}\) has
\[
 |\mathcal E|/T\le
 \begin{cases}
 \ell^{-1-\epsilon/2+o(1)},&\log D_0\le\ell^5,\\
 \ell^{-3+o(1)},&\log D_0>\ell^5 .
 \end{cases}                                                     \tag{3}
\]
In fact repeated primes cost \(O(T L^{-F}+z)\). Otherwise at most \(4(K-1)\) bands occur. Each permitted index set costs the product of the complementary survival fractions \(\ll_K F\ell/\log z\), and the number of choices is \(\ell^{o(1)}\). For this estimate truncate inclusion-exclusion at adjacent orders about \(100\log\ell\): the sum of the omitted-band prime reciprocals is at most \(5\log\ell\) for large Y, so the factorial tail is \(O(\ell^{-100})\), and the floor costs total \(z^{100\log\ell+3}=D_0^{o(1)}\) by (2). The same truncation on \(p\le w\), using that \(p\mid qm\) has no forbidden class for admissible q and otherwise there is exactly one, gives the unweighted model \(TG(qm)(1+O(\ell^{-10}))\) after multiplying by \(\prod_{p\le w}G(p)\ll\ell\). The omitted Euler factors cost \(O_B(L/w)\). Inserting W costs \(O(\ell|\mathcal E|)\). Hence the W-weighted log-prime count is \(TG(qm)(1+O(\ell^{-\epsilon/4}))\) for every test off the common exceptional set.

## 3. A sieve with s growing

Let \(s=\lceil\ell\rceil\). For any s distinct \(d_i\) in the test, put
\[
 H_0=h \prod_i d_i\prod_{i<j}(d_i-d_j),\quad
 y=Y^{1/(10000s)}.
\]
The number of integers \(Y<q\le2Y\) for which every \(qd_i+h\) is prime is bounded by
\[
 Y\left(\frac{C s R_0}{L}\right)^s,\qquad
 R_0=\log\big(3+s^2\log(3D_0)\big),                                \tag{4}
\]
with C fixed independent of s. Ignore primes \(p\le2s\) and \(p\mid H_0\); at each remaining \(p\le y\) exclude the s distinct roots in q, since every output exceeds y. The survival product is at most
\[
 \prod_{\mathrm{used}\ p}(1-1/p)^s
   \le\left(\frac{C}{\log y}\,
      G\left(|H_0|\prod_{p\le2s}p\right)\right)^s
   \le\left(\frac{C' s R_0}{L}\right)^s .
\]
Indeed \(\log(2|H_0|)\ll_h s^2\log(3D_0)\), and \(G(v)\ll1+\log\log(3v)\) by Mertens and splitting at \(\log(3v)\).

For the interval count apply **upper** Bonferroni separately to each block
\(y^{2^{-j-1}}<p\le y^{2^{-j}}\), \(j=0,1,\ldots\), using even order \(100s+2j\). The sum of excluded fractions is at most \(2s\) per nonempty block by Mertens, uniformly since used primes exceed \(2s\). Each local survival product is at least \(e^{-4s}\). The relative excess of the independent block expectation is thus at most
\[
 e^{4s}\frac{(2s)^{100s+2j+1}}{(100s+2j+1)!}
 \le e^{4s}(2e/100)^{100s+2j+1}.
\]
The sum over j tends to zero. The upper polynomials are nonnegative and may be multiplied. Each squarefree modulus f occurs at most once, satisfies
\(f\le y^{\sum_j(100s+2j)2^{-j}}=y^{200s+4}\),
and has at most \(s^{\omega(f)}\le f\) residue classes. All CRT floor errors are therefore \(O(Y^{1/10})\), negligible relative to (4) since \(s\log L=O(\ell^2)=o(L)\). This proves (4) without any constant allowed to depend on a growing dimension.

## 4. Uniform conclusion

Write \(R(q)=\#\{d\in\mathcal E:dq+h\in\mathbb P\}\), \(\eta=|\mathcal E|/T\), and \(\lambda=\ell^{-\epsilon/10}\). Sum the **falling factorial** \((R(q))_s\), applying (4) to each distinct tuple. As \(T\lambda/L\gg s\), the number with \(R(q)>T\lambda/L\) is at most
\[
                    Y (2C s R_0\eta/\lambda)^s.                    \tag{5}
\]
For \(\log D_0\le\ell^5\), one has \(R_0\ll\log\ell\), so the base is at most \(\ell^{-2\epsilon/5+o(1)}\). Otherwise \(R_0\ll_B\ell\), and the base is at most \(\ell^{-1+\epsilon/10+o(1)}\). Consequently (5) is \(O(YL^{-M})\) for **every fixed M**. This absorbs the whole grid union. Reinsert the missing primes using \(0\le1-W\le1_{\mathcal E}\) and divide the weighted count by \(\log(YD_0)+O_h(1)\). The integral has the same relative normalization up to \(O_{B,h}(1/L)\). Finally bracket on the meshes of at most two slabs; their total length error \(O(DL^{-J})\) is harmless. This proves (1).

**Closer endpoint.** With the same K (depending on \(A,b,\tau\), not on D), one may instead take
\[
 \log D\ge\ell^2(\log\ell)^{4K},\qquad \lambda=1/\log\ell .
\]
For \(\log D_0\le\ell^5\), replace the first cutoff in (2) by \(\log D_0/(1000\log\ell)\). The floor error is now \(\le D_0^{.11}\) for large Y. There are \(O_K((\log\ell)^{4K-4})\) possible occupied sets, so the missing fraction is
\(\ll_K \ell(\log\ell)^{4K-3}/\log D_0\ll_K 1/(\ell(\log\ell)^3)\).
The weighted model loss is \(O_K((\log\ell)^{-3})\), and the base in (5) is \(O_K(1/\log\ell)\), still sufficient. The larger slabs use the unchanged second cutoff. This does not remove the second power of \(\ell\): with this direct upper estimate the s-dimensional cost in (4) is paid on every one of the s positions.
