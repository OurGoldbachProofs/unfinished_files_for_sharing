# Two affine graphs for the signed C4 moment at a fixed even integer

Paper calculation for batch 10, 12 December 2026. Uses [the definitions and arithmetic normalization of C4](../slopes/joint.md), the random-affine device in [paper 1](01.md) and no claim about its main theorem. This tests a different output. The statistic is preserved globally. No approximation of every individual row or of every subsequent selection of rows is asserted.

## 1. Sample across rows instead of within each row

Fix $a>0$ sufficiently small. Let $L=\log N$, $H=N/2$ and retain exactly the original prime labels $q$, valid slopes, signed $c_{qk}$, composite profile $Y$, and normalizers $B_q,B$. Put $F_{qk}=c_{qk}Y(N-qk)$ for valid slopes and zero for all other integers. For each dyadic block $Q\le q<2Q$ intersecting the labels, write
\[
 J_Q=\sum_{q\ {\rm in\ block}}\frac{1}{BB_q}\sum_{k\ne j}F_{qk}F_{qj},
 \qquad J(Y)=\sum_Q J_Q.
\]
Take any prime $p=p_Q$ with $2H/Q<p<4H/Q$ (Bertrand, or the prime number theorem). This auxiliary prime is larger than every valid slope and every label in the block for sufficiently large $N$ since $Q\le N^{1/2-a}$. Let $A,B_0,C,D$ be independent uniform residues modulo $p$. Put
\[
 k(q)=[Aq+B_0]_p,\quad j(q)=[Cq+D]_p,\quad
 Z_Q=\sum_q\frac{p^2}{BB_q}1_{k(q)\ne j(q)}F_{q,k(q)}F_{q,j(q)} .       \tag{1}
\]
Brackets denote the least nonnegative residue. The same four parameters are used for *every* prime in the block.

For a fixed $q$ the two slopes are independent uniform residues, so $\mathbb E Z_Q=J_Q$ exactly. For distinct $q,q'$ the two by two evaluation matrix has determinant $q-q'\ne0\bmod p$. The pair of slopes at $q$ is independent of the pair at $q'$. No assertion about three labels, or about independence of primes, is needed.

As $N\to\infty$ with $a$ fixed, $Y(x)\le (\log N)\tau(x)^4/S=N^{o(1)}$ uniformly, and $|c_{qk}|\ll_a1$. The latter follows from $w_{qk}\ll_a1$ and the positive $D(k)$ average in $A_q/V_q$. We have $B_q\ge H/(qL^2)$ and $B\gg H/L$ for the fixed small $a$ under consideration. Thus each summand of (1) is bounded by $Q^{-1}N^{o(1)}$ in absolute value, uniformly in all four parameters. Pairwise independence gives
\[
                 \mathbb E |Z_Q-J_Q|^2\le Q^{-1}N^{o(1)}.                  \tag{2}
\]
The notation $N^{o(1)}$ may depend on $a$. It can be majorized by $Q^{o(1)}$ here since $Q\ge N^a/2$.

## 2. Force the two graphs to be piecewise quadratic after reflection

Choose fixed $0<\sigma<1/2$ and restrict the two slopes of the affine maps, not the original arithmetic slopes, to
\[
 0\le A,C<\lfloor pQ^{-1/2+\sigma}\rfloor .
\]
Call this event $R$. Its probability is $(1+o(1))Q^{-1+2\sigma}$. The two intercepts remain independent uniform residues, so even the conditional mean is unchanged. The conditional second moment about $J_Q$ is at most the unconditional one divided by $\Pr(R)$, giving
\[
 \Pr\{|Z_Q-J_Q|>Q^{-\sigma/2}\mid R\}\le Q^{-\sigma+o(1)}.                \tag{3}
\]
The maps in (1) together have $O(1+Q^{1/2+\sigma})$ wrap points on the integer interval $[Q,2Q)$. Between consecutive wrap points the two arguments of $Y$ have the form
\[
 N-Aq^2-(B_0-mp)q,\qquad N-Cq^2-(D-np)q
\]
with fixed integers $m,n$ on that interval. These pieces have *average* length $\gg Q^{1/2-\sigma}$, without any minimum-length claim. The validity indicators, the diagonal exclusion and the original signed profile remain in force. In particular the quadratic formula is not a license to replace $c$ by a constant.

Choose parameters with the prescribed conditional marginal law in each block. Union bound gives, with probability $1-O(N^{-a\sigma+o(1)})$,
\[
              \left|\sum_Q Z_Q-J(Y)\right|\ll N^{-a\sigma/2}.             \tag{4}
\]
Here the geometric series over dyadic $Q$ starts at $Q\ge N^a/2$. This is true for each fixed large even $N$, **without excluding any $N$**. Independent blocks use $O(L^2)$ random bits of entropy in total. No deterministic algorithm to find a good seed from the target value is presupposed.

## 3. Actual criterion and cost

For any fixed $\epsilon>0$ choose $a$ sufficiently small for the original central-miss inequality $J(Y)\ge 1/9-\epsilon$ to hold at all sufficiently large misses. If, for every such miss, the event
\[
                    \sum_Q Z_Q\le 1/9-2\epsilon
\]
has conditional probability at least $N^{-a\sigma/2}$, (4) contradicts it for large $N$. A single exceptional seed does not suffice. All the probabilities here are over the chosen graphs at the specified even integer.

Only **two slope lookups per label** are needed in (1) *given the original row normalizers and weights*. This differs from the simultaneous row approximation in [paper 1](01.md). It has no uniformity over adaptively selected labels. Computing all the $A_q,V_q,B_q$ may still require dense arithmetic. Formula (2) concerns a statistical error and does not prove any cancellation in $J_Q$ itself. The conditional restriction trades sampling variance for geometry. It turns an open bound into a test on a family of paired quadratic pieces, not a lower-difficulty decomposition or a new prime-pair bound.
