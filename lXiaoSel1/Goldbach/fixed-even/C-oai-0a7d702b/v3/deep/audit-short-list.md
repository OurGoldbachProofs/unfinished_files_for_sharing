# Independent audit of the short graph list

12 December 2026. Reviewer dioph, author /root. All four disk SHA-256 hashes agree with audit 21. The audited [short-list.md](short-list.md) has hash 1E1D815A7809AD77BB3D6BD10F3310B307E743AE2120BFAF4157DC1322169492. Paper only.

**PASS for (1)–(3), the branch count, deterministic trimming and the probability criterion.** The mean-square estimate concerns one aggregate over the random graph choices at a given $N$. The approximation of the original statistic uses the separate arithmetic comparison in [marked (4)](../scout/marked-prime-errors.md).

## 1. The two masses and the weighted error

Write $G=G^+-G^-$ for the two nonnegative terms in its definition, without taking a positive part after subtraction. On each row the prime part of $\sum G^+/B_q$ equals $r_q$ up to the newly allowed nonunits. There are $\ll (K_q/N^a+1)L$ such positions as the common prime divisor must exceed $q$. Proper powers among distinct reflected arguments cost at most $O_a(\sqrt N L^2/B_q)$ after normalization. Both losses are $N^{-a+o(1)}$ by the original regularizer. By [marked (1)](../scout/marked-prime-errors.md) the negative term has normalized mass $h_q+O_{a,M}(L^{-M})$ uniformly. One must use an input exponent at least $M+2$ since $K_q/B_q\le L^2$. Here $D(k)=1+O_a(N^{-a})$ on the marked support. These are the two separate estimates needed for (2). The signed difference alone would not suffice. Use $|G|^2\le O_a(L/S)(G^++G^-)$ to finish.

The exact input of [joint (7)](../slopes/joint.md) is an absolute sum over $q$ of row errors bounded by $O_{a,T}(NL^{-T})$ for every fixed $T$. It gives
\[
 \sum_q\mu_q E_q\ll_{a,T}\frac{L}{SB}NL^{-T}\ll_a L^{2-T}.
\]
Pointwise $r_q\le C_a+E_q$ and $r_q\ll_a L^3$, so $r_q^2\ll_a1+L^3E_q$ by separating $r_q\le2C_a$ from the complement. Since $B\ll_a H/L$ and $B_q\ge H/(qL^2)$, one has $Q^{-1}\ll_a L\mu_q$ on the block. The total exceptional contribution to (3) is therefore $\ll_a L^{6-T}$. The main contribution is at most a constant times $\sum_{N^a<q\le N^{1/2-a}}1/q=O_a(1)$. Taking $T>6$ suffices. No claim follows that every $E_q$ tends to zero.

A separate check uses only crude pointwise bounds here. For fixed $a$ and all large $N$, every prime $k$ in $[K_q/2,3K_q/2]$ exceeds $q$, and all but $O(L)$ avoid $N$. On this subfamily $w_{qk}=\min(1,\log q/(\rho L))^2\gg_a1$. The prime number theorem gives $B_q\ge A_q\gg_a K_q/L$. The two-root sieve on $k,N-qk$ used in [01 §1c](01.md) bounds the number of nonzero prime summands by $O_a(SK_q/L^2)$ uniformly. Thus $r_q\ll_a1$ also proves (3). This gives no pointwise prime asymptotic. It does not remove the role of [joint (7)](../slopes/joint.md) in identifying the original scalar through [marked (4)](../scout/marked-prime-errors.md).

## 2. Completion and variance

Both slopes together with their independent intercepts give independent uniform slots at a fixed label even after restricting the affine coefficients. Consequently the expectation of $Z$ is exactly the off-diagonal scalar $J^\sharp$. The mean over the field square of $|f_q|^2$ is at most
\[
 \frac{p^2}{B^2}\left(\frac{\sum_k G_{qk}^2}{B_q}\right)^2
       \ll_a\frac{L^4}{Q^2 S^2}(1+r_q)^2 .
\]
For a nonzero frequency $(h,g)$ after intercept orthogonality, extend the square in $A$ when $h\ne0$, holding $C$ fixed. Distinct $qh$ modulo $p$ give exact orthogonality. If $h=0$, extend in $C$ instead. This proves the single loss $p/s\le Q/D$ as in [graphs (1)](../scout/graphs.md). Pairwise independence between labels after restriction is unnecessary and generally false. Centering removes the constant mode. Independence of the blocks permits addition of variances, giving by (3)
\[
 \operatorname{Var}(Z)\ll_a
 \frac{L^4}{D S^2}\sum_Q \frac1Q\sum_{q\text{ in block}}(1+r_q)^2
 \ll_a 1/W .
\]
There is no missing count of dyadic blocks in this line. Nor is there a claim that each sampled row is accurate.

## 3. Trimming and probability

Uniformly for $1\le W\le L^4$, $1\ll D\ll L^8$, $Q\ge N^a/2$, $p>2Q$ for large $N$. Hence $s=\lceil pD/Q\rceil\le p$ and $Qs/p\le D+Q/p$. The common partition has $O(1+D)$ branches per block. A short branch contains at most $Q/(DL^9)+1$ integers. The summand is at most $O_a(L^5/Q)$ by the original lower bounds on $B,B_q$. The deterministic absolute cost per block is thus $O_a(L^{-4}+DL^5/Q)$, giving $O_a(L^{-3})$ over all blocks. A retained branch has the stated polynomial formula only on the original integer interval, with no density assertion for its valid entries.

On a miss choose $a$ first as in [joint (2)](../slopes/joint.md), then $N$ large for the stated comparisons and trimming. Now $J^\sharp\ge1/9-3\epsilon/4$. The indicated low event for $Z_{\rm long}$ implies $Z\le1/9-7\epsilon/4$, a gap of at least $\epsilon$. Chebyshev gives $O_a(1/(\epsilon^2 W))$. At $W=L^4$ this is strictly below $L^{-3}$ eventually. At fixed $W$ a proposed positive probability must be specified independently of the choice of a sufficiently large $W$ or be shown to beat this bound. No arithmetic lower bound for that event is established.
