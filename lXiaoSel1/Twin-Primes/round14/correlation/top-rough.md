# R14 | A sharp one-sided constant on the rough part of the top conductor strip

**What is bounded.** At residue \(-2\) on actual primes, after Euler inversion, the rough part of the upper conductor strip contributes at most \((c_*+o(1))N\), where
\[
                     .91104<c_*<.91117 .
\]
This uses classical distribution, not Hughes or GRH. The **other** part, including the lower conductors, still needs a one-sided bound \(<(1-c_*)N\) by a fixed margin. In particular, **this is not a bound of .91117 on the total correction** and does not prove a positive fraction for twins. A companion [saturation calculation](top-saturation.md) explains why the particular distribution and band tests alone cannot supply that margin. The split is one explicit choice, not a canonical percentage of work completed.

## 1. Which functional is being split?

Keep \(N\to\infty,\ L=\log N,\ Y=N+2,\ m=n+2,\ S=2\prod_{p>2}(1-(p-1)^{-2})\). Use the kernel K and its inverse weight b of [Turán window §§1–3](../../round13/correlation/turan-window.md); \(0\le b\le1\), supported up to N, variation at most two, integral \(K(1)=(1+o(1))N\). Put
\[
 Z=\sqrt L,\qquad z=\exp Z,\qquad P=z^2,\qquad F=Y/P.
\]
For odd d, take
\[
 \begin{aligned}
 C_d&=S\prod_{p\mid d}(p-1)/(p-2),\\
 J_F(d)&=C_d\sum_{s\le F/d,\ (s,2d)=1}
             \frac{\mu^2(s)}{\prod_{p\mid s}(p-2)},\\
 J_*(d)&=\log(F/d)+\gamma_{\rm E}+\log 2+\sum_{p\mid d}\frac{\log p}{p-1},\\
 R_F(m)&=\sum_{d\mid m}\mu(d)\big[J_F(d)-J_*(d)\big]\quad(m\ {\rm odd}).
 \end{aligned}
\]
Take \(R_F=0\) on even m. The sum in \(J_F\) is empty for \(d>F\). Define, for the **true** von Mangoldt weight,
\[
 \begin{aligned}
 \mathcal U_{\le F} &= \sum_{f\le F,\ f\ {\rm odd\ squarefree}}
        \frac{\mu(f)}{\prod_{p\mid f}(p-2)}U_f,\\
 \mathcal C &= S^{-1}\sum_{n}b(n)\Lambda(n)1_{P^-(m)>z}R_F(m),\\
 \mathcal R &= \mathcal U_{\le F}
          + S^{-1}\sum_{n}b(n)\Lambda(n)1_{P^-(m)\le z}R_F(m).
 \end{aligned}                                                    \tag{1}
\]
Here \(U_f\) is the primitive nontrivial zero sum with the phase \(\bar\psi(-2)\) and the kernel K. Then
\[
       L^2\pi_2(N)=S\,[K(1)-\mathcal C-\mathcal R]+o(N).           \tag{2}
\]
Indeed [Euler §2](../../round13/correlation/turan-euler.md) before using any strip estimate gives
\[
 S\mathcal U_{\le F}=S K(1)-\sum_{n,\ m\ {\rm odd}} b(n)\Lambda(n)
                        \sum_{d\mid m}\mu(d)J_F(d)+o(N),
\]
and \(\sum_{d\mid m}\mu(d)J_*(d)=\Lambda(m)-1_{m=p^j}\log p/(p-1)\). Higher powers, that correction, and comparison of the weighted true sum to \(L^2\pi_2(N)\) are as in the cited notes. The coefficient comparison of [Euler §5 (6)](../../round13/correlation/turan-euler.md) also applies on \(f\le F\) because \(Y/f\ge e^{2\sqrt L}\); it uses only PNT, not the Hughes-dependent deletion there. Thus \(\mathcal C+\mathcal R-\mathcal U_{\le F}\) is exactly the original Turán contribution of \(f>F\), normalized by S, up to \(o(N)\). No split by individual zeros is used on the rough part. In particular the phase on a single zero was **not** shown small.

## 2. A fixed-scale reduction with no absolute divisor loss

On \(P^-(m)>z\) write
\[
      \Theta(m)=2-\sum_{\substack{p\mid m\\ z<p\le z^2}}
                      (2-\log p/Z).
\]
Then
\[
 \mathcal C=\frac{Z}{S}
       \sum_n b(n)\Lambda(n)1_{P^-(m)>z}\mu(m)\Theta(m)+o(N).       \tag{3}
\]

Here are the details. On rough d and \(d\le F\), the convolution proof of [Euler (2)](../../round13/correlation/turan-euler.md) has
\[
       |J_F(d)-J_*(d)|\ll(F/d)^{-1/8}.
\]
This time use the \(1/4\)-moment of the coefficients of \(H_d\), uniformly bounded: the factors off \(2d\) cost a convergent product and the large divisors \(p\mid d\) cost \(\exp(O(L z^{-3/4}))\); \(C_d\) is bounded as well. This holds even at \(F/d=1\), unlike an arbitrary log-saving estimate there.

Write \(B=m/d\). For \(B>P\), \(F/d=YB/(Pm)\ge B/P\). The part \(B>P^2\) costs \(O(NL^2 P^{-1/8})\) by the divisor first moment. For \(P<B\le P^2\), \(P^-(B)>z\), the total contribution is bounded by
\[
 \ll N\sum_{P<B\le P^2,\ P^-(B)>z}
               \frac{(P/B)^{1/8}}{\varphi(B)}+o(N)
       \ll N/Z .                                                  \tag{4}
\]
The prime progression at \(n\equiv-2\bmod B\) uses the classical [Bombieri–Vinogradov estimate at common endpoints](../../round01/repository/two-shell.md), since \(B\le e^{4\sqrt L}\); the discrepancy costs arbitrary log savings. For the second bound \(B/\varphi(B)\ll1\) and the count of such B in a dyad \((H,2H]\subset(P,2P^2]\) is \(O(H/Z)\). Indeed B has boundedly many prime factors, and fixing all but the last, with product a, gives \(O(H/(aZ))\) choices by the prime upper bound, since the last factor is \(>z\). The sum of \(1/a\) is bounded by the bounded prime-harmonic mass on \((z,2P^2]\) and a fixed number of products. Sum the geometric decay. This justification also covers clipped dyads.

If \(B\le P\) it is 1 or a single marked prime, by strict roughness. Ignore \(n\le N/L^{100}\) by the divisor first moment. The difference \(J_F(d)-J_*(d)\) equals
\(\log(P/B)+O(1+\log L)\):
for \(d>F\) this follows immediately from \(J_F=0\) and \(\log(Y/m)=O(\log L)\); for \(d\le F\) one has \(\log(P/B)\le\log(Y/m)\) and the moment estimate applies. The expected number of marks plus one, under the unnormalized positive weights \(b\Lambda1_{P^-(m)>z}\), is \(O(N/Z)\) by §3 below; thus these errors are \(o(N)\). Nonsquarefree rough m cost \(o(N)\) by Cauchy: there are \(O(N/z)\) of them by summing \(N/p^2\) on \(p>z\), and a fixed log power times the divisor second moment suffices. On the rest \(\mu(m/B)=\mu(m)\mu(B)\). The resulting weighted divisor sum is exactly \(Z\mu(m)\Theta(m)\), proving (3).

## 3. The positive mark law, not a parity assumption

For the positive measure \(b(n)\Lambda(n)1_{P^-(m)>z}\), the total mass is
\[
                   (1+o(1)) S e^{-\gamma_{\rm E}}N/Z,
\]
and under normalization the marks \(\log p/Z\) on \((1,2]\) converge to a Poisson point process of intensity \(ds/s\). In particular for
\(\Theta=2-\sum_i(2-s_i)\) under this process, the expectations of \(|\Theta(m)|\) tend to \(\mathbb E|\Theta|\). **No distribution of \(\mu(m)\) conditional on the marks is assumed.**

To see this, fix j and sum over ordered distinct marked primes \(p_1,\ldots,p_j\), each in any specified subinterval of the log range. Write \(Q=\prod p_i\). On odd n, impose \(Q\mid n+2\), then exclude primes \(2<p\le z\) from \(n+2\) by the two adjacent Bonferroni truncations at \(\lceil100\log L\rceil\) and one more. The moduli \(Q r\) are \(\le z^{2j+100\log L+2}=N^{o(1)}\); the split between marked and small primes is unique up to \(j!\). Thus the fixed-residue BV error costs arbitrary log savings after b, by bounded variation. Removing even n in the progression counts costs only \(N^{o(1)}\) in total, since only powers of 2 occur there. For the main term the Bonferroni truncation errors are \(o(1/Z)\) after normalization by \(K(1)\), using
\[
 \sum_{2<p\le z}1/(p-1)=(1/2)\log L+O(1),\quad
  \left(\sum_{2<p\le z}1/(p-1)\right)^k/k!
\]
at the first omitted k. The main factor
\(\prod_{2<p\le z}(1-1/(p-1))\sim S e^{-\gamma_{\rm E}}/Z\)
follows from Mertens; each marked factor yields \(1/(p-1)\). Summing these by Mertens on the fixed subintervals gives the asserted factorial moments; repeated-prime diagonals in the product of sums are negligible. The \(j=0\) argument gives the total mass. The limiting independent Poisson counts in disjoint intervals are moment-determinate, with bounded second moments here. Approximate \(2-s\) by step functions; the error is at most the mesh times the number of marks. This proves the expectation assertion, including uniform integrability.

The same arguments in §§2–3 work for a nonnegative comparison weight \(M(n)\ll L^{O(1)}\) on odd n if it has the required BV-type estimates for unweighted prefixes at the fixed residue and \(Q r=N^{o(1)}\), with arbitrary log savings. No such conclusion is posited for arbitrary weights.

## 4. The rigorous constant and the exact missing inequality

By (3) and positivity,
\[
 |\mathcal C|\le(c_*+o(1))N,\qquad
 c_*=e^{-\gamma_{\rm E}}\mathbb E|\Theta|.
\]
In fact the crude upper envelope before choosing the signs, namely
\(Z S^{-1}\sum b(n)\Lambda(n)1_{P^-(m)>z}|\mu(m)\Theta(m)|\), is \((c_*+o(1))N\): square exceptions have already been bounded. To check the normalization,
\(\mathbb E\Theta=3-2\log2\), **not** \(\mathbb E|\Theta|\). For \(r_i=s_i-1\) the mark law gives
\[
 \mathbb E|\Theta|=3-2\log2+
     \sum_{k=3}^\infty\frac1{k!}
      \int_{[0,1]^k} (k-2-\textstyle\sum r_i)_+
                      \prod_{i=1}^k\frac{dr_i}{1+r_i}.
\]
The factor 2 for the negative part cancels \(e^{-\log 2}=1/2\). The exact rational script [top_constants.py](top_constants.py), SHA-256 B29FA675EB05DBE2E96826876458683807FEB0C03D6046B500F5B8A0F3515632, run with `py -3 top_constants.py`, gives
\[
  .91104<c_*<.91117,\qquad .08883<1-c_*<.08896.
\]
It is a certificate by **upper and lower sums**, not a numerical integration assumption. In each coordinate a 512-bin interval \([i/512,(i+1)/512]\) has mass between \(1/(513+i)\) and \(1/(512+i)\). Round the masses outward on the \(10^{-12}\) grid and use the appropriate endpoint in the positive part. The k-fold coefficient convolution groups the endpoint sums exactly. Through \(k=10\) these are finite rational operations. For \(k>10\), bound the positive part by k and use a geometric tail with \(\log2<7/10\). The log uses the positive series for \(2\,{\rm arctanh}(1/3)\) with a geometric tail. For Euler's constant, \(H_n-\log n-1/(2n)<\gamma_{\rm E}<H_n-\log n-1/(2n)+1/(12n^2)\) at \(n=1024\) (the standard first Euler–Maclaurin remainder; equivalently telescope the inequalities for consecutive n by the series \(2\,{\rm arctanh}(1/(2n+1))\)). The exponential is bounded by the alternating series.

A concrete sufficient condition is
\[
             \limsup_{N\to\infty}\mathcal R/N\le .08883 .          \tag{5}
\]
It is not established. More sharply let
\[
 D_{\rm opp}=\frac{Z}{SN}\sum_n b(n)\Lambda(n)1_{P^-(m)>z}
             |\Theta(m)|\,1_{\mu(m)\Theta(m)<0}.
\]
Then \(\mathcal C/N=c_*-2D_{\rm opp}+o(1)\), without a sign hypothesis. Thus an upper bound on \(\mathcal R/N-2D_{\rm opp}\) strictly below \(1-c_*\) would suffice. An improvement of the absolute envelope alone cannot be taken for granted: the companion nonprime comparison saturates it. If the top conductor cutoff is changed, both the coefficient and the complementary quantity change; these estimates cannot be added over overlapping cuts.
