# A four-mark upper bound for arbitrary sets of rows

12 December 2026. Paper adaptation of [Wang–Zhu–Song (WZS), arXiv 2612.04863v1, §3.2, §§3.4–3.7 and Proposition 4.1](https://arxiv.org/pdf/2612.04863v1#page=17), local text, PDF SHA-256 986bd942ffc205a48f8fe9cb8d819f931697715c3a060a4a5198eecebb3e1f51. The analytic input used here is **[Karalis–Cleveland (K5), Proposition 7.1, (7.1), pp. 17–18](https://zenodo.org/records/24956994/files/A-prime-plus-a-product-of-two-or-three-large-primes.pdf#page=18)**, local text lines 1655–1712, under the same preprint qualification as [the earlier estimate](prime-row-tail.md). This is conditional on the correctness of that stated proposition. The fourth constraint in WZS (3.1) differs from K5. Section 2 supplies the switch to K5 throughout the product estimate. No general transfer of WZS's other bounds or of their main theorem is needed or asserted. The authors' [source repository at 70e18424](https://github.com/WestriverOfJLU/goldbach-1745928/tree/70e18424dccaf9bf10046fb1056d89d5220acc25) identifies a conditional Lean reduction. This note uses no Lean.

## 1. Result

Write $N=2x$, $L=\log x$, $y=\exp(L^{1/10})$ and $S=S(N)$ as in [the original window](ford-window.md). Use an arbitrary set $E$ of integers $r$ on a dyad $M$ with $P^-(r)\ge y$ and a prime interval $J$ on a dyad $P$. Take $X=PM\asymp x$, $X^{\epsilon_*}\le P\le X^{1/3+o(1)}$ with fixed $\epsilon_*>0$, and assume $N-pr$ lies in $[c_* x,2x]$ for $p\in J$, $r\in E$ with fixed $c_*>0$. Let $C=|E|\#(J\cap\mathbb P)$. For any $A>0$,
\[
 \sum_{r\in E}\ \sum_{p\in J\cap\mathbb P}
        1_{N-pr\ {\rm prime}}\log(N-pr)/S
 \ \le\ 3.391153\,C+O_A(xL^{-A}). \tag{1}
\]
The constants may depend on the fixed parameters. The one-dimensional sieve and its constants use [the earlier normalization](k5-window.md). The bound also holds for a nonnegative bounded right coefficient on $y$-rough integers by integration over its level sets, scaling the error by its supremum. In particular a right coefficient counting products of a bounded number of specified large primes is permitted.

With (1) in [prime-row-tail §3](prime-row-tail.md) take any larger constant, then the infimum. This gives
\[
               \limsup Q_N/V_N\le 3.391153
\]
for each of the choices in [scale-pairs](../round2/scale-pairs.md) using [the summable tail](../round2/scale-tail.md). The required upper bound is still 1. In a box for the five-factor application, choose any single prime as the first array when its exponent is at most $1/3$. Taking the smallest is always possible. The right coefficient counts products of the others. The estimate then integrates over the fixed polytopes exactly as in [the five-factor calculation §3](k5-window.md), replacing its constant 3.443 by 3.391153.

## 2. Factoring the moduli with the moving-residue inequalities

Use logarithms to base $x$. Put $p_0=\log_x P$ and $\theta=7/32$. At the level of exponents, K5 (7.1) requires a fixed strict saving in
\[
 i\le p_0,\quad 2p_0+j+2k\le1,\quad
 p_0+i+5j+2k\le57/32,\quad 2p_0+i+4j+3k\le2. \tag{2}
\]
Here $i,j,k$ are the three modulus exponents. The factor $N^\theta$ has already been paid. Replacing $X$ by $x$ in exponents costs $O(1/L)$. The first array is an interval of primes, hence rough and uniformly Siegel–Walfisz with auxiliary exclusions as stated just above K5 Proposition 7.1. Its second array is arbitrary and 1-bounded.

Set
\[
 \rho=19/96,\quad \mu=25/128,\quad H=153/256,\qquad
 v(t)=\min\{(1+t)/2,57/64-3t/2\},\quad W(t)=H-3t/8.
\]
These formulas simplify WZS (3.6)–(3.8). Indeed $(32-34t)/39$ is above $v(t)$ by the slopes and the value at $\mu$, and $(66-34t)/107>W(t)$ for $t\ge0$. Let $a\ge b\ge c$ be the first three marked prime exponents, all at most $\rho$. When $a>\mu$ take $T_3=v(a)$. Otherwise take
\[
 T_3=\max\{v(a),v(a+b),v(a+b+c),W(c),
 v(a+c)1_{v(a+c)\ge a+2b+c},
 v(b+c)1_{v(b+c)\ge 2a+b+c}\}.                         \tag{3}
\]
For $a\le\mu$ the terms $v(b)$ and $W(b)$ are dominated by $v(a)$ and $W(c)$ respectively. The $1-2b$ and $1-2c$ constraints exceed $H$. When $W(c)<(1+a)/2$ it is dominated by $v(a)$. Thus (3) is a valid version of the stated cap. In all cases $T_3\le H$.

Consider a complete descending list $t_1,\ldots,t_m$, marks followed by residual sieve primes. Its support has all the square tests
\[
               \sum_{l<j}t_l+2t_j\le D,\qquad D=T-4\delta.             \tag{4}
\]
Here $T$ is the nominal total level, $\delta>0$ sufficiently small and fixed. Every ordinary upper or lower Rosser suffix satisfies the residual tests, by the odd or even cube tests and the preceding tested prime, including the first square in the lower case. For the upper sieve at an argument between 1 and 3 use the coincident weights at argument 3. When a prefix needs a further strict test we work in compact cells inside the test and use limits as in §3.

For $1/2<T\le H$ write
\[
 A_0=p_0-\delta,\quad V=2T-1,\quad U=(57/32-2T)/3.
\]
Then $V\le U$, and $3T+U\le509/256<2$. A prescribed group of marks of total $j$ is admissible if
\[
 V\le j\le U,\qquad
 j+\sum_{l<m,\ l\notin I} t_l+2t_m\le D\quad(m\notin I).             \tag{5}
\]
In this formula $I$ indexes that group and $m$ is a running index. The critical interval in (5) is exactly $T\le v(j)$. For a leading group, its complement tests follow from (4). For other groups the tests on omitted marks appear explicitly in (3) or §3. They continue automatically on all suffix primes.

If $D-A_0-j\ge0$, distribute the complement in descending order into capacities $A_0,D-A_0-j$. At each insertion the sum of remaining capacities is at least twice the next exponent by (5). With $i,k$ the final loads, the last three left sides of (2) are at most
\[
             2D+2\delta-j,\qquad 2D+\delta+3j,\qquad 3D+2\delta+j.
\]
These give savings of at least $6\delta,7\delta,10\delta$ respectively. If $D-A_0-j<0$, distribute the full list into capacities $A_0,D-A_0$ by (4), taking the second load $j'\le D-A_0<j$ and $k=0$. The second left side of (2) is at most $p_0+D+\delta<.94$ for small $\delta$, and the last two bounds above remain valid using $D-A_0$ in place of $j$.

There is one other case, $T=W(c)\ge(1+a)/2$ with $a\le\mu$. Here $a\le V$, $c\le U-V$. Use capacities
\[
                       (A_0,V,D-A_0-V).
\]
Put $a$ in the middle bin. Either outer bin that fits $b$ can be used. Such a bin exists since $2b\le 2\mu<1-H-4\delta\le D-V$. Proceed greedily. If all primes fit, the same three displayed bounds hold with $j=V$. If some next prime of exponent $t\le c$ fits nowhere, add it to the middle bin. Its new load $j'$ is in $(V,U]$. Write $i,k$ for the outer loads just before this insertion. Since $i+t>A_0$ and $i+(j'-t)+k+2t\le D$, one has $k<D-A_0-j'$. Hence the current loads fit the new two outer capacities $A_0,D-A_0-j'$. Use (4) to append each remaining prime there. This proves (2) by the preceding calculation. It implements [Lichtman, Lemmas 6.3–6.4](https://arxiv.org/pdf/2309.08522#page=25) with the K5 constraints, accounting for the load already present when switching capacities.

For any fixed $h>0$, $v(a)\ge1/2+\min(h/2,.09)$ when $h\le a\le\rho$. Use the argument with the leading mark for one- and two-mark terms. The pure small-cutoff upper term at level $.49$ uses the ordinary two-array square-root estimate as in [prime-row-tail §2](prime-row-tail.md). Thus the proof needs no limiting version of (2) at $T=1/2$.

## 3. Sieve transfer and the subtraction

Take the multiset of $N-pr$ for the rectangle in §1. Sift by primes $\ell\nmid N$, with density $g(\ell)=1/(\ell-1)$ and the multiplicative extension on squarefree integers. Write $\mathscr S(u)$ for the count sifted below $x^u$ and use subscripts for prescribed prime divisors. The product $V_N(x^u)=\prod_{\ell<x^u,\ell\nmid N}(1-g(\ell))$ is asymptotic to $S e^{-\gamma}/(uL)$ uniformly on fixed compact intervals of $u>0$. The missing factors dividing $N$ above $x^u$ change the product by $1+o(1)$, and the dimension-one upper condition on partial products follows by comparison to all odd primes.

Here are details of the error transfer to these rectangles. The order of limits is important for arbitrary small fixed lower cutoffs.

* At a fixed positive lower exponent $h$ on all marks and final cutoffs, use strict compact pieces of the chosen caps. Fix $\delta>0$ below the needed margins, with $p_0>\delta$. Use a small auxiliary level $x^{\epsilon_0}$ with $\epsilon_0\ll\delta$, then a cutoff $w=x^\xi$ with $0<\xi\ll\epsilon_0,h$. Use ordinary Rosser weights at the remaining level on primes $\ge w$. By [WZS Lemma 3.3](https://arxiv.org/pdf/2612.04863v1#page=7), the projected upper density multiplied by $V_N(w)$ is at most the full upper density, and the projected lower density times $V_N(w)$ is at least the full lower density. Indeed the difference from the sifted density is the signed sum of $g(e)V_N(P^-(e))$ over first excluded prefixes, with the same sign for every such prefix. Projection keeps just the prefixes with $P^-(e)\ge w$. The pointwise statements follow by the same expansion using divisibility indicators.
* Restore the primes below $w$ by upper or lower linear sieve weights at level $x^{\epsilon_0}$ chosen according to the sign of each coefficient and the desired direction. The main-density error relative to $S/L$ is $O_h(\xi^{-2}\exp(-\epsilon_0/\xi))+o(1)$ by the fundamental lemma, since $V_N(w)\ll S/(\xi L)$, the absolute density of the coarse divisors is at most $\prod_{w\le \ell\le x}(1+g(\ell))\ll1/\xi$, and the fixed marks cost $O_h(1)$. These elementary projection and restoration steps are the ones in [WZS Lemmas 3.5–3.6](https://arxiv.org/pdf/2612.04863v1#page=9).
* At fixed $\xi$ all marked and coarse divisor tuples have bounded length. Partition every prime exponent into cells of a sufficiently small fixed mesh $\omega$. Use outer boxes on positive terms and inner boxes on negative terms for the upper direction, and reverse both choices for the lower direction. Here each term is an **actual count with fixed marks and divisor**, before the small-prime restoration, so is nonnegative apart from its coefficient. Boundary strips cost $O_{h,\xi,\delta}(\omega)+o(1)$ in reciprocal mass by Mertens on a finite number of affine walls. Pick a valid representative grouping for each box and retain the grouping throughout. The slack in (2) absorbs the bounded number of cell widths, the factor of level $x^{\epsilon_0}$ attached to the third slot, and dyadic endpoints. Each group coefficient counts labelled tuples with a fixed product, bounded by a fixed factorial. The small-prime and coarse factors are disjoint. Thus the three independent coefficients, after dyadic splitting and constant normalization, meet K5 (7.1). Empty groups have the coefficient at 1. The number of dyads is a fixed power of $L$.
* Cartesian products can include repeated prime labels. For each repeated prime $\ell\ge x^\xi$, summing the progression counts for moduli $d=\ell^2 k\le x^{.61}$ costs $O_{\epsilon_*}((x\log x+x^{.61})/\ell^2)$. Indeed each product $pr$ has bounded multiplicity by the lower bound for $P$, and there are $O(x/(\ell^2k)+1)$ possible products. Summing this over $\ell\ge x^\xi$ is negligible to every logarithmic order, and the analogous main-term estimate follows from $\varphi(\ell^2 k)\ge\varphi(\ell^2)\varphi(k)$. In the coprime numerator of the K5 main term, replacing the count by $C$ costs $O_{h,\xi,\omega}(xL^2/y)$ in total. For each $pr$ all its prime factors exceed or equal $y$, and $\sum_{d\le x,\ell\mid d}1/\varphi(d)\ll L/\ell$. All errors from K5 may be made $O_A(xL^{-A})$ by prescribing sufficient logarithmic accuracy. These arguments are uniform in the arbitrary set $E$. They permit additive errors even for tiny $C$.

For explicit marks in compact cells the sieve upper and lower densities now give the usual linear functions at the residual argument $s=(D-\sum t_i)/u$ at cutoff $x^u$, times $V_N(x^u)\prod_i g(\ell_i)$. Write $F,f$ for the ordinary functions **divided by $2e^\gamma$**, so $F(s)=1/s$ on $[1,3]$, $f(s)=0$ for $s\le2$, and $(sF)'=f(s-1)$, $(sf)'=F(s-1)$ above their initial ranges. The corresponding coefficients in units $CS/L$ are $2F(s)/u$ and $2f(s)/u$, integrated against $\prod_i dt_i/t_i$ by Mertens. For $s\le2$ simply use the zero lower bound. All these limiting bounds can be approached with any fixed tolerance by taking the mesh and restoration parameters in the stated order, then sending $\delta$ to zero. Compact pieces with strict constraints exhaust each active region up to its walls. Where a lower bound is dropped use zero, where a compact fourth improvement is omitted use the preceding three-mark bound. Keep the original one- or two-mark level $v(a)$ on strips near branch switches. All cutoffs are bounded below by $h$ during these limits.

Use $\rho'<\rho$ and $0<h<\rho'$. The three Buchstab steps of WZS (4.2) give
\[
 \mathscr S(\rho')=\mathscr S(h)
 -\sum_{h\le a<\rho'}\mathscr S_a(h)
 +\sum_{h\le b<a<\rho'}\mathscr S_{ab}(h)
 -\sum_{h\le c<b<a<\rho'}\mathscr S_{abc}(c),
\]
where summation denotes the corresponding ordered primes. Apply the upper, lower, upper and lower estimates respectively, at nominal levels $.49,v(a),v(a),T_3$. For the one- and two-mark terms $v(a)\ge3a$ with strict slack for $\rho'<\rho$, and $v(a)-2a\ge\rho$. Thus (4) holds on the marks. A three-mark lower contribution is used only if $T_3>a+b+3c$. This condition gives (4) through the third mark.

Compare to using $\Theta=299/500$ everywhere. The linear differential equations telescope the latter expression to $2F(\Theta/\rho')/\rho'$ since $\Theta>3\rho$. At the first three terms the difference of actual and reference estimates tends to zero with $h$ by the exponential approach of $F,f$ to the common limit, since their residual levels are bounded below and $h^{-1}\log^2(1/h)$ is harmless. Taking $h\downarrow0$, $\rho'\uparrow\rho$, the resulting coefficient before the fourth gain is bounded by
\[
 K_3=\frac{2F(\Theta/\rho)}{\rho}
   +2\int_{0<c<b<a<\rho}
     \frac{f((\Theta-a-b)/c-1)-f((T_3-a-b)/c-1)}
          {ab c^2}\,da\,db\,dc.                                      \tag{6}
\]
Section 4 bounds the integral at zero.

On $T_3>a+b+3c$ expand the last negative term once more down to $h$. Use a lower at $h$ and uppers at each fourth mark $d<c$. The same calculation with cap $T_3$ on every child reproduces the preceding bound by the differential equations, since $T_3-a-b-c>2c$. On selected cells raise the upper level to $T_4>T_3$ by a subset of the four marks containing the fourth, of total $j$ with $T_4\le v(j)$ and the strict complement square tests (5) on omitted marks at that cap. All full square tests hold already at the preceding cap. The remaining sieve suffix has argument greater than 1. This saves
\[
 G_4=2\int_{\rm selected}
 \frac{F((T_3-a-b-c-d)/d)-F((T_4-a-b-c-d)/d)}
      {abc d^2}\,da\,db\,dc\,dd.                                     \tag{7}
\]
The cells used below are bounded away from zero. The count of primes in (1) before the factor $\log(N-pr)/S$ is bounded by $\mathscr S(\rho')$ since $N-pr\ge c_* x$. Consequently $K_3-G_4$ is an admissible limiting upper coefficient. The positive margin in §4 absorbs any fixed tolerances and the factor $\log(2x)/L=1+o(1)$, leaving the additive logarithmic error claimed in (1).

## 4. Independent arithmetic enclosure

WZS (4.7) gives 3.391366285 after division by two. Their [V8 supplement](https://zenodo.org/records/24737727), zip SHA-256 6627cea1776aa2749c6024c5e88d7ce8a76d931dc9ee070d1a75d3a0d160f116, contains base.py, four_endpoint.py and two numerical transcripts. I read the source and transcripts. For the bound here I implemented [four-mark-check.py](four-mark-check.py) separately with a different recurrence, simplification (3), and different meshes. Its SHA-256 is 54055809ABA6103F659D0842FE606610FF48E6981AB2DC176D836C0D01C246F7. It requires Python 3 and NumPy.

**Table.** Use $H_0=20480$, $Z=10^{14}$ and the grid $i/H_0$ through 12. All values are enclosed after scaling by $Z$. For $F$ past 3 and $f$ past 2 integrate the delay equation over a grid cell by the trapezoid rule on the delayed function. Both second derivatives are at most 3 in absolute value on each smooth unit branch, since the function and its first derivative have modulus at most 1 and the differential equations give $s F''=f'(s-1)-2F'$, and similarly for $f$. Thus after multiplication by $2H_0 Z$ the quadrature error is at most $Z/(2H_0^2)$. Writing $Y$ for the current function and $Y'$ here for the *other* function, the integer numerator before division by $2i$ is bounded on either side using
\[
 2(i-1)Y_{i-1}+Y'_{i-H_0-1}+Y'_{i-H_0}
                  \ \pm\ \lceil Z/(2H_0^2)\rceil .
\]
Use the corresponding enclosure endpoints and round outwards. Above 12 both functions lie between $f(12)$ and $F(12)$ by monotonicity.

**Triple integral.** Take $m=4992$, $h_0=\lceil m/100\rceil/m$. The initial term of (6) is bounded by $2(1+(\Theta/\rho-3)^2/4)/\Theta$, using $f(t)\le(t-2)/2$ for $2\le t\le3$. Write $\Delta=F-f$. For $s\ge3$, $s\Delta'(s)=-\Delta(s-1)-\Delta(s)\le-2\Delta(s)$. Since $T_3-a-b\ge\rho$, both arguments in (6) are at least $(\rho-h_0)/c\ge10$ for $c\le h_0$. The tail is at most
\[
       100\Delta(10) h_0\,17/(\rho-h_0)^2
\]
after integrating $\tfrac12\log^2(\rho/c)$ and using $\log(\rho/h_0)<3$. Elsewhere use cells of width $1/m$, with all cap arithmetic on scale $256m$. This resolves $\rho$ and $\mu$ exactly. Lower bounds on $v$ use the lower end in the increasing term and the upper end in the decreasing one. To activate a gated branch use the lower cap and upper wall strictly. For upper bounds reverse both choices and retain possible equality.

Let $A$ be $\Theta$ rounded up on the cap scale, $B$ the lower cap, $s=a+b$. The difference $f((A-s)/c-1)-f((B-s)/c-1)$ increases in both $s,c$ while the second argument exceeds 2, then decreases in both after it falls below 2. Indeed on $(2,\infty)$ both $f'$ and $(t+1)f'(t)$ are nonincreasing, from $tf'(t)=F(t-1)-f(t)$. For a cell crossing the kink the maximum is bounded by $f(2+(A-B)/c_*)$ where $c_*=\max(c_{\min},(B-s_{\max})/3)$. Moving toward the upper corner or the lower corner reaches a kink without reducing the difference, and any such kink has $c\ge c_*$. Bound $abc^2$ using the lower endpoints. The ordered volume fraction is $1/6$ if all three cell indices coincide and $1/2$ if exactly two coincide. Round the scaled contribution of each cell up.

**Fourth gain.** Take $m=1024$. Use strictly decreasing disjoint cells with lower indices at least $\lceil m/500\rceil$ and upper endpoints at most $\mu$. Check the lower bound on $T_3$ strictly exceeds the upper endpoint sum for $a+b+3c$. Test the eight subsets containing $d$ by the lower bound on $v$ of their sum, requiring strict complement square tests and a strict improvement on the upper bound for $T_3$. Choose the largest passing lower cap for that cell. Using the upper old cap and lower new one, the difference in (7) is nondecreasing in both $a+b+c+d$ and $d$ since $-F'(t)$ and $-tF'(t)$ are nonincreasing for $t\ge1$. Thus use lower endpoints in both arguments, rounding the first argument up and the second one down for the table. Bound the denominator using upper endpoints and round each scaled saving down. The script omits cells incapable of satisfying the third cap, which cannot overstate a lower bound.

The table recurrence and total sums use Python integers. In the vector calculations each coordinate is at most $256m$, and the products with $H_0$ are below $10^{12}$. The largest numerator factor $2mZ$ is below $2^{62}$, since function differences are bounded by 1. The denominator products are below $6\cdot 1000^4$ for the triple grid and $201^5$ for the fourth grid. A per-slice check precedes summation in signed 64-bit arithmetic. The only floating-point output is a final display of fractions.

Running `py -3 -X utf8 -B four-mark-check.py` gave exit code 0. The scaled compact contribution for (6) was $6089533706474$, the scaled lower saving was $1461177207125$, and the rational enclosures give
\[
 K_3\le \frac{311003488071784562174371}{91316809150000000000000},\qquad
 G_4\ge \frac{11689417657}{800000000000},
\]
\[
 K_3-G_4\le
 \frac{619338375340421851444867}{182633618300000000000000}
      =3.3911520841857\ldots <3.391153 .
\]
This arithmetic checks the coefficient for the stated conditional estimate. It does not check K5's proof or establish a prime-pair asymptotic.
