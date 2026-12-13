# Independent audit of the direct arithmetic spectrum

12 December 2026. Reviewer spectral, author nt_scout. I checked audit 28 against the [direct note](c3-direct.md), SHA-256 15ae8d09d073775af75fa01d5573d3730eb791e1254259aa8552f9f8e6bf4f38, and [moving window](c3-moving.md), SHA-256 9a26eb3e26542674c5f9a767b72c4bd4375cabe5aaadf52dcfaca4dd5e668f2c. Both match. Paper review only.

**Verdict.** The direct estimates (1)–(11), the implication from the proposed test (12), the normalization of (13), and the fixed-$K$ implication (14)–(15) pass. At the same fixed $\beta=1.01$, (1) also holds for $B=L/100$. The required inputs are elementary upper sieving, the real window and ordinary transforms of it. No zero-location assumption is required. This conclusion concerns a different observable from the short critical section. Neither (12) nor (14) has been proved for genuine prime data. The absolute-value loss after (13) is a worst-case statement, as explained in §5. Section 6 separately records a quantitative check of the inverse implication.

## 1. Local upper bound uniform over the unbounded range of multiples

Write $X=kN$. For every even $X$, the singular series satisfies $\mathfrak S(X)\asymp X/\varphi(X)$ with absolute constants. In the ratio, at odd primes dividing $X$ the correction is $(1-(p-1)^{-2})^{-1}$, whose full product converges. Thus
\[
 a_k\asymp \frac{\varphi(N)}N\frac{X}{\varphi(X)},\qquad 1\ll a_k\ll k/\varphi(k).
\]
The prefactor in $\mu_k$ is $(\varphi(N)/N)/X$.

Here is an interval check with no lower bound on $|J|$. Let $Z=X^{1/12}$, $\omega(p)=1$ for $p\mid X$ and $2$ otherwise. Let $g(p)=\omega(p)/p$, $h_p=g(p)/(1-g(p))$, using multiplicative extensions on squarefree numbers. Evenness gives $g(p)<1$. On $m\in XJ$ the CRT count for $d\mid m(X-m)$ is $X|J|g(d)+O(\omega(d))$. For the Selberg square supported on squarefree $d\le Z$ the main quadratic form diagonalizes as
\[
 \sum_{d,e}\lambda_d\lambda_e g([d,e])
 =\sum_{l\le Z}^{\rm sf}\frac{1}{h_l}
      \bigg(\sum_{l\mid d}\lambda_d g(d)\bigg)^2.
\]
Set the inner sum equal to $\mu(l)h_l/G$ with $G=\sum_{l\le Z}^{\rm sf}h_l$. Finite inversion gives $\lambda_1=1$, main value $1/G$, and
$|\lambda_d|\le h_d/g(d)=\prod_{p\mid d}(1-g(p))^{-1}\le d$. Therefore the rounding error sums to $O(Z^6)$ because $\omega([d,e])\le de$. Restrict products to primes $p\le Y=Z^{1/C}$ with $C$ large and fixed. Their normalized weights give independent inclusion probabilities $g(p)$. The expected log product is at most $2\sum_{p\le Y}(\log p)/p\ll\log Y$, so at least half the mass lies below $Z$. Since $(1-g(p))^{-1}\ge(1-1/p)^{-2}(1-1/p)^{1_{p\mid X}}$, Mertens gives $G\gg (\varphi(X)/X)\log^2 X$.

At most $2Z$ prime pairs have one coordinate at most $Z$. Higher powers in either coordinate have $O(\sqrt X\log X)$ possibilities. Each weight product is at most $\log^2 X$, and the unit restriction can only reduce the sum. After normalization and adding the model measure this proves
\[
 \lambda_k(J)\ll a_k |J|+ X^{-1/2}\log^3 X.
\]
The last term is decreasing for $X\ge N$ once $N>e^6$. It is $o(B^{-1})$ for both $B=\log L$ and $B=L/100$, uniformly over **all** $k$. This proves (3) even on arbitrarily short intervals.

## 2. Absolute convergence, dilation and the two independent restrictions on $\beta$

Let $v>0$, $r\in(0,1)$, $P_v(r)=W(vr)W(v(1-r))$. The real envelope is
\[
 W(x)\ll\frac{B}{1+B^2(x-1/2)^2},\qquad
 W(x)\ll B^{-1}x^{1.04}\ (0<x\le1/4),\quad
 W(x)\ll B^{-1}x^{-2.04}\ (x\ge1).
\]
For clarity, the inverse transform $g_B$ in the window satisfies $\|g_B\|_\infty\ll B$ from the defining integral. On the line shifted by $0.77$ in the decaying direction, the derivative integral is bounded using $v=e^{-B}\sinh(2t)$, since $\cos(1.54)>0$. Thus $|g_B(y)|\ll e^{-0.77|y|}/|y|$ for $y\ne0$. Squaring, using the exact center $1/2$ and dividing by $M_B(1/2)\asymp B$ gives the envelope. No dependence on a comparison between $B$ and $\log L$ occurs here.

For $v\ge1/4$, the bins $j\le B(vr-1/2)<j+1$, $j\in\mathbb Z$, have length at most $4/B$. Their mass is $O(a_k/B)$ by (3) even when $v$ is very large. Summing against the supremum $O(B/(1+j^2))$ gives $\int W(vr)\,d\lambda_k\ll a_k$ and likewise for $1-r$. In the middle range split according to the argument at least $|v-1|/2$ away from $1/2$. Bound that factor in supremum and the other in mean. For $v>2$, one argument is at least $v/2$. For $v<1/4$, both are small. The resulting bound is
\[
 \int P_v\,d\lambda_k\ll a_k
 \begin{cases}
 B^{-2}v^{2.08}&v<1/4,\\
 B/(1+B^2(v-1)^2)&1/4\le v\le2,\\
 B^{-1}v^{-2.04}&v>2.
 \end{cases}
\]
Integration against $v^\beta$ costs $O(a_k)$, and inserting $|\log v|$ costs $O(a_k\log B/B)$. In the middle range the latter estimate is the integral of $B|v-1|/(1+B^2(v-1)^2)$ up to a constant. In the large tail the power of $v$ is precisely $-1.03$. The logarithmic moment converges as $\beta<1.04$. This justifies differentiation on the real axis and (6). Separately
\[
 \sum k^{-\beta}a_k\ll \sum k^{-\beta} k/\varphi(k)
 =\zeta(\beta)\prod_p(1+p^{-\beta}/(p-1))<\infty
\]
requires $\beta>1$ here. The constants are bounded at the given fixed $\beta$. This argument is not uniform on approach to either endpoint.

The [arithmetic definitions](../ratios/adaptive-budget.md#2-a-one-sided-fourier-norm-using-all-multiples-explicitly) give the exact difference of $A_k(ke^\tau)$ and $A_k(2ke^\tau)$ in the source. In the first term $v\mu_k$ contributes $e^\tau\varphi(N)/N^2$ times the von Mangoldt product. In the second this coefficient doubles. In the model $v\int P_v\,dr=F(v)$. Changing variables $v=jke^\tau$ for $j=1,2$ gives $(jk)^{-z}C_k(u)$ after transformation. Absolute integration over all times is bounded by
\[
 (1+2^{-\beta})\sum k^{-\beta}
          \int_0^\infty v^\beta \int P_v\,d\lambda_k\,dv\ll1 .
\]
This proves the first estimate of (1), including negative time, and justifies (4). The $v>2$ estimate implies locally uniform convergence in $\tau$ of the sum since $\sum a_k k^{-1.04}$ converges. The direct signal is continuous.

## 3. Bandwidth, endpoint powers and $B=L/100$

For the window moments at $s=\sigma+ix$, $0\le\sigma\le2.01$, the spatial integral converges absolutely. The shifted Fourier product for $M_B(s-1/2)$ is bounded in modulus by a constant times
\[
 \int_{\mathbb R}\exp\!\big(-2e^{-B}\cos(\sigma-1/2)\cosh x\cosh t\big)\,dt .
\]
The individual shifts have modulus at most $1.51/2<\pi/4$. At a real coefficient $d$ of $\cosh t$, this integral is $O(e^{-d}/\sqrt d)$ for $d\ge1$ and $O(1+|\log d|)$ for $0<d<1$. At the fixed real moment $M_B(1/2)$, comparison with an interval of length $B$ in the half-integral gives $(B+O(1))/(2\pi)$. As $\cos(1.51)>0$, normalization therefore gives
\[
 |W^*(\sigma+ix)|\ll e^{-c_0 e^{|x|-B}}
\]
uniformly on the required strip. The upper edge $2.01$ exceeds the strip used for the earlier critical test and is justified directly here.

If $r\le1/2$, use Mellin real parts $0$ and $2.01$ for the arguments $vr,v(1-r)$ respectively. Fourier convolution in $\log v$ then gives
\[
 \int_0^\infty v^{\beta+iu}P_v(r)\,dv
 =\frac1{2\pi}\int W^*(ix)W^*(2.01+i(u-x))
       r^{-ix}(1-r)^{-2.01-i(u-x)}\,dx .
\]
The $dv$ contributes one to the sum of the real parts. The positive power cost is at most $2^{2.01}$ and exchanging the roles covers $r>1/2$. Both functions in log coordinates and their transforms are integrable for each $r$. The resulting integral is bounded uniformly in $r$ by reserving half the exponential decay in the factor with larger absolute height and integrating the other over a range of effective size $O(B)$. This yields
\[
 \ll B\exp(-c e^{|u|/2-B}).
\]
With (3) and the convergent series in §2 this proves the second estimate of (1). At zero frequency the radial integral is nonnegative, so the $O(B)$ bound also holds for its absolute integral. Inversion follows from continuity and integrability on both sides.

**Wider window.** The proof of (1) applies unchanged to $B=L/100$. The sole scale comparison in (3) is $B N^{-1/2}L^3=o(1)$, and the log-coordinate estimates above use arbitrary large $B$. The factor $e^{-B}=N^{-1/100}$ enters in the translated height $|x|-B$ and imposes no additional power loss on either bound. This observation does not transfer the critical-section truncation or its GRH-based arithmetic identity to such a window.

On positive time under a miss, the higher multiples and the extra dilation are $O(e^{-(1.04-\beta)\tau})$ by the same estimates. Below $\log2$ the remaining arithmetic row is $O(B^2N^{-1/2}L^3)$ and above it the large-coordinate estimate applies. The rescaled convolution tail for the squared norm is bounded by $C(1+s)^{2\beta-1}(1+s^2)^{-2}$ on $s\ge0$, an integrable function. The constants $2/(3\pi)$ and $1/(5\pi)$ follow from Fourier inversion and half-line Plancherel for the even limiting profile.

## 4. Freezing the coefficients and the sharp budget

Use the real-window part of [the rate calculation](c3-rate.md). In its notation $w_B(s)=W(1/2+s/B)/B$, $w(s)=\pi^{-1}\operatorname{sinc}^2s$, with zero extension for $w_B$. Put $A=B^{1/4}$. The original Fourier cutoff differs from its interval approximation in $L^1$ by $O(1)$. On $|s|\le A$ the sinc argument changes by $O(s^2/B)$, giving $w_B-w=O(B^{-1/2})$. The envelope in §2 gives $O((1+s^2)^{-1})$ globally. Thus $\|w_B-w\|_2^2\ll A/B+A^{-3}$ and the convolution error in supremum is $O(B^{-3/8})$. Both convolutions again have the inverse-square envelope. In $T_B(u)$ use $s=B(v-1)$. For $|u|\le2B$ and $|s|\le A$ the error of the phase linearization is $O(A^2/B)$, while the amplitude factor differs from $1$ by $O(A/B)$. The integrated convolution error is $O(A B^{-3/8})=O(B^{-1/8})$. On the positive tail split at $s=B$, giving $O(A^{-1}+B^{-1})$ from $(1+s/B)^{0.01}/(1+s^2)$. On the negative tail $s\ge-B$ this extra power is at most one. The transformed limit is $(1-|u|/(2B))_+^2$, proving (7).

On a miss, (8) follows from the proper-power mass and the uniform radial bound. For $|u_0|\le 2B-B^{31/32}$ and $\delta=\min(1,2-|u_0|/B)$, the model amplitude is at least $\delta^2/4$, with $\delta^2\ge B^{-1/16}$. Both $B^{-1/8}$ and $BN^{-1/2}L^3$ are little-oh of this minimum. Hence $|C_1(u_0)|\gg\delta^2$.

Freeze each $C_k$ at $u_0$ and leave the two sets of Dirichlet phases unchanged. The derivative estimate from §2 gives uniform error $O(\log B/B)$ on any interval $I$ of length at most one centered at $u_0$. In the closed lower half-plane the frozen series converges uniformly and absolutely. At $u_0-iY$ each nonconstant frequency has an extra factor at most $2^{-Y}$, including the negative second dilation of the first coefficient. Choosing $Y=C(1+\log(1/\delta))$ leaves a center value $\gg\delta^2$. With $M>1$ larger than the common supremum, mapping the disk center there, applying Jensen and taking Fatou limits for the nonnegative log loss gives
\[
 \int_I\log^-|F_{u_0}(u)|\,du
 \ll Y\log(M/|F_{u_0}(u_0-iY)|)\ll (1+\log(1/\delta))^2 .
\]
This uses $Y\ge1$ and Poisson density $\gg 1/Y$ on $I$. The series has continuous real boundary values. No exclusion of real zeros is required.

Let $J(u)=\log^+((1+u^2)/B^\theta)$. Where $|F_{u_0}|\ge B^{-1/2}$ the freezing error is eventually less than half this threshold, and $J-h\le\log 2+\log^- |F_{u_0}|$. Where $|F_{u_0}|<B^{-1/2}$ the upper bound $J\le2\log B+O(1)$ costs at most $5\log^-|F_{u_0}|$. Summing (11) costs $O(B)$, since the endpoint singularity of $(1+\log(1/x))^2$ is integrable and the two possible leftover terms are $O(\log^2 B)$. The omitted strips cost $O(B^{31/32}\log B)=o(B)$. The bounds
\[
 (2-\theta)\log B+2\log(|u|/B)\le J(u)\le (2-\theta)\log B+O(1)
\]
for $0<|u|\le2B$ give the required integral, with the lower error integrable at zero.

For every even $N$, the tail estimate of (1) makes $h$ vanish at $|u|\ge 2B+2\log(C_0\log B)$ for fixed large $C_0$. At this endpoint the exponential contributes $B^{-c C_0}$, enough for the factor $O(B^3)$, and farther out its logarithmic derivative dominates that of $1+u^2$. On the remaining interval $h\le(2-\theta)\log B+O(1)$ by the first bound of (1). This proves the two upper bounds in (2) and, using the integral lower bound on misses, the claimed lower measure $4B-O_\theta(B/\log B)$. Fixed $\theta<2$ is needed for the last division. On the subset in (12), $h$ at $\theta=0$ is at most $(2-1/4)\log B+O(1)$, so (12) would give a fixed leading deficit.

## 5. Character formula and the meaning of absolute-value loss

At $\sigma=(1+\beta)/2=1.005$, $\sum_n \Lambda(n)n^{-\sigma}<\infty$ and both window transforms have integrable decay. For each $N$ all character, integer and height exchanges in (13) are justified absolutely. The two Mellin powers introduce $N^{s+t}$ and the original arithmetic coefficient includes $N^{-2}$. Since $s+t=1+z$ the resulting coefficient is $N^{z-1}$. Orthogonality gives $\varphi(N)$ on precisely the unit pairs with $N\mid m+n$. One factor $1/(2\pi)$ comes from Mellin convolution and the other from the definition of $f_{\rm dir}$. The principal character is present. This checks (13).

Taking absolute values before summing the characters gives a crude upper cost $O(N^\beta B)$ for the arithmetic part, using the bounded absolute Dirichlet series and $\varphi(N)\le N$. It can reach that order at $u=0$ along $N=2^j$. Indeed the integrand summed in absolute values then involves $|W^*(\sigma+ix)|^2\sum_\chi|Y_\chi(\sigma+ix)|^2$. By orthogonality the character sum contains the nonnegative contribution
\[
 \varphi(N)\left|\sum_{n\equiv3\bmod N}\Lambda(n)n^{-\sigma-ix}\right|^2\gg N,
\]
since the term $3$ has fixed modulus and the rest is $O_\sigma(N^{-\sigma}\log N)$. Also $\int |W^*(\sigma+ix)|^2dx\asymp B$ by Plancherel and the nonzero central profile. Accordingly the loss described in the note should be read as a worst-case cost. There is no such lower bound at every frequency, as the tails already show.

## 6. The inverse implication and an independent quantitative check

Fix $\epsilon>0$, $0\le\theta<2$ and $K\in\mathbb N$. The hypothesis (14) is imposed at the very same sufficiently large even $N$ used in the conclusion. If $\epsilon>8-4\theta$ it cannot hold. Otherwise $\int_{-2B}^{2B}(J-h)_+\ge(\epsilon/2)B\log B$ eventually. Since $(J-h)_+\le3\log B$, removing two endpoint strips of length $\eta B$ and ignoring differences below $c_\epsilon\log B$ costs at most $(6\eta+4c_\epsilon)B\log B$. For example take $\eta=\epsilon/48$, $c_\epsilon=\epsilon/32$. A set of measure $\gg_\epsilon B$ remains. On this set the positive difference forces $J>0$, and $h\ge\log((1+u^2)|f_{\rm dir}|/B^\theta)$ at nonzeros, so $|f_{\rm dir}|\le B^{-c_\epsilon}$. A unit interval centered at some $|u_0|\le(2-\eta/2)B$ then contains a subset of measure $\gg_\epsilon1$ with this bound. It is the same interval for all $k$.

Write $b_j=j^{-\beta-iu_0}C_j(u_0)$ and $D_N(w)=\sum_{j\ge1}b_j j^{-iw}$. By (6), $|b_j|\ll j^{-\beta}j/\varphi(j)$ with an absolutely summable majorant independent of $N$. On a subset $G\subset[-1/2,1/2]$ of measure $\gg_\epsilon1$, freezing and division by $1-2^{-\beta-i(u_0+w)}$ give $|D_N(w)|\le B^{-c_\epsilon/2}$ eventually. The multiplier modulus is at least $1-2^{-\beta}$.

The compactness argument of the source passes. In fact the coefficient majorant permits analytic continuation of **the frozen series** to $\Im w<\beta-1$ by normal convergence. A coordinatewise convergent subsequence converges uniformly on each smaller closed half-plane. Its limiting analytic function must vanish on a positive-measure subset of $[-1/2,1/2]$, since for each $\delta>0$ the limiting sublevel set at height $\delta$ has measure at least the uniform lower bound for $|G|$. Decreasing $\delta$ to zero and using continuity of measure on a finite interval proves the assertion even for moving subsets. Isolated zeros then force the zero function. A least nonzero coefficient would contradict this by evaluation at $-iY$ as $Y\to\infty$. Thus $C_k(u_0)=o(1)$ simultaneously for $k\le K$ fixed. This uses no uniformity in an arbitrary growing $K$.

**Separate quantitative derivation by this reviewer.** It also gives a direct way to check the fixed-$K$ step. For $R\ge1$ and $|x|\le R$, Poisson comparison for the bounded frozen series at $x-i$ gives
\[
 |D_N(x-i)|\le M_0\exp\left(-c'_\epsilon\frac{\log B}{1+R^2}\right).
\]
Indeed the Poisson mass of $G$ there is at least $c_\epsilon'/(1+R^2)$ up to adjustment of constants. Apply the nonnegative logarithmic loss inequality used in §4 with $M_0>1$ a uniform bound. A zero at the evaluation point satisfies this estimate automatically.

Take a fixed nonnegative smooth function $\psi$ supported in $[-1,1]$ with integral one. Integrate $D_N(x-i)e^{ix\log k}$ against $\psi(x/R)\,dx/R$. The diagonal term is $b_k/k$. Every other term carries $\widehat\psi(R\log(j/k))$, and $|\log(j/k)|\ge1/(2k)$ for distinct positive integers. By repeated integration by parts and $\sum_j |b_j|/j\ll1$, the total off-diagonal contribution is $O_A((k/R)^A)$ for every fixed positive integer $A$. Consequently
\[
 |C_k(u_0)|\ll_A k^{\beta+1}
 \left[\exp\left(-c'_\epsilon\frac{\log B}{1+R^2}\right)
             +(k/R)^A\right].
\]
For $0<\gamma<\rho<1/2$, set $R=(\log B)^\rho$ and take $A(\rho-\gamma)>\gamma(\beta+1)$. This gives $o(1)$ uniformly for $1\le k\le(\log B)^\gamma$. This stronger range is an additional paper deduction, separate from the frozen fixed-$K$ claim and pending its own independent review.

**Converting to prime pairs.** For the fixed-$K$ result, (7) gives $|T_B(u_0)|\gg_\epsilon1$, so
\[
 \int\!\!\int_0^\infty v^\beta P_v(r)\,dv\,d\mu_k(r)
 \ge |C_k(u_0)+a_kT_B(u_0)|\gg_\epsilon a_k .
\]
On $|r-1/2|>C/B$ and $1/4\le v\le2$, the larger of the two distances from $1/2$ is at least both $v|r-1/2|$ and $|v-1|/2$. Splitting by which distance is larger, then using the other factor's integrated bound from §2, gives $O(a_k B/(1+C^2+B^2(v-1)^2))$ before radial integration. Including the tails gives a total $O(a_k/C+a_k/B)$. For large enough fixed $C$ this leaves $\gg_\epsilon a_k$ in the central strip. Its $\mu_k$ mass is therefore $\gg_\epsilon a_k/B$ by the uniform $O(B)$ radial bound. Higher powers cost $O(X^{-1/2}\log^3 X)=o(B^{-1})$ uniformly. Dividing by the two possible logarithms gives at least a constant times
\[
 \frac{a_k kN^2}{B\varphi(N)\log^2 X}
 \asymp \frac{X^2}{B\varphi(X)\log^2 X}
\]
ordered prime pairs in the stated strip. Discarding the unit restriction only increases this count. These final estimates are uniform in $k$ and also work in the separate quantitative range above.

The source conclusion therefore covers all $1\le k\le K$ simultaneously for any fixed $K$, with $N$ sufficiently large in terms of the fixed parameters and satisfying (14). It supplies no converse from one pair to (14), no assertion for all multiples of a fixed $N$, and no proof of a budget deficit for the actual primes.
