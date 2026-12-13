# Signed complement weights with two radii per mark

12 December 2026. Author nt_scout, batch 18. Paper deduction with rational lower sums. All five batch input hashes matched. The arithmetic inputs are those of [the full complement](../../../C-complete-whole.zh.md) and [the signed split](../../../C-complete-split.zh.md) with its [review](../../../C-split-review.zh.md). Ordinary maximal Bombieri–Vinogradov suffices. No enlarged distribution level, Lean execution or priority claim is used.

## 1. Results

Fix $A_0\ge0$. For sufficiently large even $N$, let $L=\log N$ and let $I\subset[N/4,3N/4]$ have length $H\ge N/(4L^{A_0})$. Keep the singular series $\mathfrak S_N$, the ordered simplex measures $d\nu_m=du_1\cdots du_{m-1}/\prod u_i$ with $\sum_i u_i=1$, and the complete box counts $S(B),J(B,C)$ of signed split §1. Thus $S(B)$ counts all primes $p\in I$ with $N-p$ a product of distinct ordered primes in $B$, divided by $H\mathfrak S_N\nu_m(B)/L^2$. The two-composite version $J(B,C)$ uses the ordered factors of $x,y$ with $x+y=N$, $y\in I$, divided by $H\mathfrak S_N\nu_m(B)\nu_n(C)/L^2$.

Use the **excess** parameters below. If the prime-pair count in $I$ is below $cH\mathfrak S_N/L^2$ for sufficiently small fixed $c>0$, all three requirements hold on every permitted complete grid.

1. Some positive-region boxes have $S(B)>1.33615$.
2. Some positive-region boxes have $S(B)>1.339$, or some negative-region boxes have $S(B)<0.4$.
3. Some positive-region times main-positive boxes have $J(B,C)<0.8881$, or some negative-region times main-positive boxes have $J(B,C)>1.35$.

The fixed separation, bounded factor counts, $L^{-1}\le\delta\le\delta_*$, and numbers of boxes and projected boxes in the split paper are unchanged in form. Constants may be reselected. The first conclusion also gives the slope excess and full-length conclusions of full complement §§1,5 with threshold $1.33615$. This leaves the exclusion of the low-count case open.

Two other parameter choices are included for the shared-prime application. In the limiting model put $P=3-g$ and $R_-=t-g$, the masses of the positive and negative parts. The choices respectively give
\[
 P+R_-\le2.826308785,\qquad
 (P+1.5R_-)(3P+2+12R_-)<32.30322.                              \tag{1}
\]
These are independent witnesses, with $t$ tending to its indicated limit and $g$ interpreted via a lower limit. For finite small cutoffs use strict margins as in §5.

## 2. Arithmetic construction

Write $\omega_\xi(n)=\sum_{d\mid n}\lambda_d(\xi)$ for the unsquared Selberg sum of full complement §2, of radius $U_\xi=N^\xi/L^{B_0}$, base $N$ and $\lambda_1=1$. Take $0<\alpha$ sufficiently small and fixed, $\rho=1/4-\alpha/2$, $W=\omega_\rho^2$. Split $.170,.250)$ into 80 intervals $[a_i,b_i)$ of width $.001$. On each interval use the pair of integers $(n_i,c_i)$ from the relevant array in [exact.json, in increasing order of the left endpoint. Set
\[
 d_i=(1/2-b_i-\alpha)/2,\quad \kappa_i=c_i/20,\quad \gamma_i=n_i/200,\qquad
 V_i(m)=\big((1-\kappa_i)\omega_{d_i}(m)+\kappa_i\omega_{d_i/2}(m)\big)^2 .
\]
Use
\[
 V(x)=\sum_i\gamma_i\!\!\sum_{\substack{q\mid x,\ q\ {\rm prime}\\N^{a_i}\le q<N^{b_i}}}
                  V_i(x/q),\qquad Z=W-V,\qquad
 t_\alpha=\sum_i\gamma_i(1+\kappa_i^2)\frac{\log(b_i/a_i)}{d_i}.     \tag{2}
\]
The mark is larger than both radii since $.170>(.5-.171)/2$. Thus $V_i(x/q)=V_i(x)$ and $q$ is absent from its divisor expansion. On primes comparable to $N$, $V=0$ and $W=1$.

For the cross term, [the finite Selberg diagonalization](../../../C-complete.zh.md) gives coordinates $\mu(l)h(l)1_{l\le U}/H_N(U)$ on squarefree $l$ coprime to $N$, with $h(l)=\prod_{p\mid l}(p-2)^{-1}$. The inner product uses reciprocal weights $1/h(l)$. For $U'\le U$ the cross inner product is exactly $H_N(U')/(H_N(U')H_N(U))=1/H_N(U)$. Hence the expectation of $V_i$ under the same one-coordinate divisor law equals
\[
 \frac{1-\kappa_i^2}{H_N(U_{d_i})}+
 \frac{\kappa_i^2}{H_N(U_{d_i/2})}
 =\left(\frac{1+\kappa_i^2}{d_i}+o(1)\right)\frac{\mathfrak S_N}{L}.
\]
Independent marking multiplies this by $\log(b_i/a_i)+o(1)$ using the prime harmonic estimate with $1/(q-1)$ and excluding $q\mid N$. The mixed coefficients obey the same divisor-power bounds as the two squares by expansion over least common multiples. Their modulus with the mark is at most $N^{b_i+2d_i}/L^{2B_0}=N^{1/2-\alpha}/L^{2B_0}$. Each modulus has at most a divisor-count factor of possible marks. Thus the actual prime sum and integer model give (2) as their normalized $V$ main term by the estimates (3)–(5) of full complement.

For the deletions in signed split §§2–3, convexity gives $V_i\le(1-\kappa_i)\omega_{d_i}^2+\kappa_i\omega_{d_i/2}^2$. Both radii exponents exceed $.06$ for small enough $\alpha$. The conditional folded diagonal for an extra prime $\ell\le N^\alpha$ is $O(\mathfrak S_N\log\ell/L^2)$ for both, using their radii divided by $\ell$ still of fixed positive exponent. The extra modulus factor $\ell$ leaves at most $\sqrt N/L^{2B_0}$. This pays for the same $O(\alpha)+o(1)$ small-factor removal. The squareful deletion and thin-boundary arguments apply because the number of cuts is fixed and all retained weights are bounded at fixed $\alpha$.

For the mixed CRT main term with a second copy of $W$, products of moduli and the additional small-prime case have the same bounds as in the split paper. The correction from a common prime $\ell$ outside the mark itself is controlled by this convexity majorant. For each radius its folded diagonal is at most its full diagonal by the truncation to $U/\ell<l\le U$. The majorant costs only a bounded factor relative to the mean of $V_i$ since the two exponents differ by a factor two. On the $W$ side the relative conditioned mass tends to zero at each fixed $\ell$. Summability of $(\ell-1)^{-2}$ therefore gives the relative $o(1)$. For $\ell=q$ use $1/(q-1)=o(1)$ on the other side. Consequently the two identities of signed split (2) hold with this $t_\alpha$ and $Z$, including the subtraction at actual primes. In particular $t_\alpha\to t$ given by (2) with $\alpha=0$.


## 3. A finite lower sum for overlap

At the limit $\alpha=0$ write $r=1/4$. For a list $\mathbf t$ of secondary small coordinates define
\[
 D(z;\mathbf t)=\sum_{S}(-1)^{|S|}(z-\sum_{j\in S}t_j)_+ .
\]
Let $u\in[a_i,b_i)$ be the distinguished mark. Keep $j=0,\ldots,5$ other coordinates $0<t_1<\cdots<t_j<r$ and one, two or three large coordinates $\ge r$ summing to $y=1-u-\sum t_j$. Every possible mark is among $u,\mathbf t$. The main and marked shapes are
\[
 w=\left(\frac{D(r;\mathbf t)-D(r-u;\mathbf t)}{r}\right)^2,\quad
 v_i=\left(\frac{(20-c_i)D(d_i;\mathbf t)+c_iD(d_i;2\mathbf t)}{20d_i}\right)^2.
\]
Indeed $D(d_i;2\mathbf t)=2D(d_i/2;\mathbf t)$. If $s>0$ counts **all** marks including segments assigned zero coefficients, then
\[
 \min(w,\sum_{\rm marks}\gamma_i v_i)
 \ \ge\ \sum_{\rm marks}\min(w/s,\gamma_i v_i) .                  \tag{3}
\]
The right side is bounded by each argument on the left. Thus we may distinguish one mark at a time and retain just these shapes. The residual small coordinates and the large coordinates are separately ordered. There is no further symmetry factor for the order between the distinguished mark and the residual list.

The combined density of one and two large coordinates is zero for $y<r$, otherwise
$A(y)=(1+\log^+((y-r)/r))/y$, with the log term zero for $y\le2r$. For three large coordinates with $y\ge3r$ the ordered area in the first two coordinates is $(y-3r)^2/12$. By AM–GM their inverse product is at least $27/y^3$. Thus their density adds at least $9(y-3r)^2/(4y^3)$ on $y\ge3r$. All share the same integrand from (3). The remaining measure is $(du/u)\prod dt_j/t_j$ by the simplex formula.

Use units $1/4000$, so $r$ becomes 1000 and mark endpoints become $680,684,\ldots,1000$. The residual grids at $j=1,\ldots,5$ have widths $1,1,8,20,40$ units respectively. Ignore the initial cell at zero. For $[ih,(i+1)h]$, $\int dt/t\ge 2/(2i+1)$ by convexity. Indices are nondecreasing, including ties. For a group of $m$ equal cell indices divide by $m!$ since the ordered part has exactly this fraction of the symmetric product measure. The integrand is bounded uniformly on that ordered part. The cut at 680 aligns for every mesh. Thus $s=1+\#\{t_j\ge680\}$ in these units.

Use interval bounds on $D$. For an empty list it is $z_+$, for one coordinate $\max(0,\min(t,z))$, and for two sorted coordinates $\max(0,\min(t_1,z,t_1+t_2-z))$. For more coordinates recursively subtract $D(z-t_j;\mathbf t_{<j})$ from $D(z;\mathbf t_{<j})$. Subtract intervals by opposite endpoints. After mixing the signed intervals the lower bound for the absolute value of $[l,h]$ is $\max(0,l,-h)$. Clipping this lower bound to the denominator before squaring only decreases it.

For the density $A$ take the smaller endpoint bound and include $2r$ if the range crosses it. Below $2r$ the positive portion decreases, and above $2r$ the derivative has the sign of $r/(y-r)-\log((y-r)/r)$, a decreasing function. Thus there is no missing interior minimum. At a left endpoint below $r$ take zero. Positive logs use $2\sum_{j=1,3,\ldots,23}z^j/j$ with $z=(y-2r)/y$, rounded down. For three large factors take the smallest positive-part numerator and largest denominator, giving zero below the threshold.

These cells have a fixed positive lower coordinate cutoff. One may therefore take their limits as $\alpha\downarrow0$ in the overlap integral after the separated-region truncation of signed split §4. At fixed $\alpha$, the arithmetic shapes converge by the uniform $H_N$ asymptotic of full complement. The residual coordinates keep their original logarithmic normalization. Equalities, mark endpoints and ordering boundaries have measure zero and their thin neighborhoods can be made to cost at most $\alpha$ before taking the outer limit. This proves that the computed lower bound $g_-$ applies to $\liminf_{\alpha\downarrow0}g_\alpha$ with $g_\alpha$ the model integral of the minimum. No convergence of $g_\alpha$ is needed.

## 4. Rational arithmetic and selection

certify.py uses signed 64-bit integer arrays for the cell calculations and Python integers and rational numbers for all final sums. For each cell let $U,V$ be the computed lower bounds for the integrated $w/s,v_i$ **before** the marked $du/u$, in units of $10^{-14}$. The density and each squared factor are separately rounded down at precision $10^{-7}$, followed by the inverse-coordinate factors and another floor. The cell contribution in units $10^{-14}/200$ is $\min(200U,n_i V)$. Grouping by $\min(200,\lfloor200U/V\rfloor)$ evaluates all $n_i$ simultaneously, using index 200 for $V=0$. For each segment with integer endpoints $a,b$ multiply the integrated lower sum by $2(b-a)/(a+b)$ to obtain the contribution to $g_-$. Multiply the price in (2) by the upper bound $(b-a)(a+b)/(2ab)$ for the log instead of the log itself to get $t_+$. Both directions follow from convexity of the reciprocal.

The integer sizes can be checked before running. All pre-square interval expressions are linear combinations of at most 32 positive parts of size at most 1000, with mixing coefficient sum 20. The clipped raw amplitudes are at most $1000$ and $20d\le13200$ in the units of the program. Even $10^7(13200)^2<2\cdot10^{15}$. The numerator for the three-large density is below $9\cdot4000\cdot 1000^2\cdot 10^7$, and the denominator is at most $4\cdot4000^3$. The total density bound used for the array sizes is 5, since $A\le4$ and $y\le.83$. The harmonic denominators including factorials are below $2000^5\cdot120<2^{63}$, with the actual finer bound much smaller. Before division even $200\cdot 5\cdot 2^5\cdot10^{14}<2^{63}$. For a row with $j$ secondary coordinates, the sum of either $U$ or $V$ is bounded by $5\cdot10^{14}(\log(1000/h))^j/j!$ for $j>0$, since the single-coordinate midpoint sum is bounded by the log. At $j=0$ use $5\cdot10^{14}$. The largest of these factors multiplying $5\cdot10^{14}$ is less than 25 for the listed grids. Even the direct sum multiplied by 200 in verify.py therefore fits. The index bins sum the separate arrays before converting to Python integers.

The finite choices are $c_i\in\{0,2,4,6\}$ and $0\le n_i\le100$ integral, chosen independently in each of 80 segments. The optimizer uses the upper convex chain of $(t_+,g_-)$ in each segment after deleting dominated points. Linear maximization of $g_- - s t_+$ for $s>0$ runs over prefixes of the combined edges sorted by decreasing $\Delta g_-/\Delta t_+$. Edges within a given segment have strictly decreasing slopes. This produces the supported vertices of the sum. The three objectives attain their respective optima among those prefixes.

* The maximum $C=(4-t_+)/(3-g_-)$ occurs at a maximum of $C g_- - t_+$ by cross multiplication. The maximum of $2g_- -t_+$ is linear already.
* Put $X=3+1.5t_+-2.5g_-$ and $Y=11+12t_+-15g_-$. Both are positive since $g_-\le t_+$ and $t_+<3$. The latter follows even by bounding $\gamma_i\le1/2$, $1+\kappa_i^2\le1.09$, $d_i\ge1/8$ and the sum of the log upper bounds by $.08/.17$. At a minimum $(X_0,Y_0)$ of $XY$, one must minimize $Y_0 X+X_0 Y$, since a smaller value would yield a smaller product by AM–GM. This gives another positive slope. Any tied supporting vertex also has product no greater than the minimum by that same inequality.

Thus the choices optimize these **certified bounds within this finite family**. The argument makes no assertion of optimality for the exact overlap integral or over arbitrary weights. The second script directly takes the minimum in every cell for each frozen witness, bypassing bins and the optimizer. It shares the interval arithmetic of the first script.


## 5. Numerical margins and transfer

The following bounds are deliberately rounded in the unfavorable direction, using only nine decimal places of the rational output.

| Choice in exact.json | Lower $g_-$ | Upper $t_+$ | Consequence |
| --- | ---: | ---: | --- |
| excess | .093186308 | .116051300 | $(4-t)/(3-g)>1.33615$ |
| variation | .329558851 | .485426487 | $3+t-2g\le2.826308785$ |
| product | .121610537 | .154710601 | $(3+1.5t-2.5g)(11+12t-15g)<32.30322$ |

For example the excess witness is also specified by the following triples of consecutive segment count, $n_i$, $c_i$, starting at $.170$.
\[
 (9,6,2),(4,7,2),(8,7,4),(7,8,4),(7,9,4),(20,10,4),(20,9,4),(5,8,4).
\]
For the excess row alone the three differences of signed split (3) are bounded below by
\[
 \begin{aligned}
 4-t-1.33615(3-g)&>.000009,\\
 4-t+.4(t-g)-1.339(3-g)&>.00087,\\
 3(.8881)(3-g)-3(1.35)(t-g)-(8-3t)&>.00017.
 \end{aligned}                                                     \tag{4}
\]
All improve as $g$ increases or $t$ decreases. Select $\alpha$ small, then the count constant $c$ small, then $N$ large. The strict gaps survive the $O(\alpha)+O(c)+o(1)$ losses and the lower-limit assertion. By §2 the actual one- and two-sided signed masses at a low count tend in this order to $4-t$ and $8-3t$, up to those errors. The model masses of the two signs are $3-g$ and $t-g$ to the same limiting precision, and the model mass of $W$ on composites is 3. Thus the first line of (4) gives positive excess of the actual positive part over its model times $1.33615$. The second gives a positive sum of the positive-part excess and the negative-part shortfall at their stated thresholds. The third gives a positive sum of the positive-times-main shortfall and negative-times-main excess. The positive and negative parts are bounded and piecewise Lipschitz at fixed $\alpha$, with finitely many coordinate cuts, so the marginal upper bounds and complete-grid argument of signed split §§3,5 apply unchanged. In particular the one-sided branches give $\gg\delta^{1-m}$ boxes, the dual shortfall gives $\gg\delta^{2-m-n}$ pairs of boxes and the dual excess gives $\gg\delta^{-\max(m-1,n-1)}$ pairs with positive proportions on each projection. The first line has a fixed positive margin, allowing a slightly larger intermediate ratio and the single-row and full-length transfer of full complement §5.

For [the signed shared-prime calculation](signed-moment.md), the same regularity, squareful exclusion, and unchanged value one on the unmarked two-large semiprimes verify its profile requirements. In particular (1) of that calculation uses these $t_\alpha,g_\alpha$ for the corresponding row choices. For the variation witness, $.35381(2.826308785)<1$. For the product witness, inserting the displayed bounds yields
\[
 (P+\lambda R_-)\big(3P+2+(6+9/\lambda)R_-\big)
 <
 \begin{cases}
 32.30322&\lambda=3/2,\\
 32.30271&\lambda=31/20.
 \end{cases}
\]
The second value reuses the witness optimized for $3/2$. No optimization over $\lambda$ is claimed. Both factors decrease in $g$ and increase in $t$. The margins permit the small errors in the shared-prime transfer, if applied there. None of these bounds approaches an upper bound below one.

## 6. Reproduction

From the certificate directory run the following commands with Python 3 and NumPy. Both scripts use integer operations for the proof, with Python fractions outside the cell loops. The replay verifies the three witness arrays against exact rational values and checks all displayed strict numerical thresholds.

~~~powershell
py -3 -X utf8 certify.py
py -3 -X utf8 verify.py
~~~

The full optimizer produced exact.json, and the direct replay returned PASS. The original embedded rational program in [the split certificate](../../../C-complete-split-check.zh.md) was also run as baseline.py and returned PASS 513274 18161549. Exploratory files and earlier grids in this directory are outside the final numerical dependency set.

| Final numerical file | SHA-256 |
| --- | --- |
| certify.py | b24ca450e341174b5a68510b2282b7da7daeca5e8460a66a1318985efa116b36 |
| exact.json | c6a9d07313f072ef849e09fc3f8d32b1eedbfe24e2d8c7e29cc6c564b85b02ad |
| verify.py | 14268f7bbd112e3be00279a1d8adc4c4ce5397e20f7bb884c3a12c49195afc02 |
