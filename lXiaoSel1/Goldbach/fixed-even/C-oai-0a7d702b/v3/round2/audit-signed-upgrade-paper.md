# Independent paper review of the two-radius signed witnesses

12 December 2026. Astra (lean_check), non-author, second assignment in audit 38. All five input hashes matched. The reviewed [signed upgrade](signed-upgrade.md) has SHA-256 4575c2802eb2929e6943227ae79139ce1788ed67f2048c2d742ea3c07784ce31. I checked the analytic reduction, the three rational price sums and the arithmetic consequences of the recorded lower sums in exact.json. Rebuilding the cell enumeration and verifying its implementation are separate assignments.

**Verdict with one scope qualification.** The new weights give the three indicated box alternatives and the two separate shared-prime improvements, subject to the independent lower-sum verification. A low prime-pair count on a single short $I$ yields the slope test normalized by its length $H$. To use $N$ in place of $H$ one needs a miss at $N$ or a suitable low count on the full range or on a separately specified broad interval. This qualification is explicit in [the full-complement review §4](../../../C-whole-review.zh.md) and [the split review §5](../../../C-split-review.zh.md). Read the reference to the full-length conclusion in §§1,5 of the upgrade with that hypothesis. The calculation makes no exclusion of all misses.

## 1. The two radii and the price per mark

Write $S=\mathfrak S_N$, $A=1/\rho$, $g(p)=1/(p-1)$ and $h(p)=1/(p-2)$ for primes outside $N$. Both Selberg sums in a segment use the same base $N$. Put $U=U_{d_i}$ and $U'=U_{d_i/2}$, using the same log denominator in each radius. The diagonal variables of the [flat sum](../../../C-complete.zh.md) for a radius $R$ are
\[
 y_l(R)=\mu(l)h(l)1_{l\le R}/H_N(R)
\]
on the squarefree lattice coprime to $N$. For the Bernoulli divisor law with inclusion probabilities $g(p)$, polarization gives
\[
 {\bf E}[\omega_{d_i}\omega_{d_i/2}]
 =\sum_l y_l(U)y_l(U')/h(l)
 =\frac{H_N(U')}{H_N(U)H_N(U')}=\frac1{H_N(U)}.
\]
Thus, writing $\kappa=\kappa_i$, the coefficient of $1/H_N(U)$ in the square is $(1-\kappa)^2+2\kappa(1-\kappa)=1-\kappa^2$, and the other coefficient is $\kappa^2$. The Euler estimate at the two radii gives $(1+\kappa^2)S/(d_iL)+o(S/L)$. The radii are nested, so treating the unsquared sums as independent would give the wrong cross term.

For small fixed $\alpha$ one has $d_i\le .1645<.170$ and $d_i/2\ge .0625-\alpha/4>.06$. Each marker $q$ is absent from both divisor expansions of its term. This gives $V_i(x/q)=V_i(x)$ even before the squarefree deletion. The factor $g(q)$ for the indicator $q\mid x$ is independent of $V_i$ in the one-coordinate model. Primes dividing $N$ are absent on the unit support and their omitted harmonic mass is $O(LN^{-.170})$. The harmonic sum on the segment gives $\log(b_i/a_i)+o(1)$. This proves the price $t_\alpha$ with each $\gamma_i$ included once. In using [signed moment](signed-moment.md), its old term $\gamma v$ must be replaced by the entire new marked shape.

Every marked modulus is at most $N^{b_i+2d_i}/L^{2B_0}=N^{1/2-\alpha}/L^{2B_0}$. The nonmarked square has the same bound. The linear combinations, their LCM expansion and the possible choices of a marker at a given modulus cost only fixed divisor powers. Thus [full complement (3)–(5)](../../../C-complete-whole.zh.md) applies by maximal BV and the integer model, uniformly for the given $H\ge N/(4L^{A_0})$. The wider log savings may be fixed in terms of $A_0$. No product of two prime distributions is needed.

## 2. CRT, small primes and true-prime subtraction

Take a common cutoff covering all radii and all markers, for example $N^{1/4}$. For every prime $\ell$ under it outside $N$, the two-coordinate integer law assigns probabilities $(\ell-2)/\ell,1/\ell,1/\ell,0$ to the four indicator pairs $00,10,01,11$. Relative to independent Bernoulli samples with probability $g(\ell)$, the first three have common ratio $(\ell-1)^2/(\ell(\ell-2))$. The product of the ratios times $\varphi(N)/N$ is $(1+o(1))/S$ by the convergent product outside the cutoff. The remaining condition on the two random samples is absence of a common prime. The summed CRT rounding error after imposing units is $O(N^{1-2\alpha+o(1)})$ since each pair of moduli costs at most $\tau(N)$.

For one ordinary square at radius $R$, conditioning on $\ell$ gives the relative expectation
\[
 H_N(R)^{-1}\sum_{R/\ell<l\le R,\ (l,\ell N)=1}^{\rm sf} h(l)\le1.
\]
This is $O(\log\ell/L)$ for fixed $\ell$ in the main square, uniformly when $\ell\nmid N$. For each marked summand and $\ell\ne q$, convexity bounds its conditioned square by the corresponding combination of the two ordinary conditioned squares. The original unconditioned combination has size comparable to the mean of $V_i$, with an absolute factor because the radii exponents differ by a factor two. Hence the total relative loss from a common $\ell\ne q$ is $o(1)$ uniformly in the choice of mark. Sum $O(g(\ell)^2)$ in the tail and use the fixed-prime saving on the main side in the finite initial segment. A common $\ell=q$ costs at most $g(q)$ in relative terms after conditioning on the mark in the first sample. This also covers marks above the main radius. The two full normalized integer totals are therefore $A^2+o(1)$ and $At_\alpha+o(1)$, as in [the two-sided derivation](../../../C-complete-dual.zh.md).

When imposing a small prime $\ell\le N^\alpha$ on the marked side, $\ell\ne q$. Each radius divided by $\ell$ still has exponent bounded away from zero. The folded conditional expectation is $O(S\log\ell/L^2)$ with uniform constant. The factor $\sum_i\gamma_i\sum_{q\text{ in }i}g(q)$ is bounded. Summing with $g(\ell)$ costs $O(\alpha)+o(1)$ after normalization. For the one-sided distribution the new modulus is at most $\sqrt N/L^{2B_0}$, and the summed two-sided CRT rounding now costs at most $N^{1-\alpha+o(1)}$. On the other side the same fold is available. The positive majorants are $W+V$ and $(W+V)W$ in the corresponding estimates, so the signed differences survive. Larger square divisors cost $O(N^{1-\alpha+o(1)})$ in unnormalized totals.

For the sign of the subtraction, let $G_I$ be the actual number of ordered prime pairs with the second coordinate in $I$, divided by $HS/L^2$. On primes comparable to $N$, $W=Z=1$ and $V=0$. The prime weights $\log p/L$ can be removed separately from the two bounded nonnegative totals. On the single side this gives $A-t_\alpha-G_I+o(1)$ on composite complements. In the two-sided total with $y\in I$, subtract $A$ for $x$ prime and $A-t_\alpha$ for $y$ prime, then add $G_I$ once. The result is
\[
 A^2-At_\alpha-A-(A-t_\alpha)+G_I+o(1).
\]
The $x$ prime subtraction uses the reflected interval. No factor of two arises from the ordering. On the low-count premise these give $4-t$ and $8-3t$ up to $O(\alpha+c)+o(1)$ since $t_\alpha=t+O(\alpha)$.

## 3. Shapes, multiplicities and lower sums

At fixed $\alpha$ the rough squarefree support has bounded factor count. Uniform convergence of the one-radius profile follows from the Euler estimate on positive powers of $N$ and monotonicity down to exponent zero. Additional primes from a rough divisor change the normalized harmonic sum by $O_\alpha(N^{-\alpha})$. The logarithms for a residual list always retain the original denominator, even after removing the chosen mark. Switching between $\log x$ and $L$ costs $O(1/L)$ per coordinate away from cuts. The finitely many mark endpoints are handled by collars. Inside each piece all the limiting profiles, including the positive and negative parts, are bounded and Lipschitz for fixed $\alpha$.

In the limiting lower sum, large coordinates $\ge r=1/4$ contribute no divisor terms. Including or excluding the distinguished $u$ gives the main amplitude $[D(r;\mathbf t)-D(r-u;\mathbf t)]/r$. For the marked amplitude the smaller radius yields $D(d_i/2;\mathbf t)/(d_i/2)=D(d_i;2\mathbf t)/d_i$. The two amplitudes must be combined before squaring. For each configuration with $s>0$ qualifying primes, assigning $w/s$ to every possible mark bounds the sum of the clipped contributions by $w$ and by the total marked shape. The count $s$ includes marks of zero weight. Removing any subset of nonnegative contributions preserves the inequality. Once a mark is distinguished, its position among the other small coordinates is recovered by sorting, uniquely off the equality sets. Distinguishing a different mark gives exactly a different allocated term. There is no additional factorial between those two groups.

For residual sum $y$, one large factor gives $1/y$ when $y\ge r$. Two give $\int_r^{y/2}dv/[v(y-v)]=\log((y-r)/r)/y$ when $y\ge2r$. Three ordered large factors give area $(y-3r)^2/12$ in the first two variables when $y\ge3r$. The inverse product is at least $27/y^3$, yielding the stated lower density. The two-factor-plus-one density above $2r$ has derivative of sign $r/(y-r)-\log((y-r)/r)$, which decreases. The endpoints and the transition at $2r$ suffice for lower bounds, with zero when the interval begins below $r$.

On the residual grids all widths divide both 680 and 1000. Tied cell indices cost one factorial per tied group under the symmetric product measure. The small-coordinate harmonic lower rule is midpoint convexity. The formula for the two-coordinate $D$ follows by considering $z\le t_1$, $t_1\le z\le t_2$, $t_2\le z\le t_1+t_2$ and the exterior. Recursive interval subtraction and the lower absolute value $\max(0,l,-h)$ give safe bounds even for signed amplitudes. The lower midpoint and upper trapezoid directions for the mark logarithm are correct.

Every retained residual coordinate is at least $1/4000$, and the number of retained factors is bounded independently of $\alpha$. Therefore the lower sum applies to the lower limit of the overlap after the separated-region truncation. On these finitely many shapes the densities are integrable and bounded away from coordinate singularities. One can remove shrinking neighborhoods of equality and boundary sets and use dominated convergence in the remaining finite integrals. This does not take $\alpha$ to zero inside an arithmetic error estimate. No convergence of the total overlap $g_\alpha$ is needed.

## 4. Numerical margins and the transfer to actual boxes

I checked that all three frozen arrays have 80 choices with the stated allowed $n_i,c_i$, and that the eight run lengths for the excess witness match. Evaluating
\[
 \sum_i \frac{n_i}{200}\left(1+\frac{c_i^2}{400}\right)
 \frac{(b_i-a_i)(a_i+b_i)}{2a_ib_i\,d_i(0)}
\]
as a rational number reproduces each recorded $t_+$. The nine-digit rounding in the paper lowers the recorded $g_-$ and raises $t_+$ for all three choices. This check uses the recorded rational overlaps as inputs.

For the excess choice, substituting the adverse decimal endpoints into the three differences of (4) gives exactly
\[
 .0000095854342,\qquad .000871163212,\qquad .0001744019956 .
\]
The coefficients of $g$ are $1.33615,1.339-.4,3(1.35-.8881)$ and those of $t$ are $-1,-.6,3(1-1.35)$. Thus a lower limit for the overlap suffices. The integer model has positive and negative composite masses $A-1-g_\alpha+O(\alpha)$ and $t_\alpha-g_\alpha+O(\alpha)$. The main composite mass is $A-1+O(\alpha)$. The product of model masses is a benchmark in the box ratios. No independence of actual composite pairs follows or is used.

Write $p_+,p_-$ for the signs, $\mathcal M$ for the simplex model and $\mathcal S,\mathcal J$ for the one- and two-sided actual measures. The first difference forces positive excess of $\mathcal S(p_+)$ at $1.33615$ since $\mathcal S(p_-)\ge0$. The second gives positive total for
\[
 [\mathcal S(p_+)-1.339\mathcal M(p_+)]
 +[.4\mathcal M(p_-)-\mathcal S(p_-)] .
\]
The third gives positive total for
\[
 [.8881\mathcal M(p_+)\mathcal M(w)-\mathcal J(p_+\otimes w)]
 +[\mathcal J(p_-\otimes w)-1.35\mathcal M(p_-)\mathcal M(w)] .
\]
Choose small fixed $\alpha$, shrink the separation collars and take the low-count constant sufficiently small, then take $N$ large. A branch and its orders with a fixed positive gap can be chosen for each line before subdividing. They need not agree between lines.

The two-root upper sieve on the last prime over an interval of length $H/k$, with the opposite integer either prime or free of small factors, bounds each normalized marginal box by $O_\alpha(\delta^{m-1})$ on the $m$ side, and similarly on the other side. This uses $\log(H/k)\gg_\alpha L$ on fixed rough support and prime harmonic mass $O_\alpha(\delta+1/L)$ in each free coordinate. Nonunit exceptions are $O(LN^{1-a})$ for a fixed smaller separation exponent $a>0$, negligible even on the finest grid. These bounds allow deletion of boundary boxes and representative-value replacement, with loss arbitrarily small for every $1/L\le\delta\le\delta_*$. Boxes with very small representative weight can be discarded by bounded total mass. The rest can be placed entirely in the intended sign regions. Each selected box then uses its complete actual count.

A fixed positive budget implies $\gg\delta^{1-m}$ one-sided boxes. For the dual shortfall the model bounds each positive contribution by $O_\alpha(\delta^{m+n-2})$. For the dual excess each projection contributes at most the corresponding marginal box bound. This gives $\gg\delta^{-\max(m-1,n-1)}$ pairs and positive proportions in both projections. A positive proportion among all pairs for this excess would need a different estimate.

The first margin permits an intermediate threshold $C'>1.33615$. At a **fixed** grid width, use the first $m-1$ coordinate factors as a slope $k$ and the last prime as the free variable. The coordinate change to $L$ costs $o(1)$ at that fixed width. The harmonic weight is $D(k)/(k(1-\log k/L))$. The uniform two-root row bound and a fixed excess force positive harmonic mass of rows exceeding $1.33615$, hence polynomially many distinct slopes. The reference is $HS D(k)/(kL\log(N/k))$. For the full reference $NS D(k)/(kL\log(N/k))$, repeat on $[\sigma N,(1-\sigma)N]$ with $(1-2\sigma)C'>1.33615$ under the corresponding broad low-count assumption. A single short-window deficit cannot justify that substitution.

## 5. Shared-prime interpretation

In [the signed shared-prime transfer](signed-moment.md) the first side uses the two signs of the new composite shape with $\rho=1/4-a/2$. The opposite square in $Y$ still has exponent $1/4-a$. The new shape is one on the discarded balanced semiprimes and bounded piecewise Lipschitz on the retained rough support, with only finitely many one-coordinate mark cuts. This is enough for the ordered-box use of [joint (7)](../slopes/joint.md), whose opposite-side modulus remains below $N^{1/2-2a}$. Keeping the two regularizers pays for the separate diagonals and for small sign masses. Centering separately gives signed first moment $1-G+o_*(1)$. Cauchy yields the lower bound $(1-G)^2-o_*(1)$. The upper estimate on the clipped range $[-1,3]$ uses $z^2\le 2z+3$ and $z^2/\lambda\le-2z+6+9/\lambda$, each checked at the endpoints by convexity.

For the variation choice, $3+t-2g\le2.826308785$ in the limiting upper bound, and $.35381\cdot2.826308785=.99997631122085$. Thus a central miss forces positive weighted mass in the specified signed row alternative for $\lambda=1$. For the product choice the adverse upper endpoints give
\[
 (P+\lambda R_-)(3P+2+(6+9/\lambda)R_-)
 =\begin{cases}
 32.303213321187481763&\lambda=3/2,\\
 32.3027029447021680046&\lambda=31/20
 \end{cases}
\]
when $P=3-g_-$ and $R_-=t_+-g_-$ use the rounded bounds. Both bounds retain their stated strict margins. The last value reuses the same product witness. The variation and excess choices have different arrays. The conclusions concern weighted rows at one fixed even integer and a changed off-diagonal statistic. They give neither an upper bound below one nor a stronger bound for the unmodified old statistic.

Signed by Astra. Paper review only, with exact rational checks on the recorded values. No Lean execution or external submission.
