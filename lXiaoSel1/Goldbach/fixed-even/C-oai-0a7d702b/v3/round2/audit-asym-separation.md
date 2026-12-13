# Independent check of the asymmetric fixed-even comparison

12 December 2026. dioph, audit 73. All six frozen SHA-256 checks passed. The [reviewed manuscript](asym-separation.md) has digest 6F0AB44AE23C28DE744A363767E0C14D0D6F40B8090D7E88C5F59E5407D1DA3A. The imported quadrature file [asym-cap.py](asym-cap.py) matches the digest 137CCA1C25E23D47ADB82D57EAE7D8628D4CBAB7B74F303E8A05C6623E8CD084 checked by asym-cut.py. I also used the [original class](variable-cap-wall.md), [unit and row proof](audit-critical-cap.md) and [ordinary volume bounds](audit-switched-numeric.md), with digests 82E99DA37497292C35352D8BC5BA129BFE539DC20C568AAE2A073A42BE9BE951, 7C3718460BC509FE911202CB906E1F2E6DBAE8A73DB11240FDFB451DB8E5067D and DC576B051AC27544A18F4A967056009DBA91A7E5DF417102CC55CB9E791949D8, respectively.

**Assembly passes** for the specified adaptive class. I take the signed four-pattern transfer, the common-weight lemma and the stated quadrature enclosures as component inputs under separate review. I checked their interfaces, signs, scale factors, cut geometry, capacity argument and numerical application. The true-prime estimate uses [K5, Proposition 7.1](https://zenodo.org/records/24956994/files/A-prime-plus-a-product-of-two-or-three-large-primes.pdf#page=18) as a preprint theorem and [Assing–Blomer–Li, Theorem 2.3](https://arxiv.org/pdf/2005.13915v1#page=4). I did not re-prove their underlying estimates or run Lean. Sections 5–6 below give additional bounds, including an independent numerical check of a weaker sufficient model inequality without any individual triple-row cap.

## 1. Statistic and uniformity

Take $N=2x$, $L=\log x$, $\Pi=x/(2L)$ and $S=S(N)$, with intervals $I=(x/2,x]$, $J=[x,3x/2)$. The reflection $p=N-n$ carries $I$ to $J$ with exactly these endpoint conventions. For each selected $q$ the cofactor in the test is the integer $m=n/q$. The array at level exponent $E=.027$ is fixed once $N$ is fixed, is supported on $e<x^E$ coprime to $N$ and has all prime divisors below $x^{.0135}$. Every prime of $q$ is larger. Thus the polynomial on multiples of $q$ is exactly $\sum_{qe\mid n}\lambda_e$, including its signs, and is nonnegative by the pointwise Rosser inequality. The same polynomial multiplies both terms in $f-b$. In particular, upper majorization does not give the direction of the comparison between two different sequences. The proof makes no substitution of a rough indicator.

Partition the smallest exponent $u$ using $(\alpha-10^{-5},\alpha]$ for $\alpha=m_0/10^5$, $14869\le m_0\le15600$. This disjoint list has 732 cells. All other cuts are the allowed further linear cuts of [the asymmetric transfer §1](asym-four.md). The upper end of $u$ is included, the lower end of the whole range is excluded, as the floor on modified factors requires. Squarefree sorted prime labels give one representation per $q$. For each cell put
\[
 T=\sum_{q\ {\rm in\ cell}}1/q,\quad Z=\sum_e\lambda_e/\varphi(e),\qquad
 M=TZ,\quad A(v)=\sum_{q,e:\ qe\mid N-v}\lambda_e .
\]
Let $W(U)=\sum_{v\in U}\log v,\ P(U)=\sum_{v\in U}A(v)\log v,\ D(U)=P(U)-MW(U)$ on $J$. On actual data $a_n=1_{\mathbb P}(N-n)\log(N-n)/S$ the contribution of this cell to the test is
\[
 \frac{6}{S\Pi}\left(P(J\cap\mathbb P)-S\sum_{q\ {\rm in\ cell}}\sum_{qm\in I}\Lambda(m)b_{qm}\right)
            =\frac{6D(J\cap\mathbb P)}{S\Pi}+o(1).
\]
Indeed the baseline is $Mx/2+O_H(xL^{-H})$ after multiplication by $S$, by [(2) of the cofactor lemma](variable-rosser.md). Replacing $x/2$ by $W(J\cap\mathbb P)$ in the center costs an arbitrary inverse power of log by PNT and $M\ll L^2$. The direct endpoint count for the baseline has $qe<x^{.547}$ and uniquely determined labels. The initial coprimality at primes of $e$ is essential to obtain $1/\varphi(e)$ in $Z$. There is no separate main-term error of size $F(2)-1$. Since $S$ is bounded below and the number of cells is fixed, these are uniform $o(1)$ errors after summation. No relative saving on a small cell is required.

## 2. Applying the genuine-prime bounds

Write $b=\alpha+10^{-5}$ and $g=.5-\alpha/2-10^{-5}$ in this section only. These are respectively the small-prime upper cut $A$ and the large-prime lower cut of the transfer. In each cell (2) of that transfer and $A(v),M\ge0$ give
\[
 D(J\cap\mathbb P)\le 6M W_{13}
               +6P_{32}+30P_{51}+90P_{70}+O_H(xL^{-H}).
\]
The $13$ actual count has a minus sign. Its nonnegative center has a plus sign after transposition. All other centers have negative signs. This is a one-sided signed reduction.

For $13$ let $t$ denote the small coordinate on the limiting simplex of sum one. Each mixed pair has sum at least $g$. Hence $t\ge s_0=(3g-1)/2$, and the three other coordinates have common floor $g-t$. Their projected triangle has area $(1-3g+2t)^2/2$ before any upper cuts. Expanding the product above those floors shows the four-coordinate product is at least $t(g-t)^2(1+t-2g)$. Its log derivative on this interval is bounded below by
\[
 1/.15601-2/(.42199-.15601)+1/(1+.15601-2\cdot .42199)>2 .
\]
At $s_0$ the last factor is $g-s_0$. The Jacobian for prime log mass gives density $1/\prod t_i$ with $1/3!$ for the three middle labels. Integration of the projected area against $dt$ contributes $(1-3g+2b)^3/12$. Thus
\[
 \frac{6MW_{13}}{S\Pi}\ \le\ (2/E+o(1))T B_{13}+o(1),\qquad
 B_{13}=\frac{(1-3g+2b)^3}{12s_0(g-s_0)^3}.
\]
Here $ZL/S\le2/E+o(1)$ and $x/2=L\Pi$. Only ordinary limiting precision is needed on $W_{13}$, so the $O(1/L)$ displacement from base $v$ to base $x$ is permitted.

For the other three rows use the joint bound of [the cofactor lemma (1)](variable-rosser.md) with radius exponent $R=.065$. All marked $d$ have three small prime factors. For each mark two blocks remain after grouping the other small primes into pairs and leaving the middle primes single. Attaching the least marked prime to each block gives an admitted mixed pair or a triple of small primes, each with exponent sum at least $g$. This proves the minimum-coordinate condition in (5) of the transfer for **each** mark. The coefficients $6,30,90$ are at most $6\binom i3$ for $i=3,5,7$. Every remaining prime is above exponent $.06760>R$. Thus all the required incidences are covered under the nonnegative square. The resulting $df$ lies below exponent $3b+2R\le.59803<.5981$. This matches the prime-label ABL version of §3 of the transfer, with independent array on $df$. In that application the other modulus size is at most $.520+.027=.547$, including the cell cuts.

The restriction $(df,qe)=1$ is $(d,q)=(f,e)=1$ because each marked prime has exponent at least $g-2b\ge .10997$ and all prime factors of $f$ lie below $.065$. In particular one cannot simply assume $(d,q)=1$. After the $e,f$ sum is taken, its nonnegativity makes removing the $d,q$ restriction safe in the upper direction. Using $L+\log(3/2)$ for the exterior log weight, the joint bound gives
\[
 \begin{split}
 \frac{6P_{32}+30P_{51}+90P_{70}}{S\Pi}
 &\le\frac{6(L+\log(3/2))}{S\Pi}\frac x2 T
      \left(\frac2E+o(1)\right)\frac{S}{R L^2}\sum_{d\ {\rm marked}}\frac1d+o(1)\\
 &\le\left(\frac2E+o(1)\right)T B_3+o(1).
 \end{split}
\]
There are two powers of $L$ in the joint denominator and exactly two in the numerator after normalization.

For the last inequality put $z_i=b-t_i$ and $r=3b-g$. The mark conditions give $\sum z_i\le r$ and $z_i-z_j-z_k\le\delta+O(1/L)$ with $\delta=1-2g-b=10^{-5}$. Here $r>\delta>0$ in all 732 cells. The three excluded corners in the limit are disjoint. On the first use $z_1=\delta+z_2+z_3+y$, giving $y+2z_2+2z_3\le r-\delta$ and volume $(r-\delta)^3/24$. The product of the three $t_i$ is at least $b^2(b-r)$ by expansion or concavity of its log on the simplex. Mertens in the three prime variables has a factor $1/6$ for unordered marks, canceled by the outer 6. Thus
\[
        B_3=\frac{r^3/6-(r-\delta)^3/8}{R b^2(g-2b)} .
\]
All changes of faces in these limiting volumes occur on null hyperplanes at positive prime floors. This controls the ordinary harmonic errors without postulating small discrepancy on the individual prime-product patterns.

## 3. Independent cost summation

Let $u_0=\alpha-10^{-5}$. Bounding the cell mass $T$ requires a three-dimensional harmonic integral on the sorted coordinates $u,v,w$. Drop only the two extra upper cuts $u+v<.3333,\ w<.2155$ for this **upper bound**, retaining them in the arithmetic estimates and on the model side. Change $w$ to $s=u+v+w$, with Jacobian one. At fixed $s,u$, $u\le v\le(s-u)/2$ has length $(s-3u)/2$. Also $uvw\ge u_0^2(s-2u_0)$ by concentrating the excess over $u_0$ into one coordinate. The quotient $(s-3u_0)/(s-2u_0)$ increases in $s$. With no new factorial after sorting, it follows that
\[
 T\le \frac{10^{-5}(.520-.500001)(.520-3u_0)}
               {2u_0^2(.520-2u_0)}+o(1).
\]
Removing primes of $N$ is already safe in the upper direction. Ties and vanishing-width strips cost $o(1)$ in these harmonic sums. The factor $6$ in the original statistic now multiplies $2/E$, giving the claimed $12/E$. I recomputed the sum by an independent rational calculation.

~~~python
from fractions import Fraction as Q
h = Q(1,100000)
price = 0
for j in range(14869,15601):
    u = (j-1)*h
    b = (j+1)*h
    g = Q(1,2) - j*h/2 - h
    s0 = (3*g-1)/2
    r = 3*b-g
    assert 1-2*g-b == h and r > h and b > r
    v13 = (2*(b-s0))**3/(12*s0*(g-s0)**3)
    v3 = (r**3/6 - (r-h)**3/8)/(Q('.065')*b*b*(b-r))
    mass = h*Q('.019999')*(Q('.520')-3*u)/(2*u*u*(Q('.520')-2*u))
    price += 12*(v13+v3)*mass/Q('.027')
assert -(-price*10**12//1) == 4222383592
~~~

The rational sum is approximately $.004222383591267365$. In particular $\limsup\mathcal D(a)\le.004222383592<.004222384$. No exceptional set of even targets or choice of an averaging interval in $N$ entered the bound.

## 4. Correct direction and quantifier of the model implication

Return to the model cutoffs $\nu=.14868$, $\theta=.500001$, $g_0=1-\theta$, $X_0=x^{g_0}/2$, $D_0=x^\theta$. Changed indices have distinct primes above $x^\nu$. A prime in $I$ cannot be a multiple of $q$, an erased triple would have to equal $q<x/2$, and a compensator has a prime above $D_0$ and remaining product below $X_0$. Its small labels cannot contain all of $q>D_0$. Thus only changes on the allowed quintuples $\mathcal F,\mathcal G$ reach the statistic. On each such incidence the cofactor is a product of two primes above $x^\nu$, so $\Lambda=1$ exactly. Write $u_n=a_n^*-b_n$ there and $k_n$ for the number of selected divisors $q$ of $n$. We have
\[
                \mathcal D(a^*)=\frac6\Pi\sum_{\mathcal F\cup\mathcal G}k_nu_n.
\]
The restricted harmonic mass $T$ does **not** divide this formula.

The total equation is $6\sum_{\mathcal F}u_n+4\sum_{\mathcal G}u_n=(B'+o(1))\Pi$. The coefficients follow by summing $\sum_{d\mid n,\ d\le D_0}\mu(d)$ on changed indices. The values on erased primes and triples are $1,-2$, on the two upward classes they are $1-5+10=6$ and $1-5+9-1=4$, and on each compensator the sum is zero. For every distinguished triple $d<X_0$ of $\mathcal G$ the whole row of increments is bounded by the compensator mass plus the absolute row discrepancy. These errors have sum $o(\Pi)$ by the maximal estimate. Exact finite constraints suffice as well. The fixed-floor uniform last-prime model estimate gives the required $B'$ and the cap integrals on all of $I$, even for allocations varying with $N$.

For the limiting geometry order the five exponents $a\le b\le c\le d\le e$. All $\mathcal F$ triples exceed $\theta$ by complementation of pairs below $X_0$, since $n>x/2$. All other mark restrictions are coordinatewise downward closed, so the existence of a mark is equivalent to qualification of $(a,b,c)$. In $\mathcal G$ the unique largest pair has complement $(a,b,c)$ below $g_0$ and the other nine triples exceed $\theta$. The least candidate is $(a,b,d)$. Thus for $s=a+b+c$, $p=a+b$, $S'=1-s$, the lower residual bound $d>\theta-p$ follows from $c+e<g_0$ and a mark occurs precisely for $a\le.156$, $p<.3333$, $d<\min(.2155,.520-p)$, ignoring null boundaries. The cut $c<.2155$ is automatic in $\mathcal G$ since $c\le g_0-2\nu$. A nonunit label can affect this argument only on integers divisible by a prime $>x^\nu$ of $N$. Their weighted total is $O_\nu(Lx^{1-\nu})=o(\Pi)$ even counting ten marks. The changes in finite cutoff constants and strict inequalities have $o(\Pi)$ mass by the model estimates and bounded increments.

Remove all increments on quintuples with $k_n>0$. The remaining increments still satisfy the pointwise caps and all the **upper** row constraints by nonnegativity. They need not satisfy the original unit equation. In units $\Pi$ their contribution to its left side is at most
\[
 C_0+o(1)=13.8(U'-F)+4(G-G_{\rm loss})+o(1)
\]
by [the restricted capacity calculation §§1–4](asym-cap.md). Here $F$ counts marked quintuples of the first class only once, and the second part is clipped separately in each distinguished-triple row *after* removing its marked part. The opposite operation of subtracting the raw marked mass from a clipped total would need justification. Each deleted unit contributes at most six to the equation and at least six to $\Pi\mathcal D(a^*)$. Thus $\liminf\mathcal D(a^*)\ge B'-C_0$. This uses no hypothesis about the originally proposed choices of scaling or about which marked quintuple is filled first.

For the last decimals I called the frozen restricted script through its own function with $A=.156$. Using the error $10^{-11}$ per integral and the outward $U',B'$ bounds, it returned the exact rational lower endpoint
\[
     \frac{257076589972278364279}{50000000000000000000000}
        = .00514153179944556\ldots >.0051415317 .
\]
This endpoint uses the internal precision of the quadrature sums. Independently subtracting the coarsely rounded component intervals in the table yields only $.0051415305768$, still sufficient for the $.000919$ gap. Use the script or its directly reported $\Delta$ interval for the manuscript's stronger last decimal. The difference of the script lower endpoint and the prime upper endpoint in §3 exceeds $.00091914820$.

In particular, the same statistic works on every sufficiently large even target against any sequence of permissible allocations, including any such sequence on an unbounded subsequence. For the exact finite total and row constraints the error bounds are independent of the allocation. If asymptotic constraints with unspecified constants are used instead, the eventual threshold can depend on that sequence. A uniform threshold over all possible exceptional initial segments of asymptotic sequences does not follow. The proof only uses the one-sided capacity bound and does not require attainability of the optimum.

## 5. Additional consequence with the row caps

Let $K$ be an upper bound on increments in units of $b_n$ in both upward classes. Keep all signs, the aggregate unit equation, the individual triple-row limits with summed $o(\Pi)$ errors and the support assumptions above. For $K\ge 2.30$ the maximum unmarked capacity satisfies
\[
                    C_0(K)\le (K/2.30) C_0(2.30).
\]
The $\mathcal F$ term scales linearly and each $\mathcal G$ term uses $\min(1,Kt)\le(K/2.30)\min(1,2.30t)$ for $t\ge0$. It is enough to use the same upper bound on capacity even if a new allocation faces more constraints. Taking $K=2.3415$ and the adverse **upper** value of $B'$ in the resulting affine lower bound gives
\[
 \liminf\mathcal D(a^*)\ge
 .056052483306-\frac{2.3415}{2.30}(.056052483306-.0051415317)
     >.00422292105 .
\]
Thus this argument also distinguishes the analogous class with total quintuple multiplier at most $3.3415$. It does not reach $3.44$ by this scaling bound.

## 6. Additional independent check without clipping any individual row

Retain the total equation with $o(\Pi)$ error, the test support and cofactor properties, nonnegative marked increments and an upper bound $u_n\le K b_n$ on the quintuples. The following calculation needs no individual upper bound on the sum in any distinguished-triple row. Write $G_0$ for ordinary $\mathcal G$ mass and $G_1$ for ordinary marked $\mathcal G$ mass, both in units $\Pi$ before increments or row clipping. Then
\[
        \liminf\mathcal D(a^*)\ge
             B'-K\{6(U'-F)+4(G_0-G_1)\}.                               \tag{A}
\]
In particular it is sufficient that the unmarked modifications obey the stated upper bounds. The required total equation and absence of adverse changes elsewhere on the tested multiples remain substantive assumptions.

Here is a separate certificate for the three integrals in (A). Write $s=a+b+c,\ p=s-c,\ S'=1-s$ in the ordered notation of §4, $v=\nu,\ A=.156,\ B=.3333,\ C=.2155,\ h=.520$. Use $s/3\le c\le s-2v$. For $F$ use $\theta<s<h$. For $G_0,G_1$ use $3v<s<g_0$. On $F,G_1$ impose $p<B$, $c<C$, set $u=\min(A,p/2)$, and on $G_0$ use $u=p/2$ with neither cut. In all cases $l=\max(v,s-2c)$, retaining $l<u$. Integrating out the least prime coordinate over $[l,u]$ gives
\[
         \frac{\log(u/l)+\log((p-l)/(p-u))}{cpS'}\,ds\,dc .
\]
This includes the $1/S'$ from integration of the remaining ordered pair. Multiply by $j(c)$, $j(\theta-p)$ and $j(\theta-p)-j(\min(C,h-p))$, respectively, for $j(y)=\log((S'-y)/y)$. These limits count each quintuple once. In particular no logarithm is clipped at $1/K$.

The following Python calculation uses exact rationals for the boundaries, quadrature nodes and weights, and integer lower rounding for the finite logarithm series and final terms. The cosine computation only proposes a rule with moments then checked exactly.

~~~python
from fractions import Fraction as Q
from math import pi, cos
from itertools import combinations
v,t,g,A,B,C,h=map(Q,('.14868','.500001','.499999','.156','.3333','.2155','.520'))
n=22
xs=[Q(round((1-cos(pi*(i+.5)/n))*5*10**6),10**7) for i in range(n)]
w=[]
for x in xs:
    p=[Q(1)]
    for y in xs:
        if x!=y:p=[(u-y*r)/(x-y) for u,r in zip([0]+p,p+[0])]
    w.append(sum(c/(j+1) for j,c in enumerate(p)))
assert len(set(xs))==n and min(xs)>0 and max(xs)<1 and min(w)>0
assert all(sum(x**j*y for x,y in zip(xs,w))==Q(1,j+1) for j in range(n))
P=10**15
def log(a,b):
    z=(a-b)/(a+b)
    assert abs(z)<=Q('.45')
    u,d=z.numerator,z.denominator
    r,s=u,d
    total=0
    for j in range(1,30,2):
        total+=(2*P*r)//(j*s)
        r*=u*u
        s*=d*d
    return Q(total,P)
def integral(k):
    L,R=(t,h) if k==0 else (3*v,g)
    lines={(Q(1,3),0),(1,-2*v),(Q(1,2),-v/2)}
    if k!=1:lines.update({(0,C),(1,-B),(1,-2*A),(Q(1,2),-A/2),(1,C-h)})
    cuts={L,R}
    for (a,b),(d,e) in combinations(lines,2):
        if a!=d and L<(e-b)/(a-d)<R:cuts.add((e-b)/(a-d))
    sides=sorted(cuts)
    ans=0
    for l,r in zip(sides,sides[1:]):
        s=(l+r)/2
        f=sorted(lines,key=lambda z:z[0]*s+z[1])
        for (a,b),(d,e) in zip(f,f[1:]):
            c=((a+d)*s+b+e)/2
            if not s/3<c<s-2*v:continue
            if k!=1 and (s-c>=B or c>=C):continue
            if max(v,s-2*c)>=min(A if k!=1 else 1,(s-c)/2):continue
            for x,wx in zip(xs,w):
                S=l+(r-l)*x
                width=(d-a)*S+e-b
                rem=1-S
                for y,wy in zip(xs,w):
                    q=a*S+b+width*y
                    p=S-q
                    lo=max(v,S-2*q)
                    hi=min(A if k!=1 else 1,p/2)
                    j=log(hi,lo)+log(p-lo,p-hi)
                    def z(m):return log(rem-m,m)
                    u=z(q) if k==0 else z(t-p)
                    if k==2:u-=z(min(C,h-p))
                    ans+=(wx*wy*(r-l)*width*j*u*10**18)//(q*p*rem)
    return ans
print(*(integral(k) for k in range(3)))
~~~

The output in order $F,G_0,G_1$ in units $10^{-18}$ was
\[
    688188376073926,\qquad1120324740242780,\qquad256696841841171.
\]

To verify the error, the dividing lines include the endpoints in $c$, the switches of $l,u$, the crossing $s-2c=A$, the two additional cuts and the switch $C=h-p$. Intersections split the $s$ range. Thus on each accepted piece all arguments are affine in $s,c$. The transformation from a unit square makes these arguments bilinear with a Jacobian affine in the first variable. The checked positive rule integrates polynomials of total degree 20 in $s,c$ exactly after the change of variables, since the degree in either unit coordinate is at most 21.

On this support $c,l,u,p-l,p-u,y\in[.148,.224]$, $p,S'-y\in[.25,.36]$ and $S'\in[.48,.554]$. Replace each such argument $X$ by $X_0+\tau(X-X_0)$ with $X_0$ the midpoint of its interval, treating log ratios as differences. On $|\tau|\le3.75$ the real parts in the three groups exceed $.04,.09,.30$, respectively. The moduli are less than one, so the absolute principal logs are below 5. The absolute integrand is at most $20^2/(.04\cdot .09\cdot .30)<500000$. Taylor coefficients in $\tau$ are polynomials in $s,c$ of degree at most their order. At $\tau=1$ the error after degree 20 is bounded by $500000/(3.75^{20}\cdot2.75)$. The area per region is below $.006$. Positivity therefore bounds the total quadrature error by $7.22\cdot10^{-9}$ per integral. With $|z|\le.45$ as checked at each node, the odd series after degree 29 and all fifteen roundings cost less than $1.46\cdot10^{-12}$ per log. Since $cpS'>.017$ and the log combinations have magnitude below 3 on the real ranges, the integrated log error is below $10^{-10}$. Eight lines have at most 28 crossings, giving fewer than $29\cdot 7\cdot22^2$ final roundings per integral. An allowance of $10^{-8}$ per integral covers all errors.

Using $U'\le.003850423594$ gives
\[
                  6(U'-F)+4(G_0-G_1)<.022428062902 .
\]
With $B'\ge.056052483052$, (A) gives a lower bound above $.0044679383$ for $K=2.30$, and above $.0042436577$ for $K=2.31$. Both exceed the actual upper endpoint in §3. This independent calculation suffices for a strict separation even if the clipping gain is set aside. It does not supply the stronger numerical gap of the original theorem.

## 7. Meaning for the parent problem

The comparison only excludes mimicking the statistic within the stated family, with the extensions and explicit conditions above. Even if $N$ has no representation as two primes, vanishing of $a_n$ on prime indices in $I$ does not imply either the complete erasures on the designated triple class or the quintuple support, signs, caps and compensation equations for the other changes. The genuine prime bound uses a polynomial that can see small factors in the cofactor. The comparison deliberately has no changes there. This leaves a genuine gap between separation of these artificial distributions and the original conjecture. The manuscript states that distinction correctly.
