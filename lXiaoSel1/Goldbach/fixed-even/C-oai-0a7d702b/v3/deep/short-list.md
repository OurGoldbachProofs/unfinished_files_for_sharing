# Long quadratic arcs for the actual marked prime discrepancies

Paper calculation, 12 December 2026, batch 13. Use the [C4 definitions](../slopes/joint.md), the [marked-row comparison (1), (3), (4)](../scout/marked-prime-errors.md) and [the single-coordinate Fourier argument](../scout/graphs.md). The sampling output estimates one global signed scalar. No prime-pair asymptotic, power saving in a prime distribution theorem, GRH or truth of the 12 headline manuscript claims is assumed here.

## 1. Statement

Write $L=\log N$, $H=N/2$, $S=\mathfrak S(N)$, and let $a>0$ be fixed sufficiently small. Keep the original prime labels $N^a<q\le N^{1/2-a}$ not dividing $N$, $K_q=H/q$, $B_q=A_q+K_q/L^2$, $B=\sum_q B_q\gg_a H/L$. As in the marked-row comparison, take $y=\exp(L^{1/10})$, $C_y=\prod_{\ell<y}(1-1/\ell)^{-1}$, and $\Lambda^\sharp_y(x)=C_y1_{(x,\prod_{\ell<y}\ell)=1}$. Put
\[
 G_{qk}=w^*_{qk}\frac{\Lambda(N-qk)-\Lambda^\sharp_y(N-qk)}S .
\]
Here $w^*$ uses the squared original weight on the prime factors of $qk$, with $k$ squarefree and $P^-(k)>q$, $k>0$, $N-qk\in[N/4,3N/4]$, without imposing $(k,N)=1$. Outside this support the entry is zero. The original row normalizers do **not** change. $G_{qk}$ does not denote a Goldbach count.

Take any $1\le W\le L^4$ and $D=L^4 W/S^2$. For each dyadic block $[Q,2Q)$ with labels, use a prime $2H/Q<p<4H/Q$. Independently across blocks choose uniform independent intercepts $b,d\bmod p$ and uniform independent slopes $0\le A,C<s=\lceil pD/Q\rceil$. Then $1\le s\le p$ for sufficiently large $N$. Use the least residues $k_q=[Aq+b]_p$, $j_q=[Cq+d]_p$. Form
\[
 Z=\sum_Q\sum_{q\ \text{in block}}\frac{p^2}{BB_q}
     1_{k_q\ne j_q}G_{q,k_q}G_{q,j_q}.
\]
With the same $J^\sharp$ as in the marked comparison,
\[
 \mathbb E Z=J^\sharp=J(Y)+o_a(1),\qquad
 \mathbb E|Z-J^\sharp|^2\ll_a 1/W .                                      \tag{1}
\]
The two graphs in any block together have $O(1+D)$ branches, of which one may discard all those shorter than $Q/(D L^9)$ at a total deterministic cost $O_a(L^{-3})$ in $Z$. The bounds concern each fixed sufficiently large even integer.

## 2. Row energy

Let $h_q=A_q/B_q$, $r_q=u_q(X)$ with $X(x)=1_{\mathbb P}(x)\log x/S$ and original admissible slopes. Set $U$ equal to the original Selberg square. The two separate nonnegative masses in $G_{qk}$, divided by $B_q$, are $r_q+O_{a,M}(L^{-M})$ and $h_q+O_{a,M}(L^{-M})$ for any fixed $M$. For the former use the count of prime powers and excluded nonunits from marked (3). For the latter use marked (1), $D(k)=1+O_a(N^{-a})$ on the rough support (here $D(k)$ is the arithmetic factor, unrelated to the branch parameter $D$), and the same nonunit count. Since $|G_{qk}|\ll_a L/S$, we obtain
\[
 \frac1{B_q}\sum_k G_{qk}^2\ll_a \frac LS(1+r_q).                     \tag{2}
\]
The error in [joint (7)](../slopes/joint.md) has arbitrary logarithmic saving. In particular, for $Q_0=\sum_e\beta_e/\varphi(e)$ and
\[
 E_q=\frac{L}{S B_q}\left|\sum_{k\in\mathcal K_q}w_{qk}U(N-qk)-Q_0 A_q\right|
\]
we have $\sum_q (B_q/B) E_q\ll_{a,M}L^{-M}$ for all fixed $M$. Also $0\le r_q\le (L Q_0/S)h_q+E_q$ since $U=1$ at central primes and $U\ge0$. Here $LQ_0/S\ll_a1$. The elementary bound $r_q\ll_a L^3$ follows from $B_q\ge K_q/L^2$ and bounded $w$. Consequently $r_q^2\ll_a 1+L^3 E_q$, by separating $r_q$ above twice its bounded main term. On each block $1/Q\ll_a L B_q/B$. Mertens over the full label interval now yields
\[
            \sum_Q\frac1Q\sum_{q\ \text{in block}}(1+r_q)^2\ll_a 1.    \tag{3}
\]
This step uses stronger input than a bare $o_a(1)$ row error in the weighted norm.

## 3. Completion cost and surviving branch lengths

Put $f_q(k,j)=p^2 1_{k\ne j}G_{qk}G_{qj}/(BB_q)$ on the field square. All valid slopes are less than $p$, and all labels in a block are distinct modulo $p$. From (2),
\[
 \mathbb E_{k,j}|f_q(k,j)|^2
 \le\frac{p^2}{B^2}\left(\frac{\sum_kG_{qk}^2}{B_q}\right)^2
 \ll_a\frac{L^4}{Q^2S^2}(1+r_q)^2.
\]
After averaging the two intercepts, every Fourier mode other than $(0,0)$ has at least one nonzero coordinate. Extend just that slope from its restricted set to the full field in the nonnegative square. Orthogonality separates the labels exactly. Parseval gives at most $p/s\le Q/D$ times the sum of individual second moments. Independence between different blocks permits addition of variances. Equation (3) proves (1). The zeroth Fourier coefficient gives the asserted expectation, including the diagonal deletion.

Each graph has at most $1+Qs/p$ wraps on this interval. For $G$ in (1) each summand is $\ll_a L^5/Q$ in absolute value. At most $O(D)$ short pieces each contain at most $Q/(DL^9)+1$ integers. Summing their cost over $O(L)$ blocks gives $O_a(L^{-3})$, since $Q\ge N^a/2$ and $D\le O(L^8)$. On every remaining piece both arguments are actual quadratics with integer coefficients of the form $N-Aq^2-(b-mp)q$. A piece may be linear or constant when the leading coefficient is zero. There is no claim that $w^*$ or primality is smooth on a piece.

## 4. What an analytic result would have to supply

At a central miss first choose $a$ sufficiently small, then $N$ sufficiently large so that $J(Y)\ge1/9-\epsilon/2$ and $\lvert J^\sharp-J(Y)\rvert<\epsilon/4$, and make the discarded cost less than $\epsilon/4$. For $Z_{\rm long}$ on the retained pieces,
\[
             \Pr(Z_{\rm long}\le 1/9-2\epsilon)\ll_{a,\epsilon}1/W .
\]
For example $W=L^4$ makes it enough to find a probability at least $L^{-3}$ of this low value at each candidate miss. With $W=\log L$ there are $O(L^4\log L/S^2)$ branches per block and the fixed-deviation probability tends to zero. Even fixed sufficiently large $W$ would suffice against a fixed positive probability, with constants chosen in the correct order. This estimate is not available for an adaptively chosen individual seed. It does not upper-bound the actual signed arithmetic contribution. Estimates for $\Lambda(q)$ against an external quadratic phase do not by themselves estimate two factors of $\Lambda(N-qk)$ at the graph-selected locations.
