# R55 · Parity in rough quotients of shifted primes

**Input status.** This deduction uses the **printed** [Hughes v1 Theorem 36](https://arxiv.org/html/2612.15815v1#S10), not the program's extensions of its operator estimate. Other analytic inputs are Davenport's bound and the multiplicative large sieve; the modest mean-value estimate we need is derived below. This is a local paper argument, not a verification of the cited paper.

## 1. Uniform statement

Fix a nonzero integer h, \(A,b,\tau\ge0,\ B>0,\ 0<\rho\le1\) and
\[
           \sigma>0,\qquad \xi>0,\qquad \sigma+\xi<\min(\rho,1/2).
\]
Write \(L=\log Y,\ \ell=\log L,\ \lambda(d)=(-1)^{\Omega(d)}\), with prime factors counted with multiplicity. Apart from \(O(Y L^{-A})\) integers \(Y<q\le2Y\), the following holds simultaneously:
\[
  \exp(L^\rho)\le D\le Y^B,\quad I\subset(D,2D],\quad |I|\ge D/L^b,
  \quad m\le L^\tau,\quad r\bmod m,\quad 1\le z\le\exp(L^\xi).
\]
Assume \((q,h)=(qr+h,m)=1\). For each prime p let \(j_p\) be the number of residues of n modulo p forbidden by
\[
               (r+mn)q+h\equiv0\pmod p
     \quad\text{or}\quad [\,p\le z\ \text{and } r+mn\equiv0\pmod p\,].
\]
Write
\[
             \mathcal D_z=\prod_p\frac{1-j_p/p}{1-1/p}.
\]
This is a finite modification of 1. For each sign \(\epsilon=\pm1\),
\[
 \#\{d\in I:\ d\equiv r\bmod m,\ P^-(d)>z,\ 
          dq+h\ {\rm prime},\ \lambda(d)=\epsilon\}
   = \frac{1+O(L^{-\sigma})}{2m}\,\mathcal D_z
                      \int_I\frac{dt}{\log(qt+h)} .                 \tag{1}
\]
Local impossibility means both sides are zero. The same exceptional **count** applies on restriction to prime q, and any fixed list of shifts may be used simultaneously. At \(z=1\) we have \(\mathcal D_1=qm/\varphi(qm)\). Thus this splits the unsifted asymptotic into equal odd and even parts.

For \(z\ge L^{1+\tau}\) the nonzero case requires \((r,m)=1\) and \(2\mid qh\); then
\[
 \mathcal D_z
  =(1+O(1/z))\frac m{\varphi(m)}
   \left(\prod_{p\mid mqh}\frac p{p-1}
          \prod_{p\nmid mqh}\frac{p(p-2)}{(p-1)^2}\right)
   \prod_{p\le z}(1-1/p).                                           \tag{2}
\]
Indeed for \(p\nmid m,\ p\le z\) there are two roots if \(p\nmid qh\) and one otherwise. Above z only primes of q give a nontrivial local factor; the product over other primes has tail \(1+O(1/z)\). Uniformly, whenever nonzero,
\(\mathcal D_z\gg1/\log(2z)\gg L^{-\xi}\), by comparison with the two-root product at odd primes and Mertens. No factorization into a bounded number of primes follows: in the entire range \(\log D/\log(2z)\to\infty\). In particular (1) is neither the prime-quotient case nor the singleton \(d=1\).

## 2. Mean bound for the Liouville function

For \(V\to\infty\) and every fixed N,
\[
 \sum_{s\le V^{.01}}\ \max_{(a,s)=1}
      \left|\sum_{\substack{n\le V\\n\equiv a\ (s)}}\lambda(n)\right|
                 \ll_N V(\log V)^{-N}.                             \tag{3}
\]
Here and below each V is a fixed endpoint. We include a derivation so no unproved strengthening in s is required.

First prove the same estimate for \(\mu\) with upper limit \(V^{.02}\). Expand the reduced class by characters with factor \(1/\varphi(s)\). Put \(R_0=(\log V)^{N+30}\). For primitive conductors \(r\le R_0\) use [Davenport's estimate, as stated in Green–Tao (1.1)](https://arxiv.org/pdf/0807.1736v4#page=2), with any fixed log saving. An r-periodic bounded function against \(\mu\) costs at most r times that bound by finite Fourier expansion. Passing from a primitive \(\chi^*\) to a character modulo s induced by it amounts to convolving \(\mu\chi^*\) with \(\chi^*(e)\) supported on integers whose prime divisors all divide s. Up to \(e\le\sqrt V\) their harmonic cost is \(\le s/\varphi(s)\); above it the relative tail is
\[
     \ll V^{-1/4}\prod_{p\mid s}(1-p^{-1/2})^{-1}=V^{-1/4+o(1)}
\]
since \(s\le V^{.02}\). There are at most \(R_0^2\) characters of these conductors per modulus and \(\sum_{s\le V}1/\varphi(s)\ll\log(2V)\). This gives the required saving.

For conductors \(r>R_0\), take \(U=V^{.1}\), \(f=\mu1_{[1,U]}\) and use the exact Dirichlet-convolution identity
\[
           \mu=2f-f*f*1+(\mu-f)*(\delta_1-f*1).
\]
The contributions before the last term are at most \(O(U+U^2s)\) per character by periodicity and nonprincipality. This suffices after summing over s. Both factors of the last term vanish up to U, with coefficients bounded by \(1\) and \(1+\tau_2\), respectively, where \(\tau_2\) is the divisor function. Write \(s=r v,\ R<r\le2R\); keep the restriction of both variables to units modulo v and use primitive characters modulo r. The weight is at most \(1/(\varphi(r)\varphi(v))\). In dyadic boxes of lengths comparable to \(M,N_1\gg U\), \(M N_1\le 4V\), separate the product cutoff by Perron at \(\lfloor V\rfloor+1/2\), height \(V^4\), real part \(1/\log V\). This costs \(O(\log V)\), with pointwise truncation error \(O(V^{-3})\). At each frequency apply Cauchy and the [multiplicative large sieve, Hughes §3](https://arxiv.org/html/2612.15815v1#S3) to the two factors. The sum for this box and fixed v, before the Perron cost, is at most
\[
 \ll \frac{\sqrt{(R^2+M)M(R^2+N_1)N_1(\log V)^3}}{R\varphi(v)}
 \ll \frac{V(\log V)^2}{R\varphi(v)},
\]
as \(R^2\le V^{.04}\). The divisor-square mean, the sum over v and all dyadic costs are absorbed by \(R_0\). This proves the Möbius version. Finally
\(\lambda(n)=\sum_{a^2\mid n}\mu(n/a^2)\).
For \(a\le V^{.03}\) use that version with endpoint \(V/a^2\), since any contributing a is a unit modulo s. The larger a cost at most \(O(V^{.01}V^{.97})\) even summing trivially over s. This proves (3).

## 3. The signed model

On a grid interval \(I_0\) of a dyadic slab \(D_0<d\le2D_0\) as in [R54 reverse-moment](../../round54/correlation/reverse-moment.md), use \(T=|I_0|/m\gg D_0/L^{J+\tau}\), \(J=\lceil b+\sigma+\xi+6\rceil\). Put \(w=L^{B_2}\) with sufficiently large fixed \(B_2\), as there. Then uniformly in the admissible q,
\[
 \sum_{\substack{d\in I_0,\ d\equiv r(m)\\P^-(d)>z}}
   \Lambda_w(dq+h)
    \begin{cases}1\\ \lambda(d)\end{cases}
  =\begin{cases}T\mathcal D_z\\0\end{cases}
            + O_N(T L^{-N}),                                      \tag{4}
\]
for any prescribed fixed N, provided \(B_2>\max(N+5,\tau+1)\). The notation denotes two separate estimates. If the local product vanishes the sifted sum vanishes as well.

To see this, simultaneously exclude the roots of \(d\equiv0\) through z and \(dq+h\equiv0\) through w. Use adjacent even and odd Bonferroni orders close to \(C\ell\), with C large in terms of N and the fixed exponents. In the progression \(r\bmod m\) the total forbidden probability over the primes is \(O(1+\ell)\). Hence the expectation gap is smaller than \(L^{-N-4}\) by the factorial bound. All squarefree moduli used are at most
\[
             V_0=\max(z,w)^{C\ell+3}=D_0^{o(1)}
\]
since \(\xi<\rho\). Their combined floor error is \(D_0^{o(1)}\), even allowing \(2^{\omega(f)}\) residues per modulus f. The model normalizer is \(O(\log w)\). The tail omitted from \(\mathcal D_z\) at \(p>w\) costs relative \(O_h(L/w)\): primes \(p\mid q\) and the generic two-root correction beyond w are enough, since \(m,|h|< w\). The unsigned assertion follows, and the same Bonferroni gap bounds the absolute error of truncation against \(\lambda\).

For the truncated signed sum, each modulus f is coprime to m; at primes of m there is no condition left. Split \(f=f_0 f_1\) according as the chosen root in **d** is zero or nonzero. Put \(g=(r,m)\). The nonzero root is unique wherever present, because only the linear form \(dq+h\) can supply one. Now \(d=g f_0 n\), with n in one **reduced** class modulo \((m/g) f_1\) by CRT. The weight becomes \(\lambda(g f_0)\lambda(n)\). For each fixed \(f_0\le V_0\), each distinct \(f_1\) gives a distinct modulus, with coefficient of modulus at most one after grouping if the roots coincide (take a union of roots at each prime). Apply (3) to both endpoints at scale \(D_0/(g f_0)=D_0^{1-o(1)}\), where all these moduli are eventually below the .01 power. Sum the resulting bounds over \(f_0\), paying \(\sum_{f_0\le V_0}1/f_0\ll L\). As \(\log D_0\gg L^\rho\), the arbitrary fixed power in (3) absorbs this cost, \(L^{J+\tau}\), the model normalization and every prescribed N. This proves (4).

## 4. Transferring parity

Take \(\sigma+\xi<\theta<\min(\rho,1/2)\). Use the four starts and first successful color in R54 reverse-moment §1 with this \(\theta\), W the weight defined there. The missing set has size \(T L^{-\theta+o(1)}\) as an upper bound. Removing it from (4) costs at most \(T L^{-\theta+o(1)}\) as the model is \(O(\log w)\). In the arithmetic transfer (2) of that proof one can insert, **separately on both sides**, either of
\[
         1_{P^-(d)>z},\qquad 1_{P^-(d)>z}\lambda(d).
\]
Both split completely under \(d=a'u\) into the selected tagged product \(a'\) and the complementary u. The \(a'\) part is a product of individual prime coefficients, and the u part has modulus at most 1. Thus the proof by Perron and the **printed** estimate is unchanged.

It suffices to perform the transfer at polynomially many z endpoints. Keep every change at primes \(p\le L^{2+\tau}\). Above these primes group consecutive primes up to \(\exp(L^\xi)\) in blocks of reciprocal mass at most \(L^{-\sigma}/10\), closing a block just before the next addition would exceed that amount. There are \(O(1+\ell L^\sigma)\) such blocks by Mertens. Bracket z by the corresponding endpoints. Above \(L^{2+\tau}\), the local product changes by relative \(O(L^{-\sigma})\) over a block: none of these primes divides m or h and no local obstruction can start. **Bracket the two nonnegative parity counts separately**, not the signed difference.

For detail on the loss, one can use precision parameter \(P=200(1+A+b+\tau+J)\) in R54 §1, inducing \(K,B_1,C_\flat\), and then take \(N=5,\ B_2>B_1+P+\tau+20\). The grid union for z costs \(O(L^{3+\tau})\); the transfer errors at threshold \(TL^{-2}\) and the proper prime-power exceptions still fit \(O(Y L^{-A})\). The missing true primes, even without the z or parity condition, cost at most \(T L^{-1-\sigma-\xi}\) on every grid interval and progression by R54 §3 with exponent \(\sigma+\xi\), increasing its fixed moment order to cover the stated J. No union over z is needed for this last step.

Add and subtract the two weighted counts, divide the log weights by \(\log(YD_0)+O_h(1)\), and restore the missing primes. Relative to the nonzero main term one loses at most \(O(L^\xi)\) at the model stage, which was prepaid in \(\theta\); all displayed errors fit \(O(L^{-\sigma})\). Bracket in z as above and in I on at most two adjacent slabs as in R54 §4. This proves (1). No conclusion on either sign of \(\lambda\) rests solely on an ordinary-integer model or on independence of primality and roughness.
