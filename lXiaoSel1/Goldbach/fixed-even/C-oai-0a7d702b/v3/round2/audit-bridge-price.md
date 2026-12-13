# Audit 74. Numerical lower bounds from the selected triple boxes

Astra, lean_check, 12 December 2026. All six digests in audit 74 matched before execution. The [price script](bridge-price.py) has SHA-256 `096118aba1a2f054d8c1ab44974d0263446b34dd15dd003b3de5f56eb5b8f121`. This is an independent numerical audit. I take the specified per-mark integrand, additive use of the two baseline pieces and the permission to select a fixed union of cells as inputs. The combinatorial justification for those inputs and all final asymptotic losses are outside this review.

**Verdict.** The frozen program gives valid lower bounds for that integral on its selected cells. At $\nu=.14970$ the requested sum is at least $.000689777002350402$. At $\nu=.14964$ it is at least $.000082965909802241$. In particular the latter baseline before this gain is negative. No additional local-price gain has been included.

## 1. Baseline and first replay

I ran the three frozen Python files through their functions, with exit code zero. For each integer $v=10^5\nu$, I used entry 1 (zero-based) of [baseline(v)](paired-baseline.py), the last entry of [boxes(v,75)](paired-boxes.py), then the integer returned by the price script with $(v,10,15400)$. The following are **floors in units of $10^{-18}$**. The baseline subtotal is floored after exact fraction addition.

| $v$ | Baseline $C_2$ | Paired gain | Exact subtotal floored | Bridge gain | Total floored |
|---:|---:|---:|---:|---:|---:|
|14970|−1067948554951282|1239396579851907|171448024900625|518328977449777|689777002350402|
|14964|−1673072853213734|1226738582803921|−446334270409813|529300180212054|82965909802241|

I also read and reran the [independent scalar implementation](audit-paired-boxes-numeric.py) from [audit 55](audit-paired-boxes-numeric.md), SHA-256 `b0e808d1ed63bf50fb317ebe0024cf79edd877148f4e7c5f61ad37130022f488`, with both $v$ values and exit code zero. Its baseline returns $C_2$ at both arguments. The paired result here uses constant density 3125. The optional improved density in that audit is excluded. The two calculations gave the same values.

| $v$ | Permutation-weighted count | Positive weighted count | Weighted gain numerator $Z$ |
|---:|---:|---:|---:|
|14970|78601794|73879425|5013894707233|
|14964|77736936|72868992|4962687639669|

The sign and range checks of audit 55 continue to hold. Both floors are exactly represented on the $400000$ mesh of the convolution recursion. An upper cell at index $i$ includes the previous prefix through $i-a$, while the lower cell stops before $i-a$, where $a=4v$. The bounds on $F_3(1),F_5(1),F_6(1)$ needed for the subtractions use upper prefixes. The lower reflected cross-products have positive coefficients. In the star term $-3k(T_3-2T_4)$ the code takes the upper bound for $T_3$ and the lower bound for $T_4$. No output from the additional local-rule grid is required.

On the paired $10^5$ mesh both cases have $\lfloor(10^5-5v)/75\rfloor=335$. The minimum sum of the first three bin indices is 68 and 69, respectively. Thus $i+j+k+2l\le330$ in increasing order. The reverse implementation enumerates exactly these inequalities. Repeated bins contribute the corresponding fraction of an ordered cell. All ten paired hulls are tested using a worst endpoint price, with zero improvement for a nonqualifying hull. The vector operations fit signed 64 bits by $24\cdot10^6\cdot336^4<2^{63}$. The exact gain equals $6\cdot3125(75/10^5)^4Z/(24\cdot10^6)$.

## 2. Price and box endpoints

Set $M=10^5$. In this paragraph use normalized coordinates and write $[a,A],[b,B],[s,S]$ for a cell in the code. Its third prime coordinate $c'=s'-a'-b'$ lies between $c=s-A-B$ and $C=S-a-b$, while $r'=1-s'$ lies between $t=1-S$ and $T=1-s$. The retained cells satisfy
\[
 \nu\le a\le A\le .154,\quad A\le b<B\le c,\quad
 A+B<.33330,\quad C<.21550,\quad .50001\le s<S\le .520.
\]
This suffices for [the asymmetric four-row region](asym-four.md). The omitted low strip between $.500001$ and $.50001$ earns no credit. Grid ties and the upper endpoint $.520$ are null faces, which can be assigned consistently to the intended open or closed region. A final partial width in $a$ or $s$ is included through its actual length. The $b$ width is always 10 integer units, with the explicit tests on $B$ and $C$ retained. The chosen boxes have disjoint interiors. The linear coordinate change from $(a',b',c')$ to $(a',b',s')$ has Jacobian one.

The [price formula, §§2–3](asym-separation.md) per individual mark, before the factor $3/2$ requested here, is $2(B_{13}+B_3)/E$, $E=.027$. The factor six in that paper's aggregate statistic is already accounted for by its normalization. To check the choice of the price endpoint, write $\epsilon=10^{-5}$, $b_0=\alpha+\epsilon$, $g=.5-\alpha/2-\epsilon$, $t_0=(3g-1)/2$, $r_0=3b_0-g$ and $\delta=1-2g-b_0=\epsilon$. The two expressions used are
\[
 B_{13}=\frac{(1-3g+2b_0)^3}{12t_0(g-t_0)^3},\qquad
 B_3=\frac{r_0^3/6-(r_0-\delta)^3/8}{.065\,b_0^2(g-2b_0)} .
\]
Both increase with $\alpha$ in the entire required range. For the first denominator the logarithmic derivative is $-.75/t_0+.75/(g-t_0)<0$. For the second it is $2/b_0-2.5/(g-2b_0)<0$. Both denominators are positive there. The first numerator increases from a positive value and the second has positive derivative in $r_0>\delta$ since $r_0^2/2>3(r_0-\delta)^2/8$. Thus taking $\alpha=A$ dominates the prices on all $10^{-5}$ cells in the box even with the coarser outer mesh. The exact rational result times $10^9$ is then rounded up.

## 3. Integral directions and sign selection

For $M$-normalized variables as above take $y=\max(\nu,T-.5+B)$. Every actual lower endpoint in $J_{\rm good}$ is at most $y$, and $t>2y$ on this region. The elementary antiderivative gives
\[
 J_{\rm good}\ge\frac1T\log\frac{t-y}{y}.
\]
For the subtracted term use $U=\min(.5-a-b,.520-s+A)$. If $U>b$ and $b<.154$, the program uses
\[
 J_{\rm tr}\le\frac1t\log\frac{U(t-b)}{b(t-U)}.
\]
Indeed $U$ bounds the true endpoint from above, $b$ bounds its start from below, and $1/(z(r'-z))$ decreases as $r'$ increases on this interval. Also $U<t$. A box straddling $.154$ is charged the upper bound on the entire box. If the lower edge is exactly $.154$, the part requiring the charge has zero volume. The other zero cases agree with the empty interval convention.

The two further subtractions are bounded above by
\[
 \frac{1+\log((T-\nu)/\nu)}t,\qquad
 \frac{(T-3\nu)^2}{12\nu^2(t-2\nu)} .
\]
Here $r'\ge.48>3\nu$. Each numerator and denominator is bounded in the safe direction separately. The powers of $M$ in the code follow by substitution of integer endpoints.

For the fixed-point log routine let $z=(x-y)/(x+y)\in[0,1/2]$. The lower powers are obtained by flooring the initial ratio and every multiplication. Upper powers use ceilings throughout. At the end of the eight odd summands the upper power bounds $z^{17}$, and
\[
 2\sum_{j\ge17,\ j\ {\rm odd}} z^j/j
 \le 2z^{17}/(17(1-z^2))\le 8z^{17}/51 .
\]
Thus the two outputs enclose the log times $10^9$, including the tail. The ratio checks succeeded on all reached calls. Multiplication of the difference of the integration bounds by 3.34 and flooring, then subtraction of the other upper costs, gives a pointwise lower bound. For positive retained values the density $1/(a'b'c')$ is bounded below by $1/(ABC)$. Integer cell volume cancels its three powers of $M$. A final floor in $10^{-18}$ units gives the claimed direction. Python integers do not overflow here.

This last argument bounds the integral **on the selected union**, also the integral of a positive part if desired. It does not allow dropping other boxes from a signed integral that is required over the entire region.

## 4. Independent bridge calculation

I enumerated $a,b$ first, obtained the first eligible $s$ directly from $s\ge A+2B$, and used the congruence $s\equiv1\bmod10$. I checked monotonicity at every fine-grid price. For an independent log bound I reduced each positive integer to a power of two times a number in $[1,2]$, then used a downward Horner series through degree 51. At scale $10^{24}$ the resulting bound per elementary log is short by less than 40 units. Indeed the tail with $z\le1/3$ costs less than one unit, the first ratio error changes $2\operatorname{atanh}z$ by at most $9/4$ units, and the coefficient and multiplication errors plus the single floored square are bounded by geometric summation with ratio $1/9$. There are at most 17 such terms per integer log, so a 1000-unit margin suffices.

| $v$ | Eligible boxes | Positive boxes in both runs | Independent downward gain |
|---:|---:|---:|---:|
|14970|2285552|2131173|.000518329048328286600|
|14964|2339030|2178725|.000529300252367653019|

The modest increase over the submitted floors is consistent with the higher scale and smaller series remainder. Here is the independent calculation run locally with exit code zero.

~~~python
from fractions import Fraction as F
from functools import cache
L=10**24
M=10**5
def up(a,b):return (a+b-1)//b
def down(z):return z.numerator//z.denominator
def ceil(z):return -down(-z)
@cache
def ratio2(i,j):
    assert j<=i<=2*j
    t=L*(i-j)//(i+j)
    x=t*t//L
    v=0
    for h in range(51,0,-2):
        v=2*L//h+v*x//L
    return v*t//L
@cache
def ll(i):
    k=i.bit_length()-1
    return k*ratio2(2,1)+ratio2(i,1<<k)
def cost(a):
    b=F(a+1,M)
    g=F(1,2)-F(a+2,2*M)
    s=(3*g-1)/2
    b13=(b-s)**3*F(2,3)/(s*(g-s)**3)
    r=3*b-g
    b3=(4*r**3-3*(r-F(1,M))**3)/(24*b*b*(g-2*b)*F(65,1000))
    return (b13+b3)*F(2000,27)
assert all(cost(j)<=cost(j+1) for j in range(14869,15600))
def run(nu):
    rows={}
    for s in range(50001,52000,10):
        S=min(s+10,52000); T=M-s;t=M-S
        # Each log is between ll/L and (ll+1000)/L.
        R=up((L+ll(T-nu)-ll(nu)+1000)*M,t)
        R+=ceil(F(L*M*(T-3*nu)**2,12*nu**2*(t-2*nu)))
        rows[s]=(S,t,T,R)
    ct=allct=acc=0
    for a in range(nu,15400,10):
        A=min(a+10,15400);Z=ceil(cost(A)*L)
        for b in range(A,33330-A-10,10):
            B=b+10
            for s in range(1+10*max(5000,up(A+2*B-1,10)),52000,10):
                S,t,T,R=rows[s]
                C=S-a-b
                if C>=21550:break
                y=max(nu,B+T-50000)
                assert y<t-y
                V=M*(ll(t-y)-ll(y)-1000)//T
                U=min(52000-s+A,50000-a-b)
                if b<15400 and b<U:
                    assert b<U<t
                    V-=up(M*(ll(U)+ll(t-b)-ll(b)-ll(t-U)+2000),t)
                W=167*V//50-R-Z
                allct+=1
                if W>0:
                    ct+=1
                    acc+=15*(S-s)*(A-a)*W*10**21//(L*A*B*C)
    print(nu,allct,ct,acc,flush=True)
for nu in (14970,14964):run(nu)
~~~
