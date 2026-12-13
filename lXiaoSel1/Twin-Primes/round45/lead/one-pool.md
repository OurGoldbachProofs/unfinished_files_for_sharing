# R45 · A single replacement prime, with both signs inside one short interval

**Scope.** This paper argument uses [Hughes v1, Thms. 12 and 36, second estimates](https://arxiv.org/html/2612.15815v1#S10), the projected dispersion calculation [micro-dispersion](../repository/micro-dispersion.md), and [strict-micro](strict-micro.md) with Iwaniec's well-factorable sieve. As elsewhere external estimates are taken as stated. Neither a theorem about two primes two units apart nor a claim of priority is made.

## 1. Statement

For every sufficiently large fixed integer n, put
\[
       \alpha=1/(100n),\quad J=(\log Z)^\alpha,\quad
       I=(Z,Z(1+J^{-1})).
\]
For all sufficiently large real Z there are more than \(Z^{.0147}\) different odd squarefree integers a, with exactly \(n+1\) prime factors all exceeding \(\exp(J/2)\), such that each of the signs \(h=\pm2\) has more than \(\exp(J/3)\) prime partners y for which
\[
   y>\exp(J/2),\quad (y,a)=1,\quad ay\in I,\quad ay+h\in I
          \quad\text{and}\quad ay+h\text{ is prime}.                  \tag{1}
\]
These a themselves lie in \((Z^{.0147},Z)\). For each a all partners used on both sides lie in **one** prime pool, so even opposite-sign partners have ratio between \(1/(1+J^{-1})\) and \(1+J^{-1}\). They are different by the obstruction modulo 3. The conclusion is strictly about the adjacent-shift tests in (1) at two different inputs. The absolute distance between the two inputs is at least a.

As in [R44](../../round44/lead/power-grid.md), one can in addition select a grid: each prime factor of a varies independently in its own three-term prime progression, with the **same two sets of partners** of the stated sizes working for every resulting a. The two partner sets contain three-term prime progressions of a common positive step. The factor steps need not be equal. The extra progression input for length three is Kelley–Meka; see R44 §4 for the precise optional input for longer fixed lengths.

## 2. Local sample and true means

Set \(\delta=.015\). Solve uniquely for sufficiently large \(X\) from
\[
 Z(1+1/(3J))=X^{1+\delta}\prod_{i=1}^n Y_i,\qquad
     L=\log X,\qquad Y_i=\exp(16^{i-1}L^\alpha).
\]
The right side increases continuously and \(\log Z\sim(1+\delta)L\).
Use the common relative width \(\Delta=L^{-\alpha}/(20(n+2))\) for each pool: the primes between its scale and \(1+\Delta\) times that scale. Take the n small scales \(Y_i\), one additional scale \(X^\delta\), and the large scale X. They are disjoint eventually. Any product choosing one element in each lies strictly inside I even after either shift by 2: the total relative dilation is at most \(\exp(L^{-\alpha}/20)\) and the lower edge has buffer \(Z/(3J)\).

Fix \(R=10^6\); \(W=\prod_{\ell\le R}\ell\) over primes, \(S_W=(W/\varphi(W))\prod_{\ell>R}(1-(\ell-1)^{-2})\). Independently sample each small label \(t_i\) by picking a class \(r_i=\pm1\bmod W\) equiprobably and then sampling a prime uniformly in the specified cell. Sample a prime r in the extra pool independently, uniformly in class \(+1\). Delete a uniformly random index i; write
\(e=r\prod_{j\ne i}t_j,\ \varepsilon=\prod_{j\ne i}r_j\).
The two open pools are now \(Y_i,X\). For each pair \(u,v=\pm1\) of classes in these two pools the test is \(epq+h\) prime, \(h=-2\varepsilon uv\). It avoids all primes dividing W. All probabilities on a specified pair of cells use independent uniform primes there. Normalize by \(L_i/S_W\), \(L_i=\log(XY_i)\), **not** by \((\log Z)/S_W\).

Write \(\tau=.0005,\ \zeta=.1\); take \(n\ge K+1,\ n>100K/(\zeta\tau^2)\) with K from Hughes as in [extra-prime §2](../../round44/correlation/extra-prime.md), including \(A=50,c=2,\vartheta=1/3,\kappa=1/20\). Then for probability \(>1-\zeta\) over \(i,e\), all four rectangles have normalized full counts within \(\tau\) of \(d=1/(1+\delta)\).

Here are details adapting [R44b §1](../../round44/correlation/common-steps.md) to the shorter widths. Fix the whole sign vector and v and put
\[
 F(r,\mathbf t)=\frac L{S_W}\Pr_{q\equiv v}
             (r q\prod_j t_j-2v\prod_j r_j\ \text{prime}).
\]
For each fixed set of K slots, averaging F over those slots gives \(d+o(1)\) in \(L^1\) of the remaining labels including r. Indeed the Hughes scale is \(X^{1+\delta}\prod Y_i\) and the starting parameter \(L^\alpha\) lies between the prescribed bounds. All prescribed cells fit in their bands. The outside cofactor recovers q, r and each unselected label by disjointness, so its free coefficient pays the absolute value. The tuple count divided by the scale is
\[
 \gg_{n,W} \Delta^{n+2} L^{-2-n\alpha}
   \gg_{n,W} L^{-3}.
\]
Prime Siegel–Walfisz at fixed W gives these counts even on the small cells, where \(\Delta\asymp_n1/\log Y_i\). Thus the error at exponent 50 is negligible, as are prime powers and endpoint changes by distinct products. The model on q has mean \(S_W+o(1)\): for \(w\asymp(\log Z)^{|B_0|+4}\) all variable factors exceed w eventually, the W primes are avoided, and each remaining prime removes one reduced class. Prime BV at both endpoints of the q interval with orders of Bonferroni around \(100\log L\) retains arbitrary log savings after the loss of \(\Delta^{-1}\). The true log is \((1+\delta)L+O_n(L^\alpha)\).

The uniform bound \(0\le F\le4+o(1)\) holds by the same prime BV and linear upper sieve as in R44, with q-level \(X^{1/2-\epsilon}\) for each fixed \(\epsilon>0\), then \(\epsilon\downarrow0\). Relative interval losses are fixed log powers. Thus the K-slot estimates hold in \(L^2\). In the orthogonal product decomposition in \(\mathbf t\) at fixed r, components omitting at least K coordinates have total integrated energy \(o(1)\) by those estimates. Every other component survives at most \(K-1\) single-slot averages. Since \(\mathbb E|F-d|^2\le4d-d^2+o(1)\le3+o(1)\), averaging over i, then over the signs and taking both possible missing and partner classes costs at most \((12(K-1)+o(1))/(n\tau^2)\) in exceptional probability by Chebyshev. Here \(L_i/L=1+o(1)\); the fixed slack in n absorbs this change. This proves the four assertions jointly. Exactly as in R44, r was included in the outside average, not fixed when invoking Hughes.

## 3. A strict rectangle contradiction

In any retained sample the four normalized counts on arbitrary selected subsets of proportions \(a_0,b_0\) are bounded above by
\[
                  (200/51)(a_0b_0+1/(R-2))+o(1).                      \tag{2}
\]
Indeed [strict-micro (3)](strict-micro.md) applies with \(N=Y_i,M=X,x=NM\): the two widths exceed \(1/\log x\), \(\log N\asymp_n(\log x)^\alpha,\ e=X^{.015+o(1)}<x^{.02}\), \(G(e)=1+o(1)\), and the cells are legal. The bound is uniform before selecting the retained sample.

A vertex degree is the fraction of the opposite class giving a prime output times \(L_i/S_W\), one degree of each sign. All such degrees have second moment bounded by a constant \(C_0\ge1\) depending only on the fixed data. For a large partner the two-form upper sieve is applied on the actual interval of length \(\Delta X\); its log is \(\sim L\). For a small partner expand the square in the two small primes p and \(p'\). The diagonal costs \(O(L^2/\#\text{small cell})=o(1)\). Off the diagonal the three forms in q are \(q,epq+h,ep'q+h\); the exceptional product is \(2epp'(p-p')\). As in [R43 §3](../../round43/lead/one-change.md), the extra factor from primes of e,p and \(p'\) is bounded. The mean of \(\prod_{\ell\mid p-p'}(1-1/\ell)^{-3}\) is bounded also at the new width: expand with squarefree divisor coefficients \(O(1)^{\omega(s)}/s\), use prime BV on \(p'\) up to \(Y_i^{1/4}\) at both endpoints (the coefficients are uniformly bounded), and the absolutely convergent main series with the extra \(1/\varphi(s)\). The remaining terms per distinct pair are \(Y_i^{-1/4+o(1)}\) by the divisor bound. Dropping the fixed W restriction in these upper estimates costs only a fixed factor. All lengths dominate the required logarithmic losses.

Take \(\lambda=.00005\). Suppose in every vertex cell at most a fraction \(c_0=\lambda^2/C_0\) of primes have both degrees at least \(\lambda\). Color each vertex by its larger degree. In any one rectangle, imposing its required color at both ends loses at most \(4\lambda\): on either side wrongly colored vertices outside the exception contribute at most \(\lambda\), the rest at most \(\sqrt{C_0c_0}\). By (2) the fractions in the two cells colored as required must satisfy
\[
              a_0b_0\ge (d-\tau-4\lambda)51/200-1/(R-2)-o(1)>1/4 .
\]
But multiplying over the four alternating rectangles gives the product of four quantities \(t(1-t)\le1/4\), a contradiction. Therefore **every retained sample** has a cell with fraction \(>c_0\) simultaneously good. Unlike R43, there is no third pool into which one of the two signs can escape.

## 4. Counts, progressions and limits

Choose i, the small sign vector off i, and the successful vertex cell by finite pigeonhole. A positive fraction of the corresponding base tuples \((r,(t_j)_{j\ne i},x_0)\), where \(x_0\) denotes the successful vertex, give \(a=ex_0\) satisfying both degree bounds. Unique factorization distinguishes the resulting a. The count exceeds \(Z^{.0147}\) since \(X^\delta=Z^{.015/1.015+o(1)}\) and all relative losses in counting base primes are fixed log powers. Every factor exceeds \(\exp(J/2)\) since \(L^\alpha\sim J/(1+\delta)^\alpha\). The successful partner cells are in opposite classes of the same pool; the positive scores give at least a constant times their cardinalities divided by L, greater than \(\exp(J/3)\) eventually. The proof does not prescribe which of the two scales contains \(x_0\).

Form the integer box of all base coordinates and the two partner coordinates. Successful tuples imposing both outputs as in (1) occupy density at least \(L^{-O_n(1)}\), by prime PNT in each cell and the two degree bounds. The fiber at each base is a Cartesian product, possibly empty. Every side length has logarithm at least \(.9 L^\alpha\) eventually. The repeated one-dimensional progression argument of [R44 §4](../../round44/lead/power-grid.md) gives the asserted base grid with partner sets having densities \(\ge\exp(-(\log L)^{C_n})\), hence the same lower size \(\exp(J/3)\). Translating one partner set for intersection gives the common step there, or use [common-steps §3](../../round44/correlation/common-steps.md). The synchronized layer refinement of [translated-grid](../correlation/translated-grid.md) works as well with these interval lengths. For (1) without progressions none of these additive inputs is needed.

In particular the replaced prime is now in one narrow **common** pool, but its shift-dependent class is different. The common multiplier is not 1 and cannot be canceled inside a prime test.
