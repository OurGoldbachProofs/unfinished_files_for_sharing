# Audit 101 · Nonzero determinants and the two-slope estimate

12 December 2026, erh. Local paper review of [the supplement in review-3](review-3.md), SHA-256 230c58d923a0f4cd82ba77c85af0bcf34bf94dec8e3126e0a7a0b99830f63439. The bindings in audit 101 matched. I recomputed the count, the two spectral normalizations and the endpoints from [family 3](3.zh.md) §§3.1, 3.2.3–4, 3.3.1–5 and 3.5, [the corrected dispersion](../round2/pair-dispersion-corrected.md) §§3–5 and [the row extension](../round2/pair-dispersion-weight.md) §§2–4. I treat the mixed-cusp estimate (M) of §3.1 and its analytic prerequisites as inputs. No formal build or external verification.

**Verdict.** (R) passes unconditionally as a finite inequality. (R1) and the expanded unweighted grouped boxes pass subject to the same separated-weight and spectral hypotheses. At each fixed even $N$ the worst unsquared spectral upper bound for §3.5 still has a positive exponent $8483/120000$. No conclusion follows about failure of the target estimate or about two prime indicators.

## 1. Coefficients that actually reach the estimate

Use $N=2x$, $PM\asymp x$, $P=x^p$, $Q=x^{d-t}$, $B=x^u$, $T=x^t$, $F\asymp P/Q$, $H_0=QT^2/M$, $H=H_0x^{o(1)}$. All proportional supports are fixed. The slopes $a,b\asymp B$ are distinct primes with $(ab,N)=1$. The distinguished primes $i,i',s\asymp T$ satisfy $s\ne i,i'$. Take $0<|h|,|h'|\le H$ and $0<|f|\le F$. The first Poisson character for $q=aDj$, $c=bns$, $z=y-ns\bar s_b$, $A=N(b-a)$ is
\[
 e_c(Ahf\overline{zi})\,e_j(hN\overline{cDi})\,e(Ah/(bqisn)).
\]
Keep the final real factor through Fourier separation. Its scaled slope dependence is proportional to $1-a/b$ and remains smooth for small $|b-a|$. In the grouped bound the same $\lambda_i$ is needed for all $a$ at fixed $b$, including its zero extension. The pair sign, the other arrays and the exterior factors go outside the inner sum before enlargement. The normalized step factor of §3.4.2 uses a common summable Fourier envelope and may put its pair-dependent scalar into $\alpha_n$, so it need not alter $\lambda_i$.

For a short row divisor $j\asymp x^\ell$, $d=d_0+\ell$, split the nonnegative second square by $(j,l_*)$, $l_*=N\overline{cD}\bmod j$, and insert $e_j(hl_*\bar i)$ into the inner array. This uses $(j,cD)=1$ and $i>j$. There is no requirement $(j,A)=1$. Given $j,n,y,f,a$, the old $D$ is unique. Forgetting the segment constraint therefore costs at most $\sum_{j\asymp x^\ell}j\ll x^{2\ell}$ outside these squares. Smooth majorization and extension in $g,f$ take place **before** expanding a nonnegative square. Restrictions on $c$ then persist exactly as in §3.3.4. The remaining inner array $\xi_b(h,i)$ has unit bound up to subpowers and is independent of the running modulus. The two copies give $\xi_b(h,i)\overline{\xi_b(h',i')}$.

For $\rho=0$ fix $(a,b)$, set $J=a$, $R=1$, $g=1$ and $A_{\rm sp}=|A|$. Retain $y\equiv n\bmod J$ and $(n,J)=1$. For $\rho=1$ fix $b$, set $J=1$, $R=B$, $A_{\rm sp}=N$ and enlarge $g=b-a$ to signed $0<|g|\le 2B$. The latter uses $i,i',s>2B$ so the exclusions involving $a$ disappear. The original masks still require $(ii's,N)=1$. In both cases $(z,c)=1$. For $i\ne i'$ put $(r_0,\Delta)=(ii',hi'-h'i)$. For $i=i'$ cancel one invertible $i$ and use $(r_0,\Delta)=(i,h-h')$. The transformed kernel for a nonzero determinant is
\[
 \frac{P}{Jc}\widehat\Psi_2(kP/(Jc))e_{Jb}(k\bar s)
 S(Af\Delta\overline{Jr_0},k;c),
\]
with $A=Ng$ in the enlarged grouped square. Thus at **each fixed** $b,r_0,s$ and Fourier/row segment the first vector consists of bounded weighted tuples grouped at the signed integer $v=gf\Delta$. Negative first arguments can be reversed using $S(-m,k;c)=S(m,-k;c)$, retaining the original signed twist and smooth factor. The second column includes $e_{Jb}(k\bar s)$, including at $J=1$. A sum over $b\mid c/s$ with this twist would create a running-modulus coefficient outside (M).

## 2. Independent count

First suppose $i\ne i'$ and $2H<\min(i,i')$. For fixed $r_0,s$ and nonzero signed $v$, the number of choices for $g,f$ is at most $4\tau_3(|v|)$, using signed factorizations $v=gf\Delta$. This counts distinct pairs with the **same** product too. There are at most two orders of the primes. Once their order and $\Delta$ are fixed, reduction modulo $i$ determines $h$ and reduction modulo $i'$ determines $h'$ uniquely in their ranges. No inverse of $gf$ modulo a prime is needed. Cauchy in each fiber bounds its squared coefficient by $x^{o(1)}$ times its population, even with arbitrary bounded phases or subpower weights. Only now may we drop primality to estimate the total population.

Fix $g,f,h,h'$ and write $d_h=(|h|,|h'|)$ and $M_h=\max(|h|,|h'|)$. With $0<|v|\le 2V$, the number of possible nonzero $\Delta$ is at most $2\lfloor 2V/(|gf|d_h)\rfloor$. For each such determinant the differences between integral solutions $(i,i')$ are multiples of $(h/d_h,h'/d_h)$. The coordinate with larger step gives at most $1+O(Td_h/M_h)\ll Td_h/M_h$ solutions since $M_h<T$ for all large $x$. Their product is $O(TV/(|gf|M_h))$. There are $4(2m-1)$ signed nonzero pairs with $M_h=m$, so the sum of $1/M_h$ is at most $8H$. The sums of $1/|g|$ and $1/|f|$ are harmonic, and $s$ costs $O(T)$. Consequently
\[
 \boxed{\sum_{r_0,s}\|a_{r_0,s}\|_2^2
       \ll x^{o(1)}T^2HV
       =x^{o(1)}T^3RFH^2\frac{V}{RFHT}.} \tag{1}
\]
No cancellation assumption or independence between the two copies enters (1). The count keeps the price for small $|g|$, including $|g|=1$ in the enlarged square. On a subrange $|g|\le G\le R$, $|f|\le F'\le F$, the support also gives $V\ll GF'HT$.

For $i=i'$ and $\Delta\ne0$ one difference permits $O(H)$ pairs. A fiber has size $O(Hx^{o(1)})$, and there are $O(T^2V)$ possible triples $(r_0,s,v)$. Alternatively count $O(T^2RFH^2)$ inputs. Hence the squared norm sum is $\ll x^{o(1)}T^2H^2\min(RFH,V)$, unchanged. Applying the distinct-prime injection to these fibers would be invalid.

## 3. The two zero terms and the spectral normalization

Normalize each retained $b$ by $Z_b=P^2T^3/J$. The grouped triangle inequality costs $O(B)$, giving the target $BP^2T^3$ without an extra saving in $B$.

* $\Delta=0$ requires $i=i'$ and $h=h'$ because distinct primes would force $i\mid h$. Count $O(P^2/J)$ choices for $n,y$ with their congruence, then $O(RFT^2H)$ for the other variables. The relative cost is $RFH/T$.
* For $k=0$ and $\Delta\ne0$ write $m_0=Af\Delta\ne0$. The Ramanujan sum is bounded by $(m_0,bns)$. Summing over $n\asymp P$ costs $\ll bsP\tau(|m_0|)$ by $(m_0,bns)\le bs(m_0,n)$. With $C=BPT$, prefactor $O(P/(JC))$ and $O(RFT^3H^2)$ remaining tuples, the relative cost is $x^{o(1)}RFH^2/P$. Neither argument requires $m_0$ to be a unit.

For $k\ne0$ put $K\asymp|k|$, $K_0=JBT$, $r=Jr_0$, $D_{\rm sp}=rbs$. The first-square masks ensure $(A_{\rm sp},D_{\rm sp})=1$ and a squarefree level. In the fixed case $a,b$ are distinct from $i,i',s$ and $(ii's,bA)=1$. In the grouped case the primes exceed $2B$ and stay coprime to $N$. Repetition has already been canceled. The condition $(c,r)=1$ is still present, and $bs\mid c$. Arrays in (M) may have nonunit indices. The smooth weight
\[
 (C/c)\Psi_1(c/(bsP))\widehat\Psi_2(kP/(Jc))
\]
has bounded scaled derivatives by Schwartz decay. Smooth cutoffs equal to one on the two frequency dyads suffice with the sharp restrictions in the arrays. Write $\nu=0$ for distinct primes and $\nu=1$ for repetition, $V_\nu=RFHT^{1-\nu}$. Before subpower truncation,
\[
 \frac{C^2r}{A_{\rm sp}V_\nu K_0}\asymp
 \begin{cases}B/|b-a|&(\rho=0),\\1&(\rho=1).\end{cases}
\]
At the actual enlarged lengths these comparisons allow factors $x^{o(1)}$. Since $V\ll V_\nu$, $K\le K_0x^{o(1)}$ and $|b-a|\ll B$, this gives the required Bessel condition $4\pi\sqrt{A_{\rm sp}VK}/(C\sqrt r)\le x^{o(1)}$.

Use (M) for each $r_0,s$, then Cauchy over $O(T^{3-\nu})$ choices. Before its three spectral factors, the squared relative cost is
\[
 \frac{(P/(JC))^2 C^2 r K T^{3-\nu}}{Z_b^2}
             \sum_{r_0,s}\|a_{r_0,s}\|_2^2
 \ll x^{o(1)}
 \begin{cases}
  JT^2K RFH^2(V/V_0)/P^2,&\nu=0,\\
  JKH^2 RFH(V/V_1)/(P^2 T),&\nu=1 .
 \end{cases} \tag{2}
\]
Here (2) also bounds the repeated case when the dyad includes $V>V_1$ by a constant factor. After squaring, the remaining factors are
\[
 (1+\sqrt{A_{\rm sp}}/D_{\rm sp})
 (1+VK/D_{\rm sp})
 (1+C^2r/(A_{\rm sp}VK))^\vartheta,\qquad \vartheta=7/32 .
\]
Set $\lambda=VK/(V_\nu K_0)$, $L=V_\nu K_0/D_{\rm sp}$ and $E_c=C^2r/(A_{\rm sp}V_\nu K_0)$. The part depending on the two dyads is exactly bounded by a constant times
\[
 \lambda^{1-\vartheta}(1+\lambda L)(\lambda+E_c)^\vartheta .
\]
This increases in $\lambda$. For $\lambda\le1$ the upper bound is at most $\lambda^{1-\vartheta}$ times its value at full lengths. In particular the old loss $(T/H)^\vartheta$ can be removed. For fixed slopes the independent small-difference factor $E_c^\vartheta$ cannot simply be dropped.

## 4. Exponents and endpoints

Use $f_*=p-d+t$, $h_*=p+d+t-1$, $m_*=2p+t+\rho u-1$. Put
\[
 D_0=p+d+6t-2+(3-\rho)u,\qquad
 D_1=2p+2d+4t-3+(3-\rho)u,\qquad
 U_\nu=(1/2-(3-\nu)t-(3-\rho)u/2)_+.
\]
With the row cost reinstated, the two zero terms have exponents $m_*+2\ell$ and $\rho u+f_*+2h_*-p+2\ell$. For either $\nu$ the nonzero **squared** bound is
\[
 \boxed{D_\nu+U_\nu+(1-\rho)\vartheta u+(m_*)_++4\ell.} \tag{3}
\]
A joint bound for $\rho=0$ replaces $U_\nu+\vartheta u$ in (3) by
\[
 \max_{\gamma=0,u}
 \big\{(1/2-(3-\nu)t-2u+\gamma/2)_+ +\vartheta(u-\gamma)\big\}.
\]
Indeed $\gamma=\log_x|b-a|$ runs from zero to $u$ up to endpoint constants. The function is convex. This avoids charging the largest singleton and the smallest slope difference simultaneously. For $\rho=1$, shorter $g$ in (1) reduces the supported $V$ without changing $A_{\rm sp}$.

For the unweighted grouped windows of §3.3, $3t>1/2$ and $m_*<0$ up to each indicated threshold. Thus the worst distinct exponent is $p_{\max}+d_{\max}+6t_{\max}-2+2u$. The **open** upper thresholds are $12479/150000$ (narrow) and $47/600$ (wide). At equality this term is zero, with no strict power saving. Every fixed closed subinterval with $u\ge u_0>0$ below the threshold retains a margin. I checked the following upper exponents using (3), with the same parameter boxes for all unlisted coordinates as in §§3.3–4.

| Case | Upper $u$ | Determinant zero | Frequency zero | Distinct squared | Repeated squared |
|---|---:|---:|---:|---:|---:|
| Narrow | $.082$ | $-25381/300000$ | $-9419/37500$ | $-179/75000$ | $-62681/150000$ |
| Wide | $.078$ | $-323/3750$ | $-7483/30000$ | $-1/1500$ | $-313/750$ |
| Fixed | $.150$ | $-149/2500$ | $-3989/10000$ | $-1139/16000$ | $-17679/80000$ |
| Selberg | $.0416$ | $-11/2000$ | $-971/5000$ | $-357/10000$ | $-1383/5000$ |
| Jordan | $.1663$ | $-537/10000$ | $-1951/5000$ | $-9111/320000$ | $-11211/64000$ |

Each function is convex in the box coordinates after $d=d_0+\ell$, so vertices suffice. The prior losses $Q/P$, $1/b$ and $1/T$ still save powers, using $u_0>0$ for $1/b$. One has $0<f_*<.02$ (or $.04$ in §3.4), $f_*<t$, $0<h_*<t$, $\ell<t$, $d_0-t>u$ and $t>u$ where grouped. Thus $2H<\min(i,i')$, $M/(QT)$ grows by a power and the first-square exclusions apply. A margin $\delta$ in a squared spectral bound yields $\delta/8$ at the original discrepancy up to subpowers and the other errors, by undoing this square and the two Cauchy inequalities. The Selberg and Jordan entries check only the dispersed short-divisor part. They retain the fixed-band quantifier and the separate fixed-damping Jordan tail argument of §3.4, with no uniform conclusion for varying damping.

For the integer branch use $F\asymp P/(QE)$, a single prime $e\asymp E$, $C=PT$, $K_0=ET$, $r=r_0$, $V_\nu=FHT^{1-\nu}$ and normalization $P^2T^3/E$. Both levels $r_0s$ and $r_0se$ are permissible, the smaller giving the larger upper bound. The prefactor $P/(eC)$ replaces $P/(JC)$. Here $C^2r/(A V_\nu K_0)$ has exponent zero. The singleton contributes $1/2-(3-\nu)t$, positive throughout. At $k=0$ one can sum $(Af\Delta,s)$ over $s$ at cost $T x^{o(1)}$ since $Af\Delta\ne0$ is independent of $s$. This gives the §3.2.4 zero-frequency ratio $FH^2/(PT)$. The revised distinct squared exponent is $p+d+3t-1.5+(2p+t-1)_+$. The four maxima become $-1/200,-151/500,-3/200,-93/500$. The determinant-zero term still limits the second square.

## 5. The open point

At $(p,d,t,u)=(1/3,.50005,.168,.150)$ the four bounds are
\[
 -23/1500,\quad -10757/60000,\quad 8483/60000,\quad -10417/30000 .
\]
For the §3.5.1 block with $V_*=BFHT$, $K_*=BT$, the new squared exponent is bounded by
\[
 E_{\rm new}=\frac{8483}{60000}-\frac{25}{32}\log_x\frac{V_*K_*}{VK}+o(1).
\]
Only blocks with $\log_x(V_*K_*/(VK))\le8543/46875+o(1)$ can remain above $-.001$. An additional uniform $.071$ saving against **this improved unsquared bound** on those blocks would suffice. It does not follow from the count. At full lengths the bound gets no gain. The original sufficient probe with $.09$ remains sufficient and unproved.

If a putative merger of $b$ saved a whole $B$ and pointwise twist separation cost exactly $\sqrt B$ up to subpowers, the remaining unsquared exponent would be $-517/120000$. The lower bound on separation cost in §3.5.2 alone no longer rules this out numerically. It supplies no such upper bound or merger, and it does not resolve the $b$-dependence of the columns, level or divisibility test. The count establishes no automatic improvement for a product of genuine prime indicators.

## 6. Reproducible arithmetic

I ran this independent check locally with Python 3 and assertions enabled. It starts with the powers of the original prefactors, the number of levels and the first norm. On each numerical row it prints the two zero bounds, then the safe and joint small-difference bounds for each spectral case. The edge rows are diagnostic only. The finite check allows both signs, repeated products and shared divisors of $g,f$. It checks the ordered-prime fiber injection and a direct lattice count on integer intervals. It does not test (M).

~~~python
from fractions import Fraction as Q
from itertools import product
from collections import Counter
from math import gcd
z=Q(0)
th=Q(7,32)
half=Q(1,2)
pos=lambda x:max(z,x)
third=Q(1,3)

# Compute from the unsimplified length exponents.
def row(p,d0,t,u,l,rho,chi,rough):
    d=d0+l
    f=p-(d-t)
    h=d-t+2*t-(1-p)
    assert 0<f<rough and f<t and 0<h<t and l<t and d0-t>u and p>u
    assert not rho or t>u
    J=(1-rho)*u
    R=rho*u
    A=1+(1-rho)*chi
    C=u+p+t
    K=J+u+t
    Z=2*p+3*t-J    # per b when grouped
    values=[R+f+h-t+2*l, R+f+2*h-p+2*l]
    for i in [0,1]:
        V=R+f+h+(1-i)*t
        r=J+(2-i)*t
        D=r+u+t
        count=(3-i)*t
        norm2=2*t+(1+i)*h+V
        raw=2*(p-J-C)+2*C+r+K+count+norm2-2*Z
        E=2*C+r-A-V-K
        L=V+K-D
        assert E==(1-rho)*(u-chi) and L==2*p+t+rho*u-1
        assert raw==(2*p+2*d+4*t-3 if i else p+d+6*t-2)+(3-rho)*u
        exact=raw+pos(A/2-D)+pos(L)+th*pos(E)+4*l
        safe=raw+pos(half-(3-i)*t-Q(3-rho,2)*u)+pos(L)+(1-rho)*th*u+4*l
        assert exact<=safe
        values.extend([safe,exact])
    return values

def corners(tag,pair,dl,dh,tl,th,um,rho,cap='0',lo='0',boundary=False):
    A=[]
    for (p,d,t,u,l) in product(pair,map(Q,[dl,dh]),map(Q,[tl,th]),map(Q,[lo,um]),map(Q,['0',cap])):
        for chi in (z,u):
            A.append(row(p,d,t,u,l,rho,chi,Q('.04' if Q(cap) else '.02')))
    out=[max(v) for v in zip(*A)]
    if boundary: assert out[2]==out[3]==0 and max(out[:2]+out[4:])<0
    else: assert max(out)<0
    print(tag,*out)

for tag,rad,dl,dh,tl,tht,test in [
 ('narrow','.00001','.500002','.500010','.16670','.16671','.082'),
 ('wide','.0005','.50005','.50030','.168','.1682','.078')]:
    pp=[third-Q(rad),third+Q(rad)]
    cap=(2-pp[1]-Q(dh)-6*Q(tht))/2
    print('threshold',cap)
    corners(tag,pp,dl,dh,tl,tht,test,1)
    corners(tag+'-edge',pp,dl,dh,tl,tht,cap,1,boundary=True)

for tag,rho,pl,ph,dl,dh,tl,tu,um,cap,lo in [
 ('fixed',0,'.4299','.4301','.5001','.5003','.080','.0802','.15','0','.149'),
 ('Selberg',1,'.3829','.3831','.5001','.5003','.1449','.1451','.0416','.0208','0'),
 ('Jordan',0,'.4299','.4301','.50005','.50030','.0799','.0801','.1663','.003','0')]:
    corners(tag,[Q(pl),Q(ph)],dl,dh,tl,tu,um,rho,cap,lo)
point=row(third,Q('.50005'),Q('.168'),Q('.15'),z,1,z,Q('.02'))
print('point',*point,'half',point[2]/2,'hypothetical',(point[2]-Q('.15'))/2)
print('danger-width',(point[2]+Q('.001'))/(1-th))
I=[]
for d,t,upper in product(map(Q,['.500001','.547']),map(Q,['.14868','.156']),[0,1]):
    p=Q('.438') if upper else half-t/2-Q('.00002')
    e=p-Q('.401')
    f=p-d+t-e
    h=p+d+t-1
    K=e+t
    assert 0<f<Q('.0676') and 0<h<t and 0<e<t
    R=[f+h-t,f+2*h-p-t]
    for i in [0,1]:
        V=f+h+(1-i)*t
        r=(2-i)*t
        raw=2*(p-e)+r+K+(3-i)*t+2*t+(1+i)*h+V-2*(2*p+3*t-e)
        assert 2*(p+t)+r==1+V+K
        R.append(raw+pos(half-r-t)+pos(V+K-r-t))
    I.append(R)
print('integer',*[max(v) for v in zip(*I)])

# Small exact checks. Distinct primes only. Signed g,f need not be coprime.
T,H=10,5
pr=(11,13,17,19)
hs=[v for v in range(-H,H+1) if v]
fs=[v for v in range(-4,5) if v]
gs=[v for v in range(-3,4) if v]
full=Counter()
fibres=Counter()
for i,j,h,k,f,g in product(pr,pr,hs,hs,fs,gs):
    if i==j: continue
    D=h*j-k*i
    assert D and D%gcd(h,k)==0
    v=g*f*D
    full[(i*j,v,g,f,i)]+=1
    fibres[(i*j,v)]+=1
assert max(full.values())==1
def df(v):
    return sum(v%(g*f)==0 for g,f in product(gs,fs))
assert all(n<=2*df(v) for (r,v),n in fibres.items())
print('inputs per free s',sum(full.values()),'fibres',len(fibres),'peak',max(fibres.values()))
for c,d in product(hs,hs):
    n=Counter(c*j-d*i for i,j in product(range(T+1,2*T+1),repeat=2))
    for V in (1,2,4,8,16,32,64,128,256,512):
        for a in (1,2,6,12):
            mass=sum(m for w,m in n.items() if 0<abs(a*w)<=V)
            assert mass*max(abs(c),abs(d))*a<=4*T*V
print('all direct checks passed')
~~~

~~~text
threshold 12479/150000
narrow -25381/300000 -9419/37500 -179/75000 -179/75000 -62681/150000 -62681/150000
narrow-edge -8341/100000 -12499/50000 0 0 -10417/25000 -10417/25000
threshold 47/600
wide -323/3750 -7483/30000 -1/1500 -1/1500 -313/750 -313/750
wide-edge -429/5000 -2491/10000 0 0 -417/1000 -417/1000
fixed -149/2500 -3989/10000 -1139/16000 -13/125 -17679/80000 -1269/5000
Selberg -11/2000 -971/5000 -357/10000 -357/10000 -1383/5000 -1383/5000
Jordan -537/10000 -1951/5000 -9111/320000 -12391/320000 -11211/64000 -4231/20000
point -23/1500 -10757/60000 8483/60000 8483/60000 -10417/30000 -10417/30000 half 8483/120000 hypothetical -517/120000
danger-width 8543/46875
integer -1/200 -151/500 -3/200 -93/500
inputs per free s 57600 fibres 3304 peak 80
all direct checks passed
~~~
