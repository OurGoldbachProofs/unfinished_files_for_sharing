# Independent numerical audit of the marked two-radius witnesses

12 December 2026, dioph, audit 37. Scope covers the discrete lower sum, its interpretation as an ordered simplex integral, the selection and unfavorable rounding, and the numerical substitutions. The analytic transfer from prime and composite counts is a separate review. No Lean execution.

**Verdict.** I find the three rational witnesses valid as lower bounds on the limiting overlap and upper bounds on the limiting price, with the numerical consequences in [the upgrade §§3–5](signed-upgrade.md). The optimizer and direct verifier both exited 0. I also recomputed the three witnesses without importing either source program, using the independent verifier in the appendix. All saved rational values match, including the derived objective fields. The variation cap has a strict margin above $1.9\cdot10^{-9}$ when using the exact fractions. Its nine-place endpoints alone would only give equality.

## 1. Inputs and replay

| Item | SHA-256 |
|---|---|
| Optimizer | b24ca450e341174b5a68510b2282b7da7daeca5e8460a66a1318985efa116b36 |
| Saved choices | c6a9d07313f072ef849e09fc3f8d32b1eedbfe24e2d8c7e29cc6c564b85b02ad |
| Verifier | 14268f7bbd112e3be00279a1d8adc4c4ce5397e20f7bb884c3a12c49195afc02 |
| [Shared-prime bound](signed-moment.md) | 5ca1eb91bd0f848db0a7dfa104ed977aa40947f47203297f702d690d63e14459 |
| [Predecessor](../../../C-complete-split-check.zh.md) | 5bac912999d362aa4372e75cd82a48905df6a38214498fb6aa3d209b7e8c5d57 |
| [Supplementary exposition at final read](signed-upgrade.md) | 4575c2802eb2929e6943227ae79139ce1788ed67f2048c2d742ea3c07784ce31 |

The first five are the fixed inputs. The exposition was still being completed at the first read. The last hash identifies the complete version checked for numerical agreement. The final certificate imports no floating scan, baseline, probe, older certificate or other project code. The verifier **does** share the optimizer's cell preparation, density, interval geometry and contribution arithmetic. It directly sums the minimum for the three selected choices, bypassing the bins and chain search.

I replayed both programs with 64-bit CPython 3.12.10 and NumPy 2.4.4, bytecode writes disabled, assertions enabled and a Python audit hook denying file opens for creation, writing or truncation. The optimizer module was compiled in memory from the pinned bytes and registered as the verifier's import. I checked the three file hashes before and after each run. The optimizer took the existing-file comparison path and returned `MATCH exact.json`. The verifier returned `PASS` for all stated thresholds. The independent computation below also exited 0. Selected runtime fingerprints follow to identify the arithmetic environment. These are not a full binary dependency closure.

| Component | SHA-256 |
|---|---|
| python.exe | 4d6f5f81a4bca11191c4c7c6b43632694d0a4ce74e068619d8fdc161d469859a |
| fractions.py | f9e59117aa3b27cf17fc653d1be912cc6cb78d35f4e173ef8237098cdd80e1da |
| NumPy package initializer | b16a4f347c6583c878e1973a208564e01686b79cc70911ad0157e05d8eecda37 |
| NumPy _multiarray_umath.cp312-win_amd64.pyd | f4523c2dfe641a904605029ce4a5046388bd61b18afc0594d34018b5e6d848f8 |

## 2. Marks, folds and ordered measure

In the limiting simplex set $r=1/4$ and use $H=4000$ for the grid scale. This $H$ is independent of the integer interval length in the prime-counting application. A marked coordinate $u$ in $[a/H,b/H)$ has $b=a+4$, $680\le a\le996$. In integer coordinates $R=1000$ and $d=R-b/2$ ranges from 658 down to 500. In particular $a>d$. The marked prime cannot occur in either divisor sum defining its own residual shape. Every other coordinate $\ge r$ can be dropped from the folds of both shapes since all the relevant arguments are at most $r$.

The outer prime in the shared-prime statistic is the **least** prime factor, while the distinguished mark in this integral can occupy **any** rank below $r$. To see the distinction, fix the ordered list of the other small coordinates. Inserting $u$ gives exactly one ordered list together with its distinguished index away from ties. This accounts for the first prime whether it is $u$ or a smaller residual prime. The change of independent simplex coordinates has absolute Jacobian one, using the last large coordinate as the dependent one. There is no extra factor counting possible insertion positions. Conversely one ordered product with $s$ eligible marks occurs once for each retained mark. The total assigned to it is bounded by
\[
 \sum_{i\ {\rm marked}}\min(w/s,\gamma_i v_i)
 \ \le\ \min\left(w,\sum_{i\ {\rm marked}}\gamma_i v_i\right).
\]
The denominator includes even the unused marks and the zero-coefficient ones. All residual meshes divide 680 and 1000, so the code gets this $s$ exactly almost everywhere, including when $u$ and another coordinate occupy overlapping bins. Repeated prime factors are excluded in the arithmetic construction. Equal logarithmic coordinates form a null set for the integral. Repeated **bin indices** do require the factorial correction. If a residual bin occurs $m$ times, the ordered part has $1/m!$ of the product measure by symmetry. The optimizer accumulates the successive multipliers $1,\ldots,m$ correctly.

For two ordered residual coordinates $t_1\le t_2$, the finite difference at argument $z$ is piecewise $0,z,t_1,t_1+t_2-z,0$ on the intervals separated by $0,t_1,t_2,t_1+t_2$. Thus the positive part of the minimum in the code is valid even if both coordinates occupy the same bin, since only ordered points count. For more coordinates the recurrence subtracts the range at the shifted argument by opposite endpoints. Dependencies may widen that interval but cannot shrink the actual range. The main numerator is the range at $R$ minus the range at $R-u$. The second radius uses $D(d;2\mathbf t)=2D(d/2;\mathbf t)$, so its common denominator really is $20d$ after mixing. Take the distance of the final signed interval from zero before squaring. Clipping this lower distance at the denominator only loses positive mass.

## 3. Density, grid scale and arithmetic safety

For $y=1-u-\sum t_j$, one large coordinate has density $1/y$ when $y\ge r$. Two contribute $\int_r^{y/2}dx/(x(y-x))=\log((y-r)/r)/y$ when $y\ge2r$. Above $2r$ the sign of the derivative of their combined density is the sign of $r/(y-r)-\log((y-r)/r)$, decreasing in $y$. Below $2r$ the positive portion decreases. Consequently the least density on a cell is bounded from below by taking its endpoints, the join at $2r$ when crossed, and zero below $r$. For $Y_0=Hy$, $z=(Y_0-2R)/Y_0$ is exactly the argument of the positive odd-power series for the log divided by two, with $z=0$ used below the join. Truncating through degree 23 and flooring the scaled sum is safe.

Three ordered large coordinates have area $(y-3r)^2/12$ on their two free coordinates when $y\ge3r$. The reciprocal product is at least $27/y^3$ by AM–GM. In grid units their additive lower density is therefore
\[
 \frac{9H (Y_{\rm lo}-3R)_+^2}{4Y_{\rm hi}^3}.
\]
Replacing a nonpositive upper denominator coordinate by 1 in the code affects only a zero numerator. The terms for one, two and three large coordinates concern disjoint numbers of factors. Dropping further shapes, small-coordinate bins at zero and partial cells where the lower density vanishes cannot inflate the result.

The measure of a single secondary cell of index $i$ and width $h/H$ is at least $2/(2i+1)$ by midpoint convexity of the reciprocal. Thus the factor $2^j$ sits in the numerator, with the odd products and multiplicity factorials in the denominator. These are dimensionless. For the marked coordinate the midpoint and trapezoid bounds on $\int_a^b dx/x$ are $2(b-a)/(a+b)$ and $(b-a)(a+b)/(2ab)$ respectively. The price uses $(1+(c_i/20)^2)H/d$, including the conversion back to the simplex radius. The two separately floored factors each have scale $10^7$, the integrated cell has scale $10^{14}$, and $\min(200U,n_iV)$ is in units of $1/(200\cdot10^{14})$. The factor $1/s$ belongs only on $U$.

The six numbers of residual cells are $1,999,499500,325500,270725,98280$, respectively. Their sum is 1,195,005 per segment and there are 95,600,400 segment-cell combinations. Signed 64-bit operations are safe for the following reasons.

* The pre-clipping differences use at most $2^6$ terms each of magnitude $\le1000$, including the marked coordinate. The largest clipped mixed amplitude is $20d\le13160$. All squared and scaled amplitudes fit below $2\cdot10^{15}$ before division.
* The unscaled density is at most 5. The three-coordinate numerator before division is at most $9\cdot4000\cdot1000^2\cdot10^7$. The denominator of the residual product is below $2000^5\,5!<2^{63}$. The scale times density times $2^j$ even with an additional factor 200 is at most $200\cdot5\cdot32\cdot10^{14}$.
* For $j>0$ each of the two row sums before the factor 200 is at most $5\cdot10^{14}\log(1000/h)^j/j!$ by the midpoint inequality and ordering. The logarithmic factor divided by $j!$ is below 25 on every listed mesh. For $j=0$ use 1 instead. Thus even a single signed 64-bit row reduction after multiplying by 200 stays below $2.5\cdot10^{18}$. Histogram bins are nonnegative and no larger than their row sums. Sums across meshes use Python integers.

## 4. Selection and margins

For $V>0$ the cell contributes $nV$ when $n\le\lfloor200U/V\rfloor$ and $200U$ above that switch. Index 200 safely handles zero $V$ and larger switch points because $0\le n\le100$. Each segment has $101\cdot4$ choices. Cost ties keep the largest lower gain. Dropping weakly dominated points and making edge slopes strictly decreasing produces the upper chain of each segment. At any positive supporting slope the segment choices maximize the same linear form independently. Merging all edges by decreasing slope visits the supported endpoints. Sorting equal slopes in either order is safe, since slopes are strictly decreasing within a segment.

For every finite choice $0\le g_-\le t_+$ follows from the overlap bound and the price, and $t_+\le(1/2)(1.09)8(.08/.17)<3$. The ratio objective is linear-fractional with positive denominator. At optimum $C$ the supporting functional is $C g_- - t_+$. The variation objective is linear. For the product at $\lambda=3/2$, set $X=3+1.5t_+-2.5g_-$, $Y=11+12t_+-15g_-$. Both are positive. At an optimum $(X_0,Y_0)$, any strict improvement in $Y_0X+X_0Y$ would decrease $XY$ by AM–GM. Ties at the supporting minimum have product no larger than the optimum. This proves the finite supported search is sufficient for all three objectives. The alternative $\lambda=31/20$ uses the already frozen witness. The proof makes no optimization claim there, over the exact continuous integral, or over other families.

Using the adverse nine-place endpoints $(g,t)$ gives the following checks in rational arithmetic.

| Witness | Lower $g$ | Upper $t$ | Verified value |
|---|---:|---:|---|
| Excess | .093186308 | .116051300 | Three gaps $.0000095854342,\ .000871163212,\ .0001744019956$ |
| Variation | .329558851 | .485426487 | $3+t-2g=2.826308785$ |
| Product | .121610537 | .154710601 | Upper costs $32.303213321187481763$ and $32.3027029447021680046$ |

The three gaps subtract respectively $1.33615(3-g)$ from $4-t$, $1.339(3-g)$ from $4-t+.4(t-g)$, and $8-3t$ from $3(.8881)(3-g)-3(1.35)(t-g)$. Their coefficients of $g$ are positive and those of $t$ negative. The displayed run lengths in the exposition also match the saved excess choices. For variation the exact fractions satisfy $2.826308785-(3+t_+-2g_-)>19/10^{10}$ by direct rational comparison, and $1-.35381(2.826308785)=.00002368877915$. The product bounds use $P=3-g$ and $R_-=t-g$ in [signed moment (2)](signed-moment.md), with $G=0$ in that formula. The margins below the proposed caps are $.000006678812518237$ and $.0000070552978319954$ respectively. Both positive factors increase in $t$ and decrease in $g$. These checks do not establish the separate arithmetic identities or exclude any missed integer.

## Appendix. Independent exact replay

Run the following Python source in the certificate directory, with assertions enabled. It reads only the saved JSON for its witness data. Compared to the shared code it generates ordered cells via shifts of strictly increasing combinations, counts multiplicities by run length, uses one common integer denominator for the odd log polynomial and expands the last $j-2$ differences by subsets without recursive folding. Python and NumPy remain shared runtime dependencies. The SHA-256 of this source with LF line endings and one trailing newline is de21825f69b8ec39d037bcd096584324733d7eaf8e868c01d19b5a1bc72a19a1. The digests of the 80 unscaled row sums in Python list representation are as follows.

| Witness | SHA-256 |
|---|---|
| Excess | a8d5261a170baf956f31e0355ca9669e4a99d8b74e75a48dcfe70829cb5293d3 |
| Variation | b654d35b161a8eb45b9e32d85584d0038d6b0c1f68f49333cd18ad3f0a8d7b84 |
| Product | ab6874e00c30c09508f87577e168b3931bd1f63d71de3fdd0a27c247767c6a84 |

```python
from itertools import combinations
from fractions import Fraction as Q
from math import lcm, comb
from hashlib import sha256
from pathlib import Path
import numpy as n, json

data=Path("exact.json").read_bytes()
assert sha256(data).hexdigest()=="c6a9d07313f072ef849e09fc3f8d32b1eedbfe24e2d8c7e29cc6c564b85b02ad"
w=json.loads(data)
S=10**7
odd=range(1,24,2)
L=lcm(*odd)
def one_two(y):
    if y<1000: return 0
    den=L*y**23
    numer=den+2*sum((L//i)*max(0,y-2000)**i*y**(23-i) for i in odd)
    return (4000*S*numer)//(y*den)
A=n.array(list(map(one_two,range(4001))),dtype=n.int64)
p=n.maximum
m=n.minimum
def base(zl,zh,T,h):
    if not len(T): return p(zl,0),p(zh,0)
    a=T[0]
    if len(T)==1: return p(0,m(zl,a)),p(0,m(zh,a+h))
    b=T[1]
    return p(0,m(m(zl,a),a+b-zh)),p(0,m(m(zh,a+h),a+b+2*h-zl))
def diff(x,y,T,h):
    low=high=0
    for i in range(1<<max(0,len(T)-2)):
        t=sum(T[j] for j in range(2,len(T)) if i>>(j-2)&1)
        r=i.bit_count()
        u,v=base(x-t-h*r,y-t,T,h)
        low=low+(-v if r%2 else u)
        high=high+(-u if r%2 else v)
    return low,high
def square(lo,hi,den,s=1):
    return S*m(den,p(0,p(lo,-hi)))**2//(den**2*s)
rows={k:[0]*80 for k in w}
for j,h in enumerate((1,1,1,8,20,40)):
    # Ordered bins via distinct indices shifted down by 0,1,...,j-1.
    T=(n.array(list(combinations(range(1,1000//h+j-1),j)),dtype=n.int64)-n.arange(j)).T
    size=comb(1000//h+j-2,j)
    assert T.shape==(j,size)
    mult=n.ones(size,dtype=n.int64)
    times=mult.copy()
    for l in range(j):
        if l: times=n.where(T[l]==T[l-1],times+1,1)
        mult*=times*(2*T[l]+1)
    T=T*h
    s=1+(T>=680).sum(axis=0)
    U=T.sum(axis=0)
    left,right=diff(1000,1000,T,h)
    for i in range(80):
        a=680+4*i
        d=998-a//2
        y=4000-a-U
        x=y-4-h*j
        u=m(A[p(0,x)],A[p(0,y)])
        u=n.where((x<=2000)&(y>=2000),m(u,2*S),u)
        u+=9000*S*p(0,x-3000)**2//p(1,y)**3
        def weight(sq): return (sq*(u*(1<<j)))//mult
        lo,hi=diff(996-a,1000-a,T,h)
        main=weight(square(left-hi,right-lo,1000,s))
        a0,a1=diff(d,d,T,h)
        b0,b1=diff(d,d,T*2,h*2)
        for name,v in w.items():
            num,c=v["choice"][i]
            z=weight(square(20*a0+c*(b0-a0),20*a1+c*(b1-a1),20*d))
            rows[name][i]+=int(n.minimum(main*200,z*num).sum())
    print(j,size,flush=True)
for name,v in w.items():
    G=C=Q(0)
    for i,(num,c) in enumerate(v["choice"]):
        a=680+4*i
        G+=Q(rows[name][i]*4,(a+2)*200*S*S)
        C+=Q(4*(a+2)*num*(400+c*c),a*(a+4)*20*(998-a//2))
    assert G==Q(v["g"]) and C==Q(v["t"])
    assert Q(v["ratio"])==(4-C)/(3-G) and Q(v["gap"])==2*G-C
    assert Q(v["cost"])==(3+Q(3,2)*C-Q(5,2)*G)*(11+12*C-15*G)
    print(name,sha256(str(rows[name]).encode()).hexdigest())
```
