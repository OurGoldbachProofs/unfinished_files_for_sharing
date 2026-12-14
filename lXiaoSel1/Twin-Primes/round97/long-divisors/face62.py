"""LD62: check the combinatorial change of basis; no distribution input."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod, isqrt
from random import Random


def partitions(n, k):
    if k < 1 or k > n:
        return
    if n == k:
        yield tuple((i,) for i in range(n))
    else:
        for q in partitions(n-1,k):
            for i in range(k):
                yield q[:i]+(q[i]+(n-1,),)+q[i+1:]
        for q in partitions(n-1,k-1):
            yield q+((n-1,),)


def collapse(q,i):
    # An unordered three-block partition with one specified surviving block.
    a = q[i]
    b = tuple(sorted(v for j,u in enumerate(q) if i!=j for v in u))
    return tuple(sorted((a,b)))


def beta(q):
    return 1-sum(2**(len(a)-1)-1 for a in q)


def coeffs(n):
    p2, p3 = list(partitions(n,2)), list(partitions(n,3))
    marks = Counter(collapse(q,i) for q in p3 for i in range(3))
    assert set(marks) <= set(p2)
    assert all(beta(q)==1-marks[q] for q in p2)
    assert len(set(p2))==len(p2) and len(set(p3))==len(p3)
    c = F(3)-3*F(2**n,2)+F(3**n,3)
    result = [int(c),sum(beta(q) for q in p2),len(p3),0,0,0]
    result[n-1]-=1
    assert sum(result)==0
    return result


def gamma(x,f):
    ans = 6*f((sum(x),))-f(tuple(x))
    for k in (2,3):
        for q in partitions(4,k):
            z = tuple(sorted(sum(x[i] for i in u) for u in q))
            ans += f(z)*(1 if k==3 else beta(q))
    return ans


def face():
    rng=Random(62)
    nn=0
    delta=F(1,10**6)
    r=delta+delta**2
    for a,i,j,h in product(range(11),range(6),range(6),range(3)):
        if i+j>5:
            continue
        x=F(1,6)-2*r+(F(3,14)+r-F(1,6)+2*r)*a/10
        u,w=2*r*i/5,2*r*j/5
        v=1+delta*h/100
        y=x+u
        z=(v-x-y-w)/2
        X=(x,y,z,z+w)
        assert x<=y<z<=z+w and sum(X)==v
        read=lambda t: int(len(t)==2 and abs(t[0]-F(1,2))<=2*delta)
        assert gamma(X,read)==-2
        assert gamma(X,lambda t: int(len(t)==1)+3*read(t))==0
        data={}
        def f(y):
            if y not in data:
                data[y]=rng.randint(-100,100)
            return data[y]
        g=gamma(X,f)
        assert gamma(X,lambda t:f(t)+(t==X)*g)==0
        nn+=1
    return nn


def telescopes():
    rng=Random(762)
    n=0
    for N in range(2,20):
        for h in range(1,N+1):
            for I in (0,1,F(22,71)):
                f=[rng.randint(-15,15) for _ in range(N+1)]
                U=[rng.randint(0,15) for _ in range(N+1)]
                z=U[h]*f[h]+(I-U[N])*f[N]+I*(f[0]-f[h])
                z+=sum((U[j]-U[j-1])*f[j]-(I-U[j-1])*(f[j]-f[j-1])
                       for j in range(h+1,N+1))
                assert z==I*f[0]
                n+=1
    return n


def rows(h):
    X=25000
    nmax=2*X+5
    sp=list(range(nmax))
    for p in range(2,isqrt(nmax)+1):
        if sp[p]==p:
            for k in range(p*p,nmax,p):
                if sp[k]==k:
                    sp[k]=p
    def split(a):
        while a>1:
            p=sp[a]
            yield p
            a//=p
    # Finite toy only: replace the input cutoff by 5 and output by 3,
    # so enough fourth-order examples occur to test actual signed rows.
    bydiv=Counter()
    direct=Counter()
    counts=Counter()
    for n in range(X+1,2*X+1):
        m=n+h
        if sp[n]<=5 or sp[m]<=3:
            continue
        q=list(split(m))
        if len(set(q))<len(q):
            continue
        p=list(split(n))
        v=sorted(set(p))
        a=0
        for b in product((0,1),repeat=len(v)):
            d=prod(f for f,e in zip(v,b) if e)
            if d*d<n:
                u=(-1)**sum(b)
                a+=u
                bydiv[len(q),d]+=u
        na=sum((-1)**len(list(split(d))) for d in range(1,isqrt(n-1)+1)
               if n%d==0 and len(set(split(d)))==len(list(split(d))))
        assert na==a
        if len(p)==len(v) and not len(p)%2:
            assert a==0
        counts[len(q)]+=1
        direct[len(q)]+=a
    assert counts[4]>0
    assert all(sum(w for (j,d),w in bydiv.items() if j==i)==v
               for i,v in direct.items())
    return sorted(counts.items()), sorted(direct.items())


if __name__=="__main__":
    c=[coeffs(j) for j in range(1,7)]
    assert c[:3]==[[0]*6]*3
    assert c[3:]==[[6,-11,6,-1,0,0],[36,-60,25,0,-1,0],[150,-239,90,0,0,-1]]
    print("defect rows",c[3:])
    print("D samples / telescoping",face(),telescopes())
    for h in (-2,2):
        print("true finite samples; toy cutoffs",h,*rows(h))
