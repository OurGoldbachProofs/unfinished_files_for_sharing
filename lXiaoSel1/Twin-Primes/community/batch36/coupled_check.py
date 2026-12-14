"""B36. Standard library only. No primality claim based on finite data.
The tolerance comparison and complete periods are exact; dyad logs are diagnostic.
"""
from fractions import Fraction as F
from math import gcd, isqrt, lcm, log, sqrt
from collections import defaultdict
assert __debug__

def log_bounds(u):
    """For 1 <= u <= 2, bound log u from the atanh series."""
    assert 1 <= u <= 2
    z=(u-1)/(u+1)
    lower=2*sum(z**j/j for j in range(1,32,2))
    return lower,lower+2*z**33/(33*(1-z*z))

def budget():
    eta=F(1,10000)
    lo,hi=log_bounds((1-eta)/(F(1,2)+eta))
    W=F('1.27574556220')  # B33 center_check upper
    cut=2*W*(log_bounds(F(2))[1]-lo)+8*eta*hi
    assert cut < F('.001319687')
    assert hi*F('.000046') < F('.005645439')**2
    assert cut+F('.005645439') < F('.006966') < F('.007')
    print('cut upper, sqrt-cost diagnostic, sum upper',
          float(cut),sqrt(float(hi*F('.000046'))),float(cut+F('.005645439')))

def data(Z):
    phi=[0]+[sum(gcd(d,j)==1 for j in range(1,d+1)) for d in range(1,Z+1)]
    mu=[0,1]
    for d in range(2,Z+1):
        mu.append(-sum(mu[j] for j in range(1,d) if d%j==0))
    def c(d,v):
        return sum(j*mu[d//j] for j in range(1,d+1) if d%j==0 and v%j==0)
    C=[[]]+[[F(mu[d]*c(d,v),phi[d]) for v in range(d)] for d in range(1,Z+1)]
    def R(v):
        return sum(C[d][v%d] for d in range(1,Z+1))
    return R,phi,sum(F(mu[d]**2*c(d,2),phi[d]**2) for d in range(1,Z+1))

def periods():
    tests=0
    for Z in (2,3,4,6,8,9):
        R,phi,S=data(Z)
        M=lcm(*range(1,Z+1))
        tab=[R(v) for v in range(M)]
        for p,r in ((11,13),(17,11),(13,19),(23,17)):
            q0=(-2*pow(p,-1,r))%r
            s0=(p*q0+2)//r
            Q=[tab[(q0+r*i)%M] for i in range(M)]
            S1=[tab[(s0+p*i)%M] for i in range(M)]
            assert sum(x*y for x,y in zip(Q,S1)) == M*S
            for y0,h,V in ((q0,r,Q),(s0,p,S1)):
                for d in range(1,Z+1):
                    for u in range(d):
                        assert sum(V[u::d])==F(M*int(gcd(y0+h*u,d)==1),phi[d])
                        tests+=1
    print('exact class means, complete pairs',tests,24)

def table(n):
    P=bytearray(b'\1')*(n+1)
    P[0:2]=b'\0\0'
    for p in range(2,isqrt(n)+1):
        if P[p]: P[p*p::p]=b'\0'*((n-p*p)//p+1)
    return P

def lower(p,X):
    a,b,d=1/7,2/7,sqrt(.26/4)
    v,u=log(p,2*X),log(p,X)
    def f(x):
        return 4*x*(1-x)-(min(.26,4*x*x) if a<x<=b else 0)
    vals=[f(v),f(u)]
    if v<=a<u: vals.append(4*a-8*a*a)  # jump down
    if v<=b<=u: vals.append(f(b))
    if v<=d<=u: vals.append(f(d))
    return min(vals)

def run(X):
    assert X<2**10000
    Z=int(log(X))
    P=table(2*X+3)
    v=isqrt(X)
    high=X**4999
    while v**10000>high:v-=1
    assert v**10000<=high<(v+1)**10000
    labels=[p for p in range(Z+1,v+1) if P[p]]
    R,_,_=data(Z)
    cache={}
    def err(t):
        if t not in cache:cache[t]=P[t]-float(R(t))/log(t)
        return cache[t]
    rows=hits=0
    pm=pt=dm=major=single=0.
    fibres=defaultdict(list)
    for p in labels:
        if p**7<=X:continue
        g=lower(p,X)
        for r in labels:
            if p==r:continue
            omega=g*2*log(r,2*X+2)
            q0=X//p+1
            q0+=(-2*pow(p,-1,r)-q0)%r
            for q in range(q0,2*X//p+1,r):
                n=p*q
                s=(n+2)//r
                assert n+2==r*s and X<n<=2*X and q>p and s>r
                rows+=1
                e,f=err(q),err(s)
                A,B=P[q]-e,P[s]-f
                hits+=P[q]*P[s]
                pt+=omega*P[q]*P[s]
                major+=omega*A*B
                single+=omega*(e*B+f*A)
                dm+=omega*e*f
                pm+=omega*A*P[s]
                if gcd(s,6)==1:fibres[s].append((p,r,q,omega*e))
    def close(x,y):
        return abs(x-y)<1e-8*(1+abs(x)+abs(y))
    assert close(pt,major+single+dm)
    star=deleted=total=ab=actual=weight=0.
    count=0
    for s,block in fibres.items():
        D=sum(t[-1] for t in block)
        total+=s*D**2
        if P[s]:
            actual+=D
            weight+=1/s
        for p,r,q,c in block:
            for u,v,w,b in block:
                if len({p,r,u,v})==4 and s*(r-v)**2>X:
                    assert q!=w
                    star+=s*c*b
                    ab+=s*abs(c*b)
                    count+=1
                else:deleted+=s*c*b
    assert close(star+deleted,total)
    assert close(pt,pm+actual)
    assert actual**2<=weight*total+1e-8
    assert ab+1e-8>=abs(star)
    assert count and hits
    print('finite X, labels, points, true hits, separated ordered pairs',
          X,len(labels),rows,hits,count)
    print('finite signed cross, absolute cross (unnormalized; NOT asymptotics)',
          star,ab)

if __name__=='__main__':
    budget()
    periods()
    for X in (8192,65536,262144):
        run(X)
