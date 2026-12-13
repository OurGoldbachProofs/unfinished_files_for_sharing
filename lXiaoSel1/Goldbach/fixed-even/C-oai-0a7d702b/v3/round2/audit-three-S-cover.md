# Audit 67b. Three marked small primes, one cover

Independent paper review by Astra, lean_check, 12 December 2026. I checked the [frozen note](three-S-cover.md), SHA-256 `69a75bcc844c70cef1d7fba895debf9549221ed4dc2fd3dfedfe5e3d7186bd41`, against audit 67. All four fixed inputs matched. I take the [factored divisor estimate](../scout/divisor-with-factor.md) in the range verified by [audit 65](audit-divisor-with-factor.md) as an input. I checked compatibility with [the two upper weights](two-weights.md) and [the four-row identity](four-small.md). Their underlying proofs have separate assignments.

**Verdict.** Formula (3) passes. In units $D_0=xTV_N/2$, the three positive rows **together** cost at most $.002656313935133+o(1)$ for $K\le1.001$, or $.002653792957872+o(1)$ if the companion $K=1.00005$ holds. These bounds cover the uncentered combination and therefore also the centered one. For convenience $.002657+o(1)$ works in either case. Section 5 gives a further centered saving of my own, unnecessary for this verdict.

## 1. Support, ordering and multiplicity

Write $b=.14903$, $g=.42490$, $S=[.09,b]$, $M=[.274,.301]$ and use logarithms to base $x$. In the admitted products, every $SS$ pair belongs to $M$ since its sum is in $[.18,.29806]$. Thus an $SSS$ sum is at least $3(.274)/2=.411>.301$ and hence at least $g$. Also $.09+.274>.301$ forces every $SM$ sum to be at least $g$.

For any unordered triple divisor $d$ from the $S$ factors write its coordinates $a_i$, sum $t$ and minimum $m$. They satisfy
\[
 a_i\in[g-2b,b]=[.12684,.14903],\qquad
 g\le t\le3b=.44709 .
\]
The unmarked part can always be split into two blocks. For row $(3,2)$ these are the two $M$ primes. For $(5,1)$ they are an $SS$ pair and an $M$ prime. For $(7,0)$ they are two $SS$ pairs. Each block together with the same minimum marked prime is a tested subproduct. Thus
\[
 t+2(g-m)\le 1+\log(3/2)/L,\qquad m\ge .13735-O(1/L).
\]
The use of the minimum in both tests is legitimate because the tests are separate. It gives a necessary condition on $d$ alone. The actual residual $k=v/d$ has scale between $x^{.55291}$ and $(3/2)x^{.57510}$ and all its primes are at least $x^{.09}$. The sum $\sum_{f\mid k}\rho_f$ is therefore at least one on each required incidence.

The number of marks on the respective squarefree rows is $1,10,35$. Multiplication by six yields $6,60,210$, dominating $6,30,90$. For the last row there are three possible pairings of the four remaining primes, but these certify the same necessary condition and contribute no multiplicity. The three sets of $v$ are disjoint. Consequently one copy of the enlarged sum over $v,d$ bounds the weighted total. On the right the log can be bounded by $L+\log(3/2)$ because $A_\lambda$ and the residual majorant are nonnegative. This enlargement must precede the signed divisor expansion.

## 2. Simultaneous congruences and coefficient grouping

Each $q$ has its three unique labels and is coprime to $N$. The prime factors of $e$ are $<x^{.003}$ and do not divide $N$, so $(q,e)=1$ and $e\mid N-v$ on the $q$ progression is equivalent to $e\mid (N-v)/q$. The $f$ factors are $<x^{.084}$, hence coprime to both $d$ and $q$. The integer $d$ is also coprime to $e$. Thus the two moduli are $D=df$, $Q=qe$ with $(Q,N)=1$. An incidence requires $(D,Q)=1$ since any common divisor divides $N$. Here that condition is exactly
\[
 (d,q)=1,\qquad(f,e)=1.
\]
The first restriction is real because the interval for $d$ overlaps the first modulus label. Neither $(f,N)=1$ nor $(d,N)=1$ is necessary. The second restriction is the incompatible pair of small-prime conditions encoded by the joint main term.

The signed coefficient on $D$ depends only on $D$ and is obtained by separating primes below $x^{.084}$ from the larger three primes. The coefficient on $Q$ depends only on $Q$ and separates $e$ from the three modulus labels. Both are $x^{o(1)}$ for the specified weights. All order, minimum and sum cuts on the marked primes stay on the first side. The exact support bounds are
\[
 D\le x^{.44709+.168}=x^{.61509},\qquad
 Q\le x^{.50023+.020}=x^{.52023}.
\]
With the factor $r\mid Q$ of exponents $[.149,.14901]$, I obtain
\[
 a_1=1+.149-.61509-.52023=.01368,\qquad
 a_2=2-.61509-2.5(.52023)-.14901/2=.00983 .
\]
At smoothing parameter $.0005$ the two analytic savings in the unimproved version are $a_1/2-.0015=.00534$ and $a_2/2-.002=.002915$. For the sharper assertion use [audit 65, formula (D)](audit-divisor-with-factor.md) at the larger $D$ exponent $.619$ with $(\sigma,\beta)=(.0014,.0015)$. The minimum of $.0014,.004135,.001460$ is $.0014$. After subpower losses this gives the stated $O(x^{.9987})$. This is a single sum with product coefficients. A sum of absolute per-pair discrepancies is not supplied or needed.

The unweighted enlarged sum in (7) is thus
\[
 \frac{x}{2}
 \left(\sum_{d\in\mathcal D,\ q\in\mathcal H,\ (d,q)=1}\frac1{dq}\right)
 \Phi_N+O(x^{.9987}),\qquad
 \Phi_N=\sum_{(e,f)=1}\frac{\lambda_e\rho_f}{ef}.
\]
Indeed the density at a coprime pair is $1/(dfqe)$, and the two unit conditions separate at this stage. The constant $\Phi_N$ is also the average of the two nonnegative weights $\Lambda(N-u)B(u)$ over a complete common period. A shared factor of $e,f$ would divide $N$, impossible since $(e,N)=1$. Thus $\Phi_N\ge0$. One may simply insert its positive upper bound before dropping $(d,q)=1$ in the remaining positive harmonic sum. The bound in [two-weights, (2)](two-weights.md) already contains the entire factor $K$, so there is no second factor from the one-sided estimate on $\lambda$.

By Mertens, $T$ tends to a fixed positive constant even after removing the bounded number of large primes dividing $N$. The product for $V_N$ is bounded below by the product over all odd primes below $x^{.003}$, of order $1/L$ since each factor splits as $(1-1/p)(1-1/(p-1)^2)$. Therefore $Lx^{.9987}=o(xTV_N/L)$ uniformly at fixed coefficient envelopes. The logarithm from the outside of the cover cancels the $1/L$ of the joint estimate. In units $D_0$ the cost is at most
\[
 \frac{6(K+o(1))}{.084}\sum_{d\in\mathcal D}1/d+o(1).
\]
Finally $M_\lambda=T\sum_e\lambda_e/\varphi(e)\ge TV_N$. To see this, take a period divisible by all supported indices and all primes in the cofactor sieve. Average $\Lambda(N-u)$ over its reduced residue classes $u$. A condition $u\equiv N\bmod e$ has probability $1/\varphi(e)$ by surjectivity and $(e,N)=1$. Avoidance at all the cofactor primes has probability $V_N$ by CRT. Pointwise majorization proves the claim. In particular replacing each uncentered positive count by $D_{ij}$ only decreases the combination.

## 3. Cone and orientation of the corner cuts

Set $z_i=(b-a_i)/b$, $s=\sum z_i$, $r=2219/14903$, $\delta=117/14903$. Then $t=3b-bs$ and $m=b-b\max_i z_i$. The two cuts are exactly
\[
 s\le r,\qquad 2\max_i z_i-s\le\delta+\frac{\log(3/2)}{bL}.
\]
In particular the finite endpoint permits a slightly **larger** domain than the limiting one. Its contribution is $O(1/L)$ in harmonic measure. All denominators $1-z_i$ are bounded below by $1-r$. The three deleted open corners $z_i>z_j+z_k+\delta$ are disjoint since $\delta>0$. Each has volume $(r-\delta)^3/24$, either by the submitted change of variables or by integrating $u(r-\delta-2u)$ for $0\le u\le(r-\delta)/2$ with $u=z_j+z_k$.

For the limiting retained region $\mathcal U$, Mertens on fixed positive exponent ranges and $da_i/a_i=|dz_i|/(1-z_i)$ as measures give
\[
 \sum_{d\in\mathcal D}\frac1d
 =\frac16\int_{\mathcal U}\prod_{i=1}^3\frac{dz_i}{1-z_i}+O(1/L).
\]
Each coordinate section for fixed other coordinates is an interval by the linear inequalities. The Mertens error per replacement is uniform and the remaining measures have bounded total mass. The error from any two equal primes is $O(\sum_{j\ge x^{.12684}}j^{-2})$ times bounded harmonic masses. The divisor is unordered, giving $1/6$. This cancels the cover multiplier **once**. Even the bound by the retained volume divided by $1-r$ gives a coefficient below $.002793$ for $K=1.001$.

## 4. Independent exact numerical check

I used slices $u=z_2+z_3$, $v=z_1$, keeping the first $22$ homogeneous degrees. For fixed $u$ the integral over $z_2\in[0,u]$ of the degree-$m$ part of $1/((1-z_2)(1-u+z_2))$ is
\[
 c_m u^{m+1},\qquad c_m=\sum_{i=0}^m \frac{i!(m-i)!}{(m+1)!}.
\]
The outer range is $0\le u\le h$, $a+bu\le v\le r-u$, using $(a,b,h)=(0,0,r)$ for the full simplex and $(\delta,1,(r-\delta)/2)$ for a corner. Here $b$ temporarily denotes the slope. Integrating $v^{j-1}$ and expanding the powers gives the following rational calculation. It uses a different parametrization from the frozen code.

~~~python
from fractions import Fraction as F
from math import comb, factorial as fac
r,d=F(2219,14903),F(117,14903)
K=21
def coeff(a,b,h):
 val=0
 for m in range(K+1):
  cm=F(sum(fac(i)*fac(m-i) for i in range(m+1)),fac(m+1))
  for j in range(1,K-m+2):
   val+=cm/j*sum(comb(j,i)*(r**(j-i)*(-1)**i-a**(j-i)*b**i)*h**(m+i+2)/(m+i+2) for i in range(j+1))
 return val
full=coeff(0,0,r)
corner=coeff(d,1,(r-d)/2)
clip=full-3*corner
tail=r**(K+4)/(6*(1-r))
for value,scale in [(full,1),(corner,1),(clip,1),(clip,F(1,6)),
                    (full,F(1001,84)),(clip,F(1001,84)),(clip,F(100005,8400))]:
    print(value*scale*10**15//1, -(-(value+tail)*scale*10**15//1))
~~~

The homogeneous tail is nonnegative on each region, including the retained region directly, and at most $r^{25}/(6(1-r))<4.12\cdot10^{-22}$. Subtracting the three truncated corners first permits **one** tail bound. My rational enclosures in units $10^{-15}$ coincide with all seven rows of the submitted table.

| Quantity | Lower | Upper |
|---|---:|---:|
| Full integral | 617614956788 | 617614956789 |
| Corner | 131569164566 | 131569164567 |
| Retained integral | 222907463088 | 222907463089 |
| Retained divided by six | 37151243848 | 37151243849 |
| Full, $K=1.001$ | 7359911568401 | 7359911568402 |
| Retained, $K=1.001$ | 2656313935132 | 2656313935133 |
| Retained, $K=1.00005$ | 2653792957871 | 2653792957872 |

## 5. Additional lower bound for the center of the $(3,2)$ row

This section is a separate observation by the reviewer. Only the positive rows are considered. Let $\sigma=1-t$, $c=g-m$ on the limiting retained region, returning to $b=.14903$. Then $m\ge .13735$ gives $2m\ge .27470$, so the marked pairs are in $M$. The two complementary $M$ coordinates may occupy the entire interval
\[
 c\le u\le\sigma-c,\qquad .27587\le c,\qquad
 \sigma-c\le .57510-.27587=.29923.
\]
They both lie in $M$. Their pair is in $G$, each $SM$ pair is in $G$, and all larger subproducts pass. Thus these completions contribute to the $(3,2)$ row. Restrict first to compact interior cuts and shrink the omitted strips after taking the limit. Counting the last prime in $[x/k,3x/(2k))$ for the other four factors of product $k$ gives $(1+o(1))x/(2kL(1-\log_x k))$ there by PNT. Mertens on the remaining coordinates, removal of repeated factors at fixed positive floor, $\log v=L+O(1)$ and the ordering divisor $3!\,2!$ give
\[
 \liminf \frac6{x/2}\sum_{v\in\mathcal R_{32}}\log v
 \ \ge\ \int_{\mathcal U}\prod_{i=1}^3\frac{dz_i}{1-z_i}
        \frac12\int_c^{\sigma-c}\frac{du}{u(\sigma-u)}
 \ \ge\ \frac{2}{.57510^2}\int_{\mathcal U}(\sigma-2c)\,d\mathbf z.
\]
The last bound uses $u(\sigma-u)\le\sigma^2/4$. The nonnegative slack is $b(\delta+s-2\max z_i)$. On the full simplex the means of $s$ and $\max z_i$ are $3r/4$ and $11r/24$. For the second, integrate the inclusion-exclusion tail $\sum_{j=1}^3(-1)^{j+1}\binom3j(1-jy/r)_+^3$. Each removed corner contributes a negative integral $-b(r-\delta)^4/96$ by its volume and mean excess $(r-\delta)/4$. Hence the last lower bound is
\[
 \frac{2b}{.57510^2}
 \left(\frac{r^3}{6}\left(\delta-\frac r6\right)
             +\frac{(r-\delta)^4}{32}\right)
 > .000002734 .
\]
Since $M_\lambda\ge TV_N$, this may be deducted in units $D_0$ from the positive-row bound for $6D_{32}+30D_{51}+90D_{70}$. With $K=1.00005$ the resulting upper coefficient is below $.00265106$ up to $o(1)$. It does not change the uncentered estimate, and the term with coefficient $-6$ on the other row requires its own treatment.
