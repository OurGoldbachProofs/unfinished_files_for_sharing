# R50c · Finite cutoffs cover almost all odd rows

**Scope.** Elementary covering and an implication; no operator estimate is assumed in §§1–3. The point is that a *fixed* positive proportion at one cutoff cannot simply be declared to approach 1. We need a small but **linear** allowance in its log exponent, and one can then vary the cutoff finitely many times before passing to the height limit.

Let \(L=\log Z,\ \ell=\log L\), \(\exp(L^{.01})\le D\le\exp(L^{.03})\), \(I\subset(D,2D]\) an interval of length \(H\ge D L^{-b}\), b fixed nonnegative. Let \(F_*\) be any fixed sufficiently large constant and let \(0<c\le .1\) be a fixed number, however small. For \(F\ge F_*\) fixed put
\[
   z_F=L^F,\qquad U_F(d)=\prod_{p\le z_F}p^{v_p(d)},\qquad n_F=d/U_F(d).
\]
At F call an odd d acceptable if \(U_F(d)\le L^{cF}\), \(n_F\) is squarefree, and the counts in the complete dyadic-log bands of [ordinary-labels](ordinary-labels.md) obey
\[
 .001\ell\le k\le\ell,\quad
 \sum_{m_j>0}m_j\log(2m_j)\le100\ell,\qquad
 \max_jm_j\le k/1000 .                                             \tag{1}
\]
We prove that for each \(\epsilon>0\) there is a **finite** increasing sequence of fixed constants \(F_1,\ldots,F_T\ge F_*\) such that
\[
 \#\{d\in I\text{ odd}:\ d\text{ is not acceptable at any }F_i\}
                 \le(\epsilon+o(1))\,H/2.                           \tag{2}
\]
The choice depends on c and \(\epsilon,F_*\), not on Z,D or I. The o term is uniform in D and I at those fixed choices. In particular for a true conclusion one can let \(\epsilon\downarrow0\) *after* the upper limit in Z. No uniform theorem for moving F is needed.

## 1. Total variation for all small factors

For fixed \(F'\), uniformly in the intervals above, the distribution of all valuations \(v_p(d)\) at odd primes \(p\le y=L^{F'}\) for a uniform odd \(d\in I\) has total variation \(o(1)\) from independent variables \(V_p\) of law
\[
                 \Pr(V_p=r)=(1-1/p)p^{-r},\quad r=0,1,\ldots .
\]
Indeed, for **each** y-smooth odd \(u\le\sqrt D\), the condition \(U_{F'}(d)=u\) means that \(d/u\) has no prime factor \(\le y\), including 2. The Bonferroni proof of ordinary-labels (2) with \(H/u\ge\sqrt D L^{-b}\) gives the probability
\[
    (1+o(1))\frac1u\prod_{2<p\le y}(1-1/p)
\]
with uniform relative error, since \(\exp(O_{F'}(\ell^2))\ll D^{.1}\) eventually. This is precisely the comparison probability times \(1+o(1)\). In the independent law,
\[
    \mathbb E\log \prod_{2<p\le y}p^{V_p}
      =\sum_{2<p\le y}\frac{\log p}{p-1}
      =\log y+O(1)=F'\ell+O(1).
\]
Hence its mass beyond \(\sqrt D\) is \(o(1)\). Summing the relative errors up to this cutoff gives the claim, including the unknown tail by normalization. This argument handles prime powers, not just divisibility indicators.

## 2. Separated chances to meet the small-part cutoff

Work in the preceding independent law at \(F'=F_T\). Put \(\lambda=c/16\). Take \(T\) so large that \((1-\lambda/2)^T<\epsilon/2\). Choose \(F_1\ge F_*\) fixed and
\[
          F_i=F_1 B^{i-1},\qquad B>\max(2/\lambda,16T/(c\epsilon)),
          \qquad F_0=0.
\]
All integer parts in prime limits are implicit. In block \(L^{F_{i-1}}<p\le L^{F_i}\), using odd p only, require
\[
 \begin{cases}
    V_p=0 & (L^{\lambda F_i}<p\le L^{F_i}),\\
    \displaystyle\sum_{L^{F_{i-1}}<p\le L^{\lambda F_i}}V_p\log p
                    \le (c/2)F_i\ell.&
 \end{cases}                                                       \tag{3}
\]
The first event has probability \(\lambda+o(1)\) by Mertens. The second has failure probability at most \(2\lambda/c+o(1)=1/8+o(1)\) by the expectation in §1. They are independent, and the T block events are independent of each other. Thus for large Z some block succeeds except with probability \(<\epsilon/2\). Separately the probability that for any \(i\ge2\) the accumulated log from all primes up to \(L^{F_{i-1}}\) exceeds \((c/2)F_i\ell\) is at most \(2T/(cB)+o(1)<\epsilon/4\), by Markov and a union bound. Outside these failures a successful i has \(\log U_{F_i}\le cF_i\ell\). Transfer this conclusion to the actual d by §1. The large number of fixed trials does not incur a growing union loss.

## 3. The other restrictions fail only on a vanishing fraction

For each of the finitely many fixed F, the probability that \(n_F\) is not squarefree is \(o(1)\), by the count \(O(H/z_F+\sqrt{2D})\) of multiples of prime squares \(>z_F^2\). To upgrade the entropy step from a constant error to a vanishing one, truncate the remaining prime divisors at \(D^{.05}\). For up to four distinct odd primes in \(z_F<p\le D^{.05}\), the probability all divide a uniform odd d equals \(1/\prod p+O(1/H)\), uniformly. Equivalently each probability has relative error \(O(D^{.2}/H)\). Hence the first two moments of
\[
                  k_0=\sum_j M_j,\qquad T_0=\sum_j M_j^2,
\]
where \(M_j\) counts these truncated distinct factors in band j, agree up to \(o(1)\) with those computed from independent Bernoulli variables of parameters \(1/p\). To see the absolute error, expand each moment into monomials with nonnegative coefficients; the independent moments are \(O(1+\ell^4)\) or smaller since the total mean is \(O(\ell)\).

In the independent comparison, write \(\lambda_j=\mathbb E M_j\le \log2+o(1)<1\) and \(\lambda_0'=\sum_j\lambda_j=\log\log D-\log(F\ell)+O(1)\). We have
\[
 \begin{split}
     &.009\ell\le\lambda_0'\le .031\ell,\quad
     {\rm Var}(k_0)\le\lambda_0',\quad
     \mathbb E T_0\le2\lambda_0',\\
     &{\rm Var}(T_0)\le\sum_j\mathbb E M_j^4
       \le \sum_j(\lambda_j+7\lambda_j^2+6\lambda_j^3+\lambda_j^4)
       \le15\lambda_0'.
 \end{split}
\]
The last display uses independent bands and the factorial moments within a band. Thus with probability \(1-o(1)\) on the actual integers we have \(.004\ell<k_0<.05\ell,\ T_0<.2\ell\). At most twenty distinct primes exceed \(D^{.05}\), so \(k\) meets (1) and \(\sum m_j^2\le 2T_0+800\) there. Use \(\log(2m_j)\le m_j\) when \(m_j>0\), and \(\max m_j\le(\sum m_j^2)^{1/2}=o(k)\). This proves (1) off a vanishing fraction for each F, and the finite union bound with §2 proves (2). On these same typical profiles one can even use \(\sum m_j\log(4m_j)\le2\sum m_j^2\le .8\ell+1600\), much smaller than the original loss budget.

## 4. Precise conditional transfer

Suppose an analytic estimate, for each **fixed** sufficiently large F, proves that a specified property independent of F fails on at most \(o(H)\) of the acceptable rows in I. Then it fails on \(o(H)\) of **all odd rows**, by (2) and the finite union bound followed by \(\epsilon\downarrow0\). A uniform error such as \(O_F(L^{-R-1})\) for survivors can be relaxed to \(L^{-R}\) in defining that property. If the estimates have only vanishing unspecified errors, fix each positive tolerance before taking the upper limit. For a global per-F exceptional count \(O_F(DL^{-b-1})\) the same assertion holds simultaneously as an upper bound on the **fraction** in every I.

For example the individual-u cost in [ordinary-labels §3](ordinary-labels.md) is now \(L^{cF}\) rather than L. An estimate paying for this with higher precision must admit a **common positive c** for all the finitely many cutoffs if this lemma is used as stated. It is enough that the required lower bound on F is at most a fixed linear function of the precision exponent, with fixed slope independent of that exponent. A version with genuinely superlinear cost would require a separate check; a positive proportion at one F alone does not imply this conclusion.
