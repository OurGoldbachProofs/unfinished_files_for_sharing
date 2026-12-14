# All intervals from one list of product matchings

**Local finite tool and a conditional interface to the true rows.** This refines [R87a §§1–2,4](../../round87/lead/matching.md) by controlling every cumulative cutoff at once, with a second-moment estimate on the maximum **before** averaging the matching. Both prime squares and prime cubes are sharp obstructions even for real signed cumulative functions with the even and primitive restrictions below. The resulting empirical energy is a compressed diagnostic, **not** an arithmetic bound on the energy in [angular-energy §1](angular-energy.md).

## 1. Finite statement

Fix \(q\ge2,\ U=U_q,\ M=\phi(q),\ b=b(q)=\prod_{p^a\parallel q}p^{\lfloor a/3\rfloor}\). Let \(a_\chi,c_\xi\) be unitary multiplicative character coefficients of complex vectors A,C on U, with basis \(\chi/\sqrt M\) and counting norms. Write \(E=\|A\|_2\|C\|_2\). Use a binary pair mask \(m_{\chi,\xi}\) zero on \(\chi=\xi\), admitting a sum or integral of separated multipliers bounded by one in each coordinate, with total absolute outer coefficient \(q^{o(1)}\). Optionally delete a fixed edge set with maximum row and column degrees r,s, of cost \(b_E=\min(\#\text{edges},rs)\le M^2/q\). Write m for the resulting mask. The diagonal cut is itself of bounded cost by character orthogonality. Put
\[
 Z_\psi(u)=M^{-1}\sum_{\chi\xi=\psi} m_{\chi,\xi}\,a_\chi\overline{c_\xi}(\chi\bar\xi)(u),
 \qquad A_\psi(t)=\sum_{\substack{1\le u<q,\ u\in U\\u/q\le t}} Z_\psi(u)
 \quad(0\le t\le1).
\]
Every individual \(A_\psi(1)=0\). Then
\[
 \boxed{\quad
 \sum_\psi\|A_\psi\|_\infty^2\le q^{o(1)}\sqrt{b/q}\,E^2,\qquad
 \Big\|\sum_\psi A_\psi\Big\|_\infty\le q^{o(1)}E .\quad}              \tag{1}
\]
The same applies to real parts. A supremum over arbitrary intervals instead of prefixes costs at most a factor two on norms. All powers \(q^{o(1)}\) here require a uniformly subpower projective cost. The optional graph is treated **after** the binary cuts, without charging its projective norm.

### Proof

Write \(S_\psi(k)=\sum_{u\in U}e_q(-ku)Z_\psi(u)\), \(e_q(t)=\exp(2\pi it/q)\). For \(k\ne0\) put \(g=(k,q)\). We first verify
\[
 \sum_\psi|S_\psi(k)|^2\le q^{o(1)}g\sqrt{b/q}\,E^2,\qquad
 \Big|\sum_\psi S_\psi(k)\Big|\le q^{o(1)}\sqrt g\,E .                \tag{2}
\]
For the unmasked term the second bound is Cauchy on physical vectors. For the first, character orthogonality gives
\[
 \sum_\psi|S_\psi(k)|^2=\mathbb E_{z\in U}
      \left|\sum_{v\in U}e_q(-kvz) A(vz^2)\bar C(v)\right|^2
\]
before any cuts. In the resulting two-copy operator, at \(p^a\parallel q\) stratify by \(j=\min(a,v_p(v-v'))\) and put \(l=\min(a,v_p(k))\). The local operator on this stratum has norm
\(O(p^{-(a-j-l)_+/2})\): after forming its adjoint-product and setting \(z'=zw\), the multiplier is the unit average of the phase with coefficient a unit times \(k(v-v')(w-1)\) and argument \(z^{-1}\). At remaining conductor \(p^t,\ t=(a-j-l)_+>0\), its magnitude is 1 on \(w=1\bmod p^t\), \(1/(p-1)\) on exact valuation \(t-1\) of \(w-1\), zero elsewhere. Their total average is \(O(p^{-t})\); for \(t=0\) use 1. Translation by \(w^2\) preserves that stratum. This includes the prime 2 without an odd-unit assumption on k.

Use the local operator estimate on primes with \(j<(a-j)/2\). On the others, with \(d=\prod p^j\) over these latter primes, use the rank-one estimate of R87a §1: fix their coordinates and z, apply the operator norm on the first group, then enlarge the remaining congruences to \(v=v'\bmod d\). If \(a_0,c_0\) are the slice norms on these latter coordinates, the left-over expression is bounded by
\[
 \mathbb E_z\sum_{r\in U_d}
 \sum_{y\equiv rz^2(d)}a_0(y)^2\sum_{x\equiv r(d)}c_0(x)^2
 \ \le\ 4^{\omega(d)}E^2/\phi(d).
\]
Here reduction is uniform and squaring has fibres of size at most \(4^{\omega(d)}\). Thus the exponent saved at each prime is at least
\(\max(j,(a-j)/2)-l/2\ge(a-\lfloor a/3\rfloor-l)/2\).
The number of strata and bounded-per-prime factors cost \(q^{o(1)}\). This gives the stronger square-sum price \(\sqrt g\sqrt{b/q}\) before the optional graph. Separated masks preserve it by the triangle inequality over \(\psi\), since each factor contracts an individual vector.

For the graph the additive Gauss entry has magnitude at most \(\sqrt{qg}/M\): upon reduction modulo \(q/g\) a character cancels or descends, the uniform lift multiplicity is at most g, and a unit frequency has Gauss magnitude at most \(\sqrt{q/g}\) by additive Parseval and equality of magnitudes on unit frequencies. Thus the sum over \(\psi\) of absolute removed values is at most \(\sqrt{qg b_E}\,E/M\) by Schur or Hilbert–Schmidt, and the largest removed value is at most \(\sqrt{qg}\,E/M\) by Cauchy on one matching. Their product gives \(q^{o(1)}g q^{-1/2} E^2\). This proves (2).

The zero frequency vanishes separately for each matching. On the full cyclic grid, an initial-interval indicator has normalized Fourier coefficient \(\ll1/|k|\) at nonzero centered frequencies. Consequently
\[
 \left(\sum_\psi\sup_t|A_\psi(t)|^2\right)^{1/2}
 \ll\sum_{1\le |k|\le q/2}\frac{(\sum_\psi|S_\psi(k)|^2)^{1/2}}{|k|}.
\]
This is a maximum **inside** the matching average; one must take the envelope of each Fourier coefficient before using the triangle inequality. Now
\[
 \sum_{k\le q/2}\frac{\sqrt{(k,q)}}k
 \le (1+\log q)\sum_{d\mid q}d^{-1/2}=q^{o(1)}.
\]
The second part of (2) applied before the same Fourier summation gives the second part of (1). ∎

## 2. Signed sharpness in both exponent classes

Let \(q=p^a,\ a=2,3,\ p\) odd prime. On U take
\[
 A(v)=(2p^{a-1})^{-1/2}1_{v=\pm1\bmod p}\,e_q(v),
 \qquad C(v)=\overline{A(v)} .
\]
These are Hermitian unit vectors. Keep only pairs for which both characters and their quotient are primitive, and the quotient is even. The latter means \((\chi\bar\xi)(-1)=1\); no individual parity is required. These are bounded-cost masks: imprimitive quotient means equality on the kernel of reduction to \(U_{p^{a-1}}\). In each of the two residue classes a vector is an eigenvector for multiplication by \(1+p^{a-1}\) with eigenvalue \(e_p(1)\) or \(e_p(-1)\). Hence its character support is primitive. For the cosine statistic
\[
 H_\psi=\sum_{u\in U}\cos(4\pi u/q)\,Z_\psi(u)
\]
the odd or imprimitive quotient terms already vanish (pair \(u,-u\), or sum over a lift). Thus before or after masking,
\[
 \sum_\psi H_\psi\psi(z)
 =\sum_{v\in U}\cos(4\pi vz/q)\,A(vz^2)\overline{C(v)}
 =:H(z).
\]
The two exponentials have phases \(v(z\mp1)^2/q\). Summing over each residue class of v kills either unless \(p^{a-1}\mid(z\mp1)^2\), equivalent here to \(z=\pm1\bmod p\) with the matching sign. On the surviving class \(z=\pm1+pj\), both supports hold and
\[
 H(z)=\tfrac12\begin{cases}1,&a=2,\\ \cos(2\pi j^2/p),&a=3.\end{cases}
\]
Else H is zero. Inversion preserves this function, so all \(H_\psi\) are real. Therefore
\[
 \sum_\psi(\Re H_\psi)^2=
 \frac{1}{2(p-1)}
 \begin{cases}1,&a=2,\\ \tfrac12+O(p^{-1/2}),&a=3,\end{cases}
\]
using the elementary quadratic Gauss sum for \(a=3\). Also \(\sum_\psi\Re H_\psi=H(1)=1/2\). By integration by parts,
\(|\Re H_\psi|\le2\sqrt2\pi\|\Re A_\psi\|_{L^2[0,1]}\). This gives the reverse order of the first bound of (1), even with real parts and interval \(L^2\) in place of the supremum. A single uniformly sampled matching multiplied by M has cosine variance \(p/2-1/4\) for squares and \(p^2/4+O(p^{3/2})\) for cubes. For independent uniform draws on this one row the variance of their mean is that number divided by the number of draws. This does not address stratified algorithms, nor claim these vectors arise from primes.

## 3. An empirical curve with the actual cross terms

Use **exactly** [angular-energy §1](angular-energy.md)'s rows, with the orientation-averaged even quotient and no residual beta phase in the multiplier. Replace \(Z_\psi(u)\) in each row by the integral in \(\beta\) of that product-matching component, then take real parts. The both-ends norms in (1) are absorbed by
\[
 E_q=\int_{-b_q}^{b_q}\|A_{q,\beta}\|_2\|C_{q,\beta}\|_2\,d\beta,
\]
or the sum over the fixed components when these have different masks. Minkowski applies. As in R87a §4, the unitary norms use the transforms with L included; the same contraction and disjoint-arc Parseval estimates give \(\sum E_q\ll XL\) and \(q>X^{.31}\) for retained rows. Individual dropped coordinates need not be paid again. Keep masks fixed before drawing. The integrated cumulative functions are denoted \(A_{q,\psi}(t)\) and their sum divided by \(\mathfrak S_2X\) is \(A(t)\).

On a dyadic block \(q\asymp Q\) with \(W=\sum E_q>0\), choose q with probability \(E_q/W\), then \(\psi\) uniformly. Return the whole step function \(Y(t)=M W A_{q,\psi}(t)/E_q\). Its mean is the unnormalized block curve. By (1)
\[
 \mathbb E\|Y\|_\infty^2
 \le W^2 Q^{2/3+o(1)},
\]
or \(W^2 Q^{1/2+o(1)}\) for a cube-free block. For \(N=\lceil Q^{2/3+\delta}\rceil\) independent draws, \(\delta>0\) fixed, the mean \(\overline Y\) satisfies
\[
 \mathbb E\|\overline Y-\mathbb E Y\|_\infty^2
 \ll \frac{\log(2Q)}N\,\mathbb E\|Y\|_\infty^2 .
\]
Indeed use an independent copy and Jensen to replace the centered sum by differences of copies. Independent signs multiplying these differences preserve their law. Conditional on the copies, a signed sum at each endpoint has two-sided tail at most \(2\exp(-s^2/(2\sum_i\|Y_i-Y_i'\|_\infty^2))\) at level s, by the elementary cosh bound (the zero case is trivial). Integrate the union bound over the \(O(Q^2)\) possible distinct endpoints, then average. This uses **one set of draws for every t**, not different samples for adjacent cuts.

Skip zero blocks, add block means, divide by \(\mathfrak S_2 X\) and call the result \(\widetilde A\). Thus
\[
 (\mathbb E\|\widetilde A-A\|_\infty^2)^{1/2}
       \le X^{-.155\delta+o(1)}.                                     \tag{3}
\]
On cube-free blocks replace \(2/3\) by \(1/2\) in N. This controls all intervals or bounded-variation tests with the corresponding variation multiplier. In particular take two independent copies and
\[
 \widetilde V=\int_0^1\widetilde A_1(t)\widetilde A_2(t)\,dt .
\]
It is unbiased for the full V, including cross-modulus terms, and has RMS error at most \(X^{-.155\delta+o(1)}\): use the second bound of (1) to get \(\|A\|_\infty\le X^{o(1)}\), expand about A, apply (3) and independence to the product of the two errors. Equivalently the finite integral on a common sorted list can be computed by summing the constant products times intervening lengths. Squaring a single noisy curve would introduce a positive bias.

This is an existence and accuracy statement per X, not efficient access to all \(E_q\), a fixed seed through all X, or an upper bound for V. The target \(V\le.004\) along a subsequence and the separate complement bound are both still unproved. The input does not count any optional graph deletion at a weaker threshold as an arithmetic saving.
