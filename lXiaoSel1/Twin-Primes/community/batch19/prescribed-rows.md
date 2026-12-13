# DS · Two prescribed short prime factors and an absolute row error

## 1. The open question and a route

Let X tend to infinity through integers. Put \(L=\log X,\ P=L^F,\ R=L^{16F}\), F a sufficiently large **fixed** positive real. Independently choose uniform primes \(p\in(P,2P]\), \(r\in(R,2R]\), and write \(a=pr\). Use the uniform measure on odd integers \(q\in(X,2X]\); q is **not** required to be prime. Set
\[
 \begin{split}
  \Phi(t)&=(\log t)1_{\mathbb P}(t),\quad A(q)=\mathbb E_a\Phi(aq+2),\\
  s_l&=1-1/(l-1)^2,\quad h_l=(l-1)/(l-2)\qquad(l>2),\\
  \Psi(q)&=2\prod_{l>2}s_l\prod_{l\mid q,\,l>2}h_l ,
 \end{split}
\]
with prime products. **Is \(\mathbb E_q|A(q)-\Psi(q)|=o(1)\) for every sufficiently large fixed F?** Equivalently, can one handle every bounded complex twist of the complementary integer q at once? A dual twist can depend on X and on the sign of this error.

The estimate would give the asymptotic number of two-factor completions in almost all these individual rows, since \(\log(aq+2)=L+O_F(\log L)\) and \(\inf_q\Psi(q)>0\). Each completion produces a prime at distance two from an integer with a prescribed factorization. The latter is **composite**. The estimate would treat two prescribed slots rather than the average over many slots in [short-records](short-records.md); it does not follow by fixing a favorable partner there. Conversely the intervals, normalization and additional disclosures in that result differ, so this single task does not imply the entire erasure theorem.

The pre-sieve part of the question can be removed rigorously. Take \(w=L\) and
\[
 W(t)=\prod_{l\le w}(1-1/l)^{-1}\,1_{P^-(t)>w},\qquad
 B(q)=\mathbb E_a W(aq+2),\qquad
 V=\prod_{l>2}\left(1+\frac1{(l-1)^3}\right).
\]
We prove the following for each \(F>1\):
\[
 \begin{split}
   &\mathbb E_q|B-\Psi|^2=o(1),\quad
      \mathbb E_q(A/\Psi)=1+o(1),\quad
      \limsup_X\mathbb E_q(A/\Psi)^2\le4,                              \tag{1}\\
   &\liminf_X\Pr_q(A\ge t\Psi)\ \ge\ \frac{(1-t)^2}{3+(1-t)^2}
                                              \quad(0<t<1).           \tag{2}
 \end{split}
\]
In particular at least \(1/13-o(1)\) of the rows reach half price. The variance in (1) is **not** proved to vanish. DS is equivalent to replacing \(\Psi\) by B in the absolute error, i.e. estimating the difference between true and pre-sieved primes on the stated two axes. It is also equivalent to \(A/\Psi\to1\) in probability by (1), the square budgets below, and \(\Psi\gg1\). The latter argument uses a bounded second moment, not convergence of that second moment.

One attack is to expand the two-row correlation with the *same q*, keeping the determinant \(2(a-a')\) and real complements at both places instead of using an upper sieve on one of them. A bound \(\limsup_X \mathbb E A^2\le4V\) would suffice by §4. A constant better than 4 in the last bound of (1) would be genuine progress even without that. The high-order signed comparison in [Hughes v1, Theorems 12 and 36](https://arxiv.org/html/2612.15815v1#S10) is useful for many selected factors; the printed result does not allow setting that order to two. The whole dyad of q here and the two selected prime dyads have no extraction weights or additional free selected factors.

## 2. Local computations

For \(z\ge3\) fixed write \(M_z=\prod_{l\le z}l\),
\[
  \Psi_z(q)=2\prod_{2<l\le z}s_l\prod_{l\mid q,\,2<l\le z}h_l,\qquad
  V_{>z}=\prod_{l>z}(1+(l-1)^{-3}) .
\]
Write \(\langle\ \rangle_b\) for the average over \(q\equiv b\bmod M_z\) in the dyad, b odd. In the limit X first, these classes have equal probabilities. Then
\[
 \lim_X\langle A\rangle_b=\lim_X\langle B\rangle_b=\Psi_z(b).
                                                                         \tag{3}
\]
For a fixed a, this class requires \((ab+2,M_z)=1\), otherwise both counts vanish. In the prime case the progression for \(aq+2\) has modulus \(aM_z=L^{O_F(1)}\) and a unit residue, since a is odd. Siegel–Walfisz gives the mean \(G(aM_z)+o(1)=G(M_z)+o(1)\), \(G(n)=n/\varphi(n)\). In B the mean is \(G(M_z)+o(1)\) by elementary sieving, since a has no prime factor below or equal to w. One may use adjacent Bonferroni orders \(\lceil C\log L\rceil\) and one higher. At most two roots per prime are needed even for the square below. The reciprocal sum of their densities is \(O(1+\log\log w)\); the factorial remainder beats any fixed inverse log power. All products and the number of terms are \(X^{o(1)}\). Hence endpoint errors remain negligible after multiplying by the weights, uniformly in the chosen multipliers.

For fixed z the variable a is asymptotically uniform on the units modulo \(M_z\), independently for a second choice \(a'\). At odd \(l\le z\) the allowable fraction is 1 if \(l\mid b\), and \(1-1/(l-1)\) otherwise. Multiplying by G gives (3). For an odd uniform row on these classes, the local factors \(s_l h_l^{1_{l\mid q}}\) have mean 1 and second moment \(1+(l-1)^{-3}\). It follows that
\[
  \lim_{z\to\infty}\limsup_X\mathbb E|\Psi-\Psi_z|^2=0,\qquad
  \lim_X\mathbb E\Psi^2=4V .                                          \tag{4}
\]
Indeed expand \(\prod_{l\mid q} h_l^2\) over odd squarefree divisors d. The sum of the coefficients divided by d converges, since \(h_l^2-1=O(1/l)\). The divisibility probabilities are \(O(1/d)\) uniformly, including zero probability beyond \(2X\); the tail involving primes above z therefore vanishes. The deterministic products of \(s_l\) converge to a positive limit. This proves the required uniform integrability directly.

For distinct multipliers define
\[
         S_z(a,a')=\prod_{l>z}s_l\prod_{l>z,\,l\mid a-a'}h_l .
\]
With \(\chi_b(a)=1_{(ab+2,M_z)=1}\), we have
\[
 \lim_X\mathbb E_{a,a'}1_{a\ne a'}\,\chi_b(a)\chi_b(a')\,S_z(a,a')
        =\left(\frac{\Psi_z(b)}{G(M_z)}\right)^2 V_{>z}.             \tag{5}
\]
For each fixed additional prime the collision probability is \(1/(l-1)\), independently of the old residue tests. The resulting expectation is
\(s_l(1+(h_l-1)/(l-1))=1+(l-1)^{-3}\). For uniformity expand the correction in odd squarefree divisors d of \(a-a'\) with coefficient \(\prod_{l\mid d}1/(l-2)\). For \(d\le P^{1/3}\), fixing \(r,p',r'\) prescribes one unit class for p; Brun–Titchmarsh gives probability \(\ll1/\varphi(d)\). The resulting series is absolutely summable. Larger divisors together cost \(P^{-1/3+o(1)}\) for each **nonzero** difference by the divisor bound and \(|a-a'|\le4P^{17}\). This proves (5), also if all factors beyond w are dropped.

## 3. A conditional second moment for the actual primes

The diagonal \(a=a'\) costs \(o(1)\) in both squares because its probability is \(O_F((\log L)^2 L^{-17F})\), by disjointness of the two prime intervals, and the weights are \(O_F(L)\). In the model square, for distinct admissible multipliers, each prime \(z<l\le w\) forbids two roots except for a collision, when it forbids one. The elementary sieve above gives \(G(M_z)^2 S_z(a,a')\) with the factors above w deleted, up to \(o(1)\). Thus (5) gives
\[
                 \lim_X\langle B^2\rangle_b=\Psi_z(b)^2 V_{>z}.       \tag{6}
\]

For the genuine square we claim
\[
              \limsup_X\langle A^2\rangle_b\le4\Psi_z(b)^2 V_{>z}.    \tag{7}
\]
Here are details of the factor 4, to distinguish it from a two-linear-form sieve with no prime already present. Fix a distinct pair with both \(\chi_b\)'s one. Use the first genuine prime weight \(\Phi(aq+2)\) as the sieved sequence and test the second form for small prime divisors. For a prime l use density
\[
 \rho_l=\begin{cases}
      1/(l-1),& l\nmid M_z a a'(a-a'),\\
      0,&\text{otherwise}.
 \end{cases}
\]
Zero means **skip** that prime, even if imposing it might be useful. For squarefree d composed of tested primes and \(\rho(d)=\prod_{l\mid d}\rho_l\), the extra condition \(d\mid a'q+2\) selects a single unit class for \(aq+2\) modulo \(aM_z d\). Indeed modulo a tested l its residue is \(2(a'-a)/a'\), a unit. Its mean on b is \(G(aM_z)\rho(d)\) plus a progression error and negligible interval-normalization error.

Take fixed \(0<\eta<1/10\), \(D_0=X^{1/4-\eta}\). The remainders in the Selberg square with support \(d\le D_0\) cost \(o(1)\) in this mean uniformly in both multipliers. To detail this, write \(T=aX\), let \(E(s)\) be the maximum absolute discrepancy for the log-prime count on \((T+2,2T+2]\) in any unit class modulo s from \(T/\varphi(s)\). By the classical Bombieri–Vinogradov estimate (or its maximal form)
\[
  \sum_{d\le D_0^2} E(aM_zd) \ll_{F,z,N,\eta} T L^{-N}
\]
for every fixed N: \(aM_zD_0^2\le T^{1/2-\eta}\) eventually. Removing prime powers separately costs \(O(D_0^2\sqrt T L^2)\), also admissible. The multiplicity of d as the lcm of the two squarefree indices is \(3^{\omega(d)}\), with \(\omega\) the number of distinct prime divisors. The minimizing Selberg coefficients have size at most
\(\prod_{l\mid d}(1-\rho_l)^{-1}\ll L^2\) by square completion, using only tested primes. The divisor weight is absorbed by Cauchy from the displayed estimate and
\[
 \sum_{d\le D_0^2}9^{\omega(d)}E(aM_zd)\ll_z X L^{O(1)}.
\]
For the latter use the elementary count \(E(aM_zd)\ll_z XL^2/d\) and the Euler product with \(9^{\omega(d)}\). Division by the class size \(X/M_z+O(1)\), with \(T/X\le4L^{17F}\), leaves arbitrary fixed log savings before multiplying by the second log weight. The main normalizing factor is \(X/(M_z\#\{q\text{ in class}\})=1+O_z(1/X)\).

The Selberg denominator equals
\[
 \sum_{d\le D_0}\mu^2(d)\prod_{l\mid d}\frac{\rho_l}{1-\rho_l}
    =(1+o(1))\frac{\log D_0}{\mathfrak S},\qquad
        \mathfrak S=\prod_l\frac{1-\rho_l}{1-1/l},                  \tag{8}
\]
where \(\mu\) is the Möbius function. To see uniformity, factor the arithmetic function on the left as the convolution of \(1/n\) with coefficients c specified at l by
\((1+\rho_l y/(1-\rho_l))(1-y/l)\); the formal variable y marks the exponent of l. At tested primes both nonconstant coefficients are \(O(1/l^2)\); at the others the only one is \(-1/l\). Thus \(\sum |c(n)|(1+\log n)\ll_{F,z}(1+\log L)^{O(1)}\) uniformly: the skipped primes divide a nonzero integer of size \(L^{O_F(1)}M_z\), so their reciprocal sum is bounded by the harmonic sum up to \(O_{F,z}(1+\log L)\) and their log sum by \(O_{F,z}(1+\log L)\). The harmonic sum then gives (8), since \(\sum c(n)=1/\mathfrak S\) and \(\mathfrak S\ll_{F,z}(1+\log L)^{O(1)}\). In particular
\[
                  \mathfrak S=G(M_z) S_z(a,a') (1+O(1/P)),
\]
because skipping each of at most four additional primes of \(aa'\) beyond those of the difference has relative price \(1+O(1/P)\).

The second form, if prime, survives the square and costs at most \(L+O_F(\log L)\). Thus the two-weight mean is at most
\[
 ((1/4-\eta)^{-1}+o(1))G(M_z)^2 S_z(a,a')+o(1).
\]
Average using (5), then let \(\eta\downarrow0\), proving (7). We never used a lower sieve for pairs of primes.

## 4. The unresolved part of the row problem

By (3), (4), (6), \(B-\Psi\to0\) in mean square: first subtract \(\Psi_z\), whose resulting limiting squared error is \(4V(1-1/V_{>z})\), then take z large. Also
\[
           \lim_X\mathbb E A\Psi=4V,\qquad
           \limsup_X\mathbb E A^2\le16V.
\]
Indeed (7) gives the second bound and permits removing the tail of \(\Psi\) in the first by Cauchy. For the normalized first moment use \(\Psi_z\) in (3), then (4) since the inverse is Lipschitz on the range bounded away from zero. For the normalized second moment use (7) and \(\Psi\ge\Psi_z\prod_{l>z}s_l\), then let z increase. This proves (1). The one-sided second-moment inequality applied to \(A/\Psi\), of limiting mean 1 and upper variance 3, gives (2). Explicitly, for a real Y of mean \(\mu>t\) and variance v, apply the square bound to \(\mu-Y+v/(\mu-t)\) on \(Y<t\).

For DS it would suffice to replace 4 in the second moment of (1) by 1, or \(16V\) by \(4V\) in the unnormalized bound. Neither is a consequence of the first moment in every fixed class. For example an auxiliary variable equal to 4 with probability \(1/4\) and zero otherwise, independent of all local data, multiplied by \(\Psi(q)\) would have all the same limiting linear class tests and attain the upper second moment in (7), while keeping positive absolute error. This is only a calibration of these statistics, not a model of genuine prime completions.

A second challenge is to retain a small additional residue and interval for **each** of the two fixed prime slots. Even there, if the residue pins down q locally, one must first correct the main term: for example, when \(p\equiv r\equiv 1\bmod 3\) the rows \(q\equiv1\bmod 3\) give no outputs at all. That modified challenge is not included in DS.
