# R13 | All bands: prime strip and total variation over prime powers

**Strengthening, paper only.** This supersedes the single-strip exponents of [03-extended-strip](03-extended-strip.md), which includes a self-contained upper-sieve calculation (S). It does not duplicate a saving. Inputs: [Hughes v1 Theorem 12, second display, and Lemma 14](https://arxiv.org/html/2612.15815v1#S2), [OurGoldbachProofs/anon-manuscript 03 (T) at ffde79a](https://github.com/OurGoldbachProofs/anon-manuscript/blob/ffde79a89b96c8f37aa0bcf49f5bcbf573722112/03-polylog-short-interval-elliott/paper/main.tex#L310-L346) with its [band parameters](https://github.com/OurGoldbachProofs/anon-manuscript/blob/ffde79a89b96c8f37aa0bcf49f5bcbf573722112/03-polylog-short-interval-elliott/paper/main.tex#L114-L129), and [the prime-power interpolation of the repository seat, §3](../repository/small-complement-elliott.md). No verification of the upstream proofs in their entirety or Lean statement is intended.

## 1. Two assertions at gap two

Fix \(L=\log X,\ 0<a<1/2,\ 1\le T\le\exp(C L^a)\) with C fixed, or smaller T. On odd m let
\[
 C_\alpha(m)=\sum_{B\mid m,\ B\le T}\alpha_B\mu(m/B)\log B,\quad |\alpha_B|\le1,
\]
zero on even m. For \(I\subset[X-2,2X+2]\) any interval, \(\nu=\pm2\), and \(\eta>0\),
\[
 \sum_{n\in I} C_\alpha(n+\nu)(\Lambda(n)-\Lambda_w(n))
     \ll X L^{-1/2+r+\eta},\qquad
 r=\begin{cases}
 a,&\alpha\text{ is one-bounded multiplicative},\\
 2a,&\text{arbitrary coefficients}.
 \end{cases}                                                     \tag{A}
\]
Here \(w=L^b\) for any sufficiently large fixed b, and \(\Lambda_w\) is Hughes's small-prime model. In particular, using arbitrary coefficients gives an absolute sum over B (a saving for \(a<1/4\)); the stronger bound for the original \(\alpha=1\) is signed (a saving for \(a<1/2\)). In either case \(\Lambda_w\) may be removed by the same Möbius BV/Bonferroni proof as [R11 §4](../../round11/lead/paper-only-hughes-strips.md), since its moduli are subpower relative to \(X/B\).

A different uniform assertion requires no multiplicativity of \(\alpha\). For any common one-bounded multiplicative g, with \(n=m+\nu\), we have
\[
 \sum_{\substack{p^j\le3X\\p\ {\rm prime},\ j\ge1}}
 \left|\sum_{\substack{m\in I\\p^j\mid n}}C_\alpha(m)\,g(n/p^j)\right|
 \ll X L^{-1/2+2a+\eta}.                                        \tag{B}
\]
The same estimates allow fixed smooth weights by partial summation. Formula (B) cannot be charged a further full logarithm. The proof of (B) works for \(1\le|\nu|\le L^{B_*}\) for a fixed \(B_*\), with the minor modification in §4. Assertion (A) uses a fixed shift only.

## 2. Choice of the bands, and (A) with arbitrary coefficients

Use the prefix/dyadic split in [03-extended-strip §1](03-extended-strip.md), **all** standard bands at scale x with \(\ell=\log x=L+O(\log L)\), and parameters chosen to meet both quoted source conditions. Choose the manuscript epsilon small with \(\vartheta=1/2-\epsilon/8>a\), its \(\kappa\) smaller than a and arbitrarily small, and c sufficiently large. Write \(\kappa_*=\log c/\log(8c)\). We may have both
\[
 \gamma=(\vartheta-\kappa)\kappa_*>1/2-\eta/10,\qquad
 \gamma_a=(a-\kappa)\kappa_*>a-\eta/10.
\]
For any fixed number of omitted bands the remaining primes have reciprocal sum \(\gamma\log L+O(1)\). From Hughes choose \(A_*=100\), its own \(K_0\) and \(B_0\), then \(b>B_0\). Denote by H and E having at least \(K_0\) occupied bands and the opposite. The cutoff T is not moved as x varies.

For arbitrary \(\alpha_B\), impose H on **the unmarked quotient \(d=m/B\)** where \(m=n+\nu\). Write \(\rho_J(v)\) for the omission indicator and reciprocal multiplicity in [03-high-band-intersection](03-high-band-intersection.md), i.e. \(1_{\omega_i(v)=0\ (i<\max J,\ i\notin J)}\prod_{i\in J}(1+\omega_i(v))^{-1}\). In the heavy part use \(m=ut\), u one prime from each band of J, with
\[
 \xi_p=-1,\quad
 \Gamma_J(t)=1_{t\ {\rm odd}}\sum_{B\mid t,\ B\le T}
          \alpha_B\log B\ \mu(t/B)\rho_J(t/B).
\]
Indeed \(B\mid t\) enforces \(u\mid d\), and outside repeated band primes \(\mu(u)\mu(t/B)=\mu(d)\). For each B the first occupied set is chosen on d, not on m. This makes the coefficients admissible despite the possible intersection between small primes and the bands. For instance if \(m=Bpqv\) is band-squarefree, B already contains one band prime, p,q are the first two marked primes of d in distinct bands, v unmarked, and \(K_0=2\) in the illustration, then \(u=pq\) and the B prime plays no role in \(\rho_J(v)\); no term with that prime in u and \(B\mid t\) occurs. The formula does not require such a pattern for the true \(K_0\).

Clip \(\Gamma_J\) at \(\ell^{30}\), restore the norm after applying Theorem 12, and sum the \(O((1+\log\ell)^{K_0})\) possible J. For every m there are at most \(\tau(m)\) choices of u across all J. Since \(|\Gamma_J(t)|\le \ell\tau(m)\), any clipping requires \(\tau(m)>\ell^{29}\); the tail against \(\Lambda+\Lambda_w\) costs at most \(O(\ell^{2-29}\sum_{m\le3x+2}\tau(m)^3)\ll x\ell^{-20}\). The repeated-square exceptions are negligible to any log power by the companion proof, with threshold now \(e^{\ell^\kappa}\). This proves the heavy estimate with full uniformity in \(\alpha\).

For E(d), fix an omitted set of fewer than \(K_0\) bands and B, and sieve d. For all odd \(p\nmid B,\ p\le x^{.01}\), exclude \(Bd-\nu=0\bmod p\) on the prime side, and exclude \(d=0\bmod p\) for non-omitted band primes. For \(p\mid B\) there is no prime obstruction, but **retain** the restriction on d from non-omitted bands. The elementary Selberg inequality (S) yields
\[
 \ll \frac{x}{\varphi(B)\ell}\ell^{-\gamma}+x^{.2+o(1)}.
\]
The product check at a band prime \(p\mid B\) is \(1-1/p\), since the first residue is absent. At \(p\nmid B\) in the bands the factor \(1-2/p\le(1-1/p)^2\); this proves the bound using the Mertens product excluding divisors of B for the prime condition only. The log weight cancels \(\ell^{-1}\). For the model use only the high exclusions on d and its \(O_b(\log L)\) pointwise bound. Summing with \(\log B\) costs \(O((1+\log T)^2)\) as in the companion. This proves the r=2a case of (A).

## 3. The multiplicative improvement: the marked factors themselves are sifted

Now impose H on **m**, not d. For real s use
\[
 F_s(m)=1_{m\ {\rm odd}}\sum_{B\mid m}\alpha_B B^{is}\mu(m/B).
\]
This is multiplicative, \(|F_s(m)|\le\tau(m)\), and, outside repeated band primes, \(F_s(ut)=F_s(t)\prod_{p\mid u}(\alpha_p p^{is}-1)\). Hence
\[
 \xi_p=(\alpha_p p^{is}-1)/2,\qquad
 \Gamma_J(t)=2^{K_0}F_s(t)\rho_J(t)
\]
reconstruct \(F_s(m)H(m)\). The choice is 1-bounded on primes. The previous clipping calculation, adjusting for the fixed \(2^{K_0}\), is uniform in every s and gives \(O(x\ell^{-20})\) or better for the resulting sum against the prime error.

Fourier inversion of \(v\mapsto v1_{v\le\log T}\) **on integer logarithms** is legitimate at total cost \(O((1+\log T)^2)\). Explicitly, for \(N=\lfloor T\rfloor\), multiply v by smooth steps vanishing at \(v\le-1\) and \(v\ge\log N+1/(4T)\), equal to one on \([0,\log N]\), with fixed smooth profiles rescaled on the two boundary intervals. Its first two derivative \(L^1\) norms are \(O(1+\log T)\) and \(O(T(1+\log T))\). Split the Fourier integral at 1 and T as in [small-complement-elliott §2](../repository/small-complement-elliott.md). The estimate for the heavy component thus transfers to \(C_\alpha(m)H(m)\) at negligible cost, even though its sharp cutoff need not be multiplicative.

In E(m), omit fewer than \(K_0\) occupied bands. Each surviving B must itself avoid every remaining band prime. The upper-sieve bound of §2 applies to d since it too avoids those primes. Uniformly over omissions,
\[
 \sum_{\substack{B\le T\\B\ {\rm avoids\ remaining\ bands}}}
        \frac{\log B}{\varphi(B)}
 \ll L^{2a-\gamma_a}\ll L^{a+\eta/10}.
\]
Indeed enlarge the B bound to \(T_*=\exp(C' L^a)\) with fixed \(C'\ge\max(C,1)\), remove complete bands below \(T_*\) of reciprocal mass \(\gamma_a\log L+O(1)\), and use \(\sum_{j\ge1}1/\varphi(p^j)=p/(p-1)^2=1/p+O(p^{-2})\) in the Euler product on allowed primes. One logarithm is paid trivially. The model with denominator B is no larger at this stage, up to its \(O_b(\log L)\) normalization. Summing over omitted sets and the dyads proves (A) with \(r=a\).

## 4. All prime powers, including arbitrarily small ones

For a common one-bounded multiplicative g, first show
\[
 \sum_{m\in I} C_\alpha(m)g(m+\nu)\ll X L^{-1/2+2a+\eta/2}. \tag{C}
\]
Apply **03 (T)** at parent scale X with \(A_*=100\) and \(B_{\rm shift}\ge B_*+1\). The X-side \(C_\alpha(m)=C_\alpha(s(m))\mu(r(m))\), since \(T\le Z\), so its clipped version meets the G hypothesis. Take H on \(n=m+\nu\) using the full family with the fixed K of this theorem. Choose \(\xi_p=g(p)\), \(\Gamma_J(t)=g(t)\rho_J(t)\). The reconstruction of \(g(n)H(n)\) is exact away from repeated band primes; the same divisor tail estimate as before applies. For \(E(n)\), fix B dividing m, omit fewer than K bands, count d with \(Bd+\nu\ne0\bmod p\) for each remaining \(p\nmid B\). This gives \(O((X/\varphi(B))L^{-\gamma}+X^{.2+o(1)})\) by the same sieve. It uses no coprimality assumption on \(\nu\); ignoring restrictions at \(p\mid B\) is safe. Summing over B proves (C), including moving shifts as stated. No factor \(1/\ell_{\rm AP}\) for an extra progression is asserted.

Use the [repository seat's interpolation, §3](../repository/small-complement-elliott.md), with \(J_0=\lceil 60\log L/\log2\rceil\). For arbitrary unit-disc row coefficients \(a_{p^j}\), replace \(g(p^k)\) by
\[
 (1-t)g(p^k)+\frac{t}{J_0}\sum_{j\le\min(k,J_0),\,j\ge1}a_{p^j}g(p^{k-j}),\qquad 0\le t\le1
\]
and subtract the choice with all coefficients zero. The identically zero g gives a trivial conclusion; otherwise \(g(1)=1\). The multiplicative extension remains one-bounded. After applying (C) remove \(\omega(n)>J_0\), at absolute cost \(O(XL^{-20})\) by \(\sum2^{\omega(n)}\ll XL,\ |C_\alpha(m)|\le L\tau(m)\), and Cauchy. The resulting sum is a polynomial of degree at most \(J_0\). Its derivative at zero multiplied by \(J_0\) inserts precisely the rows \(a_{p^j}g(n/p^j)\) with \(1\le j\le J_0\). Markov's inequality costs \(O(J_0^2)\) for the derivative; all three factors are absorbed within \(\eta/2\). The removed integers and the set with a power \(j>J_0\) cost \(O(XL^{-20})\) even paying \(O(L)\) per n for all the rows, as \(\sum_{p,j>J_0}p^{-j}\ll 2^{-J_0}\). Taking the diagonal row phases now gives (B).

## 5. Link to the long-long remainder

Combine (A) with [the all-band intersection](../repository/all-band-intersection.md) in its multiplicative case. For \(D=\sqrt X\exp(-L^{1/10})\), \(T=\exp(2L^{1/10}-(\log L)^2)\), \(V\) fixed and \(\alpha=\beta=1\), the signed union in R11 is \(O(X L^{-2/5+\eta})\), the overlap separately \(O(X L^{-4/5+\eta})\). The Möbius BV margin and nonintersection with the short corner are unchanged from [03-extended-strip §2](03-extended-strip.md). With a separately redefined \(D=\sqrt X\exp(-L^a), T=\exp(L^a)\), the same proof gives \(O(XL^{-1/2+a+\eta})\) for **any fixed \(0<a<1/2\)**. This is a new decomposition, not a license to excise the wider strips at the original D. The unpaid family still includes both B,Q growing as positive powers of X. No sign conclusion on that family, and no twin-prime theorem, follows.
