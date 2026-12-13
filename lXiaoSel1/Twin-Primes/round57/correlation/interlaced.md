# R57 · Interlaced visible and hidden prime factors, with parity

A paper deduction from the **printed** second estimate of [Hughes v1, Theorems 12 and 36](https://arxiv.org/html/2612.15815v1#S10), classical Bombieri–Vinogradov (BV) for primes and elementary sieves. No transfer to arbitrary tensor weights is required. This does not certify the upstream result or assert priority.

## 1. Statement

Use the notation of [R56 exterior §1](../../round56/lead/exterior.md): fixed nonzero integer h, \(0<\alpha<\theta<1/2,\ \beta,\tau\ge0\) fixed,
\[
 L=\log X,\quad \ell=\log L,\quad U=\exp(L^\alpha),\quad Z=\exp(L^\theta),
 \qquad XL^{-\beta}\le H\le X,\quad m\le L^\tau,\quad (a,m)=1.
\]
Draw a uniform prime \(p\in(X,X+H]\), \(p\equiv a\bmod m\). Write \(\mathcal J=(X-h,X+H-h]\), and use the independent B-star and ordinary integer N of R56 §1 (N uniform in \(\mathcal J\)). For any set S of hidden primes from \((U,Z]\), put
\[
 B(n)=\prod_{l\le U}l^{v_l(n)},\quad
 C(n)=\prod_{l\in S}l^{v_l(n)},\quad
 T(n)=n/(B(n)C(n)),\quad K_S(n)=\Omega(C(n)),\quad
 \sigma=\sum_{l\in S}1/l .
\]
Thus every prime in the gap but outside S is **fully visible** in T, including its multiplicity. The symbol l here denotes a prime.

Take consecutive logarithmic doubling bands \((e^{W_i},e^{2W_i}]\) meeting \((U,Z]\), where \(W_i=2^i F_0\ell\) with \(F_0\) fixed below. Suppose S in band i is given by \(N_i\) disjoint prime intervals there, with \(N_i\le L^{o(1)}\). We may omit empty intervals. Equivalently, up to the same subpower loss, start the log-doubling bands at U instead: every band meets at most two of the other system. With E a fair sign independent of B-star and N,
\[
 \mathrm{TV}\big((B(p-h),T(p-h),(-1)^{K_S(p-h)}),(B_*,T(N),E)\big)
 \ll e^{-\sigma}\big((1+\sigma)^{4K}+1+\sum_i N_i\big),                 \tag{1}
\]
where K is a fixed positive integer. In particular this is \(e^{-\sigma}L^{o(1)}\); taking every other full log-doubling band hidden gives \(L^{-(\theta-\alpha)/2+o(1)}\). We may multiply the observed sign by \(\lambda(BT)\) to give the sign of all factors. The lower tests in [R57 sharp §§1–3](../lead/sharp.md) have \(s=e^{-\sigma}(1+O(1/U))\). The comparison is an absolute total-variation bound, not a relative asymptotic on rare events.

No such independence is claimed for an arbitrary positive-density **set of primes**. For instance take \(m=3,h=2,a=1\) and hide just the \(l\equiv -1\bmod3\) in the gap. Then \(n\equiv-1\bmod3\), and \((-1)^{K_S(n)}\) is determined by the residues of B and T. The transfer in §2 below nevertheless applies even in this case. A companion [count version](poisson.md) retains the entire integer \(K_S\), with a different error scale.

## 2. Prime-to-model transfer for the full count; no interval hypothesis

Let \(G(d)=d/\varphi(d)\), \(w=L^{B_2}\), \(\Lambda_w(v)=1_{P^-(v)>w}\prod_{l\le w}G(l)\). For any test \(|F(b,t,k)|\le1\), set \(F_n=F(B(n),T(n),K_S(n))\). Uniformly, with a fixed K and sufficiently large fixed \(B_2\),
\[
 \mathbb E F_{p-h}=\frac{\varphi(m)}H
   \sum_{\substack{n\in\mathcal J\\ n\equiv a-h\ (m)}}F_n\Lambda_w(n+h)
   +O\big(e^{-\sigma}(1+\sigma)^{4K}\big).                           \tag{2}
\]

Use the four starts of [R54 reverse-moment §1](../../round54/correlation/reverse-moment.md) as in [R56 §2](../../round56/lead/exterior.md). Take the band parameter 2, \(\theta<\vartheta<1/2\) and \(0<\kappa<\min(\vartheta,(1-2\vartheta)/3)\), shift \(\nu=-h\), accuracy \(4P,\ P=200(1+\beta+\tau)\) in Hughes. Set K to the resulting slot count, take \(B_2\) above its model threshold and \(P+\tau+20\), then \(F_0>C_\flat+B_2+20\). Starts \(2^jF_0\ell,\ 0\le j<4\), are legal and the within-color ratio is 16. Retain indices of bands **wholly** between U and Z, skipping early and late indices. At most two boundary bands are lost, of bounded harmonic mass. Only primes in S count as tags: their indicators are permitted individual prime coefficients.

Choose the first color having K occupied retained bands, then its first K occupied indices. Sum over ways to extract one such prime per selected index to form c with \(n=cv\). Use weight \(\prod_{i\ {\rm selected}}(1+k_i(v))^{-1}\) where \(k_i\) counts distinct S primes in band i dividing v. The total weight lies in \([0,1]\) and is one in the absence of repeated S primes whenever there is a selection. For each possible index list (\(O_K((1+\ell)^K)\) choices), every earlier failed-color test and skipped-index test is on v alone. So is
\[
                   F_n=F(B(v),T(v),K_S(v)+K).
\]
Split c by characters modulo m (it is a unit), costing at most m, and cut \(\mathcal J\) by half-integer Perron as in [R53 §2](../../round53/lead/reverse.md), at cost \(O(L)\). The dyadic output \(X<n+h\le2X\) is retained. Thus with this weight the total comparison error for \(\Lambda(n+h)-\Lambda_w(n+h)\) is \(O(X L^{-P/2})\). Removing proper prime powers costs \(O(\sqrt X L^2)\).

Here is a uniform bound on the omitted weight without a loss from a large number of very sparse bands. Squares cost \(O(L(H/(mU)+Z))\) before normalization even with the weights. Otherwise, when no selection exists, at most \(4(K-1)\) retained bands are occupied. For each such band choose **one** S prime dividing n. Call the squarefree product of the chosen primes d, allowing 1; \(d\le Z^{4K}=X^{o(1)}\). Sum over these choices. In the class \(n\equiv a-h\bmod m,\ d\mid n\), forbid all S primes outside the chosen and boundary bands as divisors of n. Their survival product is \(\ll_K e^{-\sigma}\) by Mertens. Also forbid divisors of \(n+h\) up to a small fixed power of X for the prime bound, or up to w for the model. For primes of m or d there is no output root (d is prime to h); otherwise coincident tests on one prime have two distinct roots, with survival at most the product of separate survivals. The dimension-at-most-two upper sieve [R53 (4)](../../round53/lead/reverse.md) applies on progression length \(H/(md)=X^{1-o(1)}\). After multiplying by \(O(L)\) or \(O(\log w)\), respectively, and normalizing by \(\varphi(m)/H\), the result is
\[
              \ll_K \frac{G(d)}d e^{-\sigma}.
\]
The total harmonic price of all d is at most \(\sum_{j\le4K}\sigma^j/j!\) and \(G(d)=O_K(1)\). This also bounds the normalized contribution with \(C(n)=1\); for ordinary integers with \(C(N)=1\) simply omit the output sieve and the progression. Finally use the ordinary prime number theorem in the given small progression (or BV) and \(\log p=L+O(1)\) to pass to uniform primes. The resulting \(O(L^{-1})\) is absorbed by \(e^{-\sigma}\). This proves (2).

## 3. A moving marked prime and the two laws

Use **all** the intersecting bands from now on, including any partial ones. Let \(S_i\) denote the portion of S in band i; \(\sigma_i=\sum_{l\in S_i}1/l,\ s_i=\sum_{j<i}\sigma_j\). Let
\[
 g_i(y)=\frac{1_{\{\text{logarithms of the defining real intervals of }S_i\}}(y)}{y}
\]
(with value zero off the intervals). Assume the real intervals are clipped to their bands and \((U,Z]\). Let \(\pi_b^0=\prod_{l\le U}(1-1/l)l^{-v_l(b)}\) on U-smooth b; let \(\pi_b'\) be the product law of B-star through w, with the ordinary geometric exponents of \(\pi_b^0\) thereafter. In particular \(\|\pi'-\mathcal L(B_*)\|_{\rm TV}\ll1/w\), as each changed marginal costs \(O(1/l^2)\).

For a distribution \(\mu\) equal to \(\pi'\) or \(\pi^0\) define
\[
 \mathcal I_\mu(F)=\frac{1}{H}\int_{\mathcal J}
 \sum_i\sum_{b,t,v,r}
 \frac{\mu_b}{b\pi_b^0}\,
 \frac{F(b,t,1+\Omega(v)+\Omega(r))}{tvr(1+\Omega(r))}
 g_i\big(\log z-\log b-\log t-\log v-\log r\big)\,dz.              \tag{3}
\]
Here b is U-smooth; t has no prime \(\le U\) or in S; v and r have all prime factors in \(\bigcup_{j<i}S_j\) and \(S_i\), respectively. Each may equal one. We claim
\[
 \mathbb E F_{p-h}=\mathcal I_{\pi'}(F)+O(e^{-\sigma}(1+\sigma)^{4K}),
 \qquad \mathbb E F_N=\mathcal I_{\pi^0}(F)+O(e^{-\sigma}).           \tag{4}
\]

In the model of (2) or the ordinary integer count, discard \(C=1\). For the highest occupied S band i, mark one prime l from that band, writing \(n=btvrl\) with the four supports above. Weight the possible markings by \(1/(1+\Omega(r))\). They count once if the top band primes are simple and at most once in all cases. The square error is negligible as in §2. Neither the visible records nor the third argument of F now depend on l.

For fixed \(b,t,v,r\), integrate l by the prime number theorem with density \(du/\log u\) on the indicated intervals intersected with \(\mathcal J/(btvr)\). In the model also average the normalized coefficient
\[
 \varphi(m)\,1_{btvrl\equiv a-h\ (m)}\Lambda_w(btvrl+h)
\]
over reduced residues l at all the primes through w, keeping their full powers in m. The answer is exactly \(\pi_b'/\pi_b^0\). Indeed, write \(g=(a-h,m)\). One needs \((b,m)=g\); if so there is one reduced class modulo \(m'=m/g\). At \(q^e\Vert m\), \(i_q=v_q(g)<e\) requires \(v_q(b)=i_q\); the local multiplier is \(\varphi(q^e)G(q)/\varphi(q^{e-i_q})=q^{i_q}G(q)\). If \(i_q=e\), it is \(q^e\) on \(v_q(b)\ge e\). For \(q\le w,\ q\nmid m\) the multiplier is G(q) times the survival among units: one excluded unit if \(q\nmid bh\), all excluded if \(q\mid b,h\), none otherwise. This is just the stated ratio, also for 2.

For rigor take a dyad \(Y<l\le2Y\) meeting the tagged intervals, so \(\log Y\gg L^\alpha\). Impossible constraints give zero. Otherwise use the two adjacent Bonferroni truncations at order \(C_A\ell+O(1)\) on the excluded single units, for an arbitrarily large fixed A. The Euler remainder is \(O_A(L^{-A})\) even after the prefactors by \(\sum_{q\le w}1/(q-1)=O(\log\ell+1)\) and the factorial tail. The moduli \(m'd\), d the squarefree product of the selected primes coprime to m, are distinct and at most \(m w^{C_A\ell+3}=\exp(O_A(\ell^2))=Y^{o(1)}\). BV in its maximal version over endpoints and reduced residues, with exponent large after A, gives integrated errors \(O_A(YL^{-A})\) per tuple and interval piece. For ordinary counts the prime number theorem suffices. There are \(O(X/Y)\) tuples per fixed band and dyad since the product \(btvr\) determines the split uniquely and is \(\le3X/Y\). Only \(O(L^\theta+\sum_i N_i)\) intersections of intervals with dyads occur. Hence these errors, divided by H, are negligible to any fixed log power. Changing variables to \(z=btvr u\), and replacing the ordinary integer count's denominator by H, proves (3)–(4).

## 4. Removing the small record from the kernel

In (3) keep only \(\sqrt X\le t\le3X\). In the discarded nonzero terms \(bvr>X^{.4}\) for large X; the product is Z-smooth and the supports are disjoint. Its harmonic tail is
\(O(\log Z\,e^{-.4L/\log Z})\) by Rankin with exponent \(1/\log Z\), as in R56 §3. Even paying \(O(m\ell)\) for \(\mu_b/\pi_b^0\), the t harmonic sum and all bands, the loss is negligible.

For any interval of \(\log t\) of width d in this range, t subject to the support in (3) satisfies
\[
                         \sum_t\frac1t\ll (1+d)\frac{e^{-\sigma}}{\log U}.
\]
Apply the elementary upper sieve separately in full dyads meeting the interval, excluding primes \(\le U\) and in S; each full dyad has length \(\gg\sqrt X\), and \(Z^{O(\ell)}=X^{o(1)}\). Consequently for every y and real \(\Delta\),
\[
 \begin{aligned}
 \sum_t\frac{|g_i(y-\log t)|}{t}
 &\ll \frac{e^{-\sigma}}{\log U}\min(1,\sigma_i+N_i/W_i),\\
 \sum_t\frac{|g_i(y-\log t-\Delta)-g_i(y-\log t)|}{t}
 &\ll \frac{e^{-\sigma}}{\log U}
        \min(1,N_i(1+|\Delta|)/W_i)                                  \tag{5}
 \end{aligned}
\]
for nonempty i. The first line uses the total length of the log intervals divided by \(W_i\), which is \(O(\sigma_i+N_i/W_i)\) by Mertens with \(O(1/\log x)\) error, or by the prime number theorem. The second uses boundary strips of width \(|\Delta|\) at each endpoint and derivative \(O(W_i^{-2})\) on the common support. The cap follows also from the whole band.

Write \(D_U=1/(b\pi_b^0)\asymp\log U\), constant on the support. The mean of \(\log b\) under either law is \(O(\log U+\log m)=O(\log U)\) from the local laws. Moreover
\[
 \sum_v 1/v\asymp e^{s_i},\qquad \sum_r 1/r\ll1,\qquad
 e^{s_i}\ll W_i/\log U
\]
by Euler products and Mertens, with \(W_i\ge(\log U)/2\). Thus (5) permits deleting \(\log b\) from the kernel of (3) at cost \(O(e^{-\sigma}\sum_i N_i)\). Denote the new integral by \(\mathcal I_\mu^0(F)\). Its b variable is independent; all remaining factors at \(F=1\) are nonnegative with total mass \(O(1)\), directly from the first line of (5) and \(\sum_i e^{s_i-\sigma}\sigma_i\le1\), \(\sum_i N_i/W_i=o(1)\). Replacing \(\pi'\) by the B-star distribution is therefore harmless. For F depending only on b and t, the remaining measure of t agrees with the ordinary \(T(N)\) law up to \(O(e^{-\sigma}(1+\sum_i N_i))\) in bounded tests by (4) for \(\pi^0\). This proves the unsigned assertion.

## 5. The parity test

Take \(F(b,t,k)=F_0(b,t)(-1)^k\). In \(\mathcal I_\mu^0\) the signed distribution of \(\log v\) is a convolution, one factor per hidden prime l in bands below i. In **increasing** order of these primes replace each
\[
 \sum_{j\ge0}(-1)^j l^{-j}\delta_{j\log l}
       \quad\hbox{by}\quad (1+1/l)^{-1}\delta_0.
\]
Here \(\delta_y\) is a point mass. Write \(s(l)=\sum_{q\in S,\ q<l}1/q\). At step l the earlier scalars are \(O(e^{-s(l)})\) in product, the later absolute measures have mass \(O(e^{s_i-s(l)})\), and the difference factor is
\(\sum_{j\ge1}(-1)^j l^{-j}(\delta_{j\log l}-\delta_0)\).
By (5), after the t sum and the \(D_U\) factor, the total cost at i is
\[
 \ll e^{-\sigma}N_i
       \sum_{l\ \mathrm{below}\ i}
       e^{s_i-2s(l)}\frac{\log l}{lW_i}
 \ll e^{-\sigma}N_i.                                                   \tag{6}
\]
In the last inequality use \(e^{s_i-s(l)}\ll W_i/\log l\) by Mertens, and
\(\sum_{l\in S} e^{-s(l)}/l\ll1\) by telescoping. The fully collapsed product is at most one; the remaining contribution is \(O(e^{-\sigma})\) per nonempty band by (5). Every indicator of the triple is a sum of an unsigned and signed test of this form. Together with §§2–4 this proves (1).

**Scope.** Neither (2) nor the moving-prime argument isolates the event that \(p-h\) itself is prime at its natural relative scale. The interval geometry enters in §3 and especially (5), not in the individual-prime coefficient of Hughes.
