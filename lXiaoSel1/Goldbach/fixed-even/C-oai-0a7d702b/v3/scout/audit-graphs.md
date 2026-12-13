# Independent audit of one-coordinate Fourier completion and the Shiu bound

12 December 2026. Reviewer Astra (lean_check), non-author, audit 21. Frozen [graphs](graphs.md), SHA-256 c46a1e0e2a60d9c3f728318cb53b6fd243ef448a0fd57dddba0d36cfa7b1fe8d. I use the definitions of [joint C4](../slopes/joint.md). Paper audit only.

**Decision.** Equations (1)–(6) and the stated short-piece deletion are valid. The single loss $p/s$ requires the given independent parameters and the tables fixed before drawing them. The sufficient probability for a low signed value remains unproved. The last section below combines these estimates with a row calculation to reduce the exponents further.

## 1. Exactly one completion per frequency

For deterministic $f_q$ on the field square, use the Fourier coefficients with divisor $p^2$. For any fixed $A,C$, intercept averaging maps each selected pair to a uniform point on the square. This gives the exact mean and removes the zero Fourier frequency. Orthogonality in the two independent intercepts gives
\[
 \mathbb E|Z_Q-J_Q|^2=\sum_{(h,g)\ne(0,0)}
 \mathbb E_{A,C}\left|\sum_q \widehat f_q(h,g)e_p(q(Ah+Cg))\right|^2.
\]
For $h\ne0$, hold $C$ fixed, put $z_q=\widehat f_q(h,g)e_p(qCg)$ and enlarge the sum of nonnegative squares over $A$ while retaining its original denominator. Then
\[
 \frac1{|\mathcal A|}\sum_{A\in\mathcal A}
 \left|\sum_q z_q e_p(qAh)\right|^2
 \le\frac{p}{|\mathcal A|}\sum_q|z_q|^2.
\]
The cross terms after enlargement vanish since $h(q-q')\ne0$ in the prime field. For $h=0$, complete only in $C$ since $g\ne0$. Each frequency costs at most $p/s$ in total. Parseval gives (1) with the variance of each table. The bound $|\mathcal Q|\le2Q$ then gives (2). This proof would fail for slope-dependent tables or for arbitrary dependent slopes lacking a suitable conditional law.

For actual C4, $3H/(2q)<p$ and $2Q<p$ eventually since $Q\le N^{1/2-a}$. Hence zero padding and the inequality of the two representatives preserve every intended ordered off-diagonal entry exactly. The denominator in (3) cancels the slot probability $1/p^2$. The first choice $s=\lfloor pQ^{-1+\sigma}\rfloor$ has $p/s\ll Q^{1-\sigma}$ since $p>2Q$. With $M=N^{o(1)}=Q^{o(1)}$, (2) gives the stated variance and Chebyshev at $Q^{-\sigma/4}$ gives failure $Q^{-\sigma/2+o(1)}$. The floor functions of the two affine maps have $O(1+Qs/p)$ changes, by monotonicity and total variation on $[Q,2Q)$.

## 2. Selberg coefficients and Shiu's theorem

For a supported $d$, the map $(r,l)\mapsto rl$ from $r\mid d$ and the indices of $H_{Nd}(R/d)$ takes values among the squarefree indices of $H_N(R)$. It is injective since $(rl,d)=r$. The sum of their weights equals $D(d)H_{Nd}(R/d)$ by multiplicativity. This proves $|\lambda_d|\le1$ for these specific coefficients and $U(n)\le\tau(n)^2$. Outside the support the coefficient is zero. With $|c_{qk}|\ll_a1$ we get
\[
 |F_q(k)|^2\ll_a (L/S)^2\tau(N-qk)^4
\]
on valid slopes. Dropping the unit condition and composite indicator can only increase this majorant.

I verified the fixed-function statement in [Wright, Theorem 1.1, pp. 1–2](https://arxiv.org/pdf/2508.17217v4#page=2). The function $f(n)=\tau(n)^4$ is nonnegative and multiplicative with $f(\ell^j)=(j+1)^4\le16^j$ and $f(n)\ll_\epsilon n^\epsilon$. Set $x=3N/4$, $y=N/2$, $\alpha=\kappa=1/4$. Then $x^\kappa\le y\le x$, $q<y^{1-\alpha}$ and the residue $N\bmod q$ is reduced. The interval in this statement includes both endpoints. The exponential factor is at most $O(L^{16})$ by the prime harmonic sum. Thus the progression sum is $O((N/\varphi(q))L^{15})$. Since $\varphi(q)=q-1\gg Q$ and $p>N/Q$, this proves (5), even retaining a factor $S^{-2}$. The alternative [Drappeau, Lemma 3.2, p. 7](https://arxiv.org/pdf/1504.05549#page=7) also applies after increasing $y$ by one if needed. Indeed $(1+1/j)^4\le1+15/j$ for integers $j\ge1$ compares the successive prime-power ratios with $\tau_{16}$.

The inequalities $B\gg_a H/L$, $B_q\ge H/(qL^2)$ give $p^2/(BB_q)\ll_a L^3/Q$. Hence
\[
 \mathbb E_{k,j}|f_q|^2
 \le \left(\frac{p^2}{BB_q}\right)^2
       \left(\frac1p\sum_k|F_q(k)|^2\right)^2
 \ll_a L^{6+34}/Q^2.
\]
The number of prime labels is $O(Q/\log Q)=O_a(Q/L)$ as $Q\ge N^a/2$. Summing and applying (1) gives (4) with exponent 39. The unrestricted integer count costs one more logarithm.

## 3. Combining blocks and deleting short pieces

With $s=\lfloor pL^{46}/Q\rfloor$, this is an admissible nonzero size below $p$ and $p/s\ll Q/L^{46}$. There are $O(L^{46})$ pieces per block and the variance is $O_a(L^{-7})$. With $O(L)$ blocks, the $L^2$ triangle inequality gives total squared error $O_a(L^{-5})$ under any coupling preserving the specified block marginals. Chebyshev gives (6) at $1/L$ and $O_{a,\epsilon}(L^{-5})$ at fixed $\epsilon>0$. The alternative supremum estimate with $M\ll_a L^u$ and $s=\lfloor pL^{2u+6}/Q\rfloor$ gives block variance $O_a(L^{-6})$, hence failure $O_a(L^{-2})$ at $1/L$. As usual for an upper log exponent one can take $u\ge0$.

The short-piece set depends on the sampled parameters. For each realization its size in integer labels is $O(QL^{46-b})$, since each interval contributes at most $Q/L^b+1$ and $Q/L^b\to\infty$. Cauchy first in the labels, then in probability, gives expected absolute deletion cost
\[
 \ll (QL^{46-b})^{1/2}
       \left(\sum_q\mathbb E|f_q(k(q),j(q))|^2\right)^{1/2}
 \ll_a L^{(85-b)/2}.
\]
The unrestricted sum on the right uses the exact two-intercept marginal. No uniform distribution condition on the randomly deleted labels is required. At $b=101$ the exponent is $-8$. Over all blocks the expectation is $O_a(L^{-7})$, with probability $O_a(L^{-6})$ of exceeding $1/L$. This gives the claimed threshold $2/L$ jointly with (6). At fixed tolerance the deletion cost has failure $O_{a,\epsilon}(L^{-7})$. The low-value event of probability at least $L^{-4}$ would still contradict concentration on central misses with the stated lower bound.

## 4. Additional consequence of the previous marked-row calculation

These refinements use the extra estimates in [audit 20, §5](audit-marked-prime-errors.md). They are separate from the verification of the frozen note.

* For the original $Y$, the prime-$k$ portion alone gives $B_q\gg_a K_q/L$. Thus $p^2/(BB_q)\ll_a L^2/Q$ and the exponent 39 in (4) decreases to 37. Choosing $s=\lfloor pL^{44}/Q\rfloor$ and deleting pieces shorter than $Q/L^{97}$ preserves the previous block variance and expected deletion bounds, since $37-44=-7$ and $(44+37-97)/2=-8$.
* For the [marked signed entries](marked-prime-errors.md), replace $F_q(k)$ in (3) by $G_{qk}$. The mean is then $J^\sharp$ summed over blocks. By (A) in the preceding audit, $\sum_k G_{qk}^2\ll_a LB_q/S$. Consequently
\[
 \sum_{q\ \mathrm{in\ block}}\mathbb E_{k,j}|f_q(k,j)|^2
 \ll_a\sum_{q\ \mathrm{in\ block}}\frac{p^2L^2}{B^2 S^2}
 \ll_a\frac{L^3}{S^2Q}.
\]
One-coordinate completion bounds the block variance by $O_a(pL^3/(sS^2Q))$. Now $s=\lfloor pL^{10}/Q\rfloor$ and deletion below $Q/L^{29}$ give $O(L^{10})$ pieces per block, variance $O_a(L^{-7}/S^2)$ and expected short-piece cost $O_a(L^{-8}/S)$. The retained sum approximates $J^\sharp$ within $2/L$ except with probability $O_a(L^{-3})$. At fixed positive tolerance the failure probability is $O_{a,\epsilon}(L^{-5})$. Its transfer to $J(Y)$ uses the additional $o_a(1)$ comparison from (4) of the marked note. There is no claimed $O(1/L)$ bound for that last comparison.

These results retain the masks, the two intercepts, the diagonal exclusion and the actual fixed-even normalizers. They give no new signed prime estimate on a prescribed long piece or lower bound for the probability of the required low value.

Signed by Astra, independent reviewer. No Lean execution or external submission.
