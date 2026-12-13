# A lower bound for the two original allocations after sifting the cofactor

12 December 2026. dioph, batch 35, fourth assignment. All four input SHA-256 values matched. The increment formulas are those of [the separation calculation §§1–3](audit-direct-separation.md), SHA-256 B5953FBFB74CC41A771E5C1ED7BEFCD43AA7FEC787A7910D1E9CA12EF07437CB, checked also in [the independent review §1](audit-avoid-triples.md). The baseline estimate below uses only elementary sieve brackets and Mertens. The existing increment calculation uses classical prime-distribution estimates. No K5 estimate or assumption on a genuine-prime upper bound enters this side of the comparison.

## 1. Statistic and conclusion

Let $N=2x$ be sufficiently large and even, $I=(x/2,x]$, $L=\log x$, $\Pi=x/(2L)$, $y=\exp(L^{1/10})$, $z=x^\rho$, $\rho=.003$. Let $\mathcal H$ be the products $q=rst$ of primes in the logarithmic box to base $x$
\[
 [.149,.14901]\times[.150,.15001]\times[.20120,.20121],\qquad(q,N)=1.
\]
Thus $x^{.50020}\le q\le x^{.50023}$, the labels are unique, and $T=\sum_{q\in\mathcal H}1/q$ tends to a fixed positive constant. Write
\[
 R_N(m)=1_{\ell\nmid m\ \text{for every prime }\ell<z,\ \ell\nmid N},
 \qquad V_N=\prod_{\ell<z,\ \ell\nmid N}\left(1-\frac1{\ell-1}\right)
\]
with products over primes. Let $S=S(N)$ be the binary singular series and define
\[
 \mathcal M(f)=\sum_{q\in\mathcal H}\sum_{qm\in I} R_N(m)\,S f_{qm},
 \qquad D=xT V_N/2 .
\]
Then $\mathcal M(a)$ for $a_n=1_{N-n\ {\rm prime}}\log(N-n)/S$ is the genuine log-weighted count with this cofactor restriction. Incidences with different $q$ are counted separately.

Let $a_1^*$ be the [original all-small-pair allocation](switched-wall.md) and $a_2^*$ the [specific common scaling in §5](variable-cap-wall.md) using the proposed increments $2.30$ and $4/3$ on the two quintuple classes. Use their dense versions with the stated cell limits. I obtain
\[
 \boxed{\quad
 \liminf_{N\to\infty}\frac{\mathcal M(a_1^*)}{D}>1.01025,\qquad
 \liminf_{N\to\infty}\frac{\mathcal M(a_2^*)}{D}>1.01431.\quad}          \tag{1}
\]
A genuine limsup at most $1.0095$ would therefore distinguish these two allocations. The pointwise evasion construction in [the separation calculation §5](audit-direct-separation.md) has ratio within $10^{-16}+o(1)$ of one in this test. No lower bound of the form (1) is asserted for arbitrary reallocations.

## 2. Singular factors and the model density

With $P(z)=\prod_{\ell<z}(1-1/\ell)$, the ratio $V_N/P(z)$ has factor 2 at 2, factor $\ell/(\ell-1)$ for odd primes dividing $N$, and $1-1/(\ell-1)^2$ at every other odd prime below $z$. Thus this ratio is precisely the singular series truncated below $z$. The omitted log tail is $O((1+L)/z)$ by the square-summable factors and the bound on the number of prime divisors of $N$. Mertens gives, uniformly in the target,
\[
 V_N=(1+o(1))\frac{S e^{-\gamma}}{\rho L},
 \qquad D=(1+o(1))\frac{S\Pi T}{\rho e^\gamma}.                         \tag{2}
\]
Here $S\ge1$ follows by extending the odd-prime product of $1-1/(\ell-1)^2$ to all integers at least 3 and multiplying by 2. In particular $V_N\gg 1/L$.

The dense model is
\[
 b_n=C_y1_{(N-n,\prod_{\ell<y}\ell)=1}/S,\qquad C_y=P(y)^{-1}.
\]
For each $q$ all primes below $z$ are units against $q$. Eventually $y<z$. Let $g_\ell$ be the forbidden fraction of residues of the integer $m$ for the joint conditions in $R_N(m) S b_{qm}$.

| prime range | $\ell\mid N$ | $\ell\nmid N$ |
|---|---:|---:|
| $\ell<y$ | $1/\ell$ | $2/\ell$ |
| $y\le\ell<z$ | $0$ | $1/\ell$ |

In the first row the model removes $N\bar q\bmod\ell$. If $\ell\nmid N$, the cofactor removes the distinct class 0. If $\ell\mid N$, the model alone removes 0. These choices cover 2 because $N$ is even. In the second row only the cofactor test is active. Consequently the joint density including $C_y$ is
\[
 C_y\prod_{\ell<z}(1-g_\ell)
 =V_N\prod_{\substack{y\le\ell<z\\\ell\nmid N}}
       \left(1+\frac1{\ell(\ell-2)}\right)
 =(1+O(1/y))V_N .                                                     \tag{3}
\]
The finite correction is nonnegative in relative terms. Discarding all primes of $N$ from the model condition itself would give an incorrect normalization.

## 3. Controlling the joint sieve error

We prove the uniform estimate
\[
                 \left|\mathcal M(b)/D-1\right|\le10^{-16}+o(1).       \tag{4}
\]
Split the primes into the first block below $y$ and the subsequent nonempty blocks
\[
 \max(y,z^{2^{-j-1}})\le\ell<z^{2^{-j}},\qquad j=0,1,2,\ldots .
\]
There are $O(\log L)$ blocks. For each block take a Bonferroni upper polynomial $U_i$ of even degree $k_i$ and lower polynomial $L_i$ of degree $k_i-1$ in the indicators of the forbidden sets. The exact indicator $E_i$ of avoiding the block satisfies $L_i\le E_i\le U_i$ and $U_i\ge0$. The joint brackets are
\[
 \prod_i U_i-\sum_i (U_i-L_i)\prod_{j\ne i}U_j
            \ \le\ \prod_i E_i\ \le\ \prod_i U_i.
\]
This follows by telescoping the upper product against the exact one, bounding all other factors by their nonnegative upper bounds. It avoids multiplying possibly negative lower bounds.

Write $P_i=\prod_{\ell\in i}(1-g_\ell)$ for the exact block density. The complete residue mean of $U_i-L_i$ is the degree $k_i$ elementary symmetric function of the $g_\ell$, by CRT. Divided by $P_i$ this is at most
\[
                        e_i=\frac{(\sum_{\ell\in i}g_\ell)^{k_i}}
                                      {k_i!\,P_i}.
\]
For the block below $y$ take $k_i=2\lceil(\log L)^2\rceil$. Its sum of fractions is $O(\log L)$ and $P_i^{-1}\le L^{O(1)}$ by Mertens and $g_\ell\le2/3$. Its $e_i$ tends to zero faster than any fixed inverse power of $L$. For the block indexed by $j\ge0$, use $k_i=20+2j$. The sum of fractions is at most $\log 2+o(1)<1$ uniformly since the lower endpoint is at least $y$. Here $P_i^{-1}\le e^2$ eventually by $g_\ell\le1/y$. Thus
\[
 E=\sum_i e_i \le e^2\sum_{j\ge0}\frac1{(20+2j)!}+o(1)
             < 7\cdot10^{-18}+o(1).
\]
The product upper mean is at most $\exp(E)\prod_iP_i$ and at least $\prod_iP_i$. The sum subtracted for the lower mean is at most $E\exp(E)\prod_iP_i$. These are relative bounds with respect to the **full** product of densities.

The support of either expanded bracket consists of squarefree divisors bounded by
\[
 y^{2\lceil(\log L)^2\rceil}
      z^{\sum_{j\ge0}(20+2j)2^{-j}}
       =x^{.132+o(1)} .
\]
Every divisor determines its prime subsets in the disjoint blocks. Its coefficient is $O(1+\log L)$ even after summing the lower correction terms. For fixed $q$ each residue count on $m\in(x/(2q),x/q]$ has endpoint error at most the number of forbidden CRT classes, bounded by $2^{\omega(d)}=x^{o(1)}$ for divisor $d$ on this support. Summing even over all $q\le x^{.50023}$ and multiplying by $C_y=x^{o(1)}$ gives an error $O(x^{.63223+o(1)})=o(D)$. This proves (4) by (3). No asymptotic fundamental lemma with a growing level-to-sifting ratio is required.

## 4. The cofactor test preserves the full increments

On a multiple of any $q\in\mathcal H$ in $I$, neither an erased prime nor an erased triple can occur. A compensator has one prime above $x^{.500001}$ and all its remaining factors of product below $x^{.499999}/2$. Each prime of $q$ is below the former cutoff and $q$ exceeds the latter. Thus no compensator can occur, whether it has one, two or three prescribed factors. The only changes on these rows are upward quintuple increments, and every prime factor of a changed quintuple exceeds $x^{.14868}$. Hence $R_N(n/q)=1$ on **every** incidence with a change, regardless of coprimality of the remaining factors with $N$. It follows exactly that
\[
 \mathcal M(a_i^*)-\mathcal M(b)
         = S\sum_{q\in\mathcal H}\sum_{n\in I,\ q\mid n}(a_{i,n}^*-b_n).
\]
The [existing full-row calculation, (5)–(6)](audit-direct-separation.md) gives the right side as $(C_i+o(1))S\Pi T$, with $C_1>1.92$ and $C_2>2.68$. To record the necessary size check, the all-small-pair completion has limiting coefficient $J_F>.792$ per $\Pi/q$, and the completion with one large pair has coefficient $J_G>.903$. These are model masses before the increments. The first multiplier on $\mathcal F$ is $t_1>2.4262$. The second has $t_2>2.04$ on $\mathcal F$ and $(40/69)t_2$ on $\mathcal G$. Thus $C_1>2.4262(.792)>1.92$ and $C_2>2.04(.792+(40/69)(.903))>2.68$, with the lower endpoints valid under harmonic averaging in $q$. The argument uses the full eligible completions rather than a restricted interior lower sample.

Combining with (2) and (4) gives
\[
 \limsup_{N\to\infty}
       \left|\mathcal M(a_i^*)/D-1-\rho e^\gamma C_i\right|\le10^{-16}.
\]
For an elementary lower enclosure, convexity gives $\log(1+1/k)-1/(k+1)<1/(2k(k+1))$. Summing yields $\gamma>H_{16}-\log16-1/32$, with $H_{16}=\sum_{k=1}^{16}1/k$. The rational sum $\frac1{16}\sum_{j=0}^{12}(H_{16}-1/32)^j/j!>1.7804$ shows $e^\gamma>1.78$. The two gains exceed $.003(1.78)(1.92)=.0102528$ and $.003(1.78)(2.68)=.0143112$. Subtracting the possible $10^{-16}$ proves (1).

Finally [the pointwise avoidance construction](audit-avoid-triples.md) leaves every multiple of the tested triples unchanged, since their exponents all belong to $[.500001,.502]$. It has exactly the baseline statistic (4). The difference between that construction and the two fixed allocations concerns the permitted distribution of increments. This test alone cannot establish a lower bound on the original prime-partner count.
