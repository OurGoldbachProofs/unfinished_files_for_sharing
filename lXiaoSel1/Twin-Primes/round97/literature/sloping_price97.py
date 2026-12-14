"""Finite checks for L8 (integral identities, packing, integer sample)."""
from decimal import Decimal as D, getcontext
from math import isqrt
import hashlib
assert __debug__
getcontext().prec=70
def poisson(n,k):
    # Poisson(k) cdf through n and integral from k to infinity of the same cdf
    if n<0:return D(0),D(0)
    q=(-D(k)).exp();v=w=D(0)
    for j in range(n+1):
        v+=q;w+=(n-j+1)*q
        q*=k;q/=j+1
    return v,w
for k in (4,5,25,100,256,1024,4096,10000):
    g=D(k).sqrt()
    # Variable r=e^-w. Integral of y^-1: power series after dividing by r.
    if k>=100:
        z=D(0);a=2*D(k);b=2*g
        for j in range(1,46):
            t=D(k)-2*D(k).ln() if j==1 else (D(k)**(-2*(j-1))-D(-k*(j-1)).exp())/(j-1)
            z+=(a**j-b**j)*t/j
        assert (a-b)*(D(k)-2*D(k).ln())<z<(a-b)*(D(k)-2*D(k).ln())/(1-2/D(k))
        K=isqrt(k)//10
        assert g-4*K-5>0 and D('0.25')+D(4*(k//10)+4)/(4*k)<D('.5')
    # Poisson integral and direct gamma integration by parts at w=k.
    cdf,I=poisson(k-2,k);cdf1,_=poisson(k-1,k)
    p=D(k)-(D(k-1)-I)+I
    q=D(k-1)*(2*cdf1-1)-D(k)*(2*cdf-1)
    assert abs(p-q)<D('1e-45') and 0<p<=g
    print('k, core / k^2 (w/o exp(-gamma)), Gamma L1 / sqrt(k)',k,
          'n/a' if k<100 else float(z/k**2),float(p/g))
X=2**16
sf=list(range(2*X+3))
for r in range(2,isqrt(2*X+2)+1):
    if sf[r]!=r:continue
    for x in range(r*r,2*X+3,r):
        if sf[x]==x:sf[x]=r
for h in (2,-2):
    stats=hashlib.sha256();count=unit=0
    for n in range(X+1,2*X+1):
        if sf[n+h]!=n+h:continue
        t=n;ps=[]
        while t>1:
            ps.append(sf[t]);t//=sf[t]
        p=ps[0]
        for k in (2,3,5,9):
            if len(ps)>k+1:continue
            S=sorted({q for q in ps if p<q and q*q<=n and (q*p**k)**2>n})
            U=0
            for q in sorted(set(ps)):
                if not p<q<=isqrt(n):continue
                m=n//(p*q)
                assert m>1 and sf[m]>=p
                j=0
                while m>1:
                    j+=1;m//=sf[m]
                assert j==len(ps)-2 and j<=k-1
                U+=int((p**k*q)**2>n)
            assert len(S)==U
            count+=U;unit+=int(bool(U))
            stats.update(f"{k} {n} {p} {S}\n".encode())
    print(h,count,unit,stats.hexdigest())

