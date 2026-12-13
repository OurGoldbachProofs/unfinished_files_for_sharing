# Independent audit of the four-mark rectangle and pair bound

Audit 90, first assignment, dioph. Paper and numerical review on the local Windows checkout. All seven audit digests matched before the checks. The reviewed [four-mark-row.md](four-mark-row.md) has SHA-256 3ee6bf893cc338bf6d5e7d0654d0161370681e69cfff41d23c9a1e46e48a5148 and [four-mark-check.py](four-mark-check.py) has SHA-256 54055809aba6103f659d0842fe606610ff48e6981ab2dc176d836c0d01c246f7.

**Verdict.** The rectangle bound with coefficient $3.391153$ passes subject to Karalis–Cleveland Proposition 7.1 as stated. So does the indicated upper bound for the ordered distinct-pair statistic using the separate summable-tail result. In fact the same reasoning gives
\[
  \limsup_{N\to\infty,\ N\ {\rm even}}\frac{Q_N}{V_N}
  \le K_{\rm cert}=
  \frac{619338375340421851444867}{182633618300000000000000}
  =3.391152084185707\ldots .
\]
The infimum over larger **fixed** coefficients is taken after the limits. At an individual rectangle the proof gives every coefficient strictly larger than $K_{\rm cert}$ with an additive error of any fixed inverse-log order. I do not get this endpoint rectangle estimate with the same error. There is no estimate at coefficient one or a resolution of the fixed-even problem here.

## 1. Source interface

* Wang–Zhu–Song, local text, arXiv 2612.04863v1, text digest d4bda87e26f08507e2169f6c1b26f3c1a430a3c95783ada23e465acdcace3825. I checked pp. 3–6, in particular (3.1), (3.6)–(3.10), pp. 7–10, Lemmas 3.3–3.6, and pp. 16–18, (4.1)–(4.7). The original Proposition 4.1 covers the product families described there. Extending to arbitrary right arrays needs the distribution and support argument below.
* Karalis–Cleveland, local text, text digest cd2a94615bd8ed1779b2bbb10b208291aaae93fc66cc0641f1f3881cec2bded4, pp. 17–18, lines 1615–1712 on its notation, uniformity, Proposition 7.1 and (7.1). This audit takes that proposition as an input. I did not re-audit its spectral proof or invoke a WZS theorem for residues outside the hypotheses of the distribution input.
* Iwaniec, *A new form of the error term in the linear sieve*, local scan, digest a6a962b15345953fe522160e0323df2bee9b29a93102c9fba2ad2c9b047d70e9. See printed p. 313, Lemmas 2 and 3, especially (12) and (13). The actual odd/even cube supports are given immediately above those lemmas. The strict level and the range for the lower density matter here.

Set $N=2x,\ L=\log x,\ X=PM\asymp x$. Write $J\subset(P,2P]$ for the prime interval and $E\subset(M,2M]$ for the arbitrary row set, and use $C=|E|\#(J\cap\mathbb P)$. If a closed lower endpoint is used, an isolated first or second coordinate costs $O((M+P)L)$ after the log weight, negligible since both scales have fixed positive lower exponents. The product of the arrays is supported in the rectangle with $c_*x\le N-pr\le 2x$. This excludes a zero difference and guarantees that a prime complement passes the cutoff for sufficiently large $x$.

Apply K5 at its scale $X$, residue $N$, say with shift parameter $B=1$ since $2x\le X\log X$ eventually. Its first array on $(P,2P]$ is the indicator of the prime interval, which has the required common Siegel–Walfisz data including the auxiliary exclusion $(n,d)=1$ by the statement immediately preceding Proposition 7.1. $P\ge X^{\epsilon_*}$ gives primes strictly above $X^{1/(\log\log X)^3}$. The right array $1_E$ is independent of the first coordinate and the modulus coefficients. K5 allows it without a distribution hypothesis. The weaker right roughness $P^-(r)\ge y=\exp(L^{1/10})$ is for changing the principal term. In general it would not certify K5 roughness for the first coordinate.

For $p_0=\log_xP$ and modulus exponents $i,j,k$, the four leading inequalities, all requiring strict room, are
\[
 i\le p_0,\quad 2p_0+j+2k\le1,\quad
 p_0+i+5j+2k\le57/32,\quad 2p_0+i+4j+3k\le2 .
\]
Indeed $|N|^{7/32}$ costs $7/32+O(1/L)$, while WZS (3.1) has a different fourth expression. The actual exponents on the right lose respectively $\varepsilon,8\varepsilon,15\varepsilon,15\varepsilon$ in K5 coordinates. Empty groups can take $Q_i=1/2$ since that dyad contains 1. The coprimalities required of each coefficient hold by sieving only at primes outside $N$. No pairwise coprimality restriction is needed on the three groups. The total change from using powers of $x$ instead of $X$, with fixed proportional dyads, is $O(1/L)$.

## 2. Reconstruction of the level switch

Use the reviewed $\rho=19/96,\ \mu=25/128,\ H=153/256$. The two lines of $v$ intersect at $\mu$ with value $H$. The line $(32-34t)/39$ is strictly above their lower envelope by comparison at $\mu$ and the slopes to either side. Also $(66-34t)/107>H-3t/8$ for $t\ge0$. If $a\le\mu$ then $1-2b,1-2c\ge1-2\mu>H$ and $v(b)\le v(a)$. The larger $W$ candidate is $W(c)$, and an inactive value below $(1+a)/2$ is dominated by $v(a)$. This recovers (3), including the gates on $a+c,b+c$. Above $\mu$ only $v(a)$ is required by WZS (4.1).

For a cap $1/2<T\le H$ let $V=2T-1,\ U=(57/32-2T)/3$, $D=T-4\delta$, $A_0=p_0-\delta$. We have $V\le U$, $3T+U\le509/256$, and $V\le j\le U$ exactly when $T\le v(j)$. Take $0<\delta\ll\epsilon_*,1$ and use $p_0\le .334$ for sufficiently large $x$. I checked all three allocation cases.

1. For a prescribed middle group of exponent $j$, when $D-A_0-j\ge0$, put the complement into capacities $A_0,D-A_0-j$. The remaining capacity sum is at least twice the size of the next item by (5), so one bin accepts it. For an initial segment of marks (5) follows from (4). For the noninitial pairs it requires exactly $a+2b+c$ or $2a+b+c$ below the cap. For a selected fourth subset every omitted mark is tested separately. Thereafter each residual test is the full square test. At the resulting capacities the last three left sides are bounded by $2D+2\delta-j,\ 2D+\delta+3j,\ 3D+2\delta+j$. Available margins are at least $6\delta,7\delta,10\delta$ respectively, while the first inequality has margin $\delta$.
2. If $D-A_0-j<0$ use the full square tests with capacities $A_0,D-A_0$, and put $k=0$. Here $0<D-A_0<j$, the second bound becomes $p_0+D+\delta<.94$ and the last two bounds from case 1 apply with $j$ replaced by $D-A_0\le U$. There is no use of a lower bound $V$ on this replacement.
3. At $T=W(c)\ge(1+a)/2$ with $a\le\mu$, $a\le V$ and $U-V=c$. The outer capacities are $A_0,D-A_0-V$, both positive, and $D-V\ge1-H-4\delta>2\mu$ for small $\delta$. The middle bin takes $a$ and an outer bin takes $b$. If the remaining items all fit, evaluate the upper bounds at the capacities with $j=V$. At the first failure, an item $t\le c$ takes the middle load to $j'\in(V,U]$. Before this, if the outer loads are $i,k$, then $i+t>A_0$ and $i+j'+k+t\le D$, so $k<D-A_0-j'$. Freezing the middle bin leaves the two outer capacities of case 1 with the previous loads still admissible. The remaining insertions are justified by the full square tests.

At fixed positive cutoff $h$ and $\rho'<\rho$, one or two initial marks can use $v(a)$ because $v(a)\ge1/2+\min(h/2,.09)$ and $v(a)>3a$ there. For the three-mark lower keep only $T_3>a+b+3c$. At a fourth child $d<c$ this already implies $a+b+c+2d<T_3$. Thus all the marked squares have room on compact pieces. A residual cube test implies that square, and at the following untested index the preceding cube bounds the new square since primes descend. For the lower sequence the initial square is automatic at residual argument $>2$. At argument $\le2$ one uses zero. For the upper at $1<s<3$ the support automatically cuts off at the **cube root of the residual level**. Keeping that level unchanged is essential. The density may also be read at $s=3$ with the shortened cutoff by Mertens.

Pick $\delta$ below the compact margins. With at most $R$ coarse labels, aperture $\omega$ per slot and a small-prime factor of exponent $\epsilon_0$ in the last group, the change in each left side is at most $8R\omega+3\epsilon_0+O(1/L)$. Taking $\epsilon_0\ll\delta$, then $\xi\ll h,\epsilon_0$ and $R=\lceil .61/\xi\rceil+1$, then $\omega\ll\delta/R$ makes the change smaller than $\delta/2$. Choose $15\varepsilon<\delta/2$ with slack and $\varepsilon\le .01$. Thus all four physical K5 tests hold, including the extreme $P=X^{1/3+o(1)}$. The small cutoff term without a mark uses the ordinary product bound through $.49$ as described next.

## 3. Uniform passage to the main term

At level $x^{.49}$ the [two-array argument](mu-window.md) §2.1 applies with arbitrary $E$. For a dyadic primitive conductor $R_1\ge L^B$, with the complementary modulus fixed, the multiplicative large sieve bounds the character error by
\[
 \ll x/R_1+\sqrt{xP}+\sqrt{xM}+R_1\sqrt x .
\]
The last three terms save fixed powers. The remaining modulus factor costs $O(L)$ after summing reciprocals of its totient. Take $B$ large for the first term and use Siegel–Walfisz on the prime array for smaller conductors. This argument and the subsequent K5 estimate need no regularity of $E$.

At a sieve prime $\ell\nmid N$ put $g(\ell)=1/(\ell-1)$ and use zero at excluded primes. The inverse-product condition is uniform by comparison with all odd primes. With the binary series of [ford-window](ford-window.md),
\[
 V_N(x^u)=\prod_{\ell<x^u}(1-g(\ell))
      =(1+o(1))\frac{S(N)e^{-\gamma}}{uL}.
\]
This follows by factoring out $\prod_{\ell<x^u}(1-1/\ell)$, including the missing factor 2, and controlling the factors of $N$ above $x^u$. The usual dimension-one estimates for the upper and lower cubic weights apply at fixed positive exponents by Iwaniec (12) and (13). Normalized $F,f$ here are the usual functions divided by $2e^\gamma$. They approach the same constant $1/(2e^\gamma)$.

I checked the transfer in WZS Lemmas 3.3–3.6 directly for this rectangle.

* A first omitted prefix in the upper sieve has odd length, in the lower sieve even length. The unrestricted continuation contributes a product of survival factors over smaller primes. Hence the difference between the Rosser density and the exact survival product is a sum of one sign, positive for the upper and negative for the lower. Restricting to suffix-sieve primes at least $w=x^\xi$ and multiplying by $V_N(w)$ keeps only omitted prefixes above that threshold. This decreases the upper and increases the lower. The same decomposition with hit indicators supplies the one-sided inequalities on the coarse primes.
* A fixed coarse divisor term with the exact avoidance of primes below $w$ counts a nonnegative set before its sign. It therefore admits outer covers for positive terms and inner covers for negative terms in an upper estimate, with both reversed in a lower estimate. Use the descending slots directly with their ordering inequalities, or label and sort and divide by the two factorials as in WZS (3.17). In the former convention an admissible distinct tuple occurs once. A boundary cell has reciprocal mass controlled after summation by the fixed-width strips around finitely many nonconstant affine walls, giving $O_{h,\xi,\delta}(\omega)+o(1)$. This is a density comparison after distribution, without asserting cancellation on an unweighted unknown boundary subset.
* Assign the labelled slots by one admissible representative in each retained box. The coefficient of each group is the number of prime tuples there of the given product. It is bounded by $R!$ by unique factorization. These are independent coefficients on three factors. Restore the small primes with upper or lower weights according to the coefficient sign. Their convolution into the third factor retains the fixed bound by the disjoint supports. The coarse absolute density costs $O_h(1/\xi)$, by the marked reciprocal mass and the product of $1+g(\ell)$ from $w$ upwards. The restoration error relative to $S/L$ therefore costs $O_h(\xi^{-2}e^{-\epsilon_0/\xi})+o(1)$. The fixed choice of parameters and the subsequent order of limits allow this and the boundary error to be arbitrarily small.
* Even with coincident labels the Cartesian convolution counts the prescribed tuples. To return to distinct coarse labels remove moduli $\ell^2 k\le x^{.61}$ with $\ell\ge x^\xi$. A value $pr$ has $O_{\epsilon_*}(1)$ representations by its possible large prime divisors. The total multiple-count cost for each $\ell$ is $O_{\epsilon_*}((xL+x^{.61})/\ell^2)$, up to fixed tuple constants. Here one sums $x/(\ell^2 k)+1$ over $k\le x^{.61}/\ell^2$. The principal sum uses $\varphi(\ell^2k)\ge\varphi(\ell^2)\varphi(k)$. Both errors are smaller than any fixed inverse-log target after summation.
* On all remaining squarefree moduli coprime to $N$, the principal contribution in K5 has denominator $\varphi(d)$. Replacing its numerator by $C$ costs at most a fixed multiple of $\sum_{p,r}\sum_{\ell\mid pr}L/\ell\ll xL^2/y$, because every prime factor is at least $y$. This is where the weaker right roughness suffices. The only dyadic subdivisions of the modulus groups cost a fixed power of $L$. K5 permits any prescribed logarithmic saving after accounting for these subdivisions, the bounded coefficients and the final log weight.

Thus the approximation errors in density multiply $C$. Only the distribution, repetition and principal corrections need additive $O_A(xL^{-A})$ precision. This distinction is necessary for an arbitrarily sparse $E$. The nonnegative right-weight case follows by integrating indicators of its level sets with an error scaled by the supremum. A new restriction depending jointly on $p$ and $r$ must be accounted for separately. In the five-prime application one may take the smallest prime on the first side. On a fixed positive exponent domain it is below the upper bound on $P$ and the others give a bounded right multiplicity. If treating sorted boxes, a comparison against the first coordinate can be removed on boxes touching an equality plane by the enlarged-box upper bound and the vanishing harmonic volume of its strip.

## 4. Buchstab expansion and endpoint limits

The normalizing coefficient at residual exponent $R$, cutoff $u$, is $2F(R/u)/u$ or $2f(R/u)/u$ in units of $CS/L$. In particular this is half the coefficient in the WZS convention with $C(N)=S(N)/2$. Write $a>b>c>d$ for prime exponents here. The first three Buchstab steps have signs $+,-,+,-$, at cutoffs $h,h,h,c$. With $\Theta=299/500>3\rho$ the reference levels telescope by
\[
 \frac{d}{du}\frac{F(R/u)}u=-\frac{f(R/u-1)}{u^2},\qquad
 \frac{d}{du}\frac{f(R/u)}u=-\frac{F(R/u-1)}{u^2}
\]
on $R/u>1$ and $R/u>2$ respectively. The reference three-mark lower may itself be zero and only the first identity is needed at its parent. Near zero the actual and reference residual exponents for the first three terms are bounded below independently of $h$ by $v(a)-2a\ge\rho$ or the corresponding unmarked and reference bounds. The exponentially small difference of their functions absorbs $h^{-1}\log^2(1/h)$. The remaining difference is exactly (6) in the reviewed paper. $H<\Theta$ ensures its integrand is nonnegative.

On the compact positive three-mark lower expand the negative parent into a negative lower at $h$ and positive upper children at $d$. The second differential identity at the old cap is legitimate because $T_3-a-b-c>2c$. A child has residual argument $>1$ even before improvement. Its cap increase reduces the upper charge by the difference in (7) with multiplier 2. The selected cells are fixed, disjoint, and bounded below in $d$. The smallest permitted index in the fourth computation is 3, so one can take $h<3/1024$ and $\rho'>\mu$. The affine activation and strict margin strips can be removed first and restored in the limit. At inactive or borderline branches use the old positive-level estimate or a zero lower as appropriate. The strict subset tests on the selected fourth cells are checked in §5.

Take the large-$x$ limit with all parameters fixed, then exhaust the compact regions and pass to the limiting caps, then send $h$ to zero and $\rho'$ to $\rho$. Equivalently for a fixed target margin choose all approximations sufficiently fine before taking $x$ large. The integral near zero is bounded as in §5. Multiplication by $\log(N-pr)/S\le (L+\log 2)/S$ costs only a vanishing relative error. This proves the stated family of fixed rectangle coefficients.

## 5. Independent numerical and rounding audit

The two Python calculations below use Python 3.12.10 (64-bit) and NumPy 2.4.4. Before starting, I checked that the original script has no external operations, uses at most $137989180$ ordered triple cells and $\binom{197}4=60862165$ strictly ordered fourth cells. Its largest single leading-index slice is bounded by $440391$ and $1235780$ entries respectively. The host had over 27 GiB of free physical memory. The original entry point ran locally with exit code 0.

~~~powershell
Set-Location 'reports/abc-20261212-r5/C-oai-0a7d702b/v3/scout'
py -3 -X utf8 -B four-mark-check.py
~~~

The printed exact values were

~~~text
triple 4992 gap 28257/10000000000000 small tail 18734391/13747562500000 interior 6089533706474
fourth 1024 gain 1461177207125
three 311003488071784562174371/91316809150000000000000 3.4057638562569568 four 11689417657/800000000000 0.01461177207125 upper 619338375340421851444867/182633618300000000000000 3.391152084185707
~~~

The original line 169 asserts only $K_{\rm cert}<3.392$. I checked the stronger target by rational subtraction, giving
\[
 3.391153-K_{\rm cert}
   =\frac{167258478048555133}{182633618300000000000000}>0.
\]

**Function table.** Write $H_0=20480$, $Z=10^{14}$. On the unit branches the initial $F=1/s$ and $f=0$ and the delayed derivatives $sY'=Y_{\rm other}(s-1)-Y$ give $|Y|,|Y'|\le1$. The second derivatives have modulus bounded by 3 by another differentiation, including the initial branches on $s\ge1$. The trapezoid error on a step is at most $3/(12H_0^3)$. Multiplying by $2H_0Z$ gives $Z/(2H_0^2)$, so the ceiling in the script suffices. No cell straddles a nonsmooth integer. The recurrence is monotone in the input ordinates and divides by $2i$ with outward rounding. For arguments past 12, the bounds $f(12)\le f(s)\le F(s)\le F(12)$ justify both clipped table lookups and the switched bounds.

**Triple cells.** The initial term uses $\Theta/\rho\in(3,4)$, $f(t)\le(t-2)/2$ on $[2,3]$ and integration of $(sF)'$. With $\Delta=F-f$, $s\Delta'=-\Delta(s-1)-\Delta(s)\le-2\Delta(s)$ for $s\ge3$. For $h_0=50/4992$ and $c<h_0$ the smaller argument of $f$ is at least $(\rho-h_0)/c>10$. Its gap from the larger function is bounded by $100\Delta(10)c^2/(\rho-h_0)^2$. Integrating $1/(ab)$ gives $\tfrac12\log^2(\rho/c)$. After the outer factor 2 the integral up to $h_0$ uses $\log^2(\rho/h_0)+2\log(\rho/h_0)+2<17$. The script verifies $\rho/h_0<e^3$ by ten positive terms. I reproduced the tabulated gap and the exact tail.

On the main grid $m=4992$ both $\rho m$ and $\mu m$ are integers. The cap routines use outward choices in both pieces of the minimum, the maximum and the activation gates. At a gate the lower candidate needs a strict pass against the upper wall, while the upper candidate retains equality against the lower wall. The branch at $a=\mu$ can ignore that face for integration. For the upper difference in (6) put $s=a+b$, replace $\Theta$ upwards by $A$, $T_3$ downwards by $B$. For arguments $t>2$, $tf'(t)=F(t-1)-f(t)$ is nonnegative and nonincreasing. Thus both $f'$ and $(t+1)f'$ are nonincreasing. The difference increases in $s,c$ until the smaller argument reaches 2 and decreases afterwards. If the cell crosses that kink the maximum is at most $f(2+(A-B)/c_*)$ with $c_*=\max(c_{\min},(B-s_{\max})/3)$. The three program branches and the zero clamp implement these upper choices. Denominators use lower endpoints. For coincident coordinate cells the ordered volume is $1/2$ or $1/6$ according to multiplicity, giving exactly the divisor in the upward cell rounding.

**Fourth cells.** Here $m=1024$ and $\mu m=200$. The triangular indices generate strictly decreasing disjoint cells only. The short loop bound on the third index can safely omit other cells because each retained gain is nonnegative. The test against $a+b+3c+5/m$ uses the lower cap and the three lower endpoints in $a,b,c$. For each of the eight subsets including the last slot, the cap lower bound uses the lower packed sum for the increasing line and the upper packed sum for the decreasing line. Each omitted slot in descending order checks the latter sum plus the preceding omitted upper endpoints plus twice its own upper endpoint. Strict comparison to the old upper cap and every wall establishes the required slack. The maximum over passing constant levels is valid throughout its cell.

For $s=a+b+c+d$ and $A<B$ the saving $F((A-s)/d)-F((B-s)/d)$ decreases when $A$ increases or $B$ decreases. Both $-F'$ and $-tF'$ are nonincreasing on $[1,\infty)$ by the explicit initial function and $-tF'=F(t)-f(t-1)$ thereafter. Hence lower endpoints of $s,d$ give a lower bound. Rounding the old argument up and the new argument down, applying the corresponding lower and upper function enclosures and clamping at zero can only lower the saving. Upper endpoints in the denominator and downward rounding are correct. Cell widths against the triple or fourth denominator leave precisely the factor $2m$ in both codes.

**Integer safety.** The recurrence and full totals use Python integers. In the vector expressions even $3(256m)H_0<10^{12}$ on these grids. Function differences are at most $Z$ in scaled units, verified also by the independent table. $2mZ<2^{62}$, and denominators are below $6\cdot1000^4$ and $201^5$. All cell contributions are nonnegative. The original script checks the slice length times the maximum with Python integers before each signed 64-bit sum. Decimal printing is outside the inequalities.

**Independent reproduction.** The code in §7 instead traverses the triple domain by its last index and the fourth domain by its fourth index, calculates caps in units $1/(8m)$, and forms each complement test by summing independently over the omitted labels. The common precision and reference rounding allow comparison of all scaled totals. In my first exploratory fourth pass a reversed triangular-index offset admitted unordered cells and produced the invalid gain integer 1555768128025. I corrected the offset to the strict upper triangle and added the order assertion. The original program already used the strict ordering. The corrected independent pass gave exit code 0, $137989180$ triple cells, $39770694$ fourth cells passing the strict three-mark condition and $16189501$ with an accepted improvement. Its interior integer 6089533706474, saving integer 1461177207125, two rational bounds and final difference all agree with the original entry.

## 6. Passing to rows and ordered pairs

For one fixed band $b_j<u\le 2b_j$, partition $r$ into $O(L^4)$ intervals $[l,h]$ with $h/l\le1+L^{-3}$. Use the common enlarged prime interval $(x/(2h),x/l]$ split into at most two dyads. It gives $N-pr\gg x$ throughout each rectangle, and its prime count is $(1+o_j(1))m_r$ uniformly by PNT. Each prime scale lies above a fixed positive power and below $x^{.1663+o(1)}$. For any fixed $K>K_{\rm cert}$ choose a rectangle coefficient strictly between them. Select exactly the $y$-rough rows with $F_r>K m_r$ inside each interval as $E$. Uniformity in $E$ permits this choice even though it uses the observed rows. The strict margin absorbs the enlarged prime count. Increasing the logarithmic accuracy to cover the intervals proves
\[
 \sum_{r\ {\rm in\ band},\,P^-(r)\ge y}(F_r-Km_r)_+\ll_{A,j,K}xL^{-A}.
\]
This is an aggregate excess bound with possible exceptional rows.

By [prime-row-tail §3](prime-row-tail.md) and [scale-tail §5](../round2/scale-tail.md), at fixed $j$ we have $F_r/m_r\ll_j\log L$, and the nonrough rows have $W_jm_r$ mass in units of $\Pi$ bounded by $O_j(L^{-9/10})$ plus a power-saving endpoint error. Their second-moment contribution is negligible. On the rest $W_j\le\tau(r)^2$, so $\sum W_j^2 m_r\ll xL^{16}$. Cauchy on the excess gives a weighted excess at most $O_j((xL^{16}\log L\cdot xL^{-A})^{1/2})$. Taking $A>24$, the inequality $F_r^2/m_r\le K F_r+(F_r/m_r)(F_r-Km_r)_+$ and the established first moment give $Q_j\le K V_j+o_{j,K}(\Pi)$. Only an upper bound on ordered distinct pairs is required at this step.

Sum finitely many bands first. Use [the distinct-pair tail, §§2–4](../round2/scale-tail.md) to bound the omitted part by $O(\Pi\sum_{j\ge J}\sqrt{b_j})+o(\Pi)$. This avoids any uniform distribution assertion as the lower exponent vanishes. Adding the diagonal on every scale would be invalid. The positive limiting mass of $V_N/\Pi$ permits taking the upper limit, then $J\to\infty$ and the infimum over fixed $K>K_{\rm cert}$. This argument needs no independence of the two slopes. It gives no estimate on the centered simultaneous-prime discrepancy at the accuracy needed for Goldbach.

## 7. Self-contained arithmetic rerun

With the same local working directory and Python environment as in §5 the following PowerShell snippet runs the independent check from this file.

~~~powershell
$body = Get-Content -LiteralPath 'audit-four-mark-row.md' -Raw -Encoding UTF8

~~~

~~~python
import numpy as n
from fractions import Fraction as R
from math import comb
H,Z=20480,10**14
def tab(sign):
 T=[[0]*(12*H+1) for _ in range(2)]
 def rd(v,b):return -sign*((-sign*v)//b)
 for j in range(H,3*H+1):
  T[0][j]=rd(H*Z,j)
 e=(Z+2*H*H-1)//(2*H*H)
 for r in range(2,12):
  for l in range(1,-1,-1):
   if r+l<3:continue
   Y,L=T[l],T[1-l]
   for j in range(r*H+1,(r+1)*H+1):
    Y[j]=rd((2*j-2)*Y[j-1]+L[j-H]+L[j-H-1]+sign*e,2*j)
 return [n.asarray(v,n.int64) for v in T]
Fu,fu=tab(1)
Fd,fd=tab(-1)
assert min(Fd[H:])>=0 and min(fd)>=0
assert max(Fu)<=Z and max(fu)<=Z
assert (Fu>=Fd).all() and (fu>=fd).all()
print("gap",Fu[10*H]-fd[10*H],"err_table",max(Fu-Fd),max(fu-fd),flush=True)
def bounds(m,i,j,k,up):
 # cap units 1/(8m), with 25/128 and 153/256 on the grid
 def v(x,y):
  return n.minimum((m+x)*4,(57*m)//8-12*y)
 if up:
  w=lambda x,r: v(x+r,x)
  A,B,C=i,j,k
 else:
  w=lambda x,r: v(x,x+r)
  A,B,C=i+1,j+1,k+1
 basic=w(i,1)
 rich=n.maximum(w(i+j,2),w(i+j+k,3))
 rich=n.maximum(rich,153*m//32-3*C)
 for s,gate in ((i+k,A+2*B+C),(j+k,2*A+B+C)):
  # for upper endpoints count equality as admissible
  candidate=w(s,2)
  rich=n.maximum(rich,n.where(candidate+int(up)>8*gate,candidate,0))
 return n.where(128*i<25*m,n.maximum(rich,basic),basic)
m=4992
r0,r1=(m+99)//100,19*m//96
i0,j0=n.triu_indices(r1-r0)
i0,j0=r1-1-i0,r1-1-j0
theta=(299*256*m+499)//500
def ceilratio(a,b):return (a+b-1)//b
def upper(t):
 return n.where(t>12*H,Fu[-1],fu[n.clip(t,0,12*H)])
total=cnt=0
for k in range(r0,r1):
 keep=(j0>=k)
 i,j=i0[keep],j0[keep]
 B=32*bounds(m,i,j,k,False)
 s=256*(i+j)
 c=256*k
 # Kink first, below second, above third
 hot=B-s-512>=3*(c+256)
 cold=B-s<=3*c
 arg=2*H+ceilratio(3*H*(theta-B),n.maximum(3*c,B-s-512))
 arg[cold]=ceilratio((theta-s[cold])*H,c)-H
 arg[hot]=ceilratio((theta-s[hot]-512)*H,c+256)-H
 sec=n.zeros_like(arg)
 sec[hot]=n.minimum((B[hot]-s[hot]-512)*H//(c+256)-H,12*H)
 diff=n.maximum(0,upper(arg)-fd[sec])
 den=i*j*k*k*(1+(i==j).astype(n.int64)+(j==k))*(1+(i==k).astype(n.int64))
 cell=ceilratio(2*m*diff,den)
 assert int(cell.max())*len(cell)<2**63
 total+=int(cell.sum())
 cnt+=len(cell)
assert cnt==comb(r1-r0+2,3)
print("interior",total,"cells",cnt,flush=True)
r,th,h=R(19,96),R(299,500),R(r0,m)
gap=R(int(Fu[10*H]-fd[10*H]),Z)
K=2/th*(1+(th/r-3)**2/4)+1700*gap*h/(r-h)**2+R(total,Z)
print("K",K,flush=True)
m=1024
floor=(m+499)//500
i,j=n.triu_indices(m*25//128-floor,1)
i,j=j+floor,i+floor
assert n.all(i>j)
sets=[]
for k in range(floor+1,25*m//128):
 i1,j1=i[j>k],j[j>k]
 keep=bounds(m,i1,j1,k,False)>8*(i1+j1+3*k+5)
 ii,jj=i1[keep],j1[keep]
 sets.append(n.stack((ii,jj,n.full(len(ii),k))))
A,B,C=n.concatenate(sets,axis=1)
old=bounds(m,A,B,C,True)
gain=ok=tot=0
for d in range(floor,int(C.max())):
 keep=C>d
 a,b,c,o=A[keep],B[keep],C[keep],old[keep]
 tot+=len(a)
 nextcap=n.zeros_like(a)
 for mask in range(8):
  marks=(a,b,c)
  J=d+sum(marks[j] for j in range(3) if mask>>j&1)
  U=J+1+mask.bit_count()
  cap=n.minimum(4*(m+J),57*m//8-12*U)
  omitted=[marks[j]+1 for j in range(3) if not(mask>>j&1)]
  feasible=cap>o
  for l,p in enumerate(omitted):
   feasible=feasible & (cap>8*(U+sum(omitted[:l])+2*p))
  nextcap=n.where(feasible,n.maximum(nextcap,cap),nextcap)
 mask=nextcap>o
 if not mask.any():continue
 a,b,c,o,N=[z[mask] for z in (a,b,c,o,nextcap)]
 ok+=len(a)
 q=8*(a+b+c+d)
 u=ceilratio((o-q)*H,8*d)
 v=(N-q)*H//(8*d)
 assert min(int(u.min()),int(v.min()))>=H
 lo=n.where(u>12*H,fd[-1],Fd[n.minimum(u,12*H)])
 step=n.maximum(0,lo-Fu[n.minimum(v,12*H)])
 cell=2*m*step//((a+1)*(b+1)*(c+1)*(d+1)**2)
 assert int(cell.max())*len(cell)<2**63
 gain+=int(cell.sum())
print("gain",gain,"admissible",ok,"of",tot,flush=True)
out=K-R(gain,Z)
print("final",out,"gap",R(3391153,10**6)-out,flush=True)
assert out<R(3391153,10**6)
~~~
