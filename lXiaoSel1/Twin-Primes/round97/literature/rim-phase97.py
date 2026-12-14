"""R97-L43. Exact integer / residue checks, no asymptotic assertions."""
from fractions import Fraction as F
from math import prod, isqrt
from collections import Counter
from itertools import product
X=1<<17
lp=list(range(2*X+3))
for i in range(2,isqrt(2*X+2)+1):
    if lp[i]==i:
        for j in range(i*i,len(lp),i):
            if lp[j]==j: lp[j]=i
def fac(n):
    f=[]
    while n>1:
        f.append(lp[n]); n//=lp[n]
    return f
def mu(n):
    f=fac(n)
    return (-1)**len(f) if len(set(f))==len(f) else 0
def divs(n):
    a=[1]
    for p,k in Counter(fac(n)).items():
        a=[d*p**e for d in a for e in range(k+1)]
    return a
from math import log,exp,pi,fsum
from cmath import exp as ce
from functools import lru_cache
import mpmath as mp
U,T=log(3),log(37)
@lru_cache(None)
def chis(p):
    if p<=3:return 0j
    if p>37:return 1+0j
    z=1-ce(1j*log(p)/U)
    return z/abs(z) if z else 1j
def chi(n):return prod(map(chis,fac(n)))
for h in (-2,2):
    hits=pos=neg=0
    J=direct=0j
    for n in range(X+1,2*X+1):
        if lp[n+h]!=n+h or lp[n]<=3:continue
        d=fac(n)[-1]
        if not (d*d<n<=(37*d)**2) or n%(d*d)==0 or d<=37:continue
        hits+=1; m=n//d
        v=log(n)/2-log(d)
        A=sum(mu(a) for a in divs(n) if a*a<n)
        phase=ce(-1j*v/U)
        left=chi(n)*phase*A
        right=-phase*sum(chi(a)*chi(m//a)*(mu(a)+mu(m//a)) for a in divs(m) if (a*d)**2<n)
        assert abs(left-right)<1e-9
        J+=left;direct+=right
        pos+=max(A,0); neg+=max(-A,0)
    assert abs(J-direct)<1e-7 and abs(J)<=pos+neg+1e-7
    print('actual',h,hits,pos,neg,J)
mid=[p for p in range(4,38) if lp[p]==p]
for p in mid:
    assert abs(-chis(p)*ce(-1j*log(p)/U)-chis(p).conjugate())<1e-12
terms=[(1,1)]
for p in mid:terms.extend([(d*p,-w*chis(p)) for d,w in terms])
for t in (-16,0,1.2,30):
    s=sum(w*ce((1j*t/T-1j/U)*log(d))/d for d,w in terms)
    q=prod(1+chis(p).conjugate()*ce(1j*t*log(p)/T)/p for p in mid)
    assert abs(s-q)<1e-12
for p in (2,3,5,31,43):
    z=chis(p)
    for k in range(1,7):
        # Local mu* c and 1 * delta, with x^0=1 even at x=0.
        c=lambda j:(1-z if j>0 else 1)
        assert abs(c(k)-c(k-1)-(-z if k==1 else 0))<1e-13
        assert abs(1+sum(z**i-z**(i-1) for i in range(1,k+1))-z**k)<1e-13
print('phase and product',len(mid),len(terms),30)
mp.mp.dps=26
lam=2/mp.pi
N=1000
c0=mp.fsum(mp.ci(j)/(4*j*j-1) for j in range(1,N+1))*8/mp.pi
# |Ci(j)|<=2/j by parts, hence error below 8/(3 pi N^2).
err=8/(3*mp.pi*N*N)
for c in (c0-err,c0+err):
    k=2*mp.exp(c-mp.euler*(1+lam))/mp.gamma(lam)
    print('c0 c* both-sign lower for 1/2..1',c,k,k*(1-2**(-lam))/(2*lam))

