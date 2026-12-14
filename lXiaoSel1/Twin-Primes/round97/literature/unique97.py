"""R97-L22. Exact combinatorial and finite shift diagnostics; not an asymptotic fit."""
import itertools, math, random
from fractions import Fraction as F
from decimal import Decimal as D, getcontext
getcontext().prec=46
def det(M):
    if not M:return 1
    return sum((-1)**i*a*det([row[:i]+row[i+1:] for row in M[1:]]) for i,a in enumerate(M[0]))
def col(s,r,t):return [1,s,r,t-s]
basic=[col(0,0,0),col(1,1,1),col(0,1,0)]
for s,r in itertools.product(range(2),repeat=2):
    assert abs(det(basic+[col(s,r,1-s)]))==1
for b in [D(0),D('.1'),D('.2'),D('.3')]:
    c=D(2)*(b-1).exp()
    rate=c-1-c.ln()
    assert c<1 and rate>0 and abs(rate-(c-D(2).ln()-b))<D('1e-42')
    print('b, c, rate:',float(b),float(c),float(rate))
assert 2/D(1).exp()-D(2).ln()>D('.04261')
rng=random.Random(225945)
pivot=0
for i in range(120):
    pairs=[rng.randint(3,17),rng.randint(8000,12000),rng.randint(8000,12000),rng.randint(25000,45000)]
    y=[v for x in pairs for v in (x,x)]
    y+=[1]
    rng.shuffle(y)
    i0=y.index(1)
    N=sum(y);l=len(y);t=1
    assert 8000*t<N
    masks=[k for k in range(1<<l) if not (k>>i0)&1]
    wt={k:sum(v for i,v in enumerate(y) if k>>i&1) for k in masks}
    ok=[k for k in masks if 2*wt[k]==N-1]
    allbits=((1<<l)-1)^(1<<i0)
    assert all((k^allbits) in ok for k in ok)
    dist=lambda x,z:min(wt[x^z],N-t-wt[x^z])
    for S in ok:
        R=max(ok,key=lambda x:dist(x,S))
        assert 16*dist(S,R)>=N
        if 2*wt[S^R]>N-t:R^=allbits
        for T in ok:
            if not 0<800*dist(S,T)<N:continue
            if 2*wt[S^T]>N-t:T^=allbits
            d=wt[S^T]
            m=math.ceil(math.log(N/d))
            assert math.exp(-m)<=d/N<math.exp(1-m)
            flip=S^T
            cats=[allbits&~(S|R),S&R,R&~S]
            three=[max(y[j] for j in range(l) if w>>j&1 and not flip>>j&1) for w in cats]
            four=max(y[j] for j in range(l) if flip>>j&1)
            assert all(z*l*5>=N for z in three[:2]) and three[2]*l*40>=N and four*l>=d
            assert abs(2*(wt[T]-wt[S]))<2*t
            pivot+=1
assert pivot>=120
print('four pivots, 4 absolute determinants; valid triples:',pivot)
for j in range(65):
    for i in range(1,10):
        v=F(17*j+3*i+1,9)
        total=0.
        for m in range(1,math.floor(v)+2):
            w=float(2*v+1-m)
            total+=math.exp(-w)*w**j/math.factorial(j)
        assert total<3
print('unit-lattice tests:',65*9)
# Real inputs use odd order and no square divisors. At this scale no hypothesis
# on the smallness of the smallest coordinate is enforced.
X=2**18
M=2*X+3
spf=list(range(M))
for p in range(2,math.isqrt(M-1)+1):
    if spf[p]==p:
        for i in range(p*p,M,p):
            if spf[i]==i:spf[i]=p
for shift in [-2,2]:
    cnt=[0,0]
    energy=[0,0]
    for n in range(X+1,2*X+1):
        if spf[n+shift]!=n+shift:continue
        k=n; P=[]
        while k>1:
            p=spf[k];k//=p
            if k%p==0:
                P=[];break
            P.append(p)
        if len(P)<3 or not len(P)%2:continue
        p=P[0];q=n//p
        dd=[1]
        for r in P[1:]:dd.extend([d*r for d in dd])
        ok=[i for i,d in enumerate(dd) if d*d<n<(p*d)**2]
        if not ok:continue
        sig=sum((-1)**i.bit_count() for i in ok)
        maxd=lambda i:max(min(dd[i^j],q//dd[i^j]) for j in ok)
        bad=int(max(maxd(i) for i in ok)**8>=n)
        if bad:assert all(maxd(i)**16>=n for i in ok)
        cnt[bad]+=1;energy[bad]+=sig**2
    print('finite true shift, ordinary/exceptional row counts and sharp squares:',shift,cnt,energy)
