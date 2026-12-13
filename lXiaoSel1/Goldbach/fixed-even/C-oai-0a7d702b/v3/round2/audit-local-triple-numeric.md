# Independent numerical audit of the local triple price

12 December 2026, spectral. Audit 53, assignment 2. All three frozen digests matched. The [paper](local-triple-price.md) has SHA-256 3a76c5594c3a6142c39cdebb43a5df3eba625f842982c1c1a7572cbafce3c01a and the [certificate](local-triple-price.py) has SHA-256 b19a96e4853b39ccef63a49e7db22ac2863b0d3b060bb533476b24dacf0edf4c.

**Pass with the node comparison justified in §2 below.** All three submitted gains are valid. At $\nu=.14977$, $k=3.443$ the local grid rule clears zero while the same price functional gives a strictly negative value for every constant multiplier in $[1,5]$. The limiting coefficient for the specified 256-grid rule lies in $[.000152483715,.000165280710]$. These estimates concern the fixed upper envelope with negative actual terms discarded. Arithmetic applicability of the envelope and the missing signed sum remain separate issues.

## 1. Counting the incremental price

Use projection measure divided by $r!\prod v_i$ for $r$ ordered coordinates. Mark a triple of sum $t<1/2$, maximum $m$ and complementary mass $s=1-t$. On the layer with $i=1,2,3$ remaining factors the mark has multiplicity $\binom{3+i}3/(3+i)!=1/(6i!)$. Relative to $da\,db\,dc/(6abc\,s)$ the model cost is therefore $1+sF_2(s)/2+sF_3(s)/6$. Every marked triple pays this charge, including multiple marks on a row.

For $j=2$ the four- and six-factor coefficients on marked rows are negative. The five-factor coefficient is $6-3R$, where $R$ is the number of marks. Only $R=1$ gives an actual positive-part saving on increasing the multiplier by $g\in[0,3]$. In that case the two remaining coordinates run between $L=1/2-t+m$ and $U=1/2-m$ with sum $s$. The pair integral relative to the mark is
\[
 \int_L^U\frac{s\,dv}{2v(s-v)}=\log(U/L).
\]
This makes the increment $g(kA-B)$ in the measure used by the author. In particular the constant choice $g=3$ gives $C_5-C_2=3(k V_1^*-J/2-W_4-W_6)$, agreeing with [the previous check](audit-k5-numeric.md).

Write $w=t-3\nu$, $m=\nu+uw$, $1/3\le u\le1$. Specifying the largest of the three gives factor $3/6$. The remaining coordinate integral on $[\ell,t-m-\ell]$ equals $2\log((t-m-\ell)/\ell)/(t-m)$ with $\ell=\max(\nu,t-2m)$. Thus the two factors cancel and the Jacobian $dm=w\,du$ leaves
\[
 \frac{w}{m(t-m)(1-t)}
   \log\frac{t-m-\ell}{\ell}\,dt\,du.
\]
All denominator factors stay positive. Tie and grid hyperplanes have zero volume. The step intervals have linear boundaries after multiplication by $w$ on the sector $w>0$.

## 2. Direction of each submitted estimate

For the base constant the same one-sided recurrence as in [audit 50](audit-k5-numeric.md) applies. In particular $B_3,J,T_4$ are lower estimates, and $I_5,T_3,W_4,W_6$ are upper estimates in $C_2$. The triangle exclusion needs only $2\nu>1/4$. The comparison uses the current floor and no earlier weighted statement requiring $\nu>.15$.

The cell cost deserves an extra detail. The script evaluates the upper enclosure for $F_j$ in the cell starting at $q/M$ with $q=\lceil Ms_0\rceil$ and $s_0$ the largest $s$ in the price cell. It multiplies by $s_0$, so monotonicity of $sF_j(s)$ alone would not justify this implementation. Here both $F_2,F_3$ themselves are increasing up to the rounded node. Indeed $q/M\le1-3\nu+1/M<4\nu$ and
\[
 F_2(s)=\frac{2}{s}\log\!\left(\frac{s-\nu}{\nu}\right)
 \quad(2\nu\le s\le4\nu).
\]
With $r=(s-\nu)/\nu\in[1,3]$, the sign of $F_2'$ is the sign of $1+1/r-\log r\ge4/3-\log3>0$. Also
\[
 F_3'(s)=\frac{3}{s^2}
 \left(sF_2(s-\nu)-\int_{2\nu}^{s-\nu}F_2(v)\,dv\right)\ge0
 \quad(3\nu\le s\le4\nu)
\]
by this same monotonicity. Continuity extends the right-cell upper estimates to the node. Thus each original cost is an upper bound throughout its cell. This argument is local to the indicated range.

In the scale $D=3Mn^2$ of an $n$ by $n$ grid, all products $uw$ at corners are integral after scaling, since the integer increment in $w$ is a multiple of $3n$. The log $A$ decreases in $u$ and the log ratio is fractional linear in $t$ at fixed $u$, so the upper $u$ and both $t$ endpoints suffice for the minimum. The density log has ratio
\[
 \min\left(\frac{m}{t-2m},\frac{t-m-\nu}{\nu}\right).
\]
At fixed $u$ these two functions of $w$ have derivatives of signs $3u-1$ and $1-u$. At fixed $w$ the first increases and the second decreases with $u$. The two lower corners in the program therefore bound the log below. Independent upper bounds on $t-m$, $m$ and $1-t$ give a valid upper bound on the denominator. The log routine floors positive powers and every term of the first ten odd terms of $2\operatorname{atanh}$, so each retained log is bounded below. Only strictly positive lower prices are selected. The factor $3$ in the price times the $u$ width $2/(3n)$ gives $2/n$. Incorporating the $t$ width, the factor $w$ and the three denominator factors leaves exactly the program's $2\,dt\,wD/n$ before division by the scaled denominator and the extra log scale.

The unmodified program ran with exit code zero. Comparing exact rational outputs to the asserted decimals gave the following integers in floor units $10^{-15}$. The base floor was $-362862921594$.

| Grid | Chosen | Gain | Total |
|---:|---:|---:|---:|
| 64 | 1125 | 359100657700 | −3762263894 |
| 128 | 4577 | 385121623833 | 22258702239 |
| 256 | 18481 | 398597768260 | 35734846666 |

Thus even the submitted certificate has more than $.000000734846$ slack against $.000035$ before the fixed-$\varepsilon$ and large-$N$ errors.

## 3. Signs for all constant prices

Let $k=3443/1000$ and $W=W_4+W_6$. With $T_i=\int\binom Ri\,dV_5$, $J=2\int R\,dV_5$, and $I_5=\int dV_5$, binomial inversion gives $V_0^*=I_5-J/2+T_2-T_3+T_4$, $V_1^*=J/2-2T_2+3T_3-4T_4$. The three constants used for the comparison are
\[
 \begin{aligned}
 C_1&=B_3+(k-1)(-6I_5+J)-2kT_4,\\
 C_2&=B_3+(k-1)(-6I_5+3J/2)-3kT_3+6kT_4-W,\\
 C_5&=B_3+6I_5-3J-6kV_0^*-4W .
 \end{aligned}
\]
I used the [rational simplex integration](audit-triple-numeric.md) §3 with the $i=2$ incidence added and the exact constants above. The alternating leaf expansion ratio is at most $(1/2-3\nu)/\nu<.339$. The same truncations 19 and 20 bracket the stars. The ordered density recurrence uses one million nodes per unit length with derivative error bounds and flooring scale $10^{16}$. The following endpoints are outward integer multiples of $10^{-12}$.

| Quantity | Lower | Upper |
|---|---:|---:|
| $B_3$ | 62132156801 | 62132158536 |
| $I_5$ | 4760258189 | 4760258212 |
| $J$ | 2935062266 | 2935062790 |
| $W_4$ | 1656797170 | 1656797303 |
| $W_6$ | 59051556 | 59051583 |
| $T_2$ | 568913684 | 568913685 |
| $T_3$ | 288701312 | 288701313 |
| $T_4$ | 64500589 | 64500590 |
| $C_1$ | −917502003 | −917498668 |
| $C_2$ | −253563953 | −253559820 |
| $C_5$ | −117114302 | −117104376 |

In general the constant-rule functional here is
\[
 C_j=B_3-(j-1)W+\int\left[6-(1+j)R-k\big(6-(1+j)R\big)_+\right]dV_5 .
\]
For $1\le j\le5$ the four- and six-factor coefficients stay nonpositive on the charged rows. The five-factor positive part can change slope only where $6=(1+j)R$ for $R=1,2,3,4$. The only interior knot is $j=2$. Thus $C_j$ is affine on each of $[1,2]$ and $[2,5]$. The intervals prove $C_1<C_2<C_5<0$, so even the best constant in this range fails positivity for this functional. This comparison does not rule out stronger actual estimates on those same rows.

## 4. Independent integration on the selected cells

I retained exactly the original indices, then bounded the gain by a separate two-sided computation. No cells are chosen by the new calculation. The logs have arguments in the representation $2\operatorname{atanh} x$ given by
\[
 x_A=\frac{t-2m}{1-t},\qquad
 x_D=\frac{t-m-2\ell}{t-m}
     =\frac{w\min(3u-1,1-u)}{2\nu+(1-u)w}.
\]
Both are in $[0,1/3]$. I evaluated the odd series through degree 35 by reverse polynomial evaluation with floor and ceiling at scale $10^{18}$. The tail is bounded by $2/(37\cdot3^{37}(1-1/9))<10^{-18}$. The branch point $u=1/2$ is a node of every grid tested. The extrema of $x_D$ occur at corners by monotonicity on each branch. The extrema of $A$ likewise occur at corners. For the model cost I evaluated the independent $F_j$ enclosures at rounded-down and rounded-up nodes, multiplying by the **same rounded argument** in $sF_j(s)$. This uses only the general monotonicity of that product. Every selected subcell passed a fresh nonnegative lower-price check.

For the denominator, $m(t-m)$ increases in $u$ since $m<t/2$, and increases in $w$ at fixed $u$. I used its joint corner bounds, separately bounding $1-t$. I integrated the remaining factor $w$ exactly by its mean over the interval. The following enclose the gains and the full coefficient using the $C_2$ interval above. Units are $10^{-12}$.

| Selection | Integration per chosen cell | Gain | Total |
|---:|---:|---:|---:|
| 64 | one box | [363115086,464529992] | [109551134,210970172] |
| 128 | one box | [387287461,438277045] | [133723508,184717224] |
| 256 | one box | [399738214,425314127] | [146174262,171754306] |
| 256 | four boxes | [406047667,418840531] | [152483715,165280710] |

The 64-grid rule also works with the tighter geometric evaluation. The last row, for example, leaves room for a miss implication at $.00015\Pi$ after choosing $\varepsilon$ small and then $N$ sufficiently large under the stated hypotheses. It supplies no bound in the opposite direction on the genuine signed sum.

## 5. Reproduction

Run this Python block from v3. The two source files are checked before use. The selection counter is instrumented in memory to record the chosen indices. The integration and constant comparison use the independent enclosures.

~~~python
from pathlib import Path
from hashlib import sha256
p=Path("round2/audit-triple-numeric.md")
assert sha256(p.read_bytes()).hexdigest()=="0870f82a41a802ef437d1864eedcfa599393f12e10334e3d3c786240e25ce376"
src=p.read_text(encoding="utf8").split("~~~python\n",1)[1].split("    B0=add",1)[0]
src=src.replace("256*h*t**3/144","256*h*t**3/(24 if j==2 else 144)")
src=src.replace("[1511,1515]","[14977]").replace("digits*M//10000","digits*M//100000").replace("Q(digits,10000)","Q(digits,100000)")
exec(src)
k=Q(3443,1000)
L2,T2=stars(v,2)
V1=add((Q(1,2),Jpair),(-2,T2),(3,T3),(-4,T4))
V0=add((1,I5),(-Q(1,2),Jpair),(1,T2),(-1,T3),(1,T4))
W=add((1,W4),(1,W6))
for l in 'B3 I5 Jpair W4 W6 U3 L4 T2 T3 T4 V1 V0'.split():
    report(l,locals()[l])
def exact(k):
    c1=add((1,B3),(-6*(k-1),I5),(k-1,Jpair),(-2*k,T4))
    c2=add((1,B3),(-6*(k-1),I5),(3*(k-1)/2,Jpair),(-3*k,T3),(6*k,T4),(-1,W))
    c5=add((1,B3),(6,I5),(-3,Jpair),(-6*k,V0),(-4,W))
    alt=add((1,c2),(3*k,V1),(-Q(3,2),Jpair),(-3,W))
    assert max(alt[0],c5[0])<=min(alt[1],c5[1])
    return c1,c2,c5
c1,c2,c5=exact(k)
for name,val in [('C1',c1),('C2',c2),('C5',c5)]:
    report(name,val)
p=Path("round2/local-triple-price.py")
assert sha256(p.read_bytes()).hexdigest()=="b19a96e4853b39ccef63a49e7db22ac2863b0d3b060bb533476b24dacf0edf4c"
chosen={n:set() for n in [64,128,256]}
script=p.read_text(encoding="utf8").replace("selected+=1","selected+=1\n            chosen[n].add((i,j))")
env={'chosen':chosen}
exec(script,env)
print("C2_floor",env["C2"]*10**15//1)
P=10**18
assert 2*P*9<8*37*3**37
def up(a,b):
    return -(-a//b)
def logbound(x,y):
    assert 0<=3*x<=y and y>0
    x2,y2=x*x,y*y
    low=high=0
    for r in range(35,0,-2):
        low=2*P//r+x2*low//y2
        high=up(2*P,r)+up(x2*high,y2)
    return x*low//y,up(x*high,y)+1
@lru_cache(None)
def cost(q):
    lo=hi=P
    for j in (2,3):
        z=Q(F[j][q],K)
        y=Q(q*P,M*fact(j))
        lo+=(y*(z-E[j]))//1
        hi-=(-y*(z+E[j]))//1
    return lo,hi
def integral_gain(n,refine):
    b=n*refine
    D=3*M*b*b
    A=3*a*b*b
    dw=3*(M//2-3*a)*b
    low=high=0
    known=0
    for ia,ja in chosen[n]:
        for i in range(ia*refine,(ia+1)*refine):
            w=i*dw
            W=w+dw
            t=3*A+w
            T=t+dw
            cmin=cost((D-T)*M//D)[0]
            cmax=cost(up((D-t)*M,D))[1]
            for j in range(ja*refine,(ja+1)*refine):
                l=b+2*j
                r=l+2
                assert (2*l-3*b)*(2*r-3*b)>=0
                m=A+w*l//(3*b)
                p=A+w*r//(3*b)
                q=A+W*l//(3*b)
                z=A+W*r//(3*b)
                amin=min(logbound(t-2*p,D-t)[0],logbound(T-2*z,D-T)[0])
                amax=max(logbound(t-2*m,D-t)[1],logbound(T-2*q,D-T)[1])
                dmin=3443*amin//1000-cmax
                dmax=up(3443*amax,1000)-cmin
                assert dmax>=dmin>=0
                dl=min(logbound(t-y-2*max(A,t-2*y),t-y)[0] for y in (m,p))
                dh=max(logbound(T-y-2*max(A,T-2*y),T-y)[1] for y in (q,z))
                common=(w+W)*dw*D
                low+=common*dl*dmin//(b*z*(T-z)*(D-t)*P)
                high+=up(common*dh*dmax,b*m*(t-m)*(D-T)*P)
                known+=1
    assert known==refine*refine*len(chosen[n])
    val=Q(low,P),Q(high,P)
    print('n, selected, refine',n,len(chosen[n]),refine)
    report('increment',val)
    report('sum',add((1,c2),(1,val)))
for n in chosen:
    integral_gain(n,1)
integral_gain(256,2)

~~~
