# Long quadratic pieces for the two C4 affine graphs

12 December 2026. Paper argument for batch 10. This sharpens the sampling step of [the two affine graphs](../deep/affine-graphs.md). It retains the full sign and the original composite weight of [C4](../slopes/joint.md). The arithmetic input beyond C4 used for the branch count is Shiu's upper bound on nonnegative multiplicative functions in progressions. No Lean execution.

## 1. An arbitrary two-coordinate table

Let $p$ be prime, $Q\ge1$, and let $\mathcal Q\subset [Q,2Q)\cap\mathbb Z$ be distinct modulo $p$, with $|\mathcal Q|\le 2Q$. For arbitrary deterministic complex functions $f_q$ on $\mathbf F_p^2$, set
\[
 J_Q=\sum_{q\in\mathcal Q}\mathbb E_{k,j} f_q(k,j),\qquad
 Z_Q=\sum_{q\in\mathcal Q} f_q(Aq+B_0,Cq+D).
\]
Here $B_0,D$ are uniform on the whole field, $A,C$ are uniform on any respective subsets $\mathcal A,\mathcal C$ of size at least $s\ge1$, and all four parameters are independent. Averages over $k,j$ are uniform on the field square. Then
\[
 \mathbb E Z_Q=J_Q,\qquad
 \mathbb E|Z_Q-J_Q|^2\le\frac p s
       \sum_{q\in\mathcal Q}\mathbb E_{k,j}|f_q(k,j)-\mathbb E f_q|^2.     \tag{1}
\]
In particular if $\|f_q\|_\infty\le M/Q$ then
\[
                     \mathbb E|Z_Q-J_Q|^2\le \frac{2M^2p}{Qs}.          \tag{2}
\]

To prove (1), put $e_p(u)=\exp(2\pi i u/p)$ and use coefficients $\widehat f_q(h,g)=\mathbb E_{k,j} f_q(k,j)e_p(-hk-gj)$. Averaging over the intercepts gives the exact mean for every $A,C$. Intercept orthogonality gives
\[
 \mathbb E|Z_Q-J_Q|^2
 =\sum_{(h,g)\ne(0,0)}\mathbb E_{A,C}
     \left|\sum_q\widehat f_q(h,g)e_p(q(Ah+Cg))\right|^2 .
\]
For $h\ne0$ hold $C$ fixed. Enlarge the **nonnegative square** from $A\in\mathcal A$ to $A\in\mathbf F_p$, retaining the divisor $|\mathcal A|$. Since the $qh$ are distinct, the resulting sum is
$(p/|\mathcal A|)\sum_q|\widehat f_q(h,g)|^2$.
For $h=0$ enlarge the $C$ sum instead. Hence the loss from restricting both slopes is the **single** factor $p/s$. Parseval proves (1). This also works for any fixed number of independent coordinates by selecting one nonzero frequency. The tables can depend arbitrarily on the arithmetic labels and on $N$, provided they are fixed before the affine parameters are drawn.

## 2. Consequences for the actual graph

Keep $N$ even, $L=\log N$, $a>0$ sufficiently small and fixed, $H=N/2$, $N^a<q\le N^{1/2-a}$ prime, $q\nmid N$. Work in each dyadic block $Q\le q<2Q$ with $2H/Q<p<4H/Q$. Then $p>2Q$ for large $N$, and all valid slopes fit in the least nonnegative representatives. Define
\[
 F_q(k)=c_{qk} Y(N-qk)\text{ on valid slopes, zero elsewhere},\qquad
 f_q(k,j)=\frac{p^2}{BB_q}\,1_{k\ne j} F_q(k)F_q(j).                     \tag{3}
\]
All normalizers and weights have the original C4 definitions. Thus the sum of the $J_Q$ is exactly $J(Y)$. No extra loss is charged for the diagonal. With only the existing bound $M=N^{o(1)}$, taking $\mathcal A=\mathcal C=[0,s)\cap\mathbb Z$ and $s=\lfloor p Q^{-1+\sigma}\rfloor$ for $0<\sigma<1$ gives
\[
 \mathbb E|Z_Q-J_Q|^2\ll Q^{-\sigma+o(1)},\qquad
 \Pr\{|Z_Q-J_Q|>Q^{-\sigma/4}\}\ll Q^{-\sigma/2+o(1)}.
\]
Both maps together have $O(1+Qs/p)=O(Q^\sigma)$ wraps. This improves the earlier $O(Q^{1/2+\sigma})$ bound. Summing the displayed errors and failure probabilities geometrically over the dyadic blocks is valid.

### 2.1. A log-power bound for the original composite profile

In fact the right side of (1) admits the sharper bound
\[
                \mathbb E|Z_Q-J_Q|^2\ll_a \frac{p L^{39}}{Qs}.           \tag{4}
\]
The exponent $40$ also works using just the number of integers in the block.

First $|\lambda_d|\le1$ for the [specific Selberg coefficients](../slopes/joint.md). Indeed when $d$ is squarefree, $d\le R$ and $(d,N)=1$, append each divisor $r\mid d$ to each index $l$ counted in $H_{Nd}(R/d)$. All $rl\le R$ are distinct, as $(l,d)=1$, and give
\[
 H_N(R)\ \ge\ \prod_{\ell\mid d}\left(1+\frac1{\ell-2}\right) H_{Nd}(R/d)
       =D(d)H_{Nd}(R/d).
\]
All primes dividing $d$ are odd here. Thus $U(x)\le\tau(x)^2$. Since $S\gg1$ and $|c_{qk}|\ll_a1$, $|F_q(k)|^2\ll_a L^2\tau(N-qk)^4$ on valid slopes.

Use Shiu's 1980 Brun–Titchmarsh theorem in the form [restated in Wright, Theorem 1.1, pp. 1–2](https://arxiv.org/pdf/2508.17217v4#page=2). For $f(n)=\tau(n)^4$ one has $f(\ell^j)=(j+1)^4\le16^j$ and $f(n)\ll_\epsilon n^\epsilon$. Take upper endpoint $x=3N/4$, length $y=N/2$, residue $N\bmod q$, and both fixed exponents in that statement equal to $1/4$. Then $q<y^{3/4}$ and $(N,q)=1$. Mertens' bound gives $\exp(\sum_{\ell\le x,\ \ell\ {\rm prime}}16/\ell)\ll L^{16}$. Therefore
\[
 \sum_{k=0}^{p-1}|F_q(k)|^2
 \ll_a L^2 \!\!\sum_{\substack{N/4\le n\le3N/4\\n\equiv N\bmod q}}\!\!\tau(n)^4
 \ll_a \frac{N}{\varphi(q)}L^{17}\ll_a p L^{17}.                         \tag{5}
\]
Alternatively $\tau(n)^4\le\tau_{16}(n)$, since the successive local ratios $(1+1/j)^4\le1+15/j$ for $j\ge1$, so [Drappeau's quotation of Shiu, Lemma 3.2, p. 7](https://arxiv.org/pdf/1504.05549#page=7) suffices with a harmless enlargement of the interval.

Use $B\gg_a H/L$ and $B_q\ge H/(qL^2)$ to get $p^2/(BB_q)\ll_a L^3/Q$. Squaring (3) and summing independently over both coordinates yields
\[
 \mathbb E_{k,j}|f_q(k,j)|^2
 \le\left(\frac{p^2}{BB_q}\right)^2
      \left(\frac1p\sum_k|F_q(k)|^2\right)^2
 \ll_a \frac{L^{40}}{Q^2}.
\]
The number of prime labels is $\ll Q/\log Q\ll_a Q/L$. Substitution into (1) proves (4). No primality assumption is made on the reflected values in the bound (5).

### 2.2. A choice with a power of the logarithm as branch count

Choose $s=\lfloor pL^{46}/Q\rfloor$. This is between 1 and $p$ for all sufficiently large $N$, since $Q\ge N^a/2$ and $p>2Q$. Each graph has $O(L^{46})$ wraps. For each block the mean squared error is $O_a(L^{-7})$ by (4). With any joint law across the blocks preserving the specified marginals there are $O(L)$ blocks and
\[
 \Pr\!\left\{\left|\sum_Q Z_Q-J(Y)\right|>L^{-1}\right\}
 \le L^2\left(\sum_Q\|Z_Q-J_Q\|_{L^2(\Pr)}\right)^2\ll_a L^{-3}.          \tag{6}
\]
For a fixed positive gap $\epsilon$, the same upper bound is $O_{a,\epsilon}(L^{-5})$ instead. Thus a probability at least $L^{-4}$ for $\sum_Q Z_Q\le1/9-2\epsilon$, on every sufficiently large miss with the C4 lower bound $J(Y)\ge1/9-\epsilon$, would suffice. For any alternative table with $M\ll_a L^u$ in (2), taking $s=\lfloor p L^{2u+6}/Q\rfloor$ also gives total error $O(L^{-1})$ with failure probability $O_a(L^{-2})$ by the same argument.

On each joint interval of constancy of the two floor functions the arguments are
\[
 N-Aq^2-(B_0-mp)q,\qquad N-Cq^2-(D-np)q .
\]
There is **no minimum length** claim for the full partition. One may if desired discard pieces shorter than $Q/L^b$, $b>46$. Their total integer length is $O(QL^{46-b})$. This deletion costs $O(M L^{46-b})$ per block whenever the supremum hypothesis (2) holds. For the original unbounded table use the following separate argument. The number of possible short-piece labels is bounded for each choice of parameters, even though this set is random. Cauchy–Schwarz and the exact uniform two-intercept law give
\[
 \mathbb E\sum_{\text{short }q}|f_q(k(q),j(q))|
 \le (C Q L^{46-b})^{1/2}
       \left(\sum_q\mathbb E|f_q(k(q),j(q))|^2\right)^{1/2}
 \ll_a L^{(85-b)/2}.
\]
For $b=101$ the expected total cost over all blocks is $O_a(L^{-7})$. It exceeds $1/L$ with probability $O_a(L^{-6})$, so (6) still holds with threshold $2/L$. This gives actual long pieces, with the original validity tests retained.

## 3. The unresolved step

Even on the long pieces the roughness weight, the full centering $A_q/V_q$, the diagonal exclusion and the coupled composite condition are mandatory. Neither orthogonality nor Shiu controls the signed value of a typical $Z_Q$. The initial [source checkpoint](live-exploration.md) tests a fixed constant in a two-coefficient Bateman–Horn theorem. The graph uses a slanted subset of that coefficient box whose density is smaller than the theorem's allowed exceptional fraction. One needs cancellation for those specific pairs with their coupled weights, or a different reason for a sufficiently likely low value at a fixed even $N$.
