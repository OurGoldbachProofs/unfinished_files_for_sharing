"""R97z: integer support and finite geometry tests; no analytic asymptotic is inferred."""
from collections import Counter
from itertools import combinations
from fractions import Fraction as F
from hashlib import sha256
from math import isqrt,prod,gcd
from functools import lru_cache

# 10^-6 units, formal sum exactly 1 (the proof takes X large before testing its faces).
D=10**6; R=10
M=D//2
def labels(j,total,lo,step):
    if j==1:
        if total>=lo: yield (total,)
        return
    for x in range(lo,total//j+1,step):
        for rest in labels(j-1,total-x,x,step):yield (x,)+rest
def test(s,t):
    assert s<=t and s+t>M+3*R
    if s+t<=510000:
        if s<=230000:
            assert 2*s<499000 and s+2*t<999000
            return 'bfi4'
        assert 2*s+3*t<1499000 and 4*s+3*t<1999000
        return 'bfi3'
    assert s+t<=610000 and 4*s+t<=1270000 and t<=445000
    return 'maynard'
def four(x,y,z,v):
    if v>490000: return 'rep1'
    if x+y+z<=610000:return test(x,y+z)
    if x+v>M+3*R:return test(x,v)
    if x+v<M-3*R:
        if y+z>510000:
            assert y+z<=557000 and z<=3*y
            return 'lem86'
        return test(y,z)
    if y+v<=M+3*R:
        assert (y-x)+(v-z)<=6*R
        return 'wall4'
    if y<=240000:
        assert y+2*v<999000 and 2*y<499000
        return 'bfi4b'
    if v<=300000:
        assert 2*y+3*v<1499000 and 4*y+3*v<1999000
        return 'bfi3b'
    return 'rep2'
def branch(w):
    if len(w)==4:return four(*w)
    if len(w)==5:
        x,y,z,b,v=w
        if x+y+z>M+3*R:return test(x,y+z)
        if x+y+z<M-3*R:return test(b,v)
        if y+z+b>M+3*R:return test(y,z+b)
        assert b-x<=6*R
        return 'wall5'
    assert len(w)==6
    x,y,z,b,u,v=w
    if b+u+v>M+3*R:return test(b,u+v)
    assert v-x<=6*R
    return 'wall6'
def geometry():
    C=Counter(); A=Counter()
    for j in (4,5,6):
        for w in labels(j,D,165500,1000):
            f=branch(w);C[f]+=1
            if f[:3]=='rep':
                s=w[0] if f=='rep1' else w[1]
                t=w[-1]-2000
                assert s+t>535000 and 1500000+3*s-t<=1956000 and 2000000+s-t<=1954000
    # all four, five and six residual masks; finely include the critical faces
    for x in range(166645,166688,2):
        for y in range(x,166688,2):
            for z in range(y,166688,2):
                for b in range(z,166688,2):
                    for w in ((x,y,z,b,D-x-y-z-b),(x,y,z,b,b,D-x-y-z-2*b)):
                        if w[-1]<w[-2]:continue
                        f=branch(w);C['fine-'+f]+=1
                        if not f.startswith('wall'):continue
                        j=len(w); n=0
                        for pos in combinations(range(j),j-3):
                            v=sum(w[i] for i in pos)
                            t=tuple(w[i] for i in range(j) if i not in pos)
                            if t[-1]<=v and four(*t,v).startswith('rep'):n+=1
                        assert n<=(4 if j==5 else 20)
                        E=(36 if j==5 else 150)-6*n
                        assert 0<=E<=150
                        A[j,n,E]+=1
    for j,target in enumerate([0,1,0,0,6,36,150]):
        if j:assert 3-3*2**(j-1)+3**(j-1)==target
    assert all(C[t] for t in ['bfi3','bfi4','bfi3b','bfi4b','rep1','rep2','lem86','wall4'])
    print('branches',sorted(C.items()))
    print('appointments (order,assigned,E),count',sorted(A.items()))

# Exact 2-adic and odd local factors of the CRT comparison.
def crts():
    n=0
    for l in (2,3,5,7,11,13,17,19,23,29):
        for a in range(l):
            for h in (-2,2):
                for small in (False,True):
                    if small and a==0:continue
                    if l==2 and not small:continue
                    if l==2:
                        assert sum((a*b+h)%2==1 for b in range(2))==1
                    elif small:
                        assert F(sum(b!=0 and (a*b+h)%l!=0 for b in range(l)),l-1)==1-F(1,l-1)
                    else:
                        ratio=F(1,l if a==0 else l-1)
                        assert (F(l-1,l)/(1-ratio)-1)==(0 if a==0 else F(1,l*(l-2)))
                    n+=1
    print('CRT cases',n)

def samples():
    X=2**16;N=2*X+2;Y=3
    sp=list(range(N+1))
    for p in range(2,isqrt(N)+1):
        if sp[p]==p:
            for m in range(p*p,N+1,p):
                if sp[m]==m:sp[m]=p
    mu=[0,1]
    for n in range(2,N+1):
        p=sp[n]
        mu.append(0 if (n//p)%p==0 else -mu[n//p])
    @lru_cache(None)
    def divisors(n):
        if n==1:return (1,)
        p=sp[n]; assert mu[n]
        v=divisors(n//p);return v+tuple(p*j for j in v)
    @lru_cache(None)
    def factors(n):
        return (sp[n],)+factors(n//sp[n]) if n>1 else ()
    # purely algebraic test function with support d<196<sqrt X
    @lru_cache(None)
    def R(n):return sum(mu[d]*max(0,196-d)**3 for d in divisors(n))
    @lru_cache(None)
    def C(n):
        return mu[n]*(sum(R(d)**2 for d in divisors(n))-2*R(1)**2)
    dg=sha256()
    for h in (-2,2):
        cnt=Counter()
        for n in range(X+1,2*X+1):
            if sp[n+h]!=n+h or sp[n]<=Y or not mu[n]:continue
            cnt['rows']+=1
            p=sp[n]
            # Sparse iff at most one of three sample disjoint octaves hit.
            pop=[set(v for v in factors(n) if u<v<=w) for u,w in [(3,7),(7,13),(13,37)]]
            hit=[i for i,a in enumerate(pop) if a]
            if len(hit)>1:cnt['rich']+=1
            for q in divisors(n):
                b=n//q
                if q>256 and sp[q]==q:assert C(q)==0
                if len(hit)>1:
                    idx=next((i for i in hit if q%prod(pop[i])==0 or any(q%v==0 for v in pop[i])),None)
                    leg=q
                    if idx is None:idx=hit[0];leg=b
                    choices=[v for v in pop[idx] if leg%v==0]
                    assert sum(F(1,1+sum((leg//v)%w==0 for w in pop[idx])) for v in choices)==1
                    cnt['splits']+=len(choices)
            for lo,hi in ((10,4010),(225,303),(257,4096),(1,2*X)):
                lhs=sum(C(q) for q in divisors(n) if lo<q<=hi)
                rhs=0
                for d in divisors(n//p):
                    a=lo<d<=hi;z=lo<p*d<=hi
                    if a and z:
                        cnt['common']+=1
                        c=-mu[d]*sum(R(p*r)**2 for r in divisors(d))
                        assert c==C(d)+C(p*d)
                        rhs+=c
                    elif a:
                        cnt['upper']+=1
                        assert hi<p*d
                        rhs+=C(d)
                    elif z:
                        cnt['lower']+=1
                        assert lo<p*d and d<=lo
                        rhs+=C(p*d)
                assert lhs==rhs
                dg.update(f'{h},{n},{lo},{hi},{rhs};'.encode())
        assert all(cnt[k]>0 for k in ('common','lower','upper','splits'))
        print('h',h,sorted(cnt.items()))
    print('digest',dg.hexdigest())

if __name__=='__main__':
    geometry();crts();samples()

