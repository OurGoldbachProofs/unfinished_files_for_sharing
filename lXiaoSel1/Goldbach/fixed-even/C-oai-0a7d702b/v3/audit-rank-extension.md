RIGOROUS_PARTIAL_RESULT

# Independent check of the rank bounds and the rough-composite restriction

12 December 2026. Reviewer spectral. Both [rank deductions, §§4–5](audit-log-rigidity.md) and the [rough-composite deduction, §5](audit-slopes.md) were written by model_review. I did not author either. The SHA-256 values of these two files, [common-prime.md](slopes/common-prime.md) and [joint.md](slopes/joint.md) match all four entries of audit-11.json. This is a paper review of the deductions under the stated C4 estimates.

**PASS within that scope.** No transcendence theorem is needed for either rank bound reviewed here. The sparse full-matrix estimate uses the selected C4 rows, including their lower bound at density $p=SD_W/L$. The rough restriction is valid for the marked part in the stated iterated limit. It does not establish a saving in the centered second moment.

## 1. Untranslated rectangle

For increasing positive $k_i,q_j$ put $s_j=N/q_j$. The derivative of the logarithm in the row variable is $-1/(s_j-t)$. After bottom-up subtraction the intervals of integration have disjoint interiors in increasing order. In the Cauchy determinant with first row one, the factors $q_j$ from clearing denominators cancel those from $\prod_{i<j}|s_j-s_i|$, leaving exactly
$$
\frac{N^{n(n-1)/2}\Delta(q)\Delta(t_2,\ldots,t_n)}
     {\prod_{i=2}^n\prod_{j=1}^n(N-q_jt_i)}
$$
in absolute value with fixed sign in the interiors. With first row $(1/(s_j-x))_j$ the determinant ratio has denominator $\prod_j(s_j-x)$ and numerator of degree at most $n-1$ with roots $t_2,\ldots,t_n$. The asymptotic $-1/x$ fixes the numerator to $\prod_{i=2}^n(t_i-x)$. For $0\le x\le k_1$ every numerator factor is positive in the interiors and can be paired with a larger denominator factor leaving $s_n-x$ unpaired. Consequently the logarithmic first-row multiplier is between $\log(N-k_1q_n)$ and $L$. Both are positive under the stated hypothesis. The integral of the remaining Vandermonde is $\Delta(k)/(n-1)!$ since integrating monomials of degrees $0,\ldots,n-2$ produces the consecutive differences of degrees $1,\ldots,n-1$ divided by their degrees. The $n(n-1)$ denominator factors are in $[c_0N,N]$. This verifies both determinant bounds, including the empty-product interpretation at $n=1$.

For $n=d+1$, divide the determinant lower bound by the cofactor upper bound. The deleted Vandermonde factors are the products of distances to the removed row and column, all at least one by integer spacing. The remaining ratio is at least
$$
(\log(c_0N)/L)c_0^{d(d-1)}/(dN^d).
$$
The spectral norm of the inverse is at most $(d+1)$ times its largest absolute entry. This gives precisely the claimed $\delta_d$, with $\delta_0$ checked directly.

At most $s/(r-d)$ columns have fewer than $d+1$ untouched rows. Assign one untouched row set to each other column. A group of $d+1$ columns assigned the same set contradicts exact completion to rank at most $d$. For the approximate version take disjoint groups of $d+1$ within each class and discard at most $d$ columns per class. Each group contributes at least $\delta_d^2$ to the squared residual by testing a unit right null vector of the restricted approximant. This proves the displayed positive-part bound and the exact counting inequality. The uniform asymptotic follows from $r2^r=N^{o(1)}=o(m')$. Absorbing a rank-$t$ translation requires the effective rank $d+t<r$. The counting result gives asymptotic rigidity, and the singular-value bound can be extremely small. Neither reproduces the arbitrary algebraic translation result.

## 2. Sparse full matrix

The C4 one-row cap and the selected-row lower bound give $H_0\asymp hmp$. The weaker hypothesis of $cm/L$ hits alone would not justify this substitution. For pairs the C4 sieve cap is $O(mp^2G_2)$. Squaring the local-factor majorant only replaces its large-prime increment by $2C/\ell+C^2/\ell^2$. The same small-divisor collision and large-divisor tail bounds in C4 §5 still apply. Hence $\sum_{i\ne j}n_{ij}^2\ll h^2m^2p^4$. Cauchy on those pairs and $hp\to\infty$ give $\sum_q d_q^2\ll h^2mp^2$, including the diagonal.

Since $p=L^{-1+o(1)}$, the proposed $t$ tends to infinity and is $o(h)$, also when $s=0$. There are at most $4ts/h$ columns with more than $h/(4t)$ changed cells. Their original hits total at most $O(hmp\sqrt{ts/(hm)})$ by the preceding column bound. Choose the fixed sampling constant small enough relative to $\delta$ and the C4 constants. At least $\delta H_0/2$ untouched hits remain outside these columns. Given that an untouched hit's row was sampled, the chance that another sampled row spoils its column is at most
$$
\frac{t-1}{h-1}\frac{h}{4t}\le\frac14.
$$
Using only survival probability $1/2$ conditionally, and squared normalized hit size at least $1/4$, gives the stated expected energy $\ge\delta t H_0/(16h)$. The expected squared residual is at most $\delta t H_0/(32h)$ because each row is sampled with probability $t/h$, $\|X\|_F^2\le L^2H_0$, and the surviving columns avoid the sparse error.

For each realization project onto the restricted approximant's column space. The captured energy is at least the energy minus the squared residual and at most $\sqrt{\operatorname{rank}(B)\operatorname{tr}((YY^*)^2)}$. Column deletion cannot increase the inner products of nonnegative rows. Sampling the diagonal with probability $t/h$ and the distinct pairs with probability $t(t-1)/(h(h-1))$ gives the stated expected trace bound. Cauchy in expectation therefore yields rank $\gg_{a,c,\delta}t/(1+tp^2)$, which implies the claimed minimum since $tp^2$ is bounded. Without sparse errors use all $h$ rows and retain the factor $1-\varepsilon^2$ for fixed relative Frobenius error $\varepsilon<1$. This gives $\gg_{a,c,\varepsilon}p^{-2}$. Low-rank translations use rank subadditivity with the original error scale.

## 3. Rough-composite restriction

The outside distribution remains $B_q/B$, and $w_{qk}$ still requires $q$ to be the least prime factor of $qk$. For a small prime $\ell\le N^a$ dividing $x=N-qk$, automatically $\ell\nmid N$. The folded coefficient on $e$ coprime to $\ell$ is $\beta_e+\beta_{\ell e}$, with coefficients out of support read as zero. The new modulus is $\ell e\le N^aR^2\le N^{1/2-a}$. Its main density is $Q_\ell/(\ell-1)$ after summing over $e$, by the [folded square](../../C-complete-whole.zh.md) and [harmonic estimate (6)](../../C-complete.zh.md). Indeed $R/\ell$ remains a fixed positive power of $N$ for all sufficiently small $a$. Thus $Q_\ell\ll S\log\ell/L^2$ with a uniform constant.

For the product estimate in joint.md §3, group by the whole modulus before bounding the discrepancy. Each modulus allows at most its divisor count of marked primes. The folded coefficients consequently cost only another fixed divisor power. The unphased prime of $k$ remains available and the largest conductor term is at most $N^{1-a}$ before logarithms. Boundary losses gain at most an $O(L)$ multiplicity. The same divisor majorant in each row has polynomial logarithmic size after normalization since $K_q\gg N^{1/2+a}$. This permits the weighted $L^1$ to $L^2$ upgrade. The main contribution is $\ll L^{-1}\sum_{\ell\le N^a}\log\ell/(\ell-1)\ll a$ using $\sum_k w_{qk}\le B_q$. It is the main contribution that is pointwise bounded here. The error estimate is averaged in $q$.

For squared large factors there are $O(N^{1-a})$ possible $x$ and at most $1/a$ possible prime labels per $x$. The weighted $L^1$ loss is $N^{-a+o(1)}$ and the supremum is $N^{o(1)}$ at fixed $a$. On the remaining support the shorter square of cutoff $N^{a/2}$ is one. Its product estimate retains the original $w_{qk}, B_q$ and gives bounded $L^2$ norm at fixed $a$ after multiplication by $L/S$, since $LQ_{\rm short}/S=O_a(1)$. This pays for the uniform $o_a(1)$ profile error and $O(1/L)$ relative log change. Therefore $\|u(Y)-u(Z_a)\|_2\ll a+o_a(1)$.

The subtraction stays $v(Y)=(C_N-1)h+o_a(1)=3+o_*(1)$ in norm. The diagonal estimate and bounded norms give $J(Y)=\mathbb E_q(u_q(Z_a)-3)^2+o_*(1)$. The mean is $4-1-(1-G)/3+o_*(1)=(8+G)/3+o_*(1)$, so the raw second moment is $J(Y)+7+2G+o_*(1)$ and is at least $64/9-o_*(1)$. This rules out a uniform fixed saving below $64/9$ for that raw moment. The reduction neither replaces the unrestricted centering by $v(Z_a)$ nor proves a centered upper bound below $1/9$ on misses. It takes $N\to\infty$ at fixed $a$ before $a\downarrow0$. It gives no uniform error for an arbitrary varying $a(N)$.

~~~json
{"verdict":"PASS","first_error":null,"critical_errors":[],"gaps":[],"repair_hints":"","covered_scope":"audit-11.json. Untranslated determinant and singular-value bounds, sparse robust rank on the selected C4 matrix, rough-composite reduction of the marked average in the iterated limit.","residual_risk":"Paper review only. No compilation, arbitrary high-rank translation control, signed saving, contradiction or parent closure."}
~~~
