# R87a · A product-character matching lemma with a cube obstruction

**Internal paper candidate; not a twin-prime bound.** The new claims to check are (1), its sharp obstruction, its mask stability, and the sign-preserving compression in §4. I claim no external priority. The novelty relative to the *inputs used here* is a full-modulus valuation argument, a sharp degeneracy at prime cubes, and one structured sampling rule for a true family of integrated rows. A uniform random permutation of columns is a different, less structured estimator (§5).

## 1. The all-offset lemma

Let \(U_q=(\mathbb Z/q)^\times,\ M=\phi(q),\ e_q(t)=\exp(2\pi i t/q)\), \(h=\pm2\), \(q\ge2\). Use counting norm on the physical variable and the orthonormal basis \(\chi/\sqrt M\). Write A,C for arbitrary physical vectors, \(a_\chi,c_\xi\) for their coefficients, and
\[
 D_{\xi\chi}=M^{-1}\sum_{u\in U_q}(\chi\bar\xi)(u)e_q(-hu),
 \quad S_\psi=\sum_{\chi\xi=\psi}D_{\xi\chi}a_\chi\bar c_\xi,\qquad
 b(q)=\prod_{p^k\parallel q}p^{\lfloor k/3\rfloor}.
\]
The **product** indexes a matching; it is not the **quotient** in the Gauss sum. Then
\[
 \boxed{\quad \sum_{\psi\in\widehat U_q}|S_\psi|^2
 \ \ll_\eta q^\eta\sqrt{b(q)/q}\,\|A\|_2^2\|C\|_2^2\quad}                     \tag{1}
\]
for every \(\eta>0\). In particular the exponent is \(-1/2+o(1)\) on cube-free q, and \(-1/3+o(1)\) for all q. The latter cannot be decreased uniformly even if both characters and their quotient must all be primitive. The constant 2 in h only affects an absolute constant at the prime 2; a fixed nonzero h gives the same powers with constants depending on h.

**Proof.** The starting Fourier identity, a full-group specialization of the [local offset calculation](../../round86/repository/offset-energy.md), is
\[
 \sum_\psi |S_\psi|^2=\mathbb E_{z\in U_q}
 \left|\sum_v e_q(-hvz)A(vz^2)\bar C(v)\right|^2.                    \tag{2}
\]
Indeed expand both vectors, replace \(vz\) by u and use unit-character orthogonality in z. Thus on \(A\otimes\bar A,C\otimes\bar C\) the kernel is the tensor product of local kernels. At \(P=p^k\parallel q\) put \(j=\min(k,v_p(v-v'))\), and let \(h_P=h(q/P)^{-1}\pmod P\). Each stratum is invariant under simultaneous unit scaling. The local operator on it is
\[
 K_jF(v,v')=\mathbb E_z e_P(-h_P(v-v')z)F(vz^2,v'z^2),
 \qquad z\in U_P.
\]
Its norm is \(\ll p^{-(k-j)/2}\). In fact composing the adjoint and itself, and substituting \(z'=zw\), gives the average over \(w\in U_P\) of translation by \(w^2\) preceded by the diagonal multiplier
\[
 \mathbb E_z e_P(-h_P(v-v')z^{-1}(w-1)).
\]
Its absolute value depends only on j and w. For \(\ell_0=k-j-v_p(h)>0\), it is 1 on \(w=1\bmod p^{\ell_0}\), \(1/(p-1)\) on exact valuation \(\ell_0-1\), and zero otherwise: subtract the multiples of p in the complete sum. Its mean is at most \(1/\phi(p^{\ell_0})+1/((p-1)\phi(p^{\ell_0-1}))\ll p^{-\ell_0}\). The case \(\ell_0\le0\) costs 1. This proves the norm bound.

A different estimate for the same stratum is available because the arguments of the tensor are **rank one**. Choose the near primes with \(j\ge(k-j)/2\); put \(d=\prod_{\rm near}p^j\), and apply the preceding norm only on far primes. To see explicitly why the two estimates multiply, fix all near coordinates \(x,x'\) of \(v,v'\) and the near z. The far slice of the input is the outer product of the two vectors \(A(xz^2,\cdot),\overline{A(x'z^2,\cdot)}\), restricted by the far strata, and similarly for C. Their norms are at most the products of the one-coordinate slice norms. Put \(a_0(x)=\|A(x,\cdot)\|_2,\ c_0(x)=\|C(x,\cdot)\|_2\). Taking absolute values only **after** the far operators and enlarging the near condition to \(x=x'\bmod d\) leaves
\[
 \mathbb E_z\sum_{r\in U_d}
   \Big(\sum_{x\equiv r(d)}a_0(xz^2)c_0(x)\Big)^2
 \le\mathbb E_z\sum_{r\in U_d}
       \sum_{y\equiv rz^2(d)}a_0(y)^2\sum_{x\equiv r(d)}c_0(x)^2
 \le\frac{4^{\omega(d)}}{\phi(d)}\|A\|^2\|C\|^2 .
\]
Reduction onto \(U_d\) is uniform; each unit has at most 2 square roots at odd prime powers and at most 4 at powers of 2. For \(d=1\) the bound is the trivial product. Multiplying by the far estimates yields the local exponent \(\max(j,(k-j)/2)\). Its minimum over integer \(0\le j\le k\) is \((k-\lfloor k/3\rfloor)/2\). Summing the at most \(\tau(q)\) strata and absorbing the factors \(O(1)^{\omega(q)}q/\phi(q)=q^{o(1)}\) proves (1). This does not assume that A or C themselves factor over CRT primes.

## 2. Limits and compatibility with previous deletions

At \(q=p^3\), p odd, take \(h=2\), \(A(v)=p^{-1}1_{v\equiv1(p)}e_q(v)\), \(C(v)=p^{-1}1_{v\equiv1(p)}e_q(-v)\). These are unit vectors. Under \(v\mapsto v(1+p^2)\) their eigenvalues are \(e_p(1)\) and \(e_p(-1)\), so both characters and quotient are primitive. In (2) the support requires \(z=\pm1\bmod p\); the remaining phase is \(e_q(v(z-1)^2)\). Its average has modulus one in the plus case and zero in the minus case. Therefore the left side is exactly \(1/(p-1)\). The full signed sum at \(z=1\) is 1, and a uniform matching multiplied by M has variance \(p^2-1\). No prime counterexample is being claimed.

The estimate (1) continues to hold after the following masks on the **same table**.

* Individual restrictions, then a pair mask which is a sum (or integral) of separated, modulus-at-most-one multipliers of projective cost \(q^{o(1)}\), i.e. total absolute outer weight \(q^{o(1)}\). Use the triangle inequality in the vector of offsets. This includes the two [R83 §2–3](../../round83/lead/conductors.md) joint screens: expand divisibility of the squarefree products by Möbius inversion; each divisor has coefficient bounded by \(\tau(q)\); equality of two local characters is an average of product phases and common principality is separated. Zero Gauss entries may simply remain. It includes the even projection and a fixed number per prime of [R86 low-order slants](../../round86/literature/slanted-order.md), also covering the old quotient order. At each \(p\parallel q\) the indicator of order dividing t is an average of separated multipliers on the subgroup of t-th powers. Inverting for exact order and summing over \(t\mid p-1\) costs at most \(\tau(p-1)^2\) per cut. The product of a fixed power of \(1+\tau(p-1)\) over \(p\mid q\) is \(q^{o(1)}\) by isolating finitely many small primes and using the elementary divisor bound. No fully adaptive choice of slants by both indices is used.
* One additional arbitrary graph with edge weights of modulus at most one, **after those binary cuts**. Use this for the [R86 Ostmann-based graph deletion](../../round86/literature/gauss-graph.md) with maximum degrees r,s and \(b_E=\min(\#E,rs)\le M^2/q\). For the subtracted vector the sum of absolute box values is at most \(\sqrt{2q b_E}\|A\|\|C\|/M\) by Schur or Hilbert–Schmidt, since \(|D_{\xi\chi}|\le\sqrt{2q}/M\); the maximum box value is at most \(\sqrt{2q}\|A\|\|C\|/M\) by Cauchy on **one matching**. Their product is \(\ll q^{-1/2+o(1)}\|A\|^2\|C\|^2\), which suffices by the triangle inequality. The stricter \(b_E\le M^2/(qL^{2+\delta})\) (up to a fixed factor) is required to delete this graph at negligible cost in the original prime problem. The more permissive \(M^2/q\) is only for stability of (1).

**Why direct return to signs fails.** A uniform Cauchy estimate pays \(\sqrt{\#\psi}\). At a prime row, even (1) gives only \(p^{1/4+o(1)}\) times the norm product after this conversion. This is not merely slack in one proof: on \(U_p\) take both physical vectors equal to \(1_{\{\pm1\}}-2/(p-1)\), then normalize. The full signed scalar tends to 1. Both vectors are nonprincipal and even, the quotient diagonal costs at most \(1/(p-1)\); R84 and R86 low-order deletions have norm \(o(1)\) by their separate theorems, and a sparse deletion satisfying the stricter budget costs \(o(1)\). Thus the masked scalar still tends to 1 on this abstract example, even though nonzero character coordinates are flat. This argument concerns admissible vectors, not the actual prime lists.

## 3. Exact finite substitution

Run *py -3 -B round87/lead/bias87.py* at the report root. Take \(X=2^{21}\), \(p=257\), \(\beta=0\), no common L factor. P is the true prime list; \(f'=-P+\tfrac12 F_{(.161,.170]}+\tfrac12F_{(.206,.46]}+F_{.46}\), where F is a product of two distinct primes sorted by the smaller exponent. The exact counts are 140336, 15177, 146718, 28523 respectively. For nonprincipal i,j in a generator basis, successively keep \(i-j,\ i+j,\ 2i-3j\not\equiv0\bmod4\) (order above 64), then delete \(j=2\bmod4,\ i=2j\bmod256\) (64 edges, degree product 2). Finally keep even quotient for the average of the two orientations only. These are **finite diagnostic cuts**, not a statement that this X is in the range of asymptotic conductor or BK cutoffs.

Let \(\mathcal E=\sum_\psi|S_\psi|^2/(\|A\|^2\|C\|^2)\) with the two nonprincipal norms, r the number of occupied offsets. Each successive row already includes all previous deletions; the signs need not be monotone.

| last cut | edges | r | unscaled signed sum at +2 | \(L\sqrt{r\mathcal E}\) |
|---|---:|---:|---:|---:|
| relative | 48768 | 256 | −78102557/512 | 13.22947 |
| product | 40576 | 192 | −69278205/512 | 10.03945 |
| slope 2:3 | 28352 | 192 | 1055862655/1024 | 8.41978 |
| sparse | 28288 | 192 | 1028013107/1024 | 8.41063 |
| orientation mean | 3968 | 64 | −15763095/256 | 1.76435 |

After the sparse cut, the −2 sum is \(-1154117867/1024\) and \(\mathcal E=470316398989627/270473236969291776\). The exact mean-row energy is \(186270950139367/811419710907875328\). The displayed diagnostic compares to a pointwise \(1/L\) scale, not to a computed integral. The script computes in a certified prime field containing both groups of roots of unity. The summed values before normalization are rational algebraic integers: simultaneous unit powers on the 256-th roots relabel both indices, and a unit power on the 257-th roots reindexes the three additive sums with canceling multiplicative factors. Conjugation pairs the k and −k boxes. The integer bounds in the script rule out wraparound. This is not an asymptotic experiment.

## 4. Structured compression, not a bound on the unknown scalar

For the [R82b](../../round82/lead/signed-arcs.md) and [R84b](../../round84/lead/quotients.md) complete rows, take **unitary** character coefficients of the high pieces of \(S_P,S_{f'}\) (with L included). Thus a character coefficient in R82b's unnormalized character convention is multiplied by \(\sqrt{\phi(q)}\). The lifted nonunit correction is included, not projected away with the principal coordinate. Use the cuts of §2, measurably chosen **before** the random draw, with the stricter sparse budget. Define
\[
 B_{q,\psi}=\int_{-b_q}^{b_q} e(-h\beta) S_{q,\psi}(\beta)\,d\beta,
 \quad E_q=\int_{-b_q}^{b_q}\|A_{q,\beta}\|\|C_{q,\beta}\|\,d\beta .
\]
A finite decomposition into components can instead use their summed norm products. Minkowski and (1) give
\(\sum_\psi |B_{q,\psi}|^2\ll q^{o(1)}\sqrt{b(q)/q}\,E_q^2\).
The only true-axis energy required is \(\sum_q E_q\ll XL\), from R83 (3), R84b and Cauchy. There is **no** assumption \(E_q\ll X\log^C X/q\).

For each fixed X and \(q\sim Q\) in a nonempty dyadic block put \(W_Q=\sum E_q\) and skip zero energies. Fix \(0<\delta<1/3\), and take
\[
       k_q=\left\lceil Q^{2/3+\delta} E_q/W_Q\right\rceil .
\]
Independently over q and draws, choose \(k_q\) uniform offsets in \(\widehat U_q\) with replacement. Each is a whole matching and is fixed throughout the \(\beta\)-integral. Replace \(\sum_\psi B_{q,\psi}\) by M times the empirical mean. The estimate is unbiased, and for the whole block the complex variance is bounded by
\[
   \sum_q \frac{M}{k_q}\sum_\psi |B_{q,\psi}|^2
    \ll Q^{-\delta+o(1)}W_Q^2.                                          \tag{3}
\]
There are at most one matching per denominator **plus** \(Q^{2/3+\delta}\) further matches summed over the block. Equivalently, if visiting all denominators is not required, use just \(\lceil Q^{2/3+\delta}\rceil\) independent pairs, each q chosen with probability \(E_q/W_Q\), then a uniform offset; return the mean of \(M B_{q,\psi}W_Q/E_q\). Its variance has the same bound, by the second-moment formula. On a cube-free block the sampling exponent \(2/3+\delta\) becomes \(1/2+\delta\), and on \(b(q)\le Q^\lambda\) it is \((1+\lambda)/2+\delta\).

All nonempty blocks have \(Q\gg X^{.31}\) because the prime leg has conductor \(>X^{.31}\) (and the extra large primes do also). Thus the combined RMS error in the weighted sum is \(O(X^{1-.155\delta+o(1)})\). For example \(\delta=1/12\) yields \(O(X^{1-.0129166+o(1)})\), hence by Chebyshev absolute error at most \(X^{1-.006}\) except with probability \(O(X^{-.013+o(1)})\) for fixed X. Divide by \(L^2\) for an \(o(H)\) count error, or by \(\mathfrak S_2 X\) for an \(o(1)\) normalized error. The same finite-family conclusion holds for ±2 by using summed energy envelopes. Preceding deletions have their own \(o(H)\) budgets; this does not upgrade their rates. The untouched complement of the complete rows remains untouched. No fixed seed, efficient sampling of \(E_q\), or absolute convergence as X varies randomly is required.

## 5. Comparison, and what would still pay the arithmetic bill

This is not an advance in generic Monte Carlo cost. For instance an unrestricted uniformly random permutation \(\pi\) of the M columns retains no fixed product relation; the variance of M times its selected sum is bounded by \(M^2/(M-1)\) times the squared Frobenius norm of the weighted table, by subtracting its row and column means and expanding the second moment. By the entry bound this costs only \(O(q/M)\|A\|^2\|C\|^2\). The content of (1)–(3) is retaining **one fixed multiplicative symmetry per draw**, over all prime powers, with the sharp worst-case obstruction for this rule. Equivalently a uniform average over all matchings of a given offset and its copies requires no independent choices within that matching.

The averaging factor M **must** remain. Multiplying a degree-one graph's Gauss bound by M loses \(\asymp\sqrt q\). The cube example has unscaled single matching \(o(1)\) uniformly, but mean after rescaling equal to 1. For the real problem one still needs control of the empirical **signed** sums at this scaling together with the untouched complement, or another estimate supplying their expectation. In particular the [R86b](../../round86/lead/fixed-axis.md) sufficient bound \(\liminf\mathcal R_{f',h}\le .71512\) is not established. A sufficient *stronger* weighted condition on a class of complete rows is
\(\sum_q \sqrt{M\sum_\psi|B_{q,\psi}|^2}=o(X)\);
a necessary obstruction to proving it solely from (1) is exactly the loss in §2. No estimate of this kind on the prime vectors is asserted.
