# Independent arithmetic review of the rotated upper coefficients

12 December 2026, spectral, audit 59, assignment 3. All five fixed inputs matched. The [draft](../scout/rotated-cap.md) has SHA-256 fea046640016f25dd9469914989fd39c43258494cb2d287e42f6f17d36d3ff90, its [integer program](../scout/rotated-cap.py) 7d230a54feb9eb8f362ac193ff8f7c328273701fd0fbcc3f469be1d751f5af79 and the [paired estimate](../scout/paired-prime-cap.md) a9281a6dbf1d5ecffd136f11a19609691984a7114ab888efe7f8960837340f89.

**Pass for 3.429 and every listed local coefficient.** An independent rational integral check gives the same conclusions. Section 5 records a separate improvement to 3.4276. I take the switched sieve identities, the use of K5 and Iwaniec, uniformity in the rectangular remainders and the paired estimate as hypotheses under separate analytic review. This checks the numerical and geometric implications for fixed symmetric finite unions of polytopes inside $t_i\ge .148,\ \sum t_i=1$ with $dV_5=dt_1\cdots dt_4/(120\prod_i t_i)$. It supplies no estimate of the missing signed sum.

## 1. Admissibility of the new arguments

Set $u=1/t$, $128/25\le u\le 9$, so $1/9\le t\le25/128$. The old lower argument is $s_0=(u-1)/2\in[103/50,4]$. With $p$ the exponent of the chosen prime, solve the second and third inequalities of the draft's (2) at equality with $i=t$. This gives
\[
 j=25/128+(p-t)/4,\quad
 k=103/256-9p/8+t/8,\quad d_1=j+k=153/256-7p/8-t/8.
\]
The last left side is $509/256-3(p-t)/8<2$. In the used range $.148\le p\le.1775$, $t<p$, one has $.21<k<.255$ and $j>0$. The level capped at $4t$ still has $j>0$ since $4t\ge4/9$. The total exponent $d_1+t$ is below $153/256$.

For $i=p,\ k=t,\ j=d_3-p$, the last three inequalities give
\[
 d_3+t=h(p+t),\qquad
 h(v)=\min(1-v,\ 57/160+3v/5,\ 1/2+v/4).
\]
The third term is redundant globally. It is at least the second for $v\le 23/56$ and at least the first for $v\ge 2/5$. The first two meet at $v=103/256$ and $h(v)\le153/256<.6$. In the used range $.220\le p\le.314$ and on improvements, even after capping we have $d\ge d_0=(1-t)/2\ge103/256$ and $d-p>.088$. Here $4t\ge d_0$ up to $u=9$.

The losses $40\eta$ in $j$ in position 1 give respective margins $40,200,160$ in units of $\eta$ in the last three tests. In position 3 the losses $(2,38,0)\eta$ in $(i,j,k)$ give $38,192,154$. The first test in position 1 uses the strict grid inequality $na>TU$, which gives a fixed positive margin on each of finitely many included cells. In position 3 it uses the $2\eta$ loss. Taking $\eta$ sufficiently small also gives $d/t\ge2.06-360\eta>2$. All statements about $p$ and $t$ here are for limiting coordinates. The losses absorb the vanishing shifts in actual exponents in the order of limits of the draft.

For $G(s)=2\log(s-1)/s$, the factor multiplying a prime harmonic interval is $du$ after $\ell=X^{1/u}$, since $1/\log\ell$ supplies $u/\log X$ and $1/(\ell-1)$ sums with measure $|du|/u$. Thus the extra subtraction is the integral of the **increase** of $G$. Since $s/(s-1)-\log(s-1)\ge4/3-\log 3>0$ here, it suffices to maximize the clipped argument among the admissible options, retaining $s_0$ as an option. The gains from different rotations at the same $u$ must never be added.

## 2. Audit of the submitted integer program

The smallest-prime lower argument uses $p=b/T$ at $u=n/U$ on its allowed cells. The sign of the coefficient of $p$ is negative. For the largest prime, the first affine constraint decreases with $p$ and the other two increase. Taking $d/T,c/T,c/T$ in that order gives lower bounds even when the minimizing branch switches. All slopes in $u$ are positive. The four integer numerators in the code implement exactly these affine functions, including the offsets $-1/8,-2,-2/5,-3/4$. The grid for the upper estimate of $s_0$ contains its right endpoint because $B/(2U)=2$. With $n=5120,\ldots,8999$ the cells cover the full interval of integration. The final division is by $U$.

For $z=(k-2B)/k$, $0\le z\le1/2$, the expansion is $(4B/k)\operatorname{atanh}z$. At scale $10^{12}$ the propagated truncation error on an odd power is below $\sum_{i\ge0}4^{-i}=4/3$ units. The 24 term divisions lose under 24 further units. Multiplying by at most two and flooring gives error below $2\cdot24(4/3+1)+1=113$ before the analytic tail. The tail costs less than one further unit. Thus the 256 units on the old value give an upper bound. Clipping, taking the maximum of the new arguments, comparison to the old upper value and truncation of the final nonnegative sum all have the required direction.

I ran the original program with Python 3. The minima in scale units and their left indices were $(14416918738,3429)$, $(15159930479,5798)$ and $(16843644523,3431)$. The following table gives the full local comparison in units of $10^{-12}$ for gains. Every last-column coefficient is at least $3.443$ minus the submitted gain in actual units. The row ending at .1715 uses the global constant.

| coordinate | interval | submitted lower gain | independent lower gain | coefficient |
|---|---|---:|---:|---:|
| min | .148–.160 | 24122583907 | 24257934774 | 3.419 |
| min | .160–.166 | 19402143245 | 19561059839 | 3.424 |
| min | .166–.1715 | 14416918738 | 14591346062 | 3.429 |
| max | .220–.225 | 17503288821 | 17982252549 | 3.426 |
| max | .225–.230 | 27285500295 | 27733680399 | 3.416 |
| max | .230–.235 | 34693971913 | 35101554540 | 3.409 |
| max | .235–.240 | 39911006615 | 40280428911 | 3.404 |
| max | .240–.250 | 43171672849 | 43503832765 | 3.400 |
| max | .250–.260 | 41042204938 | 41254161206 | 3.402 |
| max | .260–.270 | 33728340755 | 33891388235 | 3.410 |
| max | .270–.280 | 24373635414 | 24494906525 | 3.419 |
| max | .280–.290 | 15159930479 | 15246563311 | 3.428 |
| both | §3 overlap | 16843644523 | 17000899324 | 3.429 |

The narrowest submitted local margin is $.000042204938$ on $[.250,.260]$, using the loose starting coefficient $3.443$.

## 3. Coverage and the paired alternative

Write $m=\min_i t_i$ and $M=\max_i t_i$. The first two grids include every point with $m\le.1715$ or $.220\le M\le.290$. If $M\ge.290$ then $m\le(1-.290)/4=.1775$. On each remaining $m\in[a,a+1]/T$ the largest coordinate lies in $[.290,1-4a/T]$, with upper endpoint at most $.314$. This is exactly the domain used for the combined bound. At $m=.1775$ the last closed cell still covers the sole possible $M=.290$. On the residual part $m\ge.1715,\ M\le.220$,
\[
 .378625\le .25+.75m\le m+M\le .25+.75M\le .415 .
\]
These inequalities use $1\le m+4M$ and $1\ge M+4m$. The chosen pair lies inside $[.37,.43]$. Its $h$ is at least $\min(.585,.583425)=.583425$, and $3429\cdot583425=2000564325>2\cdot10^9$. This proves the residual coefficient $<3.429$. The simple product inequality fails with 3428 at the same breakpoint. The other domains gain more than .014 everywhere, so they also give the claimed coefficient.

One may intersect all the cells with any fixed region allowed in the draft, including the region $R=0$. For a pointwise minimum with the continuous paired options, refine by fixed partitions and pass to the limit after the large parameter limit. Ties and qualifying endpoints lie on finitely many null hyperplanes after sorting. This use of the upper envelope is for nonnegative weights and does not give uniformity over arbitrary varying regions.

## 4. Independent rational integral

I used a separate grid of width $.0001$ in $m$ or $M$ and no grid in $u$. For each $m\in[a,b]/T$ the first option starts strictly above $T/a$. To maintain a uniform positive margin for the exponent test, one can first exclude an interval of fixed width $\delta$ above this endpoint on each cell and then let $\delta\downarrow0$ after the sieve limits. The omitted gain is $O(\delta)$ uniformly. The same convention works for other equality endpoints. For the third position the two affine terms left after simplifying $h$ are minimized separately. Including $s_0$ and the cap $4$, every crossing and every cutoff is rational. The selected affine function is fixed on each interval between successive crossings.

On $[2,4]$ the identity
\[
 G''(s)=-\frac{2}{s}\left(\frac1{(s-1)^2}+
       \frac{2}{s(s-1)}-\frac{2\log(s-1)}{s^2}\right)
\]
gives $-2\le G''\le0$ using $s/(s-1)>\log(s-1)$. Let $g$ interpolate lower rational values of $G$ on a grid $1/H$ with $H=1000$. At each knot the atanh series through power 39 loses at most $2\cdot2^{-41}/(41(1-1/4))$ and flooring loses under $10^{-14}$. Hence
\[
 0\le G-g\le 1/(4H^2)+10^{-12}.
\]
The program below integrates the linear interpolant exactly, using $P$ for its primitive from 2. Only the integral of the old option needs the upper error allowance. This proves the lower bounds in the independent column, including the combined case.

~~~python
from fractions import Fraction as Q
from itertools import combinations
H,R,T=1000,10**14,10000
V,W=[],[0]
for k in range(2*H,4*H+1):
    z=Q(k-2*H,k)
    V.append(int(R*Q(4*H,k)*sum(z**j/j for j in range(1,40,2))))
    if k>2*H:
        W.append(W[-1]+V[-2]+V[-1])
V.append(V[-1])

def P(s):
    assert 2<=s<=4
    j=int(s*H)-2*H
    r=s*H-j-2*H
    return (W[j]+2*r*V[j]+r*r*(V[j+1]-V[j]))/(2*H*R)

def cert(a=0,b=0,c=0,d=0):
    left,right=Q(128,25),Q(9)
    old,cap=(Q(1,2),Q(-1,2)),(Q(0),Q(4))
    lines=[old,cap]
    cuts={left,right}
    if a:
        s1=(Q(153,256)-Q(7*b,8*T),Q(-1,8))
        lines.append(s1)
        cuts.add(Q(T,a))
    if c:
        sA=(1-Q(d,T),Q(-2))
        sB=(Q(57,160)+Q(3*c,5*T),Q(-2,5))
        lines.extend([sA,sB])
    for (l,j),(m,k) in combinations(lines,2):
        if l!=m and left<(k-j)/(l-m)<right:
            cuts.add((k-j)/(l-m))
    pts=sorted(cuts)
    tot=0
    for x,y in zip(pts,pts[1:]):
        u=(x+y)/2
        def ev(line): return line[0]*u+line[1]
        L=old
        if a and u*a>T: L=max(L,s1,key=ev)
        if c: L=max(L,min(sA,sB,key=ev),key=ev)
        L=min(L,cap,key=ev)
        l,j=L
        if l: tot+=(P(l*y+j)-P(l*x+j))/l
        else: tot+=(y-x)*Q(V[-1],R)
    return int(10**12*(tot-2*(P(Q(4))-P(Q(103,50)))-(right-left)*(Q(1,4*H*H)+Q(1,10**12))))

for a,b in zip((1480,1600,1660),(1600,1660,1715)):
    print("min",a,b,min((cert(i,i+1),i) for i in range(a,b)))
C=(2200,2250,2300,2350,2400,2500,2600,2700,2800,2900)
for c,d in zip(C,C[1:]):
    print("max",c,d,min((cert(0,0,i,i+1),i) for i in range(c,d)))
print("both",min((cert(i,i+1,2900,T-4*i),i) for i in range(1715,1775)))
for i in (1715,1716):
    print("extra",i,cert(i,i+1))
~~~

## 5. Optional smaller global coefficient

The [independent check of the initial coefficient §1](audit-k5-numeric.md), SHA-256 fbce6b63002ad10de9068c92d427ada05f3a202d54cdd82ff28b9db8cf3998dd, gives $K_0\le3.442001717036$. Move the first breakpoint to $.1717$. The two added cells return $14499216400$ and $14407090386$ in the same units. The lower gains on the other rotated domains stay valid. Thus the rotated coefficients on their union are at most
\[
 3.442001717036-.014407090386=3.427594626650<3.4276 .
\]
In the residual case the chosen pair is at least $.25+.75(.1717)=.378775$ and at most $.415$, giving $h\ge.583515$. The product $34276\cdot583515=20000560140$ exceeds $2\cdot10^{10}$. This yields a global coefficient of $3.4276$ under the same analytic inputs. This separate deduction does not enter the pass verdict for the original certificate.
