RIGOROUS_PARTIAL_RESULT

# Independent audit of the distinct-slope covariance

12 December 2026. Reviewer model_review. Author slopes. The SHA-256 of [joint.md](slopes/joint.md) is 07580537CB583865AA6E367A2BA854DABA03911683237E6D1F485C24F78544BD, matching audit-04.json. Paper review only.

**PASS for (1)–(12) with their stated quantifiers.** For the same fixed even $N$, (7) controls a sum of absolute errors over **all** the specified primes $q$. Only (8) is uniform row by row among these two estimates. The covariance in a central miss lies between $1/9-o_*(1)$ and $11/3+o_*(1)$. The missing upper bound remains unproved. The local product calculation concerns the prime form. The surrogate separation concerns the specified random surrogate. Section 5 below records a separate reviewer reduction.

## 1. Normalization and completeness

Use the notation of the paper. Multiplying $1+b_N(p)/p$ gives $1/S$, including $1/2$ at 2. The absolute half-power sum pays both the tail and rounding at $O(\sqrt{K_q}N^{o(1)})$. The largest prime of $k$ on the marked support has size $\asymp K_q/d>N^a$ up to constants after fixing the remaining product $d$. Its count is $O_a(K_q/(dL))$, with $\sum_d1/d=O_a(1)$ by bounded factor count and the prime harmonic sum. This proves (3) and $A_q/V_q\ll_a S/L$.

In the [Selberg diagonalization](../../C-complete.zh.md), $g(p)=1/(p-1)$ and $h(p)=1/(p-2)$. The optimal diagonal coordinates are $\mu(d)h(d)Q$, giving $Q=1/H_N(R)$. Folding at $p\nmid N$ adds the coordinate at $pd$ times $(1-g(p))/g(p)$ to that at $d$ for $p\nmid d$. Hence only $R/p<d\le R$ survives and
$$
Q_p=Q^2\!\!\sum_{\substack{R/p<d\le R\\ (d,pN)=1}} h(d)\le Q.
$$
For $p\le N^a$ the [harmonic asymptotic (6)](../../C-complete.zh.md) gives $Q_p\ll S\log p/L^2$ uniformly for all sufficiently small $a$. Take $2a<1/12$ in the [complete-complement bounds](../../C-complete-whole.zh.md). Even $N^{2a}R^2=\sqrt N/L^{2B_0}$ is permitted with sufficiently large fixed $B_0$. The smaller actual cutoff $N^a$ costs $O(a)T+o_a(T)$ after summing $Q_p/(p-1)$. Repeated large factors cost $N^{1-a+o(1)}$. The missing upper strip $N^{1/2-a}<q\le\sqrt N$ has only two factors, $U=1$ and harmonic prime mass $O(a)+o(1)$. The two-root upper sieve has $\log(N/q)\gg L$ there. On the general marked support its use with last factor $r$ instead requires only $\log(N/d)\gg_a L$ for the other-factor product $d$. This gives raw mass $O_a(T)$ and justifies the uniform profile replacement. For divisors with $R/d$ close to 1 one uses monotonicity at $N^\eta$, then lets $\eta\downarrow0$.

Every surviving $n$ has one least prime, so the composite masses are $1/\rho-1+O(a)+o_a(1)$ and $1/\rho-G+O(a)+o_a(1)$ in units of $T$. Here $G=O(1)$ follows before replacing the prime log by $L$, by nonnegativity and $\log x\ge L-O(1)$. The regularization adds $O_a(T/L)$. In (5), any omitted prime $x\mid N$ must divide $k<x$, impossible for large $N$. Moduli $q\le N^{1/2-a}$ are covered by [maximal BV, Theorem 1.3](https://scholar.harvard.edu/files/pspark/files/bv.pdf#page=3). The main-term shifts sum to $O(N^{1-a})$ and the $V_q$ remainders to $O(N^{3/4-a/2+o(1)})$. Thus centering subtracts $\sum A_q$ up to $o_a(T)$, giving (6).

## 2. The prime held in common

For (7) take one phase $\epsilon_q$ on each *whole* row error before expanding $\beta_e$. These phases can be chosen simultaneously. The marked $qk$ always has at least two prime factors. On an ordered complete box reserve a prime $r$ of $k$, even when $k=r$. Place $\epsilon_q$ on the product $z$ of all remaining factors. Their decreasing or increasing order identifies them uniquely, so $|\alpha_z|\le1$. No cancellation in the phases is assumed. Endpoint collars contain $O_a(NL^{1-F}+N^{1-a}L^{O(1)})$ integers using the paper's neighboring-prime count. Their $U$ mass is bounded by Cauchy with $\sum\tau^8\ll NL^{O(1)}$. One chooses $F$ for this and the Lipschitz error, then increases the saving on each box to pay their number.

The principal correction summed over $e$ costs at most $O(NL\sum_{p\ge N^a} p^{-2})$ since $\sum_{p\mid e,\ e\le N}1/\varphi(e)\ll L/(p-1)$ for fixed $p$. For $e=tu$ and primitive conductor $t>1$, the remaining coprimality to $u$ separates on the two sides. At $t\le L^{D_1}$ [Siegel–Walfisz, Theorems 1.1–1.2](https://scholar.harvard.edu/files/pspark/files/bv.pdf#page=2) applies to the unphased prime $r$. Partial summation and deleting primes dividing $Nu$ preserve arbitrary log saving. At fixed $u$ and $t\asymp T_1$ the primitive large sieve and Cauchy cost, up to log powers,
$$
\frac1{\varphi(u)}
\left(N/T_1+N/\sqrt{X_1}+N/\sqrt{X_2}+T_1\sqrt N\right).
$$
The two lengths are at least a constant times $N^a$, and $T_1\le N^{1/2-2a}$. Thus all but the first term save a fixed power. Choose $D_1$ for the first and use $\sum1/\varphi(u)\ll L$. Finally $|\Delta_e|\ll N/\varphi(e)$ by uniqueness, so Cauchy and $\sum \tau(e)^8/\varphi(e)\ll L^{O(1)}$ restore $\beta_e$. This justifies every required $q$ without assuming a pointwise BV theorem.

For (8), CRT gives error $R^2N^{o(1)}\ll K_q N^{-3a+o(1)}$ and terms with $q\mid e$ cost $O(L^{O(1)}/q)$ in the coefficient. Changing the inclusion probability $1/(p-1)$ to $1/p$ multiplies the absent density by $(p-1)^2/(p(p-2))$ and the present density by this same factor times $1-g(p)$. The outside product times $\varphi(N)/N$ is $(1+O(1/R))/S$. Inside, the loss is bounded by $\sum g(p)^2Q_p=o_a(Q)$ by fixing a finite initial segment and using $Q_p\le Q$ on the tail. The $1/S$ here is essential.

## 3. Centering, diagonal and local product

Under $B_q/B$, $\mathbb E(1-h_q)^2\le\sum K_q/(BL^2)=O_a(1/L)$. Equation (7) gives $O_{a,E}(L^{2-E})$ in weighted $L^1$ for the initial $L$ weight. The elementary divisor bound in line 172 and $B_q\ge K_q/L^2$ supply a polynomial log supremum. This gives the first $L^2$ limit in (9). The other two follow by uniform (8) and the same upgrade of (5). The log replacement costs $O_a(1/L)$ in norm by positivity. Since $U=1$ at prime arguments, $D_0=X+Y$. Each removed diagonal is $\ll_a B^{-1}\sum_q(K_q/B_q)N^{o(1)}=o_a(1)$, also for the mixed form. Thus $z(Y)=-z(X)+o_a(1)$ in norm, and the lower bound is the squared mean. For $r=u(X)$ one has $0\le r\le u(D_0)$, hence $\mathbb E r^2\le C_N\mathbb E r+o_a(1)$. Substitution of $\mathbb E r=1+m_N+o_a(1)$ gives $C_N-1+(C_N-2)m_N+o_a(1)$, as claimed.

At $p\mid N$ the three forms share the sole root 0. For $p\nmid N$ the local ratio to $S^2D(k)D(j)$ is 1 when either slope is a nonunit, $(p-1)/(p-2)$ for equal units, and $1-1/(p-2)^2$ for unequal units modulo $p$. This includes the zero at 3. Subtracting 1 gives exactly the nonprincipal character sum divided by $(p-2)^2$. Squarefree products force primitivity. Truncate at $L^{40}$ **before** adding the diagonal. The constant term vanishes by $q$-wise centering. For each remaining character the unrestricted part costs $O(d\sqrt{K_q}N^{o(1)})$ by periods. In the marked part the last prime ranges over an interval with bounded variation weight, so Siegel–Walfisz applies uniformly. The total tail costs $O_a(L^3(\log L)^2L^{-20})$ by summing the divisor expansion over positive $|k-j|$. This verifies (11), with no prime asymptotic inferred. The open-half Bessel calculation adds no restriction since the least-factor convention gives disjoint supports and $R_k\le M_k$.

## 4. Model separation

The single-scale [endpoint model](../endpoint-test.md) has $q<H_{\rm endpoint}$ throughout. Its divisor estimates cover the folded moduli $p e\le N^{1/2-a}$ and its prime-row tests cover the product of all other factors, in $[N^a,N^{1-a}]$. The prime-complement layer vanishes, giving $\mathbb E_q z(X_A)=1/3+o_*(1)$. For $X_A^\#$ the orbit mean has the extra ratio $b_x/\log x\ll(\log L)^2/L$. The simultaneous fluctuation divided by $B_q$ is $O(L^2 K_q^{-1/4})=o_a(1)$. This proves (12) since $Y_A=D_0-X_A^\#$. Replacing $X_A^\#$ by $X_A$ in that subtraction would invalidate it. For the final informal support remark the exact sufficient condition is no prime divisor **at most** $R$, including the cutoff if integral. This convention has no effect on (12).

The same argument extends to the [rough models](model/global.md) **if the selection is augmented** by these row tests at construction, for fixed $a$ or a countable sequence tending to zero by diagonalization. The marginal ratio is then $O(\ell^{-\nu})$ with $\ell=\log L$, and every marked factor exceeds $z$. This does not assert the added tests for an arbitrary previously selected realization.

## 5. Reviewer reduction to rough composites on both sides

Let $\Psi(x)$ denote the squared profile of line 35 on the prime factors of squarefree $x$, with no requirement tying their least member to $q$. Define
$$
Z_a(x)=\frac{L}{S}\Psi(x)\,
1_{\{x\ {\rm squarefree\ composite},\ P^-(x)>N^a\}}.
$$
Then
$$
J(Y)=\mathbb E_q\big(u_q(Z_a)-3\big)^2+o_*(1).
$$
The following argument is separate from the frozen paper.

* The small-factor loss in $u(Y)$ is bounded by applying $u$ to $(L/S)U(x)\sum_{p\le N^a,\ p\mid x}1$. All $x$ in the sums are units modulo $N$. For each $p$ fold $U$ as in §1. The new moduli are $pe\le N^{1/2-a}$, $p\nmid e$. The proof of (7) still works because the last large-sieve term is at most $N^{1-a}$ before log factors. Each modulus has at most $\tau(pe)$ possible marked primes, the folded coefficients have fixed divisor-power bounds and boundary weights increase by at most $O(L)$. Thus with arbitrary weighted $L^1$ log saving the majorant is
$$
\frac{L}{S B_q}\sum_k w_{qk}\sum_{\substack{p\le N^a\\p\nmid N}}\frac{Q_p}{p-1}
\ll a
$$
uniformly in its main term, since $\sum_k w_{qk}\le B_q$. The same polynomial supremum upgrade controls the error in $L^2$. The loss is $O(a)+o_a(1)$ in norm.
* Numbers divisible by a square $p^2$, $p>N^a$, are $O(N^{1-a})$ in count. Each has at most $1/a$ incidences since $q\mid N-x$. Hence their weighted $L^1$ cost is $N^{-a+o(1)}$ and the crude row supremum is $N^{o(1)}$, proving negligible $L^2$ cost. On the surviving rough set $U(x)=\Psi(x)+o_a(1)$ uniformly. To bound the unweighted mass, use the Selberg square of shorter cutoff $N^{a/2}$ on $x$ only, keeping $w,B_q$ unchanged. It equals 1 on this set. Equation (7) and its norm upgrade apply with the shorter modulus range and $LQ_{\rm short}/S=O_a(1)$. Thus replacing the profile and $\log x$ costs $o_a(1)$ in $u$ norm.
* By (9), $v(Y)=(C_N-1)h+o_a(1)=3+o_*(1)$ in norm. The diagonal is negligible by (10), yielding the formula. Also $\mathbb E_q u_q(Z_a)=(8+G)/3+o_*(1)$. The uncentered second moment is therefore $J(Y)+7+2G+o_*(1)$. Its lower bound $64/9-o_*(1)$ holds for every even $N$ by Cauchy, so dropping the centering and seeking a universal upper bound below $64/9$ cannot succeed. The still-needed input is an upper bound with a strict margin for the centered quantity.

~~~json
{"verdict":"PASS","first_error":null,"critical_errors":[],"gaps":[],"repair_hints":"","covered_scope":"Frozen joint.md equations (1) to (12), paper proof, all stipulated common primes in their stated averages","residual_risk":"No kernel or priority audit. No strict covariance upper bound. The rough-model extension and Section 5 are reviewer deductions awaiting separate review."}
~~~
