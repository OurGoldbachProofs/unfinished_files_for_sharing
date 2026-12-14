"""Finite algebra check for R97j-k. Run py -3 -B bulk97.py. No prime estimate."""
from fractions import Fraction as Q
from functools import lru_cache
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import product
from math import comb, factorial, prod
import random

def partitions(n, lo=1):
    if n==0:
        yield ()
    for a in range(lo,n+1):
        for b in partitions(n-a,a):
            yield (a,)+b

@lru_cache(None)
def delta(y):
    c=[1]
    for t in y:
        c.extend([0]*t)
        for i in range(len(c)-1,t-1,-1):
            c[i]-=c[i-t]
    return tuple(c)

@lru_cache(None)
def denom(y):
    return prod(t**b*factorial(b) for t,b in Counter(y).items())

def diff(y,f):
    return sum(a*b for a,b in zip(delta(y),f))

def energy(n,q,f):
    assert len(f)>=n+1
    return sum(q**len(y)*diff(y,f)**2/denom(y) for y in rows[n])

def gram(n,u):
    # integer intervals fully in [0,u/4], then one boundary interval
    a,b=divmod(u,4)
    return Q(16*min(a,n)+b*b*(n>a),u*u)

@lru_cache(None)
def square(y,u):
    return Q(diff(y,[max(u-4*j,0) for j in range(sum(y)+1)])**2,u*u)

def splits(y):
    r=tuple(Counter(y).items())
    for v in product(*(range(b+1) for _,b in r)):
        if 0<sum(v)<len(y):
            yield (tuple(t for (t,b),e in zip(r,v) for _ in range(e)),
                   tuple(t for (t,b),e in zip(r,v) for _ in range(b-e)),
                   prod(comb(b,e) for (t,b),e in zip(r,v)))

@lru_cache(None)
def alpha(y,d):
    if len(y)==1:
        g=Q(y[0]*(2*d-y[0]),d*d)
    elif len(y)==2:
        g=Q(2*y[0]*y[1],d*d)
    else:
        g=Q(0)
    return g-sum(c*alpha(a,d)*square(b,d-sum(a)) for a,b,c in splits(y))

def check():
    rng=random.Random(271828)
    sig=sha256()
    def add(*args):
        sig.update((' '.join(map(str,args))+'\n').encode('ascii'))
    t=Q(1,3)
    nw=nc=ns=na=0
    fs=[tuple(rng.randrange(-23,24) for _ in range(N+1)) for _ in range(3)]
    fs.append(tuple(max(0,N-4*i) for i in range(N+1)))
    for n in range(1,N+1):
        for f in fs:
            df=tuple(a-b for a,b in zip(f,f[1:]))
            assert energy(n,Q(1),f)==sum(a*a for a in df[:n])
            first=energy(n,1+t,f)
            second=energy(n,t,f)+sum(energy(m,t,df[l:]) for m in range(n)
                                     for l in range(n-m))
            assert first==second
            add('color',n,f[:3],first)
            nc+=1
    K=defaultdict(Q)
    for u in range(1,2*N+2):
        for n in range(1,N+1):
            for y in rows[n]:
                K[u,n,len(y)]+=square(y,u)/denom(y)
            assert sum(K[u,n,i] for i in range(1,n+1))==gram(n,u)
            nw+=1
    for d in (N+1,2*N+1):
        A=defaultdict(Q)
        total=defaultdict(Q)
        for n in range(1,N+1):
            for y in rows[n]:
                A[n,len(y)]+=alpha(y,d)/denom(y)
                na+=1
            for i in range(1,n+1):
                g={1:Q(2*d-n,d*d),2:Q(n-1,d*d)}.get(i,Q(0))
                value=g-sum(A[m,i-j]*K[d-m,n-m,j]
                            for m in range(1,n) for j in range(1,i))
                assert value==A[n,i]
                add('order',d,n,i,value)
                ns+=1
            total[n]=sum(A[n,i] for i in range(1,n+1))
            assert total[n]==Q(2*d-1,d*d)-sum(total[m]*gram(n-m,d-m)
                                                for m in range(1,n))
        print('D',d,'n',N,'A',total[N])
    assert Q(11,8)<4*(Q(1,3)+Q(1,81))
    assert (1+Q(8,9))*Q(64,121)==Q(1088,1089)<1
    c=Q(4)/Q(7,2)*Q(4,3)*(4-12*Q(2,7))
    assert c==Q(128,147)<1
    margin=Q(2,7)+Q(2,3*7**3)-Q(41,150)-Q(1,80)
    assert margin>0
    print('N',N,'energy and color',nc,'ramp',nw,'partition rows',na,'order',ns)
    print('two-color',Q(1088,1089),'contraction',c,'margin',margin)
    print(sig.hexdigest())

if __name__=='__main__':
    N=17
    rows=[list(partitions(n)) for n in range(N+1)]
    check()
