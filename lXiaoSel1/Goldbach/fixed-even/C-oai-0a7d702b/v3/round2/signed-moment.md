# Two signs in a composite-only shared-prime test

Batch 19. Paper deduction at a fixed even integer from [the audited signed split](../../../C-split-review.zh.md), [its integral certificate](../../../C-complete-split-check.zh.md), and [the shared-prime calculation](../slopes/joint.md). All inputs used here are unconditional. The statistic changes. Its upper bound is still much too large to exclude a missed integer.

## 1. A reusable transfer

Keep $I,H,T,L,S,q,k,\mathcal K_q,K_q,D(k),V_q,X,Y,U$ from [joint §1](../slopes/joint.md), and set $a=\alpha$ with $\alpha$ the small cutoff in [the signed split](../../../C-complete-split.zh.md). In particular the outer factor $U$ in $Y$ has exponent $1/4-a$ and stays unchanged. Write $G$ for the normalized central representation count. Use first $N\to\infty$ and then $a\downarrow0$.

On squarefree composite $qk$ with least prime $q$, let $w^+_{qk},w^-_{qk}$ denote the positive and negative parts of the shape $w-\gamma v$ in the signed split, otherwise zero. The exponent of $w$ is $1/4-a/2$. Use $\log p/L$ for the coordinates, with the marking boundaries fixed relative to $N$. For each sign $\sigma\in\{+,-\}$ define
\[
 A_q^\sigma=\sum_k w^\sigma_{qk}D(k),\quad B_q^\sigma=A_q^\sigma+K_q/L^2,\quad
 c_{qk}^\sigma=w^\sigma_{qk}-A_q^\sigma/V_q,\quad
 b_q^\sigma=B_q^\sigma/T.
\]
Use $\mu_\sigma=\sum_q b_q^\sigma$ for the total mass, without rescaling it to one. For $\lambda>0$ fixed put
\[
 D_\lambda=\mu_++\lambda\mu_-,\qquad
 {\mathcal J}_\lambda(Z)=D_\lambda
   \sum_{\sigma,q}\frac{1}{s_\sigma T B_q^\sigma}
       \sum_{k\ne j} c_{qk}^\sigma c_{qj}^\sigma Z(N-qk)Z(N-qj),
 \qquad s_+=1,\quad s_-=\lambda .
\]
In $\mathcal J_\lambda(Y)$ each reflected integer and each complete complement is composite. The centered coefficients need not be positive. There are no diagonal terms.

The signed split supplies, writing $t=t_a$ and $g=g_a$ before the outer limit,
\[
 \mu_+=3-g+o_*(1),\qquad \mu_-=t-g+o_*(1),\qquad
 \frac1T\sum_{q,k}(w_{qk}^+-w_{qk}^-)X(N-qk)=4-t-G+o_*(1).           \tag{1}
\]
Indeed use the single-sided identity on $N-p$, subtracting the true prime part $G+o_a(1)$, and the integer model $D(n)1_{(n,N)=1}$ on the same complements. On the retained support $D(qk)=D(k)(1+O_a(N^{-a}))$. The small-prime and square exclusions are those of [the signed split §§2–4](../../../C-complete-split.zh.md). The additional loss from $q>N^{1/2-a}$ consists of semiprimes whose two coordinates exceed $1/2-a$ up to $O(1/L)$. On those the shape is 1 and no mark occurs. The two-root upper sieve and the model estimate of joint §2 give $O(a)T+o_a(T)$. The endpoints of the mark intervals are harmless by the same two-root sieve on a dyadic partition, or by choosing the original $N$ normalization from the start. The regularizers contribute $O_a(T/L)$.

Here is a generality needed for reusing (1). Any two nonnegative row profiles bounded for fixed $a$, supported as above, and piecewise Lipschitz in the ordered logarithmic coordinates with finitely many one-coordinate cuts satisfy
\[
 z_q^\sigma=\sum_k c_{qk}^\sigma X(N-qk)/B_q^\sigma
     =r_q^\sigma-1+o_{L^2(b^\sigma)}(1),\qquad
 r_q^\sigma=\sum_k w_{qk}^\sigma X(N-qk)/B_q^\sigma .
\]
Also the centered row using $Y$ equals $-z_q^\sigma+o_{L^2(b^\sigma)}(1)$, and $0\le r_q^\sigma\le4$ up to an $o_*(1)$ error in that norm. For the latter convention the upper excess has small norm. In detail, in [joint (7)](../slopes/joint.md) freeze each profile on the ordered prime boxes of relative width $L^{-F}$, deleting boxes touching its coordinate cuts. The cost on these extra boxes is $O_a(N L^{-F}+N^{1-a}L^{O_a(1)})$ before the divisor weight, by fixing the cut coordinate, counting the remaining product by its length and using unique factorization. Cauchy with the eighth divisor moment permits arbitrary logarithmic savings by increasing $F$. Taking positive and negative parts preserves the Lipschitz bound inside each piece. The disjoint-box argument with a separate free prime in $k$ therefore applies with unchanged modulus range $e\le N^{1/2-2a}$. The remaining estimates [joint (5), (8)–(10)](../slopes/joint.md) use only boundedness, support, the full comparator and the regularizer. They hold here with mass divided by $T$ instead of by the sum of the $B_q^\sigma$, even for a sign of small total mass. In particular the diagonal costs $O_a(N^{1/2-a+o(1)}/T)$ per sign. One can replace $z_q^\sigma$ by its projection onto $[-1,3]$ with error $o_*(1)$ in the weighted first and second moments.

## 2. The price of reversing a sign

By (1) and the comparator estimate,
\[
 \sum_q (b_q^+z_q^+-b_q^-z_q^-)=1-G+o_*(1),\qquad
 \mathcal J_\lambda(Y)=D_\lambda\sum_{\sigma,q} b_q^\sigma
                (z_q^\sigma)^2/s_\sigma+o_*(1).
\]
Cauchy gives the lower bound below. For the upper bound use on $[-1,3]$ both $z^2\le 2z+3$ and $z^2/\lambda\le -2z+6+9/\lambda$ (convexity and the endpoint values). Consequently
\[
 (1-G)^2-o_*(1)\le\mathcal J_\lambda(Y)
 \le D_\lambda \left[3\mu_++2(1-G)+(6+9/\lambda)\mu_-\right]+o_*(1). \tag{2}
\]
The price is linear in the two separate masses before multiplying by $D_\lambda$. This permits a certificate optimized for a second moment rather than a one-sided count. For $\lambda=1$, a miss also forces a positive amount of row mass with $z^+>d$ or $z^-<-d$ for each $d<1/\limsup D_1$. This follows by clipping and bounding the signed sum by $dD_1$ plus $(3+d)$ times the exceptional mass, with an $o_*(1)$ error.

## 3. Numerical consequence from the earlier certificate alone

Take $\lambda=3/2$ and $G=0$. The old rational certificate gives $.016\le t_0\le .0182$ and $\liminf g_a\ge .75t_0+.000513$ where $t_a\to t_0$. The two positive factors in
\[
       (3+1.5t-2.5g)(11+12t-15g)
\]
decrease in $g$. Substituting the lower envelope gives $(3-.375t-.0012825)(11+.75t-.007695)$, decreasing in $t$ on the interval. The maximum is $32.9327761488375$ at $.016$. Thus for each sufficiently small fixed $a$ and sufficiently large central miss,
\[
              1-o_*(1)\le\mathcal J_{3/2}(Y)\le 32.933.
\]
With $\lambda=1$, the upper bound for $\limsup D_1$ is $2.990974$, so the signed row test works at $d=.33433$. These are two uses of the same weights. At $t=g=0$ formula (2) gives the baseline ratio of 33 between upper and lower bounds. Its improvement here is for the **two-sign** observable and does not lower the previously published upper bound on the old $J$ itself. Replacing $32.933$ by a number strictly below 1 with an $a$-independent gap would exclude central misses. This replacement has not been obtained.
