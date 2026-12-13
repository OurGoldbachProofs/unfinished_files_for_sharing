# Independent audit of source 12 on the fixed-even row

12 December 2026. Reviewer spectral, author /root. The reviewed [note](12.md) has SHA-256 a82744734afa1fda3a476b13fd7e05c5af57b97358c3a7ebb223b13e708035ff as specified by audit 15. I used the checkout at openai/math revision 0a7d702ba75db81ba09de7600adeefcd637588c1. Its [TeX source](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex) has SHA-256 5a4a5dfd346daa14c0d8e154678375e19b133307decfac0baf82d97329f8e307. The Lean links were read as static source pointers only. This review covers the stated transfers. It grants no verification of the ERH manuscript as a whole.

**Verdict.** The algebraic tests, marginal asymptotic and numerical values pass. The mirror gain has a limit qualifier, and the signed numerical comparison depends on unproved two-variable predictions. None of the four tests yields a positive lower bound for the actual prime convolution at every large even integer.

## 1. Split and reflection hypotheses

TeX lines 7590–7606 give the exact equality in the chosen ring, log width at most $h+g+O(1)$ per part, and the increment bound with $\operatorname{rad}(B)$ on the asymmetric second term. Constants may depend on the fixed lattice and basis. Lines 7666–7681 additionally require $b\ge2$, nonempty interiors, an antipodal pair of cuts, $D_0\ge1$ and $0<\epsilon\le1$. The fan width and total increment in the note agree. Rounding a bounded coefficient $a$ to $N^{-3}\operatorname{round}(N^3a)$ costs at most $N^{-3}/2$. Hence $O(N)$ such errors cost $O(N^{-2})$ in absolute sum and against any bit, and the rounded integer has log size at most $3\log N+O(1)$. The small increment does not imply small individual analytic errors. In the split construction with $U=A=B=\{0\}$, a zero signal can give the opposite labels $t,-t$ for all $t$ in the free box, while both increment terms vanish. A trivial individual size bound from width still exists.

Lines 7848–7889 require the diagonal of all $q^n$ vectors with the independent diagonal of all $n!$ permutations. For fixed $T\ge1$ and the specified half-plane, support and horizontal-span hypotheses, the bound is
\[
 \lim_{n\to\infty}
 \frac{J(Y,\pi,\pi Y)-W(K_1)n\log q-W(S)\log(n!)}{n\log q}
 \ \ge\ \tfrac12\left(\sqrt2-\frac{T+1}{\sqrt{T^2+1}}\right).
\]
Thus the gain in the note should be read in the limit. At finite large $n$ this argument allows a strict slack as stated at TeX lines 8622–8624. A fixed reflection has one choice, and even all cyclic shifts have only $n$. They do not furnish this diagonal. Lines 8637–8652 distinguish the residue-preserving power from the subsequent filtering under regular data. Congruence alone permits real representatives arbitrarily far apart. The static pointers to Fan/Theorem line 10 and Mirror/Bound line 105 give the corresponding named routes. The latter uses an eventual estimate.

## 2. Ordered factors

Lines 10103–10177 give the finite squarefree algebra, signed displacement and the unique decreasing factorization. Lines 10186–10231 define $W_B$ as the inverse-window coefficient and allow the path expression to depend on the chosen slot and side. In the example every $M_{i,B}$ is a polynomial in the same truncated shift. Thus the product over $B$ of the proposed factors may be reordered by slots. For each slot it reduces to $1+\lambda_i\sum_B M_{i,B}$ by $\lambda_i^2=0$. Positive-degree blocks of each factor have slopes that are means of members of its interval, so uniqueness applies. Inversion changes each sign, in particular giving a positive sign on the two-slot coefficient. Since $S^qS^p e_0=e_{p+q}$ up to the cutoff and zero above it, the $e_N$ coefficient counts exactly the ordered pairs, including the midpoint if prime. The result is $G_I$. The commuting displacement pieces are essential to this direct proof. The static source references at Clock/Window/Slope line 220 and Cancellation lines 140–152 concern the two-sided factorization and the insertion formulas.

## 3. Bit identity, perturbations and classifier test

Lines 10233–10313 use $S=WE$ and $M^2=M$. For central $Y$, summing the binomial recurrence gives
\[
 \sum_n a_n S_n=P_m(M)+\sum_{i>0}W_i [Y^i]P_m(M+Y).
\]
As $P_m(1+Y)=1-P_m(-Y)$, the negative of the positive-order coefficient is $-a_i I+(1+(-1)^i)a_i M$. This vanishes for $1\le i<m$. With $m=2$ the surviving terms are exactly $W_2(6M-3I)+2W_3$, in that order. Clock/Window/Template line 61 uses idempotence explicitly. The shift polynomial of §2 need not be idempotent. The scalar construction in §3 works with the actual prime bit instead.

For $X=0$, $P_2(z)\le3z^2$ on $[0,1]$. For $X=1$ apply the same bound to $1-z$. The decomposition $TT'-XX'=(T-X)T'+X(T'-X')$ and reflection invariance give the factor 6. If $1\ge z\ge X$, then $T\ge X$. Expanding $(T-X)(T'-X')$ and interchanging $n,N-n$ gives (1) with a nonnegative remainder. The stronger sufficient test needs a mixed and a double sum on this very reflection. No product of separate marginals appears in the identity.

Writing $r=2m-1$, the wrong tail at parameter $1/4$ is at most $(3/2)^r/3^m\le(\sqrt3/2)^r$. The good sites contribute $O(N(\log N)^{-16\log(2/\sqrt3)})$, with exponent $2.3014565\ldots$. The exceptional sites contribute their cardinality. This proves the asserted little-oh under the stated assumption. In a matrix algebra,
\[
 DP_2(M)[H]=3(MH+HM)-2(M^2H+MHM+HM^2)
 =MH(I-M)+(I-M)HM .
\]
The proposed upper off-diagonal perturbation remains a projection algebraically and is unchanged by $P_2$.

For the classifier example take both $p$ and $q$ prime. The interval for $q$ is $[N/(4p),3N/(4p)]$ and its lower endpoint tends uniformly to infinity faster than $N^{0.64}$. Thus $q>p$ and the PNT gives $\gg N/(p\log N)$ choices. The reciprocal sum over $p$ tends to $\log(0.35/0.30)>0$. Both populations consist of numbers with every tested bit zero. The minimum of $A(1-t)^2+Bt^2$ is $AB/(A+B)\gg N/\log N$. This rules out the stated small global squared error and leaves the conditional remainder in (1) undetermined.

## 4. Marginal calculation and numerical scale

For fixed $1/4\le\theta\le1/3$ four prime factors each $>N^\theta$ cannot have product in $I$. Repeated prime factors cost $O(N\sum_{n>N^\theta}n^{-2})=O(N^{1-\theta})$. Use units $|I|/\log N$ and count the largest prime last. The single-prime contribution tends to 1. For two factors, the smaller prime contributes measure $du/u$ on the log scale and the larger one gives $1/(1-u)$. The resulting integral is $\log((1-\theta)/\theta)$. For three sorted factors the analogous integral is
\[
 \int_\theta^{1/3}\frac{du}{u}\int_u^{(1-u)/2}
       \frac{dv}{v(1-u-v)}
 =\int_\theta^{1/3} \frac{\log((1-2u)/u)}{u(1-u)}\,du .
\]
The largest prime lies between $N/(4p_1\cdots p_s)$ and $3N/(4p_1\cdots p_s)$ for $s=1,2$. Outside a fixed strip of log width $\eta$ about equality of the largest two factors, sorting does not change the PNT main term for large $N$. In the strip, upper count by the same full interval. Reciprocal prime mass on a strip of width $O(\eta)$ is $O(\eta)+o(1)$ uniformly as all exponents are at least $1/4$ and the last exponent is bounded below. For the two-dimensional strip this estimate applies to the inner integral for each fixed first prime. Let $\eta$ go to zero after $N\to\infty$. No contribution from reordering or a factorial survives.

For numerical reproduction set $a=1/3-\theta$, $f(u)=\log((1-2u)/u)/(u(1-u))$, and use
\[
 C_J(\theta)=1+\log((1-\theta)/\theta)
    +\frac aJ\sum_{j=0}^{J-1} f\big(\theta+(j+1/2)a/J\big).
\]
With $J=8192$, double-precision compensated summation and 42 bisections on $[1/4,1/3]$ give $2.2458329655755$ at $1/4$ and $0.28043830989125$ for the crossing. A separate 32-digit adaptive quadrature and root calculation give $2.24583296562735$ and $0.28043830989235$. As a scale check, on this interval $|f''|\le800$ by differentiating the two factors $\log((1-2u)/u)$ and $1/u+1/(1-u)$. The midpoint discretization error is at most $800(1/12)^3/(24J^2)<3\cdot10^{-10}$. Also $C'=-(1+\log((1-2\theta)/\theta))/(\theta(1-\theta))<0$, giving a unique crossing.

Only the marginal uses the PNT. **Under the proposed calibration** the difference $2C-C^2$ at $1/4$ is about $-0.55210$. Beating that loss with a positive constant margin would require more than $0.55210$ units of simultaneous double error under the same calibration. These numbers supply no fixed-$N$ estimates for $XT'$, $TT'$ or $EE'$. A cross term on distinct slopes of a common prime has different variables from the simultaneous two-composite reflection here.
