# Getting rid of three sampled terms and bounding exceptional seed counts by positive blocks

V3. Internal paper calculation in batch 53 with its scope correction. This is an implication, with the arithmetic upper estimate still open. It concerns the original affine experiment at each even $N$, not a choice of a new law.

## 1. One remaining statistic

Keep exactly [the short-list data](short-list.md) and its [independent audit](audit-short-list.md), including $I=[N/4,3N/4]$, $H=N/2$, $L=\log N$, $S=\mathfrak S(N)$, $T=H/L$, $\rho=1/4-a$, the original $A_q,B_q=A_q+K_q/L^2,B=\sum_q B_q$, $K_q=H/q$ and $N^a<q\le N^{1/2-a}$ prime, $q\nmid N$. Take fixed small $a>0$, then $N$ large. The label blocks are dyads $[Q,2Q)$ with the original endpoint restrictions. For each take a prime $2H/Q<p<4H/Q$, independent uniform $b,d$ modulo $p$ and independent uniform $A,C$ in $\{0,\ldots,s-1\}$, $s=\lceil pD/Q\rceil$, $D=L^4W/S^2$, $1\le W\le L^4$. The choices in distinct blocks are independent. Write $k_q=[Aq+b]_p$, $j_q=[Cq+d]_p$. Retain the original pieces of length at least $Q/(DL^9)$ in the common partition by the two floor quotients.

Set $x_{qk}=N-qk$, and use the [full marked weight](../scout/marked-prime-errors.md) $w^*$, without the unit restriction. In particular it vanishes unless $x_{qk}\in I$ and $k>0$ is squarefree with all prime factors $>q$. On that support the weight is the square of the **whole sum** over subsets of prime factors of $qk$, with signs $(-1)^{|E|}$ and coefficients $(1-\sum_{\ell\in E}\log\ell/(\rho L))_+$. Put
\[
 P_{qk}=w^*_{qk}\frac{1_{\mathbb P}(x_{qk})\log x_{qk}}{S},\quad
 M_{qk}=w^*_{qk}\frac{\Lambda_y^\sharp(x_{qk})}{S}
\]
with zero entries off the support. On the long pieces define
\[
 U_{\rm long}=\sum_Q\sum_{q\ {\rm retained}}
    \frac{p^2}{B B_q}\,1_{k_q\ne j_q} P_{qk_q}P_{qj_q}.                 \tag{1}
\]
The $P$ in (1) tests two actual primes. In a piece these are the values of two quadratics, possibly of lower degree, with the *same* constant $N$. The $q$ label itself is prime. No weight, diagonal constraint or denominator has been dropped.

For any fixed $0<\epsilon<1$, choose $a$ sufficiently small in terms of $\epsilon$. At every sufficiently large central miss, for $W=L^4$,
\[
 \Pr\{U_{\rm long}\le16/9-\epsilon\}
       \le \exp[-c_{a,\epsilon}L\log L].                               \tag{2}
\]
Thus an arithmetic construction of a subset of the original coefficient space of relative size at least $N^{-A_0}$ for any fixed $A_0$, on which (1) is that small, suffices to exclude central misses. An upper bound on the **conditional mean** of (1) on such a subset by $16/9-2\epsilon$ suffices as well, by nonnegativity and Markov's inequality. Neither input is supplied by (2).

## 2. The weighted combination and its exact threshold

Write $Z(F,G)$ for the untrimmed sampled bilinear expression with the weights in (1), and $\mu_q=B_q/B$. Let $u_q=\sum_k P_{qk}/B_q$ and $h_q=A_q/B_q$. For a true prime $x_{qk}$ the unit condition on $k$ is automatic because $k<x_{qk}$ and $(k,N)=(k,x_{qk})$. As in [the short-list review §1](audit-short-list.md) we have, uniformly for fixed $a$,
\[
 B_q\asymp_a K_q/L,\quad h_q=1+O_a(1/L),\quad
 u_q\ll_a1,\quad \sum_k M_{qk}/B_q=h_q+O_{a,A_0}(L^{-A_0}).
\]
For the upper bound on $u_q$ one can group each admissible $k$ by writing $k=t\ell$ with $\ell$ its largest prime. Then $\ell>N^a$ and $x_{qk}=N-qt\ell$ must also be prime. The two-root upper sieve for $\ell,N-qt\ell$ on scale $K_q/t$ gives $O_a(S K_q/(tL^2))$ pairs, since the extra odd primes dividing $qt$ are all at least $N^a$, in bounded number. If $(qt,N)>1$, there are no such pairs. The sum of $1/t$ here is $O_a(1)$ by Mertens, which proves the bound. The lower bound on $B_q$ uses the prime slopes with weight at least $\min(1,a/\rho)^2$. The model assertion has the additional input [marked (1)](../scout/marked-prime-errors.md).

At each label the two residues are independent uniform. The deleted diagonal in any of the four products of $P,M$ has normalized total $o_a(1)$ by $\max(P,M)\ll_a L/S$, the row bounds, and $\min B_q\gg_a N^{1/2+a}/L$. Consequently, writing $G$ for the normalized central Goldbach count of [joint §1](../slopes/joint.md),
\[
 \begin{aligned}
 \mathbb EZ(P,P)&=\sum_q\mu_q u_q^2+o_a(1),\\
 \mathbb EZ(P,M)=\mathbb EZ(M,P)&=\sum_q\mu_q u_q+o_a(1)=(4-G)/3+o_*(1),\\
 \mathbb EZ(M,M)&=1+o_a(1),\\
 \mathbb EZ(P-M,P-M)&=\mathbb EZ(P,P)-2(4-G)/3+1+o_*(1).
 \end{aligned}                                                         \tag{3}
\]
Here the nontrivial arithmetic first moment and $B/T=3+o_*(1)$ come from [joint (4)](../slopes/joint.md). The notation $o_*(1)$ takes $N\to\infty$ first and then $a\downarrow0$. The sampled signed form using $\Lambda$ instead of log primes differs in mean absolute value by $N^{-a+o(1)}$ at fixed $a$: proper powers in $I$ have total log weight $O(\sqrt N L^2)$ in each row before division by $B_q$. Expand the difference of products and use the independent intercepts and the bounded other row masses. Equation (3) recovers the signed threshold $1/9$ at $G=0$ by subtracting $5/3$ from $16/9$. It does not replace a lower-tail bound for signed samples by one for positive samples of the same probability. We prove (2) **directly** for the positive samples.

In particular on a miss Cauchy and (3) give $\mathbb EZ(P,P)\ge16/9-o_*(1)$. This inequality is why the target (1) would contradict a miss. The prime single moment alone cannot upper-bound the joint second moment.

## 3. One loss in the two slopes

For each block and $F,G\in\{P,M\}$ put
$f_q(k,j)=p^2 1_{k\ne j}F_{qk}G_{qj}/(BB_q)$ on the field square. For arbitrary tables $f_q$ normalized in this or any other manner,
\[
 \operatorname{Var}\left(\sum_q f_q(k_q,j_q)\right)
 \le\frac{p}{s}\sum_q\mathbb E_{k,j}|f_q(k,j)|^2 .                     \tag{4}
\]
Indeed first take Fourier series just in the two intercepts. Their orthogonality removes cross frequencies and centering removes $(0,0)$. For a nonzero frequency $(h,g)$, if $h\ne0$ extend the nonnegative squared Fourier sum in $A$ to the whole field, with $C$ fixed. The cost is $p/s$, and the characters indexed by $hq$ are distinct. If $h=0$, use $C$ and $g$ instead. Complete by Parseval. This is the [short-list proof §3](short-list.md) on arbitrary tables. A restriction of a full-field variance by the reciprocal density of both slopes would generally lose $(p/s)^2$.

Take $\alpha(P)=1$, $\alpha(M)=1/10$. Positivity and the row estimates show $\sum_k F_{qk}^2\ll_a L^{\alpha(F)}B_q/S$. Thus
\[
 \mathbb E|f_q|^2\ll_a \frac{L^{2+\alpha(F)+\alpha(G)}}{Q^2 S^2},
 \quad
 {\rm Var}(Z_Q(F,G))\ll_a
             \frac{L^{\alpha(F)+\alpha(G)-2}}{WL},                    \tag{5}
\]
by $p/s\le Q/D$ and $\#\{q\}\ll_a Q/L$. For the three terms other than $P,P$ the total variances are $O_a(L^{-9/10}/W)$ or smaller by block independence. The signs in (3) permit their combination by the triangle inequality in $L^2$, without any independence among those three terms. For any of the four products the deterministic cost of all deleted short pieces is $O_a(L^{-3})$ by [the short-list audit §3](audit-short-list.md). The stronger probability (2) uses a different argument from this three-term $L^2$ control.

## 4. Independence between nonnegative blocks

Let $Y_i=Z_{Q_i}(P,P)$, $\mu_i=\mathbb E Y_i$. We have $Y_i\ge0$ and $\mu_i\le C_a/L$ because $\mu_q\ll_a 1/q$, $u_q\ll_a1$ and the number of prime labels per block is $\ll_a Q/L$. The number of blocks is at most $C_0 L$, for an absolute $C_0\ge1$. If the event of (2) holds, taking $a$ small and then $N$ large, (3) and the trimming estimate force $\sum_i(\mu_i-Y_i)\ge\epsilon/2$. Call a block deficient if $\mu_i-Y_i>\epsilon/(4C_0L)$. Nondeficient blocks contribute at most $\epsilon/4$, so there have to be at least $\epsilon L/(4C_a)$ deficient blocks. For each block Chebyshev and (5) give
\[
 \Pr(\text{deficient})\le C'_{a,\epsilon} L/W .
\]
For $W=L^4$ use independence and the union bound on all subsets of blocks to get the upper bound $2^{C_0 L}(C'_{a,\epsilon}L^{-3})^{\lceil \epsilon L/(4C_a)\rceil}$, proving (2). If the required number exceeds the available number, the event is empty.

There is also a useful criterion allowing local selection. For *each* block let $E_i$ be any event of its own coefficient space with $\Pr(E_i)\ge L^{-3+\tau}$ for fixed $0<\tau<3$. Conditional Cauchy and (5) give
\[
 \left|\sum_i\mathbb E(Y_i\mid E_i)-\sum_i\mu_i\right|
      \ll_a L^{-\tau/2}.                                             \tag{6}
\]
The same holds when all short pieces are dropped, since the deterministic bounds sum to $o_a(1)$. Thus an arithmetic upper bound $16/9-\epsilon$ on this sum of conditional means also suffices. This uses the block density in (6), not a claim that the product event has size $N^{-O(1)}$.

## 5. Boundary and possible counterchecks

The factor $1/9$ in the old test and $16/9$ here apply to different signed and unsigned quantities. An arbitrarily chosen seed, counting solutions with either primality test removed, placing the $q$ outside the product, and estimating the size of an unweighted bad-interval set without its contribution are all insufficient. There are $\exp(O(L^2))$ seed possibilities, and in general a single one need not represent an $N^{-O(1)}$ fraction. For example forcing both slopes to vanish in all full blocks costs $\prod_i s_i^{-2}$, which is $\exp(-\Omega_a(L^2))$ by using just the blocks with $N^a\le Q\le N^{1/4}$. Making graph residues constant on every block therefore falls outside (2). A complete proof still needs a genuine estimate on the joint prime polynomial values with the original weights.
