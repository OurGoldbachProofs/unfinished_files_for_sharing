# R97g · Recursive centered squares: switch a fixed number of actual layers to the sharp middle

**Status.** A paper reduction with quantitative absolute costs, conditional only on the stated established inputs (ordinary BV and the earlier uncut quadratic-ramp estimates). It does not prove an upper estimate for the new whole signed test. Work with one fixed \(h=2\) or \(h=-2\), **not** an average. The ordinary reference discussed below is not a distribution assertion for this h.

## 1. Statement

Write \(L=\log X,\ \mathfrak S_2=2\prod_{p>2}(1-(p-1)^{-2}),\ H=\mathfrak S_2 X/L^2\),
\[
 [g]=H^{-1}\sum_{X<n\le2X}1_{\mathbb P}(n+h)g(n),\quad
 B_X=[1_{\mathbb P}],\quad F(n)=\sum_{d\mid n}\mu(d)(1-2\log_n d)_+^2,\quad
 A(n)=\sum_{d\mid n,\ d<\sqrt n}\mu(d).
\]
Fix an integer \(k\ge1\). Choose \(1000\log L/L\le\delta\le1/8\), either fixed or varying. The explicit correction \(M_k\) in §2 is a sum over proper divisors \(d\) with \(1<d\le X^{1/2-\delta}\) and \(\Omega(d)\le k\). In particular it uses **no** primality value of n or of its quotient \(n/d\). Set \(V=1+\log(1/\delta)\). We prove
\[
 \sum_d \left|\left[1_{d\mid n} M_{k,d}(n)\right]\right|=o(1),\qquad
 \sum_d \left[1_{d\mid n}|M_{k,d}(n)|\right]\ll_k V^k,                      \tag{1}
\]
\[
 \left[1_{\Omega(n)\le k+1}\left| F(n)-M_k(n)- A(n)\right|\right]
      \ll_k\delta V^{k-1},\qquad M_k=\sum_d1_{d\mid n}M_{k,d}.             \tag{2}
\]
The sums are over the indicated odd d. Constants are uniform in the stated range of \(\delta\), not in k. \(A\) here is the raw sharp sum, without taking a half-value on squares.

Take \(\delta\to0\). By [LD12 (1)](../../round89/long-divisors/riesz.md) we have \([F]=4+o(1)\), \([|F|]=O(1)\). Then \(k=3\) gives a single test with no positive contribution from any order up to four:
\[
 \begin{split}
 B_3^\triangle&=[1_{\{\mu^2(n)=1,\ \Omega(n)=3,\ P^+(n)<\sqrt n\}}],\\
 T_{\ge5}&=[1_{\Omega(n)\ge5}(F-M_3)],\\
 \boxed{\quad B_X-2B_3^\triangle+T_{\ge5}=4+o(1).\quad}                    \tag{3}
 \end{split}
\]
The bound \(\liminf (T_{\ge5}-2B_3^\triangle)<4\) is equivalent to \(\limsup B_X>0\), by subtraction along the **same** sequence. The latter would be stronger than mere infinitude. The absolute price of this signed test is \(O(V^3)\); e.g. for any \(g(X)\to\infty\) take \(\delta=\max(1000\log L/L,\exp(-g(X)^{1/3}))\) eventually, giving \(O(1+g(X))\). This does not give an absolute bound by 4 or a saving on a prior unchanged test.

For general fixed k, replace \(-2B_3^\triangle\) by the sum of \([A]\) restricted to squarefree odd orders \(3\le j\le k+1\), and replace 5 by \(k+2\). Each fixed low layer has bounded absolute price independently of \(\delta\), as seen in §4.

This combines [R97-L4](../literature/three.md)'s residue centering and [R97-L5](../literature/selberg.md)'s controlled Selberg squares with a **divisor recursion**. Multiplying the old charged terms independently by squares would not imply (2). [LD11](../../round89/long-divisors/odd.md) already has the balanced three-prime coefficient with the opposite placement in an all-odd representation. Here only a chosen finite prefix is sharp; the remaining large-order tail carries the new weight \(F-M_k\), not the all-odd sharp tail. This construction needs no distribution beyond the classical square-root level. We do not claim priority.

## 2. A triangular correction with zero model one divisor at a time

Only odd n arise, since \(n+h>2\) is prime. Let \(D=X^{1/2-\delta}\), \(\mathcal D=\{1<d\le D:d\text{ odd},\ \Omega(d)\le k\}\), \(v_d=\log_X d,\ h_d=1/2-v_d,\ Z_d=X^{h_d/4}\). The subscripted \(h_d\) is a positive real slack, not the shift h. For d in \(\mathcal D\), let \(\ell_d\) be the smallest odd prime not dividing d; it is at most \(P_k\), the \((k+1)\)-st odd prime. On \(j\le Z_d,\ \mu^2(j)=1,\ (j,2d\ell_d)=1\) put
\[
 g(j)=1/\phi(j),\quad b(j)=\prod_{p\mid j}(p-2)^{-1},\qquad
 S_d=\sum_{j} b(j),\qquad
 a_{d,j}=\mu(j)\frac{b(j)}{g(j)S_d}
       \sum_{\substack{u\le Z_d/j,\ \mu^2(u)=1\\(u,2d\ell_d j)=1}} b(u).
\]
Coefficients off that support are zero. We have \(a_{d,1}=1,\ |a_{d,j}|\le1\): for each admissible u all products \(e u\) with \(e\mid j\) are distinct across the pairs and \(\sum_{e\mid j}b(e)=b(j)/g(j)\).
Define
\[
 W_d(m)=\left(\sum_{j\mid m}a_{d,j}\right)^2,\qquad
 C_d(m)=\big(1-(\ell_d-1)1_{\ell_d\mid m}\big)W_d(m)
       =\sum_{j\mid m}c_{d,j}.
\]
Explicitly expand the square at \([r,s]_{\rm lcm}\), and at \(\ell_d[r,s]_{\rm lcm}\) with coefficient multiplied by \(-(\ell_d-1)\). Thus \(c_{d,1}=1\); every supported j is odd, squarefree, coprime to d, and \(j\le\ell_d Z_d^2\). In particular
\[
        d j\le P_k X^{1/2-\delta/2}\le \sqrt X L^{-400}                  \tag{4}
\]
for large X at fixed k.

For \(X<y\le2X\) write \(f_y(e)=(1-2\log_y e)^2\) when \(e\le D\). Compute \(a_d^*(y)\) recursively in increasing d by
\[
 a_d^*(y)=\mu(d)(f_y(d)-1)-
       \sum_{\substack{e\mid d\\1<e<d}}a_e^*(y)c_{e,d/e},
 \qquad M_{k,d}(n)=a_d^*(n)C_d(n/d)\quad(d\mid n).                      \tag{5}
\]
In particular \(a_p^*=4(\log_y p)(1-\log_y p)\); repeated-prime d have \(a_d^*=0\) by induction on the support of \(c\). For fixed k the recursion has boundedly many terms and bounded depth: on \(\Omega(j)\le k\) the lcm formula gives \(|c_{e,j}|\ll_k1\). Hence \(a_d^*\) has supremum plus total variation \(O_k(1)\) on the dyad by (5) and monotonicity of \(f_y\). Summing (5) down the divisor lattice also gives the **other** identity
\[
 a_d^*(y)=\sum_{j\mid d}\mu(j)f_y(j)
          -\sum_{\substack{e\mid d\\1<e<d}}a_e^*(y)C_e(d/e).            \tag{6}
\]
Indeed \(\sum_{j\mid d}\mu(j)=0\) for \(d>1\), and \(C_d(1)=1\).

We record uniform estimates needed for the **absolute**, not just centered, transfer. The calculation of [L5 (1)–(2)](../literature/selberg.md) applies with \(6p\) replaced by \(2d\ell_d\):
\[
 \sum_{r,s}a_{d,r}a_{d,s}g([r,s]_{\rm lcm})=1/S_d,\qquad
 S_d=c(d)\log Z_d+O_k(1),\quad
 c(d)=\frac{1}{\mathfrak S_2}\prod_{p\mid d\ell_d}\frac{p-2}{p-1}
       \asymp_k1.                                                       \tag{7}
\]
For the first equality use \(g([r,s])=g(r)g(s)\sum_{w\mid(r,s)}1/b(w)\) and inversion over multiples. For the second, convolve the squarefree summand with the inverse of \(1/n\). Local coefficients away from \(2d\ell_d\) are \(O(p^{-2})\) on the first two powers and vanish above. Omitted primes have polynomial \(1-t/p\); there are boundedly many and even the log moment is uniformly bounded. This proves (7) for any real upper cutoff \(\ge1\). Omitting also the primes of a squarefree \(j,\ \Omega(j)\le k+1\), multiplies the leading coefficient by \(g(j)/b(j)\) provided \((j,2d\ell_d)=1\). Consequently for all such j (also \(j>Z_d\))
\[
             a_{d,j}=\mu(j)(1-\log_{Z_d}j)_++O_k(1/\log Z_d).
\]
For \(P_k<p,\ p\nmid d,\ p\mid m,\ \Omega(m)\le k+1\), pair the square's **inner** divisors at j and pj with \(p\nmid j\); powers of p beyond the first carry zero. Coprimality exclusions affect the pair together. The Lipschitz estimate and \(\log p\ge1\) give
\[
 |C_d(m)|\ll_k\min(1,v_p/h_d)^2.                                      \tag{8}
\]
Similarly for **every** \(p\mid d,\ p>P_k\),
\[
 \sup_y |a_d^*(y)|\ll_k\min(1,v_p/h_d).                               \tag{9}
\]
For (9) use (6): its first sum pairs j and pj at cost \(O_k(v_p)\). In every proper-divisor term either \(p\mid e\) and (9) is already available, or (8) applies to \(C_e(d/e)\). In both cases \(h_e\ge h_d\). The distinction between (5) and (6) is important for this small-prime cancellation.

## 3. Transfer and absolute cost

Expand \(W_d\) in pairs r,s. With \(b_0=[r,s]_{\rm lcm}\), the two model terms for the signed kernel at \(d b_0\) and \(d\ell_d b_0\) cancel **exactly**, because \(\ell_d\nmid d b_0\) and h is a unit at each modulus. For the absolute kernel \(|C_d|\), replace the coefficient \(-(\ell_d-1)\) by \(\ell_d-3\); the model multiplier before (7) is now at most \(2/\phi(d)\) times \(g(b_0)\).

All total errors here can be taken absolutely over the external d. A modulus q in (4) has \(\le 2\tau(q)3^{\omega(q)}\le2\tau(q)^3\) preimages: choose \(d\mid q\), the marked or unmarked branch, then the two squarefree divisors with prescribed lcm. Supremum and variation in (5), also after modulus of the weight, cost \(O_k(1)\). In detail, by the same [Vaughan BV statement, p.3](https://personal.science.psu.edu/rcv4/Bombieri.pdf#page=3) as L4–5, for \(q\le\sqrt X L^{-400}\) the sum of maximal prime-weight discrepancies \(E(q)\) up to \(3X\) is \(\ll XL^{-160}\) (including prime-power removal). Since \(E(q)\ll XL\tau(q)/q\) and \(\sum_{q\le\sqrt X}\tau(q)^7/q\ll L^{128}\), Cauchy gives \(\sum\tau(q)^3 E(q)\ll (XL^{-160}\cdot XL^{129})^{1/2}=o(H)\). Partial summation on the common dyad for \(n+h\) is allowed with the moving logarithm. This proves the first assertion of (1), and bounds the second left side by
\[
      O_k\left(\sum_{d\in\mathcal D}
                \frac{\sup_y|a_d^*(y)|}{\phi(d)h_d}\right)+o(1)          \tag{10}
\]
using (7) and \(L/\log Z_d=4/h_d\).

To see that (10) is \(O_k(V^k)\), use
\(\sum_{p\le2X}p^{-1}\min(1,v_p/t)^{1/j}\ll_j1+\log(1/t)\)
for \(1/L\le t\le1/2,\ j\ge1\), by the reciprocal-prime estimate in dyadic bands of \(\log p\); finitely many primes \(\le P_k\) may instead have weight 1. For \(h_d>1/4\), apply (9) to all eligible factors at once by geometric mean, with exponent \(1/k\) on each. This part is \(O_k(1)\), since \(1/\phi(d)\ll_k1/d\). On \(t\le h_d\le 2t,\ h_d\le1/4\), one factor has \(v_p\ge1/(4k)\). After fixing the others it is confined to an interval of v-length t, at reciprocal cost \(O_k(t+1/L)=O_k(t)\). Apply (9) with exponent \(1/k\) on the remaining factors; the slice costs \(O_k((1+\log(1/t))^{k-1})\). Summing dyadically from \(\delta\) proves (1).

## 4. The middle band on actual bounded-order rows

For \(\Omega(n)\le k+1\), every divisor of n below \(\sqrt n\) is proper and hence has order at most k. By (4) this is also true of each product \(d j\mid n\) in the correction. Unless n has a divisor
\[
                       D<b\le\sqrt{2X},                              \tag{11}
\]
all contributions collapse by (5): on each divisor \(1<b\le D\) the coefficient of \(M_k\) is exactly \(\mu(b)(f_n(b)-1)\). On these rows \(F-M_k=A\), **including repeats**. In (11) the number of rows alone is not used when \(\delta\) tends slowly to zero.

Here is a direct edge bound. A useful elementary estimate on \(\Omega(n)=j\le k+1\) is the following. Suppose \(n=b c\), \(b,c\ge X^{1/3}\) and b is restricted to a fixed log-X interval of width \(t\in[1/L,1]\). Put \(\epsilon_0=1/(10(k+1))\). Choose one large prime \(r\mid b\) and one \(s\mid c\), each at least \(X^{2\epsilon_0}\). First discard all n divisible by a square of a prime \(\ge X^{2\epsilon_0}\); their normalized cost against all bounded-order weights here is \(O_k(L^2(X^{-2\epsilon_0}+X^{-1/2}))\). The two chosen primes then occur once and are different. Fix the other \(j-2\) primes (with multiplicity) and their assignment to b,c, of product R. The reciprocal cost for r is \(O_k(t+1/L)\) by the elementary prime upper bound. For each such r sieve \(s,rRs+h\) as two actual primes. Their number is
\[
                              \ll_k X/(rR L^2).
\]
Indeed \(X/(rR)\ge X^{2\epsilon_0}/2\) on nonempty rows; at odd primes not dividing rR there are two distinct forbidden residues, at those dividing rR just one, and at 2 one. Use the ordinary two-root upper sieve, e.g. [LD12 §2 (3)](../../round89/long-divisors/riesz.md) at radius \((X/(rR))^{1/1024}\). The exceptional local product is bounded at fixed k. Summing over r, dividing by H, the cost is \(O_k(t/R)\). This is an upper bound, so enlarging to ordered choices or allowing any of the finitely many assignments is harmless.

On the low rows \(F-M_k\) is bounded by \(O_k(1)\), and for **any** \(p\mid n,\ p>P_k\) it is \(O_k(\min(1,v_p/\delta))\): pair F directly using the Lipschitz cutoff, then use (8) or (9) for each d according as \(p\nmid d\) or \(p\mid d\). Thus on (11), apply the edge bound with \(t=\delta+O(1/L)\) and distribute this minimum over the \(j-2\) primes in R, each power \(1/(k+1)\); fixed primes \(\le P_k\) cost boundedly. The reciprocal sum used after (10) gives \(O_k(\delta V^{j-2})\).

For A, first pay (11) in the same way **without weights** on rows having no \(p>P_k\) of exponent \(v_p<\min(\delta,\epsilon_0)\). The available factors then have reciprocal sum \(O_k(V)\). On the rest choose the smallest such p. Pairing the divisors in A according to presence of p shows that nonzero A requires
\[
                          \sqrt n/p\le b<\sqrt n
\]
for a divisor b. Use this even **without** (11). Here \(p\) is among the remaining \(j-2\) primes, not either large chosen prime. For each p the b interval is contained in \([\sqrt X/p,\sqrt{2X}]\), of log-X width \(O(v_p)\), and the other remaining prime factors are fixed small primes or at least p. Thus the bound for \(j\ge3\) is
\[
  O_k\left(\sum_{\substack{p>P_k\\v_p<\min(\delta,\epsilon_0)}}
     \frac{v_p}{p}\big(1+\log(1/v_p)\big)^{j-3}\right)
             \ll_k\delta V^{j-3}.
\]
The last estimate follows by dyadic bands in \(v_p\) and \(\sum_{p\le u}(\log p)/p\ll\log u\). For \(j=2\) this case is empty. A prime n has no edge. This proves (2).

For the final simplification of A one can discard **all** repetitions at these fixed orders at \(o(1)\) absolute cost: squares of primes above \(\exp(\sqrt L)\) have negligible integer count, and any smaller repeated prime forces, when A is nonzero, the preceding b interval with width \(O(L^{-1/2})\). Even the unrestricted reciprocal sums of the remaining factors cost only \(O_k((1+\log L)^{k-1})\). For squarefree even orders the paired divisors of n give \(A=0\) since the complementary Möbius signs are equal and sum to zero on all divisors. A squarefree composite with largest prime \(>\sqrt n\) also has \(A=0\), by summing over divisors of the complementary product. On three distinct primes below \(\sqrt n\), just 1 and the three singletons remain so \(A=-2\); on one prime \(A=1\). This proves (3). For a fixed higher order A has bounded absolute mass as well: the pairing at the least prime of exponent \(<\epsilon_0\) gives the same convergent sum with the other primes at least that large, while if all factors are larger their reciprocal sums are bounded (one largest prime is handled with the two-root sieve).

## 5. Use and limits

* Merely dropping the negative balanced three-prime term in (3) loses \(2B_3^\triangle\). For perspective the **ordinary** shape mass of its indicator is \(\pi^2/12\) by [LD11 §4](../../round89/long-divisors/odd.md), so on that diagnostic the loss would be \(1.6449\ldots\), larger than one ordinary prime unit. We do not identify \(B_3^\triangle\) with that value or assert an ordinary analogue of the exact residue centers.
* \(T_{\ge5}\) need not have a fixed sign, and includes nonsquarefree rows. No term involving a lower order is silently discarded into it. The bound (1) is on the total absolute cost of all incidence terms, not on the oscillation of the signed residual about its desired threshold. Replacing \(M_1\) by \(M_3\) changes the matching weight on higher orders, including [R97f](block.md)'s two-mark sample: **do not** append that deletion here.
* One may first freeze a small \(\delta>0\) for uniform absolute cost and then let it decrease using (2), or work on a single admissible sequence. The argument does not support arbitrary growing k. No positive twin-prime lower bound is claimed.

[recur97.py](recur97.py) tests both incidence recursions with exact rational arithmetic (a bit-length substitute for the logarithm), the square normalizations, the centered true-residue model, the d-dependent trigger, and the actual sharp-layer identity away from the boundary. Toy radii and a small numerical dyad exercise the finite algebra only; they do not test an asymptotic distribution theorem.
