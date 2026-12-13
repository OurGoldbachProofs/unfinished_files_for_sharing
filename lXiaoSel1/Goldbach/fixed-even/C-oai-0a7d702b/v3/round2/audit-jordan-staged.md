# Independent review of changing the Selberg square after a prime is marked

12 December 2026, spectral. First assignment in audit 97. All eight input hashes matched. The [paper](jordan-staged.md) has SHA-256 e3f64b3d669c05f8bfa0f983509bdfcfac25455ce2f28de6915553943b4f7c91 and the [certificate](jordan-staged.py) has SHA-256 164840f0464df23b61095c83cbc4800374e08bbc05e27e99f5df2a45c763af04.

**Verdict.** The two implications on misses pass on paper with the stated classical inputs. I take limits as the even integer \(N\to\infty\) through misses. If listing a sequence, it must tend to infinity, or the lower limit must be taken only along the values tending to infinity. The nine-factor and eight-factor inequalities use different observables. The degree-three eight-factor weight permits a stronger lower certificate than .1606. An upper bound for that particular signed statistic on the actual reflected primes remains open. Neither finite computation nor the sieve transfer supplies it. No proof assistant execution.

## 1. Arithmetic transfer and signs

I used the maximal divisor bound of [the signed window §2](../scout/ford-window.md), the fixed-simplex comparison of [the explicit paper §2](jordan-explicit.md), and the tiny-label control of [the square paper §2.1](jordan-kernel.md) with [the fractional sieve](audit-ford-compact.md). Here \(N=2x,\ I=(x/2,x],\ L=\log x,\ \Pi=x/(2L)\). The model is the small-prime sifted weight of \(N-n\) at \(\exp(L^{1/10})\), divided by the same singular series as \(a_n\).

With \(\alpha=1/6,\ b=9/20,\ e=.4999\) we have
\(\alpha-U_0=.00005\) and \(e+2\delta<.49992\) for \(0<\delta<10^{-5}\). Every smoothed kernel is 1 at zero and supported on nonnegative arguments up to \(U_i+\delta<\alpha\). Thus all marked primes in the bins disappear from the finite difference. The small prime counted in the base term need not disappear. Its least common multiple with the two divisors has exponent at most \(\alpha+2(U_0+\delta)\). The other bins give \(r_i+2(U_i+\delta)\). Both bounds equal \(e+2\delta\). If the modulus is \(d\), its two divisors and optional prime give \(O_J(\tau(d)^3)\) descriptions, including overlaps. Smooth weights are bounded. With \(E_d\) the unsigned maximal discrepancy, Cauchy bounds the weighted error by
\[
 O_J\left((\sum E_d)^{1/2}(\sum \tau(d)^6 E_d)^{1/2}\right).
\]
The second squared factor is at most \(xL^{O(1)}\) by \(E_d\ll xL/d\) and the moment bound on the divisor function. The first saves every fixed power of \(L\). This establishes the required \(o_\delta(\Pi)\) for each fixed finite partition. There is no freely varying marker or separate factor-count condition inside this estimate.

On primes \(G_\delta=-1\), so the signed sum \(\sum (a-b_n)G_\delta\), with \(a=a_n\), gains the model prime mass \(+\Pi+o(\Pi)\) on a miss. For two distinct factors the larger exponent is at least \((1-\log_x2)/2>b\) eventually. If the smaller is below \(\alpha\), the base multiplier vanishes. If it belongs to a bin, the two squares are both 1 and cancel. Otherwise \(G_\delta=-1\). This last region contributes at worst
\[
 -3\Pi\cdot\frac12\int_b^{1-b}\frac{dv}{v(1-v)}
 =-3\Pi\log((1-b)/b)
\]
up to \(o(\Pi)\). The factor 3 is model mass 1 minus the upper reflected-prime mass 4, with its sign retained. Prime squares cost \(o(\Pi)\). On \(\Omega\ge3\), either \(d_\alpha\ge1\) or all squares are 1 and \(d_b\ge1\), including repetitions. Thus the omitted part of \((b_n-a_n)G_\delta\) is bounded above by \(b_n G_\delta\). Multiplying the latter by 3, dropping signs on semiprimes, or counting all copies of a repeated marked prime would change the argument.

The smooth tiny-label estimate applies to the sum of \(J+1\) fixed multiples of \((1+\omega)H_{i,\delta}^2\). At fixed smoothing and lower label \(\eta\), the comparison involves only finitely many factor counts. Repeats of primes above \(x^\eta\) cost \(O_\eta(x^{1-\eta}L)=o_\eta(\Pi)\), before any change to the limit in \(\eta\). After passing to the scale limit, send \(\eta\downarrow0\). At a retained depth \(k\), the uniform Lipschitz bound gives \(|\Delta_vF|\ll_k\min_i v_i\), allowing the same \(O_k(\eta^{2/k})\) deletion for \(a+b_n+1\) by the fractional sieve. The model can then be replaced by 1 at these depths. This does not require absolute convergence of an unsmoothed Fourier expansion at arbitrary order. Finally let the smoothing shrink. For each square the moment identity at \(z=2\) controls the direct sum with weights \(2^k\), which dominates the count multiplier \(k\). Cauchy on the difference of two squares proves convergence of the debit before or after inserting the bin indicators. Fixed \(J\) allows these limits without any uniform statement in the mesh.

## 2. Removing the marked variable

On the limiting \(k\)-simplex the unordered density is \(dv_1\cdots dv_{k-1}/(k!\prod v_i)\), with last coordinate determined by the sum. For each bin use all \(k\) choices of marked variable. The ratio \(k/k!=1/(k-1)!\) is exactly the residual normalization. There is no extra multiplicity. Its value \(v\) exceeds the support, leaving the same difference on total mass \(1-v\). The base multiplier is bounded above by \(k-1\). Consequently the upper debit for \(k>K\) is
\[
 \sum_{k\ge K+1}(k-1)A_k(1,U_0;m_0)
 +\sum_i\int_{\ell_i}^{r_i}\sum_{j\ge K} A_j(1-v,U_i;m_i)\,\frac{dv}{v}.
\]
Subtract this and the semiprime debit from 1. The different starting depths \(K+1,K\) matter.

For a check independent of the alternating sum in the source code, expand \(y-t=(y-U)+(U-t)\) in the integral of [the moment identity](jordan-kernel.md). For \(1\le z\le m\) integral and \(y\ge U\) the result is
\[
 M_z=\sum_{j=1}^z\binom zj
 \left(\frac{m!}{(m-j)!(j-1)!}\right)^2 U^{-j}
 \sum_{r=0}^{j-1}\binom{j-1}r (y-U)^{j-1-r} U^r
 \frac{(j-1)!(2m-2j+r)!}{(2m-j+r)!}.
\]
Every summand is nonnegative and nondecreasing in \(y\). This verifies the use of the left bin endpoint for the upper moment. In the nine-factor bound use \(9/5^{10}\) on the base and \(z^{-9}\) on each marked residual. The optimum at 170 bins has degree 4 on 112 bins and degree 3 on 58. The base cost is below .066825604, marked cost below .236032020 and balanced cost below .602012087. At 100 bins the recomputed lower certificate is .08919606863 to the shown precision. This explains why that mesh does not certify .09.

## 3. The all-small density

For total \(y\), rescale by \(U\), write \(Y=y/U\), and let \(h\) count labels at most \(U\). If there are \(l\ge1\) further labels, choose the \(h\) positions and integrate the rest. The \(l!\) is included in the large density. Scaling it contributes \(1/U\), and the small integrals have invariant measure \(dw/w\). With fixed small coordinates the same remaining sum \(R=Y-\sum w_i\) applies across all allowed \(l\). Hence placing the sum over \(l\) inside the supremum is valid, with nonnegative integrand and support restrictions incorporated into \(L_l\).

For \(l=0\), zero mass follows when \(hU<y\). Otherwise inserting \(\sum v_i/y=1\) and using symmetry gives the exact expression
\[
 \frac1{y(h-1)!}\int_{(0,1]^{h-1}}1_{0<t\le1}|g_w(t)|^2
                 \prod_{j<h}dw_j/w_j,\quad
 t=Y-\sum_{j<h}w_j,\quad
 g_w(t)=\Delta_w(P_3(\cdot)-P_3(t+\cdot)).
\]
The removed denominator cancels in the original variables. There is exactly one \(1/y\), with no extra \(1/U\). We have \(g_w(0)=0,\ g'_w(t)=+3\Delta_w P_2(t+\cdot)\). The fundamental theorem and Cauchy with \(u^{-1/2},u^{1/2}\) on \([0,t]\) give the displayed inequality in the source since \(u\le1\). Dropping the indicator after the estimate and applying Cauchy in the other variables gives
\[
 \frac2y\sqrt{h B_h(3,3)C_{h-1}}.
\]
The \(h\) inside the root is \(h!/(h-1)!\) from reinstating the cancelled variable into the first integral. At fixed \(u\), put \(r=1-u\). Coordinates exceeding \(r\) disappear in the difference and pay \(\log(1/r)\) each. The rest have squared amplitude \(9r^4\). Summing before integrating therefore gives \(9B(z;2,2)\int_0^1 r^{4-z}dr=9B(z;2,2)/(5-z)\). In particular \(C_0=9/5\), \(C_1=2.01\). The endpoint \(u=1\) is integrable. The small-label gamma identity extends to degree 3 because the individual inverse powers of \(s,r\) at that degree decay more rapidly than the ones at degree 2 already used in the inversion.

## 4. Rounding and independent reproduction

The integer grid in the source bounds \(L_1\) on cell \(i\) from above by \(M/i\) for \(i\ge M\), multiplied by the integer scale and rounded up. In higher rows the upper integration endpoint is \((i-M+1)/M\), so the sum ends at \(i-M\) inclusive. Dividing by the lower cell endpoint cancels the cell width and gives the divisor \(i\). For each \(h\), the sweep starts at \(\max(0,\lfloor M y_{\min}/U\rfloor-hM)\) and includes \(\lfloor M y_{\max}/U\rfloor\). At 1 the jump is covered, and touching an extra cell can only increase the bound. The tail starts at 30 in the residual degree. The unmarked coefficient \(29/2^{30}\) follows from monotonicity of \((k-1)2^{-k}\) there. After marking use \(1/2^{30}\). The square-root upper rounding, the zeta integral brackets, signed interval products, positive log tail, bin width divided by lower endpoint and final subtraction all have the indicated outward directions. The script's assertions are weaker than the paper thresholds. I checked the actual printed integer intervals.

I reran the source. In units of \(10^{-9}\) the lower and upper integer ends of the certificate are respectively [95130290,95130291] at nine, [160694745,160694746] at eight, and [−419633394,−419633393] at seven. The component enclosures agree with the local output. The negative value rejects only this particular proof of a positive margin at seven.

For a separate calculation I used the positive beta expansion in §2 and split off the polynomial carrying the negative coefficients in the log-gamma calculation. Writing \(B(z;m,m)=\sum B_h(m,m)z^h\), the expansion of the gamma products in the kernel paper gives
\[
 B(z;m,m)=\prod_{m<r\le2m}(1-z/r)^2
 \exp\left(H_{2m}z+\sum_{j\ge2}\frac{2^j-3}{j}
                            z^j\sum_{r>2m}r^{-j}\right).
\]
The exponential now has nonnegative coefficients. Compute its two endpoint sequences separately, multiplying by the polynomial with signs respected. For \(f(x)=x^{-j}\), convexity gives
\(\int_{T+1}^{\infty}f+f(T+1)/2\le\sum_{n>T}f(n)\le\int_{T+1/2}^{\infty}f\)
by trapezoids and midpoint integration. This tighter zeta bracket explains the small change even at the same mesh.

The separate lower certificates round down to .0951302903 at nine and .1606948657 at eight on the original mesh. A second mesh of 320 gives .1609819704 at eight, with the same 68 bins and weights. This last number is a check by the reviewer, distinct from the source's reported values. The following exact-arithmetic check was run locally, with the decimal conversion used only for display. Since \(y_{\max}/U<24\), more than 24 large labels have zero support.

~~~python
from fractions import Fraction as F
from math import factorial as f, comb as cb, isqrt
from collections import Counter
from itertools import accumulate
from decimal import Decimal, getcontext
getcontext().prec = 20
def fmt(q): return str(Decimal(q.numerator)/Decimal(q.denominator))
a,b,E=F(1,6),F(9,20),F(4999,10000)
u0=(E-a)/2
D=10**40
up=lambda x: F(-((-x*D)//1),D)
dn=lambda x: F((x*D)//1,D)
def root(q):
    return F(isqrt((q*D*D)//1)+1,D)

def moment(y,u,z,m):
    assert y>=u>0 and 1<=z<=m
    t=0
    for j in range(1,z+1):
        w=cb(z,j)*F(f(m),f(m-j)*f(j-1))**2*u**(-j)
        for h in range(j):
            B=F(f(j-1)*f(2*m-2*j+h),f(2*m-j+h))
            t+=w*cb(j-1,h)*(y-u)**(j-1-h)*u**h*B
    return t

def logbound(x):
    r=(x-1)/(x+1)
    return 2*(sum(r**i/i for i in range(1,30,2))+r**31/(31*(1-r*r)))
bal=3*logbound((1-b)/b)
def cases(n):
    step=(b-a)/n
    for i in range(n):
        l=a+i*step
        yield 1-l-step,1-l,(E-l-step)/2,step/l
for n in (100,170):
    T=9*moment(F(1),u0,5,5)/5**10
    tags=0
    count=Counter()
    for lo,hi,u,w in cases(n):
        v,j=min((moment(hi,u,z,z)/z**9,z) for z in range(2,7))
        count[j]+=1
        tags+=up(v*w)
    if n == 170: assert 1-T-tags-bal > F(9513029,100000000)
    print("nine",n,count,*map(fmt,[T,tags,bal,1-T-tags-bal]))

def Bdiag(m):
    N=2000
    init=sum(F(1,j) for j in range(1,2*m+1))
    q=[None,(init,init)]
    for j in range(2,30):
        finite=sum(D//k**j for k in range(2*m+1,N+1))
        low=F(finite,D)+F(1,(j-1)*(N+1)**(j-1))+F(1,2*(N+1)**j)
        high=F(finite+N,D)+F(1,j-1)*F(2,2*N+1)**(j-1)
        assert 0<low<=high
        q.append(((2**j-3)*low,(2**j-3)*high))
    exp=[[F(1)],[F(1)]]
    for n in range(1,30):
        for side in (0,1):
            v=sum(q[j][side]*exp[side][n-j] for j in range(1,n+1))/n
            exp[side].append((dn,up)[side] (v))
    poly=[F(1)]
    for j in range(m+1,2*m+1):
        for _ in range(2):
            poly=[x-y/j for x,y in zip(poly+[F(0)],[F(0)]+poly)]
    return [up(sum(t*exp[int(t>=0)][n-k] for k,t in enumerate(poly[:n+1]))) for n in range(30)]
B=Bdiag(3)
A=Bdiag(2)
C=[9*sum(A[i]*F(1,5**(j+1-i)) for i in range(j+1)) for j in range(30)]
assert min(A+B+C)>0
for j in (0,1,8,9,29):print("coeff",j,*map(fmt,[A[j],B[j],C[j]]))

def stage(grid):
    size=24*grid+1
    L=[[0]*size,[0 if i<grid else -((-D*grid)//i) for i in range(size)]]
    for l in range(2,25):
        pref=list(accumulate(L[-1],initial=0))
        L.append([0 if i<grid else -((-pref[i-grid+1])//i) for i in range(size)])
    for K in (7,8):
        all_costs=[]
        for base in (True,False):
            d=K+int(base)
            heavy=[ [sum((h+l-1 if base else 1)*L[l][i] for l in range(max(1,d-h),min(30-h,len(L)))) for i in range(size)] for h in range(29)]
            totals=[F(0)]*3
            for lo,hi,u,w in ([(F(1),F(1),u0,F(1))] if base else cases(68)):
                assert hi/u<24
                large=sum(B[h]/u*F(max(vec[max(0,lo*grid//u-h*grid):1+hi*grid//u]),D)
                          for h,vec in enumerate(heavy))
                small=sum((h-1 if base else 1)*2*root(h*B[h]*C[h-1])/lo
                          for h in range(d,30) if h*u>=lo)
                tail=moment(hi,u,2,3)*F(29 if base else 1,2**30)
                totals=[v+up(w*cost) for v,cost in zip(totals,(large,small,tail))]
            all_costs+=totals
        profit=1-sum(all_costs)-bal
        print("staged",grid,K,*map(fmt,all_costs+[profit]))
        if K==8:assert profit>(F(16098,100000) if grid==320 else F(1606948,10000000))
stage(240)
stage(320)
~~~
