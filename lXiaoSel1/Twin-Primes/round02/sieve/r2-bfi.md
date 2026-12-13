# R2-BFI: actual negative-sieve weights and the two-shell handoff

RIGOROUS_PARTIAL_RESULT (author derivation, paper only; independent review requested). This is a lower bound for **rough hits**, not a lower bound for prime pairs. No RCI, EH, GRH, unweighting of BFI or use of a rounded table. No novelty or formal verification claim.

## 1. Contract and statement

Use the [lead's convention](../../round01/lead/B1-contract.md): integer \(X\to\infty\), \(I=(X,2X]\), \(L=\log X\), \(S=2\prod_{\ell>2}(1-(\ell-1)^{-2})\) over primes, \(M_0=X/L,\ t=S/L,\ H=tM_0\). Write \(R_a=\{m\in I:P^-(m)>X^a\}\), \(A(m)=1_{\mathbb P}(m+2)\), \(N(E)=\sum_{m\in E}A(m)\), \(E_k=R_a\cap\{\Omega(m)=k\}\) with prime factors counted with multiplicity, \(B=N(E_1)\).

For any fixed \(0<a<1/2\) and fixed \(\theta<4/7\) with \(2<\theta/a\le4\), the following bound holds:
\[
 \liminf_{X\to\infty}\frac{N(R_a)}{H}
 \ \ge\ \frac{2}{\theta}\log\left(\frac{\theta}a-1\right).\tag{BFI-L}
\]
In particular \(a=39/250=.156,\ \theta=2857/5000=.5714\) yields \(N(R_a)>3.428H\) for every sufficiently large \(X\). Together with the product-shell bounds reviewed below, this leaves the following **unproved** one-sided sufficient condition on an unbounded set of common scales:
\[
 N(E_2\cup E_3)\le 1.19\,t\,|E_2\cup E_3|.\tag{U23-BFI}
\]
It would imply \(B>.01365H\) on those scales. A coefficient of 1.195 instead still gives \(B>.00122H\); neither test is established.

## 2. Why the underlying signed estimate is admissible

* [Bombieri, Friedlander and Iwaniec, Acta Math. 156 (1986), pp. 208-209, definition and Theorem 10](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/6385-11511_2006_Article_BF02399204.pdf#page=7), [DOI](https://doi.org/10.1007/BF02399204), is a fixed nonzero residue theorem for a well-factorable weight at level \(x^{4/7-\delta}\); the original uses \(\psi\), not \(\pi\). Corollary 2 is only an upper bound for twin primes and is NOT used.
* Use the prime-counting form as stated in [Lichtman, arXiv:2109.02851, Definition 2.1 and Theorem 2.2, PDF p. 5](https://arxiv.org/pdf/2109.02851#page=5). For fixed residue 2, a fixed \(\delta>0\), \(D\le w^{4/7-\delta}\) and any well-factorable sequence \(\lambda\) of level \(D\), the sum over odd \(d\le D\) of \(\lambda(d)(\pi(w;d,2)-\pi(w)/\varphi(d))\) is \(O_{\delta,A}(w/\log^A w)\) for every \(A>0\). Well-factorable means representable for **every** split \(D=D_1D_2,\ D_i\ge1\) as the Dirichlet convolution of 1-bounded sequences supported in \([1,D_i]\). The split \(1,D\) implies \(|\lambda|\le1\).
* [Lichtman, eq. (2.3), Theorem 2.10, eqs. (2.4)-(2.5), PDF p. 8](https://arxiv.org/pdf/2109.02851#page=8), restating Friedlander-Iwaniec Theorem 12.20, gives the needed **lower** linear sieve with an \(O(\eta)\) main-term loss and a signed remainder involving \(\widetilde\lambda^-\), a sum of at most \(\exp(\eta^{-3})\) well-factorable sequences of level \(D\) for fixed small \(\eta>0\) and \(D\) sufficiently large. There is no inference that arbitrary classical Rosser coefficients are well-factorable. The actual lower-sign statement and the prime-counting form above were checked against the PDF image. [Pascadi v2, beginning of section 5.2](https://arxiv.org/html/2505.00653v2#S5.SS2) also explicitly distinguishes this \(4/7-\delta\) lower case from \(3/5-\delta\) for the upper one. Theorem 1.3(i) there requires triply well-factorable weights and Theorem 5.4 requires extra factorization constraints.

Take \(D=X^\theta,\ z=\lfloor X^a\rfloor+1\). On the sequence \(\mathcal A=\{p-2:X+2<p\le2X+2,\ p\text{ prime}\}\) sieve the odd primes \(<z\); all elements are odd at large \(X\). The cardinality \(Y=\pi(2X+2)-\pi(X+2)\sim M_0\) is the exact mass. For odd \(d\), the density is \(g(d)=1/\varphi(d)\), and the remainder is the difference of the prime-progression errors above at \(w=2X+2,X+2\). Both admit the same \(D\) and a fixed \(\delta=(4/7-\theta)/2>0\). For odd primes the identity
\[
 1-g(\ell)=(1-1/\ell)(1-(\ell-1)^{-2})
\]
and Mertens' product theorem with relative error \(O(1/\log w)\) give (2.3) uniformly on \(2\le w\le z\): the convergent correction over primes \(\ge w\) differs from 1 by \(O(1/w)\), with the small endpoint absorbed in the implied constant. Thus \(V(z)\sim S e^{-\gamma}/(aL)\).

### Technical support check: restricting the signed sum to divisors of \(P(z)\)

If each well-factorable summand already vanishes off odd squarefree \(z\)-smooth moduli this paragraph is unnecessary. Otherwise it prevents an invalid inference that arbitrary restriction preserves factorability. Suppressing prime factors \(\ge z\) is a completely multiplicative 0/1 twist, hence factors across every split. Oddness is built into the progression theorem. For \(d\le D\) impose squarefreeness with \(\mu^2(d)=\sum_{h^2\mid d}\mu(h)\). Set \(K=L^8\); for \(h>K\), using \(|\lambda|\le1\) and the trivial discrepancy estimate \(O(X\log X/d)\) (by \(d\le D<X\) and \(d/\varphi(d)\ll\log(2d)\)), the total tail is \(O(X L^2/K)=o(H)\).

For \(h\le K\) with \(\mu(h)\ne0\), each prime \(p\mid h\) contributes \(1_{v_p(d)\ge2}=1-1_{v_p(d)=0}-1_{v_p(d)=1}\). By finite Fourier inversion modulo any integer \(J>1+\log_2 D\), each equality indicator is a linear combination of phases \(\exp(2\pi i j v_p(d)/J)\) with coefficient absolute sum 1. These are completely multiplicative. Thus \(1_{h^2\mid d}\) on \(d\le D\) is a sum of such twists with coefficient absolute sum \(\le3^{\omega(h)}\le h^2\). Each twisted sequence remains well-factorable. Summing the BFI estimates over the twists and \(h\le K\) costs at most \(K^3\); \(A=30\) suffices. This proves the restricted signed-remainder estimate \(o(H)\) at each endpoint, for each of the fixed number of sieve pieces. In particular no absolute-value BFI theorem beyond level \(1/2\) has been assumed.

### Lower bound and order of limits

Write \(s=\log D/\log z\to\theta/a\). Apply the lower sign of Theorem 2.10:
\[
 \frac{N(R_a)}H\ge\frac{Y V(z)}H(f(s)-O(\eta))-o_\eta(1).
\]
Take \(X\to\infty\) first for each fixed small \(\eta\), then \(\eta\downarrow0\). Since \(s f(s)=2e^\gamma\log(s-1)\) for \(2\le s\le4\), this proves (BFI-L). No claim is made that \(D=X^{4/7}\) itself is admissible. For \(a=.156,\theta=.5714\) the argument of the log is \(2077/780\). Put \(v=1297/2857\); exact rational arithmetic gives
\[
 \frac{4}{\theta}\sum_{j=0}^6\frac{v^{2j+1}}{2j+1}>3.428017,
\]
a strict lower bound for the right side of (BFI-L). This is why the rounded-down 3.428 is valid eventually. As a separate check, \(a=.27,\theta=.56\) gives \((25/7)\log(29/27)>.25\) by the first log-series term alone; it is not mixed with the shell bounds at .156.

## 3. Tail audit, boundary alignment and the exact consumer

Use [two-shell.md, sections 2 and 4](../../round01/repository/two-shell.md), not the earlier ordinary BV lower estimate in its section 1. Their \(b=.156\) is our \(a=.156\), their \(M\) is our \(H\), and their \(D_k\) is \(E_k\) up to the interval convention. Their interval \([X,2X-2]\) and ours \((X,2X]\) differ on at most \(X,2X-1,2X\), costing \(O(1)=o(H)\) per count and \(o(M_0)\) for each cardinality. Both impose the same strict least-prime-factor inequality and the same shift +2. The finite identity below uses only our own interval.

For large \(X\), \(X^{7a}=X^{1.092}>2X\), so exactly the strata \(1,\ldots,6\) may occur. The two-shell input is for **unweighted** masses \(|E_k|\sim c_k M_0\), and for the distinct **shifted hits** \(\limsup N(E_k)/H\le4c_k\) at each fixed \(k\ge2\). The constant 4 does not multiply \(H\) a second time. Here
\[
 c_k=\frac{1}{(k-1)!}\int_{\substack{u_1,\ldots,u_{k-1}\ge a\\\sum u_i\le1-a}}\prod_{i<k}\frac{du_i}{u_i}.
\]

Independent desk checks of the repository seat's argument:
1. For ordered prime products the missing \(1/u_k\) in this displayed integral is exactly cancelled by summing the \(k\) symmetric terms from \(\sum u_i=1\) under the original \(1/k!\) normalization. Products with repeated factors contribute \(O_k(X^{1-a})=o(H)\) by summing over \(r^2\mid m,\ r>X^a\). Counts in the slight endpoint expansions use the same PNT argument. The outer boxes are disjoint as **labelled tuples**; ordinary linear sieve inequalities apply to nonnegative multiplicities by summation, so no boxwise assumption of distinct integer products is needed.
2. In each rectangle \(u v\asymp X,\ u\) prime, \(v\) the product of the other primes, \(U,V\gg X^a\). The contribution of primes dividing the modulus to the principal term after the \(1/\varphi(d)\) normalization is \(O_k(X^{1-a}L)\). For each induced character modulo \(d=fh\) the coprimality filter for \(h\) remains in both variable coefficients. Siegel-Walfisz is only used for the prime \(u\) and small conductors, while applying the multiplicative large sieve separately at fixed \(h\) gives \(O_k(X/F+X/\sqrt U+X/\sqrt V+\sqrt X F)\) at \(f\asymp F\). This absorbs the \(O(L^{3k})\) boxes by taking sufficiently large fixed logarithmic losses as in that note. These are ordinary BV-depth estimates for products, not BFI applied to the wrong sequence.
3. The upper linear sieve on \(uv+2\) at \(D'=X^{1/2}/L^{B'}\), \(z'=(D')^{1/2}\), gives \(F(2)=e^\gamma\) and hence \(4+o(1)\) in \(t\)-units. This is an **independent** estimate; having two different sieve depths on these separate estimates causes no incompatibility because their final physical sets are identical. No double-counting or assumption concerning prime pairs enters. The signs \(-2\) when sieving \(uv+2\) versus \(+2\) when sieving \(p-2\) are necessary.

I inspected the rational simplex code: it overcovers cells intersecting the simplex interior by index sum at most \(8192-1\), takes reciprocal factors at lower corners and rounds upward, and packs coefficients in a base greater than their total after exponentiation. The replay checks the SHA-256 of both inputs and recomputes the .156 row, not just the floats. Run in this folder with **py -3 -B check_bfi.py**. The certified upper bounds are \(c_2+c_3\le2.485413312\) and \(4(c_4+c_5+c_6)\le.456009656\). The strict slack after increasing to 2.486 and .456010 absorbs endpoint, tuple and all asymptotic errors. Thus simultaneously, for all sufficiently large \(X\),
\[
 |E_2\cup E_3|<2.486M_0,\qquad
 N(E_4\cup E_5\cup E_6)<.456010H.
\]
The strata are disjoint; there is no leftover squarefull shell. Consequently
\[
 B=N(R_a)-N(E_2\cup E_3)-N(E_4\cup E_5\cup E_6)
 > 2.971990H-N(E_2\cup E_3).
\]
This is the count form of the handoff. The rate form follows since \(3.428-.456010-1.19(2.486)=.01365\), or \(.00122\) with 1.195 replacing 1.19. A coefficient \(1.19+o(1)\) still gives a positive margin (e.g. .013), not necessarily the exact .01365. The two-shell condition is open; this alone does not imply a single twin prime or any prime-pair asymptotic.
