# R6 / Marking a third integer: normalization under two simultaneous sieve conditions

**Standalone paper lemma for independent checking.** This note does not assume the OpenAI preprint, GRH, a twin-prime estimate, or any conjectural distribution. The form of the marks is taken from [OpenAI's Artin manuscript, fixed tree, L24–59](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Primitive-roots-for-every-admissible-integer-base-October-4-2026/build/sections/08-type-ii.tex#L24-L59). Their use here on the **third integer** \(qh-1\), and the normalization below, are our transfer argument. The Markov and CRT calculations below suffice for this step. See [the companion note](third-integer-covariance.md) for the separate source-dependent cancellation.

## 1. Setup and statement

Let \(L=\log X,\ a=7/40,\ W=\exp(L^{.24}),\ D=X^{.01}\), and \(V(z)=\prod_{p\le z}(1-1/p)\). Fix positive integers \(K,N\) and choose \(NK\) distinct exponents \(a_{ji}\in(.1,.2)\), \(1\le j\le N,1\le i\le K\), increasing within each j. Fix these before letting X grow. The groups
\[
 G_{ji}=\{p\ {\rm prime}:\exp(L^{a_{ji}})\le p\le\exp(2L^{a_{ji}})\}
\]
are disjoint for large X; \(V_{ji}=\sum_{p\in G_{ji}}1/p\to\mu=\log2\). Set \(c=1/2\),
\[
 \omega_{ji}(t)=\sum_{p\in G_{ji}}1_{p\mid t},\quad
 B_j(t)=\prod_{i=1}^K \frac{\omega_{ji}(t)c^{\omega_{ji}(t)-1}}{V_{ji}},\qquad
 B(t)=\frac1{N m_K}\sum_{j=1}^N B_j(t),\quad m_K=e^{K\mu(c-1)}.
\]
A zero numerator contributes zero. The marks are nonnegative bounded functions for fixed K.

Let \(b\) be a positive integer with \(P^-(b)>D\), and let \(s\) vary on any interval of length \(T\ge X^{.20}\) where \(s,bs-1,bs+2>0\). For \(z=W\) or \(z=D\), consider
\[
 {\cal S}=\{s:P^-(s)>z,\ P^-(bs+2)>D\}.
\]
Then, uniformly in these intervals and b,
\[
 |{\cal S}|\ll\frac{T}{\log z\log D},\qquad
 \sum_{s\in{\cal S}} |B(bs-1)-1|
 \ \ll \frac{T}{\log z\log D}
       \left(\sqrt{A_K/N}+o(1)\right),                               \tag{1}
\]
where \(A_K=\big((1/\mu+c^2)e^{(1-c)^2\mu}\big)^K-1\). The implied constants can be taken absolute, but the \(o(1)\) need not be uniform in \(K,N\) or the chosen exponents. In particular, choose K first, then N as large as necessary, then let X grow. No rate uniform in growing K or N is used. The second estimate is **in the natural upper-sieve units**, not relative to an unknown population of two simultaneous primes.

## 2. Proof

Ignore 2 in the sieve, as upper bounds suffice. For each odd prime \(p\le D\), exclude the residue \(bs=-2\) and, if \(p\le z\), also \(s=0\). They are separate roots; denote their number by \(\nu(p)=1+1_{p\le z}\). Write \(I_d(s)\) for the condition that s is in the excluded classes at every \(p\mid d\) (1 for \(d=1\)). Use only odd squarefree d, and multiplicative factors \(g(p)=\nu(p)/p,\ H(p)=g(p)/(1-g(p))\). Take
\[
 G=\sum_{d\le D} H(d),\qquad
 \sum_{d\le D,\ r\mid d}\lambda_d g(d)=\mu_{\rm Mob}(r)H(r)/G,\qquad
 {\cal R}(s)=\Big(\sum_{d\le D}\lambda_d I_d(s)\Big)^2 .
\]
All \(\lambda_d\) not on this support are zero. To avoid a notational clash, \(\mu_{\rm Mob}\) is the Möbius function, not the constant \(\mu\). The triangular inversion in [R5 §3](../../round05/literature/row-psd-radius.md) applies unchanged: \(\lambda_1=1,\ |\lambda_d|\le1,\ \sum_{d,e}\lambda_d\lambda_e g([d,e])=1/G\). Hence \({\cal R}\ge1_{\cal S}\) and
\[
 \sum_s{\cal R}(s)=T/G+O(D^4),\qquad G\asymp\log z\log D.            \tag{2}
\]
For the latter use the Euler product over \(p\le D\) for the upper bound and primes \(p\le D^{1/8}\) for the lower bound. In the smaller product the mean log of the sampled divisor is at most \(\sum_{2<p\le D^{1/8}}2\log(p)/p\le(.25+o(1))\log D\); thus a fixed fraction lies below D. Both products are of the stated order by Mertens, since \(\log\min(z,D^{1/8})\ge(\log z)/8\).

For a product d of a fixed number r of distinct group primes, the extra condition \(d\mid bs-1\) picks one residue at each prime, different from both excluded residues because each group prime exceeds 3. By CRT
\[
 \sum_{s:\ d\mid bs-1}{\cal R}(s)
 =\frac{T}{d}\sum_{\substack{e,f\le D\\(ef,d)=1}}
       \lambda_e\lambda_f g([e,f])+O(D^4).                         \tag{3}
\]
Here both (2) and (3) use at most \(D^2\) pairs, at most \(2^{\omega([e,f])}\le D^2\) classes per pair, and absolute coefficients bounded by one. The restricted main sum in (3) differs from \(1/G\) by at most
\[
 \sum_{p\mid d} \frac6p \prod_{2<l\le D,\ l\ {\rm prime}}(1+6/l)
 \ll L^6\sum_{p\mid d}1/p.
\]
Indeed a squarefree lcm allows at most three local choices per prime, each charged \(g(p)\le 2/p\). This is \(O_{r,A}(L^{-A})\) for every fixed A, since all group primes exceed \(\exp(L^{.1})\).

Consider the probability on the s-interval proportional to \({\cal R}\). Every joint factorial moment of the \(NK\) group counts at \(bs-1\) converges to that of independent Poisson variables of mean \(\mu\). In detail, expand the falling factorials as ordered distinct prime choices. Their reciprocal product sum tends to \(\mu^r\) for total degree r, since repeated primes cost \(O_{r,K,N}(\sum_{p\in\cup G_{ji}}1/p^2)\). There are at most \(\exp(2r L^{.2})=X^{o(1)}\) such choices for large X. Their accumulated rounding cost, divided by \(T/G\), is \(\ll X^{.04+o(1)}L^2/T=o(1)\). The error in the main sum similarly vanishes by the harmonic bound in (3). This proves factorial moment convergence of all fixed orders, uniformly in b and T. For clarity, bounded first moments give tightness, higher moments give uniform integrability of each fixed moment, and the limits determine the law by the everywhere finite Poisson moment generating function. The argument also applies to every sequence of admissible b and intervals, giving uniform convergence for bounded functions on this fixed integer lattice.

For \(Z_0\) Poisson of mean \(\mu\),
\[
 {\bf E}\frac{Z_0c^{Z_0-1}}\mu=e^{(c-1)\mu},\qquad
 {\bf E}\Big(\frac{Z_0c^{Z_0-1}}\mu\Big)^2=(1/\mu+c^2)e^{(c^2-1)\mu}.
\]
Our marks are bounded for fixed K, with \(V_{ji}\to\mu\). Independence in the limit therefore gives \({\bf E}_{\cal R}(B-1)^2=A_K/N+o(1)\). Multiplying by (2), then applying Cauchy--Schwarz and \({\cal R}\ge1_{\cal S}\), proves (1). This is a statement under a **positive sieve majorant**, not a claim of a Poisson law inside the actual prime-hit set.

## 3. Application to the discrepancy

Let \(X^a<q\le\sqrt X\) run over primes, \(T_q=X/q\). Allow any \(\gamma=\gamma(q)\in[a,.4]\) and any subset of the prime or semiprime slopes in \(T_q<h\le2T_q\) with all prime factors \(>X^\gamma\). Let \(J_q(h)\) be its indicator. Let \(U_q(h)\) be any coefficient with
\[
 |U_q(h)|\le C\,1_{P^-(h)>W}/(LV(W)).
\]
With \(\theta(n)=(\log n)1_{\mathbb P}(n)\), \(|\xi_q|\le C\), one obtains
\[
 \sum_{q,h}|\xi_q| (J_q(h)+|U_q(h)|)\theta(qh+2)|B(qh-1)-1|
 \ll_C \frac XL\big(\sqrt{A_K/N}+o(1)\big).                         \tag{4}
\]
For h prime take \(s=h,\ b=q,\ z=D\); (1) and \(\log(qh+2)\ll L\) give \(O(T_q/L)\) times the stated bracket. For \(h=rs,\ r\le s\) both prime, fix r and enlarge s to \((T_q/r,2T_q/r]\), of length \(\gg X^{1/4}\) because \(r\le\sqrt{2T_q}\). Take \(b=qr,\ z=D\); summing over \(r>X^a\) costs \(O(1)\) harmonically. For \(U_q\) take \(s=h,\ b=q,\ z=W\) and use \(1/V(W)\ll\log W\). Finally \(\sum_{X^a<q\le\sqrt X}1/q=O(1)\) over primes. No sign cancellation is used in (4). Proper powers in the output can instead be removed before using it, at cost \(X^{1/2+o(1)}\) for bounded or fixed logarithmically bounded coefficients since each m has at most \(1/a+O(1)\) possible marked divisors q. This concludes the source-independent part.
