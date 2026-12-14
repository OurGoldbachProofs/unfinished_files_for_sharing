"""Finite check on every eligible label; no asymptotic assertion or primality oracle."""
from math import log, fsum
from functools import lru_cache
from array import array
from collections import Counter,defaultdict

X=2**18
L=log(X)
N=2*X+2
A,D=89,481
C=2*X//A
assert A<D<C<X and A**3>2*X
spf=array('I',[0])*(N+1)
lpf=array('I',[0])*(N+1)
mu=array('b',[1])*(N+1)
for p in range(2,N+1):
    if spf[p]:continue
    for n in range(p,N+1,p):
        if not spf[n]:spf[n]=p
        lpf[n]=p
        mu[n]=0 if (n//p)%p==0 else -mu[n]
def v(n):return log(n)/L
def vm(n):return v(spf[n]) if n>1 and spf[n]==lpf[n] else 0.
def prime(a):return a>1 and spf[a]==a
def divs(n):
    ds=[1]
    while n>1:
        p=spf[n]
        k=len(ds)
        z=1
        while n%p==0:
            z*=p
            n//=p
            ds.extend(ds[i]*z for i in range(k))
    return ds
def rough(a,y):return a==1 or spf[a]>y
@lru_cache(None)
def c(a,r):
    if a*r>C:return 0.
    return fsum(mu[z]/(1-v(a*z)) for z in divs(r))
@lru_cache(None)
def w(a,t):
    return fsum(mu[t//z]*c(a,z) for z in divs(t))
def close(x,z):assert abs(x-z)<2e-11,(x,z)
def sample(h,y):
    count=Counter()
    seen=set()
    full=defaultdict(list);V=Counter();short=defaultdict(list);long=defaultdict(list);res=defaultdict(list)
    signcheck=0
    bad=0.
    for n in range(X+1,2*X+1):
        if not prime(n+h) or not rough(n,y):continue
        z=n
        giants=0
        while lpf[z]>A:
            z//=lpf[z]
            giants+=1
        count[giants]+=1
        assert (z<=C)==bool(giants) and giants<=2
        ds=divs(z)
        for a in ds:
            if a>A:continue
            seen.add(a)
            hit=int(prime(n//a))
            assert hit==int(giants==1 and z==a)
            V[a]+=hit
            lo=hi=0.
            for t in divs(z//a):
                d=a*t
                coeff=w(a,t)
                if d<=C:close(coeff,mu[t]/(1-v(d)))
                if mu[d]:
                    assert mu[t]*coeff+1.e-12>=1/(1-v(a))
                    signcheck+=1
                if d<=D:lo+=coeff*v(n//d)
                elif d!=n:
                    assert not prime(d) and n//d>y and lpf[n]<=2*X/D
                    hi+=coeff*v(n//d)
            short[a].append(lo);long[a].append(hi)
            truth=lo+hi
            full[a].append(truth)
            if giants:
                expected=float(z==a)+(v(n)-1)*c(a,z//a)
            else:
                expected=fsum(c(a,t)*vm(n//(a*t)) for t in divs(n//a) if t*a<=C)
            bad=max(bad,abs(truth-expected))
            close(truth,expected)
            res[a].append(expected-hit)
    assert seen==set(a for a in range(1,A+1) if rough(a,y))
    assert min(count[j] for j in (0,1,2))>0
    for a in seen:
        close(fsum(full[a]),fsum(short[a])+fsum(long[a]))
        close(fsum(full[a])-V[a],fsum(res[a]))
    print('h,Y,labels,n by giant count,sign checks,max row err:',
          h,y,len(seen),[count[j] for j in (0,1,2)],signcheck,bad)
    print('raw V sum, composite labels, tail V sum:',
          sum(V.values()),sum(V[a] for a in seen if a>1 and not prime(a)),
          sum(V[a] for a in seen if a*A>D))
assert __debug__
for y in (2,5):
    for h in (2,-2):sample(h,y)

