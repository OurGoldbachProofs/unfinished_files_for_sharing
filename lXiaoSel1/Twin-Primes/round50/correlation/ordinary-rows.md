# R50a · A dense family of ordinary polylogarithmic multipliers, with absolute prime-row laws

**Scope.** Paper consequence of the tensor change of [R49 §§1–2](../../round49/repository/tensor-rows.md) in the **original full-band** argument of [Hughes v1, arXiv:2612.15815](https://arxiv.org/html/2612.15815v1). We do not use the thin-band extension, any optimized path parameter, or an exponent outside that paper's band range. That paper's displayed (2.2) assumes multiplicativity on its labels; dropping this assumption is exactly the proof change just cited, not a quotation from the paper or a claim about its Lean files. Results are on multipliers growing with the height. Nothing here forces a row of multiplier one.

## 1. Statement

Fix any \(0<\rho<1/2\) and \(\eta,\tau,\beta,R>0\). Let \(L=\log Z,\ l=\log L\). There are fixed \(K\ge2,C_0>0\) such that, for all sufficiently large Z and every
\[
             L^{C_0}\le D\le \exp(L^\rho),
\]
one can take a set \(\mathcal D\) of odd integers in \((D,2D]\) with the following two simultaneous properties.

* For every real subinterval \(J\subset(D,2D]\) of length \(|J|\ge D L^{-\eta}\), every positive integer \(m\le L^\tau\) and every \(a\bmod m\) admitting odd representatives,
\[
 \#\{d\in\mathcal D\cap J:d\equiv a\bmod m\}
 \gg \frac{|J|}{m}\frac{l}{\log D}
            \left(1+\log\frac{\log D}{l}\right)^{K-1}.              \tag{1}
\]
* For **each** \(d\in\mathcal D\), both \(h=\pm2\), every positive integer \(Q\le L^\tau\), every class \(r\bmod Q\) satisfying \((r,Q)=(dr+h,Q)=1\), and every \((U,V]\subset(Z,2Z]\) of length \(\ge Z L^{-\beta}\),
\[
 \#\{q\in\mathbb P:\ U<dq\le V,\ q\equiv r\bmod Q,\ dq+h\in\mathbb P\}
 =\big(1+O(L^{-R})\big)\frac{\mathfrak S(d,Q)}{\varphi(Q)}
             \int_{U/d}^{V/d}\frac{dt}{\log t\log(dt+h)},             \tag{2}
\]
where
\[
 \mathfrak S(d,Q)=2\prod_{p>2}\left(1-\frac1{(p-1)^2}\right)
                    \prod_{\substack{p\mid dQ\\p>2}}\frac{p-1}{p-2}.
\]
Both estimates are uniform in the indicated varying parameters; the constants can depend on the five fixed ones. Including \(U<dq+h\le V\) as well changes the count by at most a constant. Inadmissible classes give zero for large Z. Taking \(m=Q=1\) already gives the principal assertion.

In particular, for every fixed \(C\ge C_0\) at \(D=L^C\), the right side of (1) is \(\gg_C |J|/m\): **positive density among ordinary integers** (with the parity qualification), not just relative density among products of K primes. There is no density-one assertion in this larger universe. At the upper end of the D range the displayed proportion tends to zero. Neither sign specifies a partner shared with the other. No primality condition is imposed on d; in fact the construction uses composite d.

## 2. Full bands and exact recovery

Set \(B=\eta+\tau+4,\ P=10(\eta+\tau+\beta+R+10)\). In Hughes [(2.2), §2](https://arxiv.org/html/2612.15815v1#S2), take \(c=2\), \(\rho<\vartheta<1/2\), \(0<\kappa<\min(\vartheta,(1-2\vartheta)/3)\), \(\mathfrak a=1,\nu=\pm2\), precision P. We use the second estimate there with arbitrary 1-bounded \(\xi(A)\) on the short products, independent of the common 1-bounded \(\gamma(t)\):
\[
 \left|\sum_{x<At-\nu\le2x}\xi(A)\gamma(t)(\Lambda-\Lambda_w)(At-\nu)\right|
                    \ll x(\log x)^{-P},                              \tag{3}
\]
where \(w=(\log x)^{B_0}\), \(\Lambda_w(n)=1_{P^-(n)>w}\prod_{p\le w}p/(p-1)\), and products A use the K prescribed bands. Here and below x is comparable with Z. The full-band variant of the tensor argument applies for the following reasons.

1. The printed [§3](https://arxiv.org/html/2612.15815v1#S3) (lines 492–522) already uses arbitrary weights for Type I. In [§8, Theorem 28](https://arxiv.org/html/2612.15815v1#S8) (lines 755–764) the lower scale may be \(e^{w_1}\) with \(C_{\flat}\log\log x\le w_1\le(\log x)^\kappa\), in the original notation. Set \(K=K_0\) there, taking the proof's fixed K large enough for P. The proof picks it before \(C_{\flat}\).
2. R49 §2.1 inserts \(\xi(b)\overline{\xi(a)}\) on joined lists; it uses the ordered-list contraction in the empty register sector, and the absolute bounds in the other sectors. It is valid with the **original** \(J=\lfloor(\log x)^\kappa\rfloor,\ R_{\rm mom}=\lceil(\log x)^{\vartheta+2\kappa}\rceil\), and with the original diagonal bound before summing initial lists. Nothing in the phase change uses the size of J beyond the unchanged norm calculation. Lists only use actual primes in the full bands. In §8 the coherent path factors are independent of the root and have modulus at most one (R49 §2.2); their absolute estimates are unchanged. In (8.15) one first fixes all other factors when estimating the extracted first prime polynomial, then averages after the norm bound (R49 §2.3). This loses no factor over the printed argument.
3. Thus use exactly the proof's full-band precision choices, in particular (4.5), (8.5), (8.10) and the requirements on \(C_{\flat}\) at lines 867, 910, 929, 960–964 and in Lemma 34. No arbitrary-log dominance assumption on \(e^{w_1}\) from R47 is invoked. Enlarge the fixed \(B_0\) if necessary to exceed \(P+10\), then take \(C_{\flat}\) sufficiently large also compared with \(B+\tau+B_0\). There is no restriction returning from \(C_{\flat}\) to K.

Choose the **last** logarithmic band-start \(w_j=(2/3)\log D\), and step backwards by factors 16 until \(2C_{\flat}l\le w_1<32C_{\flat}l\). Enlarging \(C_0\) after all preceding constants makes \(j\ge 2K\), and \(j\asymp 1+\log((\log D)/l)\). These are actual consecutive bands of the printed construction, because \(2w_j\le(\log x)^\vartheta\) and the first start is in the required range uniformly for \(Z\le x\le8Z\). For each choice T of \(K-1\) earlier bands together with j use all products \(A\) of one prime per chosen band, restricted by
\[
                    D L^{-(B-1)}< A\le D L^{-(B-2)} .               \tag{4}
\]
This restriction is implemented in the phase \(\xi\), **not** by requiring a lower harmonic mass in a conditional last band.

For every fixed product \(A'\) of the earlier \(K-1\) primes, \(\log A'\le 2 w_j/15=4\log D/45\). The allowed last prime from (4) has log in a segment of length l, entirely inside \((w_j,2w_j]\) by \(C_0\) sufficiently large. Its reciprocal sum is \(\asymp l/\log D\), uniformly by Mertens' formula with error \(O(1/\log D)\). Each previous band has reciprocal sum \(\log 2+o(1)\). With \(\mathcal A_*\) the union over T of (4), disjoint by factorization,
\[
           \sum_{A\in\mathcal A_*}\frac1A
             \asymp \binom{j-1}{K-1}\frac{l}{\log D}.                \tag{5}
\]
Take all odd b with \(d=bA\in(D,2D]\). Then \(L^{B-2}< b\le 2L^{B-1}<L^B\). Every label prime exceeds \(L^B\) and every possible m, so \((A,m)=1\), and d recovers T, A and b uniquely by its prime factors. For each A the length \(|J|/A\) exceeds \(L^{B-2-\eta}=L^{\tau+2}\), so the odd b placing d in J in the specified class number \(\gg |J|/(mA)\). This uses only congruences of ordinary integers; b need not be prime or squarefree. Summing proves (1) for the initial family \(\mathcal D_0\) before deleting exceptional rows.

## 3. Common bad rows across progressions and endpoints

Let \(U_0=3Z/D\). For \(z\in[Z,2Z]\) and each admissible \(Q,r,h\) per row, define the weighted tail discrepancy
\[
 F_d(z)=
 \sum_{\substack{q\le U_0,\ q\in\mathbb P\\dq>z,\ q\equiv r\ (Q)}}
       1_{\mathbb P}(dq+h)\log(dq+h)
     -\frac{\mathfrak S(d,Q)}{\varphi(Q)}\int_{z/d}^{U_0}\frac{dt}{\log t}.
\]
For fixed \(z,Q,r,h\) we claim
\[
               \sum_{d\in\mathcal D_0\ {\rm admissible}}|F_d(z)|
                     \ll Z L^{B+1-P}.                               \tag{6}
\]
First use \(dq+h>z\), partitioned as \(x<dq+h\le2x\) at \(x=z,2z,4z\); the last endpoint exceeds \(6Z+2\). For each x, T and fixed b use (3) with \(\nu=-h\) and
\(\gamma(t)=1_{\{t=bq:\ q\le U_0,\ q\in\mathbb P,\ q\equiv r\bmod Q\}}\).
The phase chooses the conjugate sign of each inner discrepancy independently, vanishing outside (4), the d range and the admissibility condition. Hence it costs \(O(ZL^{-P})\) **in absolute sum**, with no charge for counting labels A. There are \(<L^B\) possibilities for b and \(O_K((1+\log L)^K)\) choices of T. This proves (6) with the corresponding models and all prime powers on the actual side. Proper prime powers in \(dq+h\) cost \(O(\sqrt Z L^2)\) in aggregate since q is the unique factor of \(dq\) greater than \(\sqrt{20Z}\). Moving the endpoint in each row costs \(O(L)\).

For clarity, the model for each x uses its own w. Fix d. At primes dividing Q the prescribed class is admissible, and at 2 or primes dividing d there is never an exclusion. At any other \(p\le w\) exactly one reduced q class is forbidden. For squarefree products f of at most \(100\log L+2\) of those other primes, the combined progression has a single reduced class modulo Qf. The moduli are at most
\[
                     Qw^{100\log L+2}=\exp(O((\log L)^2)).
\]
Each occurs at most once in a given truncation, and all q lie on scale \(Z/D=Z^{1-o(1)}\). Prime Bombieri–Vinogradov at the two endpoints (with maximum over reduced classes and all upper endpoints) therefore supplies an absolute error \(O((Z/D)L^{-P-5})\) per row, allowing for the model multiplier, taking its fixed log precision sufficiently high. The two adjacent Bonferroni orders around \(100\log L\) give a gap smaller than any fixed negative log power by the factorial tail with first moment \(O(\log\log L)\). The resulting local multiplier besides \(1/\varphi(Q)\) is
\[
      \prod_{p\le w}(1-1/p)^{-1}
          \prod_{\substack{p\le w\\p\nmid 2dQ}}\!\left(1-\frac1{p-1}\right)
       =\mathfrak S(d,Q)\big(1+O(L/w)\big).
\]
Indeed the tail of the twin product costs \(O(1/w)\), while \(\sum_{p\mid dQ,\ p>w}1/p\ll L/w\). We have \(1\ll\mathfrak S(d,Q)\ll L\), even by bounding the whole correction by the product over primes up to \(2DL^\tau\). Thus, with \(B_0>P+10\), the local error is negligible in (6). After summing the three main integrals one can shift \(z-h\) to z at a cost \(O(L)\) per row. This proves (6).

Put \(H_*=(Z/D)L^{-\beta-1-\tau-R}\). Use a common grid of \(\lceil L^{\beta+\tau+R+4}\rceil\) equal subdivisions of \([Z,2Z]\). Over both signs, all \(O(L^{2\tau})\) progression choices and all grid endpoints, (6) implies by Markov that at most
\[
       O\left(DL^{B+2\beta+4\tau+2R+6-P}\right)
                        = o(D L^{-\eta-\tau-2})                    \tag{7}
\]
members have \(|F_d|>H_*\) for any admissible test. This loss is smaller than the minimum right-hand scale of (1), so deleting **the same** exceptional set for all J and m gives (1) for \(\mathcal D\). Between grid points both tails are monotone and the integral term changes by \(o(H_*)\), so \(\sup|F_d|\le 2H_*\) for the survivors. Subtract endpoints to get the weighted estimate on all intervals, including arbitrarily short ones with **absolute** error \(O(H_*)\). Partial summation by \(1/\log(dt+h)\) has cost \(O(1/L)\) in sup norm plus variation and thus an absolute error \(O(H_*/L)\) in the unweighted count. Its main term at the prescribed lengths is \(\gg(Z/D)L^{-\beta-2-\tau}\). This proves (2), including the asserted precision.

**Where the method still stops.** The unrestricted cofactor b may be as large as a fixed power of L because we pay for its values *one by one*. At a genuinely larger D the density in (1) is not constant. Most importantly the K large logarithmic labels are essential in (3); no choice of limits produces a row at any fixed d.
