# R31b · A linear loss for smooth tests by deleting one cut

This strengthens [Uniform cuts](uniform-cuts.md), keeping exactly its **conditional** assumptions and order of limits. For every fixed j and every \(C^5\) test of the increasing locations of the j old cuts, with bounded derivatives through order five on the closed simplex,
\[
 \limsup_{\sigma\downarrow0}
    \left|\mathbb E[(g_j-g_0)\psi]\right|
     \ll_{j} \|\psi\|_{C^5}\epsilon .                                    \tag{1}
\]
In particular [the integer formula (7)](uniform-cuts.md) has loss \(O_{k,a,\phi}(\epsilon)\) for fixed \(C^5\) tests supported away from the faces. This is a quantitative argument, not a claim that the parity law at levels tending to one is new. For the classical asymptotic sieve background and the parity pattern at fixed factor count, see [Tao, notes on Bombieri's sieve, formulas (7)–(8)](https://terrytao.wordpress.com/2016/07/17/notes-on-the-bombieri-asymptotic-sieve/).

The key point is that the main quadratic fluctuation in a random permutation of the spacings need not be charged afresh at each step. Its contribution is an almost exact difference.

## 1. A centered square sum has a one-gap price

Take \(n=\lfloor\epsilon^{-1/2}\rfloor\) and assume \(\epsilon\) small enough that \(n\ge j\) and \((n+2)\epsilon\le1/3\); use [§2 of the first note](uniform-cuts.md) through level \(n+1\). Put \(r=i+1\) for the number of spacings after i cuts, \(s=(s_1,\dots,s_r)\), \(Z_i=\sum s_\ell^2\), and \(c_i=\operatorname{Cov}(g_i,Z_i)\). The per-spacing assertion proved there, **before** summing to get (4), is
\[
 \left|s_\ell g_i(s)-\int_0^{s_\ell}g_{i+1}(s^{\ell\to t,s_\ell-t})\,dt\right|
       \le43\epsilon+o(1).                                             \tag{2}
\]
The little-oh is at fixed \(\epsilon,n\) as \(\sigma\downarrow0\). Multiply by \(s_\ell-2/(r+1)\), sum and average. The first term gives \(c_i\), since \(\mathbb E Z_i=2/(r+1)\). The integrated term is exactly zero. Indeed it is evaluated by adding an independent uniform cut; conditional on the unordered new spacings the rank of this cut is uniform, and its two neighboring spacings form a uniform pair of the \(r+1\) lengths. Their sum, the old length containing the cut, has conditional expectation \(2/(r+1)\); the new statistic is independent of their order conditionally on the unordered list. Since \(\sum_\ell |s_\ell-2/(r+1)|\le3\),
\[
                  |c_i|\le129\epsilon+o(1)\qquad(0\le i\le n).           \tag{3}
\]
Merging that same random pair adds twice their product to the new square sum. Thus the conditional expectation of \(Z_i\) given the unordered new spacings is
\(Z_{i+1}+(1-Z_{i+1})/\binom{r+1}{2}\). For the one-step defects \(R_i=g_i-\mathbb E(g_{i+1}\mid\mathcal F_i)\),
\[
 \operatorname{Cov}(R_i,Z_i)=
     c_i-\left(1-\binom{r+1}{2}^{-1}\right)c_{i+1}.                      \tag{4}
\]
In particular the sum of (4) for \(j\le i<n\) is \(O(\epsilon)+o(1)\) by telescoping and summability of the inverse binomial coefficient.

## 2. Projecting a smooth test onto the unordered spacings

Write \(\mathcal S_i\) for the unordered spacings and condition as in [§4 of the first note](uniform-cuts.md). There is a **single constant** \(\beta=\beta(\psi,j)\), independent of i, for which
\[
 \mathbb E(\psi\mid\mathcal S_i)-\mathbb E\psi
      =\beta(Z_i-\mathbb E Z_i)+O_{L^1,j}(\|\psi\|_{C^5} r^{-5/2})
                            \qquad(i\ge j\ge1).                         \tag{5}
\]
To see this, condition also on the old ranks \(1\le \ell_1<\dots<\ell_j\le i\), write \(a_t=\ell_t/r\), and expand to degree four at a. We can assume \(\|\psi\|_{C^5}\le1\). The increasing old positions \(X_t\) are partial sums of a uniformly random permutation of the r spacings. The constant and linear terms have no centered projection. The quadratic term is as stated with
\[
 \beta_i=\frac{r}{2(r-1)}\mathbb E_\ell\sum_{s,t=1}^j
       (\min(a_s,a_t)-a_s a_t)\partial_{st}\psi(a).
\]
It may be replaced by its limit \(\beta\) with \(O_j(1/r)\) coefficient error: use j independent uniforms rounded up to r equal bins, exclude coincidence or hitting the last bin (probability \(O_j(1/r)\)), and sort. The test in the expectation is Lipschitz on the ordered simplex. The centered square sum has \(L^1\) norm \(O(r^{-3/2})\), so this replacement has the cost required in (5).

For clarity let \(p_q=\sum_{\ell=1}^r(s_\ell-1/r)^q\). Each degree-q product of centered partial sums, averaged over permutations at fixed ranks, is a bounded-coefficient linear combination of products of power sums of total degree q. Indeed group the chosen positions by their equality pattern. For d distinct positions there are at most \(r(r-1)\cdots(r-d+1)\) assignments, canceled by the permutation denominator. The remaining sum of products over distinct spacing indices is converted to products of power sums by finite inclusion-exclusion. There are boundedly many patterns for each fixed q; impossible assignments contribute zero. All coefficients depend only on ranks and r, not on the list. As \(p_1=0\), only \(p_3,p_4,p_2^2\) remain at degrees three and four.

Their centered \(L^1\) norms are \(O(r^{-5/2})\). In fact \(p_4\ge0\) has mean \(O(r^{-3})\) by the elementary Dirichlet moments. For \(p_2=Z_i-1/r\), the mean is \(O(1/r)\) and variance \(O(r^{-3})\); expand its square around the mean. Finally \(p_3=\sum s_\ell^3-3Z_i/r+2/r^2\), with
\[
 \operatorname{Var}\left(\sum s_\ell^3\right)
  =\frac{720r+36r(r-1)}{r(r+1)\cdots(r+5)}
     -\left(\frac{6r}{r(r+1)(r+2)}\right)^2=O(r^{-5}).
\]
The fifth-degree absolute remainder has mean \(O_j(r^{-5/2})\) uniformly in ranks. With ranks fixed but spacings averaged, \(X_t\) is the \(\ell_t\)-th order statistic of \(r-1\) uniforms, hence
\(\Pr(|X_t-a_t|\ge v)\le 2\exp(-2(r-1)v^2)\): count observations below \(a_t\pm v\) using a binomial tail. The count deviates by at least \((r-1)v\); the exponential bound follows by optimizing the Markov inequality since a centered Bernoulli log moment generating function has second derivative at most \(1/4\). Integrating the tail proves the remainder estimate. Averaging the ranks and centering now gives (5).

## 3. Conclusion and scope

As \(\psi\) is measurable at step j,
\[
 \operatorname{Cov}(\psi,g_j)=
 \operatorname{Cov}(\psi,g_n)+\sum_{i=j}^{n-1}\operatorname{Cov}(\psi,R_i).
\]
Apply (5) to each term. The quadratic pieces cost \(O_j(\epsilon)+o(1)\) by (3)–(4), since their coefficient is the same for every i. The other terms together cost
\[
 O_j\!\left(n^{-5/2}+\epsilon\sum_{i=j}^{n-1}(i+1)^{-3/2}\right)+o(1)
      =O_j(\epsilon)+o(1),
\]
using \(\|R_i\|_\infty\le43(i+1)\epsilon+o(1)\) and the terminal bound. The mean drift from 0 to j is at most \(43j(j+1)\epsilon/2+o(1)\); this proves (1) after restoring the test norm. The integer deduction is exactly [§5 of the first note](uniform-cuts.md). This proof does not give a linear error for a sharp cutoff by differentiating its indicator. It neither supplies the distribution hypothesis nor rules out zero twin mass.
