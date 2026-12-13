# CP · The critical one-factor row

## 1. Sampling and the open question

Fix \(u>0\). For integers \(X\to\infty\) let \(L=\log X,\ P=uL\log L\). Let q be uniform among odd integers in \((X,2X]\) and put
\[
 {\cal P}=(P,2P]\cap\mathbb P,\qquad
 N=|{\cal P}|\sim uL,\qquad
 Z(q)=\#\{p\in{\cal P}:pq+2\in\mathbb P\}.
\]
The random variable is the number of **actual prime outputs in one row**; each candidate p is tried once. Write
\[
 s_l=1-(l-1)^{-2},\quad h_l=(l-1)/(l-2),\quad
 {\cal S}=2\prod_{l>2}s_l,\qquad
 \Psi(q)={\cal S}\prod_{l>2,\ l\mid q}h_l
\]
over primes l. Use independent bits \(B_l\) with \(\Pr(B_l=1)=1/l\), \(l>2\), and
\[
                   \lambda=u{\cal S}\prod_{l>2} h_l^{B_l}.
\]
The product is finite a.s. in the sense of convergence to a finite value, since the expected logarithmic sum converges. Fix \(z\ge3\), \(M_z=\prod_{l\le z}l\), and an odd class \(b\bmod M_z\), not necessarily a unit. Use subscript b to condition the rows on this class, and on the model side to fix \(B_l=1_{l\mid b}\) through z. Remaining bits are independent as before.

**CP (open):** for each such fixed \(u,z,b\) and each integer \(j\ge0\), is
\[
               \Pr_b(Z=j)\ \longrightarrow\
                       \mathbb E_b[e^{-\lambda}\lambda^j/j!] ?        \tag{1}
\]
Thus the proposed Poisson law is conditional on the small prime data and mixed over the rest. In particular the predicted probability of no success is **not** \(e^{-2u}\) in the unconditional case: \(\mathbb E\lambda=2u\) but \(\lambda\) is not constant, already because of \(B_3\).

This is a different regime from [DS](../batch19/prescribed-rows.md). There are only order L candidates, the diagonal of the ordinary second moment is of the same order as the whole, and even the conjectured count does not concentrate to a deterministic value given the local factors. The paper results below do not assume (1).

## 2. True means and all fixed upper factorial moments

Use the falling factorial \((Z)_k=Z(Z-1)\cdots(Z-k+1)\), and let
\[
 \Psi_z(b)=2\prod_{2<l\le z}s_l h_l^{1_{l\mid b}},\quad
 V_{k,>z}=\prod_{l>z}s_l^k\left(1+\frac{h_l^k-1}{l}\right),\qquad
 \mu_b=u\Psi_z(b).
\]
Then for every fixed integer \(k\ge1\),
\[
 \mathbb E_b\lambda^k=\mu_b^k V_{k,>z},\qquad
 \limsup_X\mathbb E_b(Z)_k
       \le (k-1)!4^{k-1}\mu_b^k V_{k,>z}.                             \tag{2}
\]
For \(k=1\) there is equality in the limit, and \(V_{1,>z}=1\). In particular the upper constants for the second and third factorial moments are **4 and 32**. Here and below all estimates are for each fixed k, not uniformly in k.

*First moment.* Put \(G(m)=m/\varphi(m)\) and \(\chi_b(p)=1_{(bp+2,M_z)=1}\). For a single p the prime \(pq+2\) runs in one class modulo \(pM_z\), with prime probability \((1+o(1))G(pM_z)/L\) if admissible and zero otherwise. This uses Siegel–Walfisz and is uniform since \(pM_z=L^{O_z(1)}\). As \(p\) varies it is asymptotically uniform on the units modulo the fixed \(M_z\). The fraction admissible tends to \(\Psi_z(b)/G(M_z)\): an odd prime l excludes just one unit if \(l\nmid b\), otherwise none. Thus \(\mathbb E_b Z\to\mu_b\).

*Local factors for k distinct candidates.* We can first enlarge z to exceed \(2k\), since averaging over finer classes recovers (2) at any smaller z. For an ordered tuple of distinct \(p_i\in{\cal P}\), put \(\nu_l=\#\{p_i\bmod l\}\) and
\[
 S_z(\mathbf p)=\prod_{l>z}\frac{1-\nu_l/l}{(1-1/l)^k}.
\]
If l is one of the \(p_i\), a zero coefficient gives no forbidden root for q; this convention in \(S_z\) costs only \(1+O_k(1/P)\), as will skipping all these primes. Then
\[
 \frac1{N^k}\sum_{\mathbf p\ {\rm distinct}}
          \prod_{i=1}^k\chi_b(p_i)\ S_z(\mathbf p)
   \longrightarrow (\Psi_z(b)/G(M_z))^k V_{k,>z}.                    \tag{3}
\]
Indeed on a fixed extra prime the expected contribution for independent uniform units \(p_i\) is the probability of k successes in the residue test for one uniform q, divided by \((1-1/l)^k\). Conditioning on \(l\mid q\) gives precisely the local factor of \(V_{k,>z}\). The prime number theorem in fixed progressions and CRT apply jointly on every fixed finite set; coincidences of actual primes cost \(O_k(1/N)\) there.

For uniform tails, off the collisions \(\nu_l<k\) the factors are \(1+O_k(l^{-2})\); in all cases the absolute logarithm is
\[
 \ll_k l^{-2}+\sum_{i<j}1_{l\mid p_i-p_j}/l .
\]
For distinct p and \(p'\), each fixed power of \(\prod_{l\mid p-p',\,l>z}(1+C_k/l)\) has bounded mean, with the mean excess from 1 on \(l>y\) tending to zero as y tends to infinity. Expand the product over squarefree divisors d with coefficients at most \(C^{\omega(d)}/d\) for a fixed C. Up to \(P^{1/3}\), fix \(p'\) and use Brun–Titchmarsh for p, paying \(O(1/\varphi(d))\) in probability. The series converges absolutely. Above \(P^{1/3}\) the total is \(P^{-1/3+o(1)}\) by the divisor bound for a nonzero difference of size at most P. Hölder over the finitely many pairs now gives bounded second moments of the whole product and vanishing relative tails in mean square (use also \((Y-1)^r\le Y^r-1\) for \(Y\ge1,\ r\ge1\)). This proves (3).

## 3. Keep one true prime, sieve the other forms

Suppose \(k\ge2\); write \(d_0=k-1\). Fix the tuple in (3), with all k admissible. Count the first prime \(p_1q+2\) exactly and test the remaining forms for small prime divisors. At \(l>z\) outside the primes dividing \(\prod_i p_i\), the conditional density of the union of forbidden residues is
\[
 \rho_l=(\nu_l-1)/(l-1).
\]
In fact among the \(\nu_l\) roots for q, the one killing the first form is not a unit in the first prime variable and is excluded. Put \(\rho_l=0\) on skipped primes and \(l\le z\). We only sieve with squarefree d made from primes of positive density. For such d satisfying the condition at every prime, CRT gives \(\prod_{l\mid d}(\nu_l-1)\) unit classes for the first prime modulo \(p_1 M_z d\). Each tested prime is much smaller than the first prime, so the exclusion of its nonunit class is exact.

For \(0<\eta<1/10\) use a Selberg square with support \(D=X^{1/4-\eta}\), constant coefficient 1. All k true primes survive with square weight 1. Put \(T=p_1 X\). The expected first-prime indicator on a b-row at the specified divisibility conditions has main term
\[
   \frac{\pi(2T+2)-\pi(T+2)}{T}\,
   \frac{X}{M_z\#\{q\text{ in the row class}\}}\ G(p_1 M_z)\prod_{l\mid d}\rho_l .
\]
The initial scalar is \((1+o(1))/L\). Use unweighted prime counts and the **maximal residue** Bombieri–Vinogradov theorem, as recorded just after [Pascadi v2 (1.1)](https://arxiv.org/html/2505.00653v2#S1.E1), at the two endpoints. For d up to \(D^2\), \(p_1 M_z D^2\le T^{1/2-\eta}\) eventually. As in [DS §3](../batch19/prescribed-rows.md), the sum of maximal discrepancies over these d is \(O_A(TL^{-A})\) for every fixed A. The extra factors from the number of classes and lcm multiplicity together are at most \((3d_0)^{\omega(d)}\). Cauchy with the elementary discrepancy bound \(O_z(XL^2/d)\) and the divisor Euler product absorbs them and all fixed log powers. Thus the total normalized remainder is smaller than any inverse log power uniformly in our tuple.

For completeness let \(w(l)=\rho_l/(1-\rho_l)\) on the tested primes and extend multiplicatively to squarefree d. For square coefficients \(\lambda_d\), put \(y_r=\sum_{r\mid d}\lambda_d\rho(d)\), with all indices supported on the tested squarefree numbers through D. The main quadratic form and constraint are
\[
 \sum_{d,e}\lambda_d\lambda_e\rho([d,e])
      =\sum_r y_r^2/w(r),\qquad \sum_r\mu(r)y_r=1.
\]
This follows by expanding \(1/\rho((d,e))\) over divisors. The minimum is \(1/\sum_r w(r)\), attained with \(y_r=\mu(r)w(r)/\sum w\). Inverting gives \(|\lambda_d|\le\prod_{l\mid d}(1-\rho_l)^{-1}\ll_k L^{O_k(1)}\), sufficient above.

The denominator is
\[
 \sum_{r\le D} w(r)=(1+o(1))\frac{(\log D)^{d_0}}{d_0!\ \mathfrak S},
 \qquad \mathfrak S=\prod_l\frac{1-\rho_l}{(1-1/l)^{d_0}}.
\]
Here \(w(r)=0\) off the indicated squarefree support. To check uniformity, factor the summand as the convolution of \(\tau_{d_0}(n)/n\) with the function whose local polynomial is
\((1+w(l)y)(1-y/l)^{d_0}\), allowing \(w(l)=0\). Every nonconstant coefficient is \(O_k(l^{-2})\) except possibly at primes of the nonzero integer \(M_z\prod p_i\prod_{i<j}(p_i-p_j)=L^{O_{k,z}(1)}\), where \(O_k(l^{-1})\) suffices. The absolute sum weighted by \(1+\log n\), and also \(\mathfrak S\), are \((1+\log L)^{O_{k,z}(1)}\) at worst. Indeed there are at most \(O_{k,z}(1+\log L)\) exceptional primes and their logarithms sum to the same order. The convolution factor has total sum \(1/\mathfrak S\). Use \(\sum_{n\le Y}\tau_{d_0}(n)/n=(\log Y)^{d_0}/d_0!+O_k((1+\log Y)^{d_0-1})\) by successive harmonic summation. The log-weighted bound handles both truncation and replacing \(\log(D/n)\) by \(\log D\). This proves the denominator estimate.

Now \(\mathfrak S=G(M_z)^{d_0} S_z(\mathbf p)(1+O_k(1/P))\). Since \(G(p_1)=1+o(1)\), the k-prime probability is at most
\[
 \frac{d_0!(1+o(1))}{(1/4-\eta)^{d_0} L^k} G(M_z)^k S_z(\mathbf p)+o(L^{-k}).
\]
Sum over distinct tuples in (3), use \(N/L\to u\), then let \(\eta\downarrow0\). This proves (2).

## 4. An unconditional test on the discrete rows

For the **unconditional** distribution of odd q take two reweightings of the same row measure. One weights a row by
\[
 A(q)=N^{-1}\sum_{p\in{\cal P}}\log(pq+2)1_{\mathbb P}(pq+2),
\]
the other by
\[
 B(q)=N^{-1}\sum_{p\in{\cal P}} W(pq+2),\qquad
 W(n)=G(M_L)\,1_{(n,M_L)=1}.
\]
Normalize each by its own mean. Write \({\cal T}_X\) for the total variation of these **q alone** laws; the choice of p is not revealed. With \(U_c\) as in [IA (3)](finite-interfaces.md), put \(V_2=\prod_{l>2}(1+(l-1)^{-3})\). We have
\[
 \begin{split}
 \liminf_X\Pr(Z>0)&\ge\mathbb E U_4(\lambda)>
                 \frac{2u}{1+8uV_2},\\
 \frac{\mathbb E[\{\lambda\}(1-\{\lambda\})]}{2u}
    &\le \liminf_X{\cal T}_X\le\limsup_X{\cal T}_X
       \le\frac{\mathbb E[\lambda(1-U_4(\lambda))]}{2u}.              \tag{4}
 \end{split}
\]
The lower bound for TV is strictly positive at every fixed u. Both sides in its bound tend to one as \(u\downarrow0\), **after** taking X to infinity. Thus the critical scale does not permit the vanishing absolute error of the supercritical conjecture in DS. This assertion is about one multiplier at this specific shorter scale.

First,
\[
  \|A-Z/u\|_1=o(1),\qquad \|B-\Psi\|_2=o(1),\qquad
  {\cal T}_X=\frac1{4u}\mathbb E|Z-u\Psi(q)|+o(1).                    \tag{5}
\]
The first follows from \(\mathbb EZ\to2u,\ N\sim uL\) and uniform logarithms. For the second, fix z. In the B average \(p>L\) eventually. Within each admissible class b, the sieve through L costs exactly the product of local survival probabilities up to \(o((\log L)^{-2})\) before inserting weights: adjacent Bonferroni orders \(\lceil C\log L\rceil\) and one more give a tail at most \((O(1+\log\log L))^{\lceil C\log L\rceil}/\lceil C\log L\rceil!\), with at most \(X^{o(1)}\) progression errors of \(O_z(1/X)\); each prime has at most two forbidden residues. In the second moment the diagonal is \(O((\log L)^2/N)=o(1)\). For distinct multipliers the local price after inserting the weights is \(G(M_z)^2 S_z(p,p')\) with primes above L omitted. The tail proof of (3) allows the omission. Thus
\[
 \mathbb E_b B\to\Psi_z(b),\qquad
 \mathbb E_b B^2\to\Psi_z(b)^2 V_{2,>z}.
\]
This gives \(\lim_{z\to\infty}\limsup_X\|B-\Psi_z\|_2=0\). The same holds for \(\Psi-\Psi_z\), by the divisor expansion of [DS (4)](../batch19/prescribed-rows.md): the odd squarefree divisor coefficients of \(\prod_{l\mid q,l>2}h_l^2\) are absolutely summable after division by the divisor, and the probability it divides q is \(O(1/d)\). Both reweightings have mean tending to 2, giving (5).

For each fixed z and b, any subsequential limit of the law of Z has mean \(\mu_b\) and second factorial moment at most \(4V_{2,>z}\mu_b^2\), by (2), tightness and uniform integrability from the next moment. Apply IA at this mean and \(c=4V_{2,>z}\) to the occupation and absolute deviation. Average over b. For TV we can replace \(u\Psi(q)\) by \(\mu_b\) at a cost tending to zero as z increases by the preceding norm bound. On the model space \(\mu_b\) with b uniform on the odd classes has the law of \(\mathbb E(\lambda\mid B_l:l\le z)\); these means converge in mean square and a.s. to \(\lambda\). The endpoints of IA are continuous (the pieces at a jump of the floor agree), with at most linear growth, and \(V_{2,>z}\to1\). Passing to the limit gives the weak bounds in (4).

For strictness, \(\lambda\) cannot a.s. lie in \(\tfrac14\mathbb Z\). Otherwise fix a large prime l and condition on all other bits. Both \(\lambda_0\) at \(B_l=0\) and \(\lambda_0(l-1)/(l-2)\) must be positive multiples of a quarter a.s. Thus \(4\lambda_0\ge l-2\), impossible since \(\mathbb E\lambda_0\le2u\). The strict occupancy improvement follows by IA and
\[
 \mathbb E U_4(\lambda)>\mathbb E\frac{\lambda}{1+4\lambda}
 \ge\frac{(\mathbb E\lambda)^2}{\mathbb E(\lambda+4\lambda^2)}
      =\frac{2u}{1+8uV_2}.
\]
This also proves the lower TV price positive. The small-u limits follow by dominated convergence after factoring \(\lambda=u(\lambda/u)\), since \(\lambda/u\) has a fixed integrable law.

The two inequalities bounding the possible laws by the given **first two** local moments are genuine limitations of these tests. Given all bits, one auxiliary count can round \(\lambda\) randomly to its nearest bracketing integers, and another can use IA's three-point law. They give the two different limiting TV prices in (4), with the latter also giving the occupation lower price. Both meet the first two conditional moment requirements for every fixed z. They are not counterexamples for actual primes. The price for three true forms in (2) is an additional upper bound, not a three-way asymptotic.

## 5. Exactly what remains

For each fixed \(u,z,b\), (1) for all j is **equivalent** to replacing (2) for every k by
\[
                   \mathbb E_b(Z)_k\ \longrightarrow\
                          \mu_b^k V_{k,>z}.                            \tag{6}
\]
Necessity follows since (2) one order higher makes every fixed power uniformly integrable. For sufficiency take any subsequential limit, which has the proposed factorial moments by the same bound. The mixed Poisson law is moment determinate here. Indeed \((\mathbb E_b\lambda^k)^{1/k}\ll_{u,z}1+\log k\) for \(k\ge2\). Up to \(k+2\) bound the product of h by \(O(\log(k+2))\) using Mertens; above \(k+2\) use \(h_l^k-1\ll k/l\) and sum \(O(k/l^2)\) in the logarithm, allowing the finitely many fixed bits separately. Hence \(\sum_{k\ge0}\mathbb E_b\lambda^k t^k/k!\) is finite at every \(t>0\). By Tonelli the generating function at \(1+t\) is fixed by these factorial moments, so its coefficients are unique. Tightness proves (1).

Under CP, (5) would give the explicit limit
\[
              \lim_X{\cal T}_X
               =\frac1{2u}\mathbb E\!\left[
                  \lambda\, e^{-\lambda}
                  \frac{\lambda^{\lfloor\lambda\rfloor}}
                       {\lfloor\lambda\rfloor!}\right].             \tag{7}
\]
For fixed z replace \(u\Psi(q)\) by \(\mu_b\) as above, and use (1) with uniform integrability. On taking z to infinity the replacement on the Poisson side vanishes in \(L^1\) as well. For \(J\sim{\rm Poisson}(a)\) one has \(\mathbb E(J-a)_+=a\Pr(J=\lfloor a\rfloor)\) by shifting the sum, which gives (7).

The first missing instance of (6) needs a two-form estimate **averaged over distinct p**. The three-form version requires prime values of \(p_1q+2,p_2q+2,p_3q+2\) for the *same* q, not three different rows. Keeping one prime in §3 preserves positivity but loses the factors 4 and 32. Trying to lower either loss is a measurable intermediate objective. [Goldston–Graham–Pintz–Yıldırım, §1 (1.2)–(1.4)](https://arxiv.org/pdf/math/0609615#page=1) explain the distinction in Chen's theorem between a prime and a number with at most two prime factors. That conclusion does not specify primality of those other two forms; even their mutual differences are \((p_i-p_j)q\), not two. A fixed-residue estimate beyond half a level also cannot simply be substituted in §3: as d varies the other form imposes residue \(2(p_i-p_1)/p_i\bmod l\) for each selected root modulo \(l\mid d\), together with the class modulo \(p_1 M_z\). The proof above uses maxima inside the classical absolute sum.

No claim of a twin pair follows even from (1). Each occurrence gives a prime next to \(pq\), which is composite. The point of this regime is to quantify the information lost when only a short list of possible factors is hidden.
