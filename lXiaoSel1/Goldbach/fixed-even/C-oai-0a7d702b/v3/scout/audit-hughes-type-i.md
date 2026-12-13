# Reflected Hughes comparison, first part of the reduction

Audit 44. I did not author the [candidate](hughes-reflected.md). The fixed source and draft hashes are 095a0fc473fa5c1a0b2ffd3def514cf9bdc042d9799fa5a839690ac5941063f0 and a2b698724372b4f86e6b40ac265cd698bd693cff8ac7d200bb6de924d1b6ded5. This checks §§1–2 through (2) and (3), not the lattice, the register, the major arcs or the proof of the preprint. References are to [Hughes v1, pp. 19–23](https://arxiv.org/pdf/2612.15815v1#page=19).

**Decision.** (2) with the specified coefficients and arbitrarily large fixed logarithmic savings implies (1). The unit restriction and Type I matching are valid for $N=2x$ and $x/2<t\le x$. The passage does not use a uniform large-shift reading of Hughes Theorem 12. The $K$ in (1) must be available for the enlarged saving in (2). The checks below allow all arithmetic constants to depend on this fixed $K$.

## 1. Real support and weights

A dual phase in $h$ gives exactly the desired norm, with $F(t)$ supported on products of one prime from each disjoint band times an arbitrary cofactor. Unique factorization gives $|F(t)|\le \tau(t)$ even if several choices of $a$ occur at the same $t$. If a prime divides $N$ and $N-t$ is prime, then for a nontrivial common divisor of $t,N$ we need $N-t\mid t$. Here $N-t\ge t$ and equality requires $t=x$ prime, impossible for the product support for all large $x$ since $a=x^{o(1)}$ and $a>1$. The notation $(n,N)=1$ in the candidate concerns the relevant prime $n=N-t$ on this support. The model is zero unless that common prime exceeds $y$. There are $O(xL/y)$ exceptional integers by a union bound, so Cauchy, the divisor second moment and $C_y\ll L$ pay the stated cost. Thus $F$ can indeed be restricted to units by zeroing weights on *each* band prime dividing $N$ and on the nonunit cofactors.

Write $\mu_s,\Lambda_s$ for the parts up to $U$, and $\mu_b,\Lambda_b$ for the rest. The identity
\[
 \Lambda=\mu_s *\log-\mu_s*1*\Lambda_s+\Lambda_s+\mu_b*1*\Lambda_b
\]
follows by adding the two halves of $\mu*1$ on $\Lambda_b$. In our range the standalone $\Lambda_s$ vanishes. Multiplication by $R_Z$ distributes through every convolution because this indicator is completely multiplicative. This gives precisely the two Type I sums and the positive Type II term in the candidate. Removal of prime powers costs $x^{1/2+o(1)}$, including the factor from $F$ at a translated argument. Dyadic ranges of the Type II factors have scales $\gg x^{1/5}$ and product comparable to $x$, and there are $O(L^2)$ possible blocks, actually $O(L)$ when boundary blocks are combined. Perron at the two half-integer cuts leaves an error $O(x^{-2})$ per product before the harmless weights. One may take $0< h\le x$ as additional support for the dual weight. The same twist $m^{iv}k^{iv}$ can be absorbed by the indicated coefficients. This checks the sign and the support required of (2), without presuming a bound on it.

## 2. Type I for the moving residue

For $j\le x^{.41}$ coprime to $N$ the elementary progression estimate needed for the high-conductor tail is
\[
 \sum_{t\in I,\ t\equiv N\bmod j}|F(t)|
 \ll (x/j)\prod_i V_i+\exp(KL^\theta)\ll_K x/j.
\]
Only unit $a$ enter, and each gives at most $x/(aj)+1$ possibilities. This is uniform in the moving residue, and is the ingredient needed after the split at $R_1=f^{1/10}$ in H Lemma 22.

For clarity, separate a conductor dyad $r\asymp D$, use $j=ru$ and a primitive character modulo $r$, retaining the restrictions $(a h,u)=1$. In a band-product dyad $a\asymp Y$ the large sieve and Cauchy, after separating $ah\in I$, give the sum of absolute character products weighted by $1/\varphi(r)$ at most a logarithmic factor times
\[
     D\sqrt{x}+\sqrt{xY}+x/\sqrt Y+x/D.
\]
Here $f\ll Y=x^{o(1)}$, $D\le x^{.41}$. Summing $1/\varphi(u)$ and the dyads costs only powers of $L$. Thus the dyad bound before divisor losses is $x L^{O(1)}(1/D+1/\sqrt f)$. For $D\le R_1$ the crude conductor count per $j$ is $O(D\tau(j))$. Hölder with powers $3,3/2$, placing the cube of the divisor loss in the first factor, now gives $x L^{O(1)}D^{-1/3}$ per dyad. For all $D>R_1$ use the full progression estimate minus the conductors up to $R_1$, bounded in absolute value by $O_K(x/j+xR_1\tau(j)/\varphi(j))$. The same Hölder argument gives $x L^{O(1)}R_1^{-1/3}$ for this whole tail. This yields (3); the conjugate character is evaluated at $N$. No bound on $N$ relative to $j$ beyond coprimality is needed. Partial summation against $\log(N-t)$ costs at most another $O(L)$.

## 3. Low conductor constants

The cutoff of smooth divisors at $E=x^{1/100}$ loses at most $x\exp(-L^\kappa/100)L^{O(1)}$ integers before weights by Rankin. Cauchy also applies to products of divisor powers at both $t$ and $N-t$ by first taking their separate higher moments. For the reciprocal-totient tail use the same exponent and the convergent correction to the prime harmonic sum. Since $r\le R_0<y<Z$, every conductor factor on the Type I side occurs in the small-prime divisor $e$. For the two remaining rough factors $d,\ell$, a common prime $p>Z$ costs at most $L^{O(1)}\sum_{p>Z}p^{-2}$ in the separated expression and at most the same in the original expression, by supermultiplicativity of $\varphi$. For the rough Möbius sum multiply the inverse zeta factor by H Lemma 23's Euler factor at each excluded prime. At real part $-1/(2\log Z)$ the absolute correction has mass $O(\log Z)$ even for excluded primes dividing $tN$, since $\omega(tN)=O(L)$ and each such prime above $Z$ contributes $1+O(1/Z)$. The principal PNT errors and the remaining tail have the claimed exponential decay because $\kappa<1/2$. This proves the two evaluations for $d$ and eliminates the term carrying $\log n$ and the separated $\ell$ sum.

For squarefree $r$ coprime to $tN$ the low-conductor coefficient at cutoff $H\in\{y,Z\}$ is
\[
 C_H\,\frac{\mu(r)}{\varphi(r)}
       \prod_{\substack{p\le H\\p\nmid r t N}}\left(1-\frac1{p-1}\right).
\]
For any other $r$ it is zero. Since $2\mid N$ the ratio at $Z$ versus $y$ is defined on this support. Its excess over one is $O(L/y)$ by the product of $1-1/(p-1)^2$ over ordinary primes in that interval and $p/(p-1)$ at the exceptions. Summing over $r,\psi$ costs fixed log powers. No implicit constant from the fixed-shift conclusion of [H Theorem 12](https://arxiv.org/pdf/2612.15815v1#page=5) was used.

This verifies only the initial reduction. Even a proof of the sparse comparison would leave the least-prime powers in the Goldbach test outside the bands.
