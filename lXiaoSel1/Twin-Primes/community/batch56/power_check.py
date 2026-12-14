"""Integer cyclotomic checks of the auxiliary prime-power Gauss kernel."""
from functools import cache
from math import gcd

def divpoly(a,b):
    r=list(a)
    q=[0]*max(1,len(a)-len(b)+1)
    for j in range(len(a)-len(b),-1,-1):
        q[j]=r[j+len(b)-1]
        for i,coeff in enumerate(b):
            r[i+j]-=q[j]*coeff
    return q,r

@cache
def cyclo(n):
    p=[-1]+[0]*(n-1)+[1]
    for j in range(1,n):
        if n%j==0:
            p,r=divpoly(p,cyclo(j))
            assert not any(r)
    return p

def log_table(p,e):
    mod=p**e
    n=mod-mod//p
    for g in range(2,mod):
        if g%p==0:
            continue
        tab={pow(g,i,mod):i for i in range(n)}
        if len(tab)==n:
            return tab
    raise AssertionError("no primitive root")

def vp(x,p,cap):
    s=0
    while s<cap and x%p==0:
        s+=1
        x//=p
    return s

def test(p,e):
    mod=p**e
    phi=mod-mod//p
    log=log_table(p,e)
    def c(x):
        if x%mod==0:
            return phi
        return -mod//p if x%(mod//p)==0 else 0
    cases=[0,0,0,0]
    for k in range(phi):
        f=0 if k==0 else max(1,e-vp(k,p,e))
        for B in [0]+[w*p**j for j in range(e) for w in (1,2,p-1)]:
            # Expand the squared Gauss magnitude using x/y and a Ramanujan sum.
            acc=[0]*phi
            for x,j in log.items():
                acc[k*j%phi]+=c(B*(x-1))
            exact=(c(B)**2 if not f else mod*gcd(mod,B)*int(vp(B,p,e)==e-f))
            assert exact<=mod*gcd(mod,B)
            acc[0]-=exact
            assert not any(divpoly(acc,cyclo(phi))[1]),(p,e,k,B)
            cases[0 if not f else 1 if not exact else 2 if f<e else 3]+=1
    return cases

if __name__=='__main__':
    for p,e in ((5,2),(7,2),(11,2),(5,3),(7,3)):
        print(p,e,*test(p,e))
