# Independent review of the two 2-adic precision tests

12 December 2026. Reviewer Astra (lean_check), non-author, audit 16. Frozen [07–08](07-08.md), SHA-256 97c1567e76f67e200015394a3fa6d0cb7bba1564d9d3cc3a6322fc0293c7a899. I checked the arithmetic on the proposed arrays and the cited passages of the pinned TeX and Lean sources at 0a7d702b. This is a paper audit with static source checks. It does not certify either upstream proof.

**Decision.** Equations (2)–(6) hold on their stated domains. The gain in (2) is local to the selected columns. Equations (3)–(5) do not require primality of the labels. Equation (6) tests the constant in the stronger fixed-tuple statement. None supplies a prime-counting upper bound. Below I give two additional deductions from the calculation, a rational choice of truncated samples and an exact rank-versus-precision formula for the whole difference matrix. These additions are independent of the upstream transcendence claims.

## 1. Rectangle, units and the logarithm

I use the growing-order incidence conclusion of [common-prime §1](../slopes/common-prime.md) under its full-range miss hypothesis. It provides $r=\lfloor\gamma\log N/\log\log N\rfloor$ rows with $N^{a-\gamma-o(1)}$ or more common columns. Each slope has fewer than $2/a+1$ prime divisors of size at least $N^{a/2}$, so discarding all columns dividing any slope costs $O_a(r)$ as in [log-rigidity §3](../new-papers/log-rigidity.md). Then $k_iq=k_jq'$ forces $q=q'$ by divisibility and $i=j$ by distinctness. Thus the primes $p_i(q)=N-k_iq$ are distinct over all cells. Each numerator prime of a nonanchor ratio occurs only there. Its ordinary valuation proves multiplicative independence even when an anchor denominator repeats.

All slopes and surviving columns are odd. The lower bound $p_i(q)\ge(\sigma-\eta)N$ follows from $k_i<(1+\eta)K$ and $q\le(1-\sigma)N/K$. The indicated $2^b$ classes leave at least $N^{(a-\gamma)/2-o(1)}$ columns in one class, and deleting its anchor still leaves more than the required polynomial in $r$. Use $v=v_2$ with $v(2)=1$. On all odd units one may set $\lambda(u)=\frac12\log(u^2)$, which is additive under multiplication and agrees with the series about 1 on $1+4\mathbb Z_2$. Hence the anchored differences of the full logarithms are precisely $Z_i(y)$, where $x_i=k_i/p_i(q_0)$ is a unit and $y=q-q_0$. For $w=v(y)\ge b\ge2$, the terms have valuations $jw-v(j)$. Each $j>1$ costs strictly more than $w$, giving $v(Z_i(y))=w$. Distinctness of the $x_i$ follows from $x_j-x_i=N(k_j-k_i)/(p_i(q_0)p_j(q_0))$.

## 2. Interpolation, including a coarse height bound

For $j\ge1$, $bj-\lfloor\log_2 j\rfloor$ increases by at least $b-1$. Therefore the first omitted degree gives the advertised bound $B_J=b(J+1)-\lfloor\log_2(J+1)\rfloor$. The difference of two tensor powers is a telescoping sum with one error and $t-1$ factors each of valuation at least $b$. This gives the stated $B_J+(t-1)b$ without a loss for the number of entries or summands.

The truncated powers have degree at most $tJ$ in $y$. Maximizing the 2-adic Vandermonde absolute value on the finite nonanchor set yields nonzero determinant. Replacing one node by any other available node gives absolute ratio at most one, and repeated-node determinants are zero. These are exactly the Lagrange coefficients. The same error bound survives substitution of the true logarithms at the nodes. For $J=\lfloor\sqrt r\rfloor$, the excess over $tb$ is $bJ-\lfloor\log_2(J+1)\rfloor\gg_{a,\gamma}\sqrt r\log N$. For $t=1$, writing the truncation as a sum of $J$ outer products gives rank at most $J$.

**Additional height check.** The absence of a useful global estimate in line 51 of the frozen note can be made more precise. The $c_\nu(y)$ are rational. Every node difference is divisible by $2^b$ and has ordinary size at most $Q=N/K$. Cancel the common $2^b$ from each numerator and denominator factor in the Lagrange product. Both rational height and complex absolute value are then at most $(Q/2^b)^{tJ}$, with the zero and unit coefficients harmless. Moreover, **keeping** the truncated samples gives
\[
 v\left(Z(y)^{\otimes t}-\sum_\nu c_\nu(y)P_J(y_\nu)^{\otimes t}\right)
 \ge B_J+(t-1)b.
\]
For row $i$, $J!p_i(q_0)^J$ clears the denominator of $P_{J,i}(y_\nu)$. The absolute numerator is at most $J\cdot J!\,(2N)^J$ since $k_i|y_\nu|\le(1+\eta)N$. This also bounds the individual rational height. The vector has common denominator dividing $J!\prod_i p_i(q_0)^J$. This option supplies algebraic samples with a calculable size. It gives no construction of the comparison tensor or the required approximation at each complex embedding. True logarithmic samples have no such algebraic height estimate here.

## 3. Valuation of every minor

For the $n$ by $n$ matrix $A$ in §3.1, first truncate at degree $M\ge n$. Cauchy–Binet gives signs $(-1)^n$ and denominator $\prod m_j$ at degrees $1\le m_1<\cdots<m_n\le M$. The starting term is
\[
 (-1)^n\frac{\prod_i x_i y_i\ \Delta(x)\Delta(y)}{n!}.
\]
Each alternant is divisible by $\prod_i u_i\Delta(u)$ over $\mathbb Z$, since these are pairwise nonassociate prime polynomial factors and each divides it. The quotient is homogeneous of degree $D=\sum_j(m_j-j)$. Its value at the $x_i$ is integral, and at the $y_j$ is divisible by $2^{bD}$. Relative to $n!$, the denominator can lose at most
\[
 \sum_{j:m_j>j}v(m_j)\le\min(n,D)\log_2(n+D)\le D\log_2(2n).
\]
For $D\le n$ use $n+D\le2n$. For $D\ge n$ use that $\log(n+D)/D$ decreases. Thus every other term has strictly larger valuation for $b>\log_2(2n)$, with margin growing linearly in $D$. Taking $M\to\infty$ preserves the exact valuation. The difference formula for $x_i$ and $y_j-y_i=q_j-q_i$ gives (3), including the negative factorial term. At $n=1$ this reduces to $v(y_1)$. At $n=2$ the extra cost beyond $v(y_1y_2)$ is $v(N)+v(k_2-k_1)+v(q_2-q_1)-1$.

Deleting row $i$ and column $j$ removes precisely the terms displayed in $H_n$, including $-v(n)$ from the ratio of factorials. Cramer's rule gives the announced inverse norm. The sup entry norm is submultiplicative over $\mathbb C_2$. An error of valuation strictly greater than $H_n$ leaves an invertible matrix, and the indicated single-entry cofactor correction attains equality. The bound $|k_i-k_h|\le K$, $|q_j-q_l|,|q_j-q_0|\le Q$ gives the upper bound (4) using $KQ=N$. The lower bound follows from $n$ column differences. The digit count uses the finite quotient over $\mathbb Z_2$, where each elementary-divisor exponent $e$ contributes $\min(e,u)$ kernel bits modulo $2^u$. All exponents are at least $b$.

For the sparse claim take $n=d+1$, $b_0=\lceil\log_2(2n+1)\rceil$. This satisfies the strict inequality even at $d=0$. Assign each usable column to one row set and residue class. A group of $n+1$ columns gives $n$ differences with errors still of valuation $>(2n-1)\log_2 N$ by the ultrametric inequality. The approximating differences have rank at most $n-1$, contradicting (4). All other columns cost at least $r-d$ changes apiece, and $n2^{b_0}\binom rn\ll r^22^r=N^{o(1)}$. This proves the uniformity claimed in (5).

### Additional consequence for the full deep class

Let $A_*$ be the entire $r$ by $m$ anchored difference matrix on one class, excluding its anchor, with $m\ge r$ and $b>\log_2(2r)$. Set $D_0=0$ and for $1\le j\le r$ let $D_j$ be the minimum of the right side of (3) over $j$ rows and $j$ nonanchor columns. Then for $0\le d<r$,
\[
 \boxed{\displaystyle\max_{\substack{B\ \mathrm{over}\ \mathbb C_2\\\operatorname{rank}B\le d}}
      \min_{i,l}v((A_*-B)_{il})=D_{d+1}-D_d.}
\]
Indeed Smith reduction over $\mathbb Z_2$ gives a rectangular diagonal matrix with exponents $e_1\le\cdots\le e_r$. Its $j$-minor ideal is generated by $2^{e_1+\cdots+e_j}$, hence $e_j=D_j-D_{j-1}$. Left and right integral invertible changes of basis preserve the minimum entry valuation, also on matrices over $\mathbb C_2$, by applying each change and its inverse. Keeping the first $d$ diagonal entries attains $e_{d+1}$. With strictly better precision the first $d+1$ square block remains invertible after dividing its rows by their respective pivots. This contradicts the rank bound.

Deleting a row and column from a minimizing $j$-minor and, separately, extending a minimizing $(j-1)$-minor give
\[
 jb+(j-1)(v(N)+1)-v(j)\ \le\ e_j\ \le\ (2j-1)\log_2 N.
\]
The extra 1 in the row difference uses odd slopes. This identifies the scale of optimal unrestricted entrywise rank approximation on the selected class. It does not count hits.

## 4. What is available from the two sources

**Paper 7.** The TeX at 1378–1462 gives the restricted character blocks and the Vandermonde scalings. Lines 1495–1557 and 1570–1612 require conditioning and an index bound after every modular automorphism for the specified rational subspaces. Lines 1533–1536 fix the tuple along the limiting sequence. The hyperplane correction at 4987–5058 uses orbit sums of distinct tensors, so the value $u$ is a unit even at small primes. The corrected direction in frequency coordinates lies in the hyperplane. This does not move the original matrix entries to a singular locus. Lines 5060–5217 use the root-of-unity split, truncation and interpolation of a tensor power with the number of parameters fixed.

I checked the cited PadicLogarithms files. Torus/Padic 35–95, 210–259, 274–316 and Torus/Binom 279–299 are relevant to the indicated local operations. Obs/Statement 121–127 places the height and every-embedding condition on the samples, with coefficients in the completion. The coarse bound for $c_\nu$ above cannot replace those hypotheses.

LocalLaw 16–24 puts the existential exponent after the tuple and degree and before all $H\ge2$. Trial 128–204, Proof 152–158, Theorems 213–220 and Consequences/Measure 53–118 confirm the distinction between this internal statement and the weakened bound. The TeX at 1690–1779 supplies a sufficiently-large-height statement with a tuple-dependent threshold. For the internal statement take $n\ge2$, $s=n^2$, $d=n$, $H=2$, $p=2$ and $b\ge5$. The determinant polynomial has distinct monomials with coefficients $\pm1$, the rational ratios satisfy the strict smallness assumption and their multiplicative independence was checked above. Its evaluation is $\det A$, so $2^{-C}\le2^{-v(\det A)}$ forces
\[
 C\ge v(\det A)\ge b n(n+1)/2-v(n!).
\]
Even with four fixed variables and degree two the required exponent grows along such changing tuples. This is a necessary cost on that family. It neither disproves a fixed-tuple bound nor assumes an infinite sequence of missed even integers.

**Paper 8.** The TeX at 2354–2378 and 2783–2863 cancels the witnesses by differencing restricted lengths and triangularizes the sample matrix by monic falling factorials. The valuation in §3 of the note is for one copy. The source doubles the kernel bound for two copies. Negligible normalized loss uses fixed degree and dimension and small step exponent. The Lean sampling basis at 123–170 factors out the same dilation power with a nonzero base determinant. MeasurementInequality 231–270, 364–374 uses its smallness and nonvanishing. A class of depth proportional to $\log N$ has no such negligible-loss conclusion at the $\log N$ scale.

Lines 2944–2977 and 3030–3064 retain dyadic scales for a fixed point, with the avoidance exponent allowed to depend on the tested subsequence and polynomials. At 3189–3280 the proof passes to $\xi_K\to0$ in a contradiction argument. Avoidance then forces the large factor degree needed to have many small Sylvester rows. The gain $d^2L_0^2/K$ and degree cost $2d^2$ match the note. TwoBoxBounds 28–33, 84–131, 205–307 also requires a gap before elimination yields visibility. In the moving test $2T\le b\log 2$, so $|Z_i(y)|_2,|a_i(y)-1|_2\le e^{-2T}$. The Gauss norms of $X$ and $X-1$ on the respective disks are at most $e^{-2T}$, defeating separation already in degree one at these scales.

Finally the smooth-germ reduction and contact estimate at 1742–1805, 1878–1975, 2865–2893 use a minimal counterexample and a transcendental multiplicative coordinate. See also PolynomialContact/Statement 29–57. All actual multiplicative coordinates are rational. Directly on the curve the first $n$ nonconstant coefficient vectors have determinant $\pm\prod_i x_i\Delta(x)/n!$, so order $n$ is attainable and maximal. Normalize an annihilator of the first $n-1$ coefficients to have integral entries and one unit. The same tail estimate as in §2 gives $v(f(y))\ge bn-\lfloor\log_2 n\rfloor$. This illustrates why finite contact alone cannot give the required distribution estimate.

Signed by Astra, independent reviewer. The frozen source is unchanged. No Lean execution or submission.
