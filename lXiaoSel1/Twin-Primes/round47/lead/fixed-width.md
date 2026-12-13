# R47 · A fixed logarithmic width at the input and output scale

**Scope.** This is a paper argument using the [sparse operator](sparse-operator.md) and [arithmetic transfer](../correlation/thin-transfer.md), **proof-level modifications** of [Hughes v1](https://arxiv.org/html/2612.15815v1). We do not quote the latter's printed estimate with a freely chosen K. The sieve inputs are [R45](../../round45/lead/strict-micro.md) with [R46 reciprocal](../../round46/repository/reciprocal.md). No numerical threshold on the size of Z, no assertion of novelty and no formal verification are intended.

## 1. Claim and parameters

For each fixed integer \(n\ge130013\), put
\[
  m=n+1,\qquad J_0=(\log Z)^{1/2000},\qquad
  I=(Z,Z(1+(\log Z)^{-1/250})).
\]
For all sufficiently large Z there are more than \(Z^{.0049}\) distinct odd squarefree \(a>Z^{.0049}\) with exactly m prime factors all \(>\exp(J_0/2)\) such that for **each** \(h=\pm2\) there are more than \(\exp(J_0/3)\) primes y satisfying
\[
       y>\exp(J_0/2),\quad y\nmid a,\quad ay,ay+h\in I,\quad
                                      ay+h\text{ prime}.              \tag{1}
\]
The signs use different y in a common short interval; the inputs differ by at least a. We have **not** obtained the two primality tests at one input or proved anything of the form “infinitely many twin primes”.

One can additionally impose [the configurations of R46](../../round46/lead/growing-grid.md) with these \(m,J_0,I\), replacing c by .0049 and using \(t=\lfloor\log_2(J_0)/(2(m+2))\rfloor\). This includes any prescribed period \(P\le\exp(J_0/5)\), **not** prescribed residue classes, and no mixing of different synchronized layers. The optional three-term summands use Kelley–Meka as there. This is a trade of the size exponent of R46 for interval and prime-size exponents independent of n.

## 2. The sparse input has adequate absolute precision

Take \(K=\lfloor n/13\rfloor>10000\), \(\alpha=.0005,\ \beta=.004,\ \gamma=.005\). Define X uniquely, for Z sufficiently large, by
\[
   x_H=Z(1+(\log Z)^{-\beta}/3)=X^{1+\gamma}\prod_{i=1}^n Y_i,
   \qquad Y_i=\exp(16^{i-1}L^\alpha),\qquad L=\log X .
\]
The equation is increasing and \(\log Z\sim(1+\gamma)L\). Use exactly the experiment of [one-pool §2](../../round45/lead/one-pool.md) with scales \(Y_i,X^\gamma,X\) for the small primes, auxiliary r, and large q, but common relative width
\(\Delta=L^{-\beta}/(20(n+2))\). Their combined dilation is at most \(\exp(L^{-\beta}/20)\), so both shifted outputs remain inside I. The pools are disjoint. Fix an initially large constant \(R_0\), write \(W=\prod_{\ell\le R_0}\ell\) over primes and \(S_W=(W/\varphi(W))\prod_{\ell>R_0}(1-(\ell-1)^{-2})\). Each small-prime cell and q-cell has a choice of classes \(\pm1\bmod W\); r has class 1. Conditional on these classes choose primes uniformly and independently. For each whole class vector let \(h=-2\) times its product. No output \(r q\prod_i t_i+h\) has a prime factor dividing W.

For every fixed choice of K small axes apply [thin-transfer (1)](../correlation/thin-transfer.md) at \(x_H\), with its shift \(\nu=-h\). Keep only the prescribed prime cells. Their starts \(16^{i-1}L^\alpha\) have successive ratios at least 16; the start and end requirements hold since the finite constants are fixed before X grows. Their reciprocal masses are \(\asymp_{n,W}L^{-\alpha-\beta}\), exceeding \((\log x_H)^{-.005}\). This uses fixed-modulus prime counting at relative width \(\asymp_n(\log Y_i)^{-8}\). The number of tuples per fixed class vector divided by \(x_H\) is
\[
 \gg_{n,W} L^{-2-(n+2)\beta-n\alpha}
      \gg_{n,W} L^{-.0585K-2.062},
\]
using \(13K\le n\le13K+12\). Thus the result with error \(x_H(\log x_H)^{-.06K-60}\) more than suffices even **without** the optional V or sparse-cofactor gains. The outside product recovers all remaining labels, r and q, so it allows a coefficient of modulus one depending arbitrarily on the other labels and r. The shift at the lower endpoint loses only \(O(1)\) distinct integers and each proper prime power comes from at most one tuple by unique factorization. Replacing their weighted contributions costs \(O(x_H^{1/2}\log^2 x_H)\).

Put \(D=1/(1+\gamma)\) and
\[
 F(r,\mathbf t)= (L/S_W)\Pr_q(rq\prod_j t_j+h\text{ prime}).
\]
Exactly as in one-pool §2, prime BV at both ends of the q interval computes the short-sieve model as \(S_W+o(1)\) uniformly in the other labels. Indeed with \(w=(\log x_H)^{B_0}\) the products of \(O(\log L)\) primes up to w are \(X^{o(1)}\); the primes of the other labels all exceed w, so the forbidden class at each prime outside W is a unit. The two Bonferroni truncations through orders about \(100\log L\) differ negligibly, and the normalization is \(\prod_{\ell\le w}(1-1/\ell)^{-1}\). The true logarithm is \((1+\gamma)L+O_n(L^\alpha)\). Hence the conditional K-axis mean of F differs from D by \(o(1)\) in absolute mean, including averaging r. This holds also in squared mean by the uniform \(F\le4+o(1)\) from the half-level linear sieve on q. In this use q is always the long prime; no gain beyond half level is assumed for F itself.

## 3. A fixed gap for the second moment

Open the small axis i uniformly and the large axis q. Let \(e=r\prod_{j\ne i}t_j\). The four class pairs have alternating legal signs. Denote the normalized full counts by \(z_j\), with factor \(\log(XY_i)/S_W\), and let z denote the count at a uniformly chosen pair. As in [low-omega §1](../../round46/repository/low-omega.md), orthogonally expand F at fixed r and fixed class vector in the independent small labels. Components missing at least K axes cost \(o(1)\) altogether by §2, after averaging r. Each remaining component survives at most \(K-1\) choices of i. Since \(\log(XY_i)/L\to1\),
\[
 E z=D+o(1),\qquad E z^2\le D^2+(4D-D^2)/13+o(1)<1.22008.               \tag{2}
\]
Here and below strict numerical inequalities hold for sufficiently large X.

Choose the level exponent \(d=.5547<(5-\gamma)/9\) and \(k=2/d\). The strict margin permits replacing \(\gamma\) in the upper-bound hypotheses by a slightly larger constant since \(e=X^{\gamma+o(1)}\). The arbitrary-subset bound of reciprocal §4 with [strict-micro (3)](../../round45/lead/strict-micro.md) is \(k(ab+1/(R_0-2))+o(1)\) for cell fractions a,b. Indeed \(\log Y_i\asymp_n\log(XY_i)^\alpha\) (power on the logarithm), \(G(e)=1+o(1)\), and the width exceeds \(1/\log(XY_i)\). The degree second moments of one-pool §3 are still bounded by a fixed \(C_0\): the endpoint BV losses in the small-prime difference calculation are fixed powers of \(\log Y_i\), and the large interval has log-length \(\sim L\).

Apply the coloring and exceptional-sample argument of low-omega §1 at degree threshold \(\lambda>0\). If probability at most \(\lambda\) of the samples have a vertex cell with more than the fraction \(\lambda^2/C_0\) meeting both thresholds, the four nonnegative values
\(q_j=(z_j-4\lambda-k/(R_0-2)-o(1))_+/k\)
off that exception, zero on it, obey \(q_j\le u_j(1-u_{j+1})\) in cyclic order. The subtracted \(o(1)\) denotes a uniform nonnegative upper error. By [low-omega (4)](../../round46/repository/low-omega.md), averaging over the four rectangles and all samples forces
\[
 E z^2\ \ge\ k C_*D+\frac{k^2}{4}(1/4-C_*)-O(\lambda+1/(R_0-2))-o(1).
\]
The constant in the loss is absolute, since \(z\le4+o(1)\). For \(C_*>1.216575\) the main expression exceeds **1.22323** (its slope in \(C_*\) is positive). Choose \(R_0\) large, then \(\lambda\) small, then X large. This contradicts (2). We need neither a Chebyshev union bound over four rectangles nor the spectral extension of the micro estimate.

## 4. Extraction

Fix i and the successful cell type by finite pigeonhole. As in one-pool §4, for a positive fraction of bases the shared multiplier is e times the successful vertex, and both partner sets have positive normalized score. They lie in opposite classes modulo 3 of the same partner pool. Each has size at least a fixed constant times the cell size divided by L, hence exceeds \(\exp(J_0/3)\). The log of the smallest scale is asymptotic to \(J_0/(1+\gamma)^\alpha\). The auxiliary interval alone has length \(Z^{.005/1.005+o(1)}\); thus the count and lower size of different multipliers exceed \(Z^{.0049}\). This proves (1).

For the optional growing configuration, the density in the integer box of m base coordinates and two partner coordinates is at least \(L^{-O_n(1)}\). All sides have log-length \(>.9J_0\) and the auxiliary side has power slack over \(Z^{.0049}\). The fibers are products of the two partner sets, so the argument of [growing-grid §§2–3](../../round46/lead/growing-grid.md) applies without change, using any intermediate exponent between .0049 and \(.005/1.005\) for that auxiliary length.
