"""Arithmetic checks for collision.md, not a claim about limiting errors."""
from collections import Counter, defaultdict
from math import isqrt, lcm, gcd
from fractions import Fraction as F
assert __debug__

def prime(n):
    return n>1 and all(n%p for p in range(2,isqrt(n)+1))
def primes(a,b):
    return [p for p in range(a,b+1) if prime(p)]
def ds(m):
    return [i for i in range(1,m+1) if m%i==0]
def phi(m):
    return sum(gcd(i,m)==1 for i in range(1,m+1))

def classes(p,r,b,t,d):
    """Here b denotes p' and t denotes r'."""
    z=lcm(6,d)
    m=r*b*z
    step=r*b*d
    q0=2*(r-t)*pow(p*t,-1,step)%step
    sol=[]
    for q in range(q0,m,step):
        if gcd(q,m)>1:continue
        assert (p*q+2)%r==0
        s=(p*q+2)//r
        if gcd(s,6)>1:continue
        assert (t*s-2)%(b*d)==0
        sol.append(q)
    expected=(d%2==1 and gcd(r-t,d)==1)
    assert len(sol)==int(expected)
    return m,sol

def collisions():
    # The labels are rescaled: 6*d < r,t and 2*max(r,t) < min(p,p').
    ps=primes(211,503);rs=primes(43,89)
    used={};nrows=Counter()
    pairs=other=0
    reverse=defaultdict(set)
    for d in [1,2,3,5,6,7]:
        z=lcm(6,d)
        for r in rs:
            for b in ps:
                hist=defaultdict(list)
                for p in ps:
                    if b==p:continue
                    for t in rs:
                        if t==r:continue
                        m,sol=classes(p,r,b,t,d)
                        if not sol:continue
                        assert m==z*r*b
                        assert used.setdefault(m,(r,b))==(r,b)
                        a=sol[0]
                        nrows[d]+=1
                        for u,v in hist[a]:
                            assert (p-u)%r==0
                            N=(r-t)*u*v-(r-v)*p*t
                            assert N%b==0
                            assert (N==0)==(p==u and t==v)
                            assert p!=u and N%p
                            reverse[r,p,t,u,v].add(b)
                            other+=2
                        hist[a].append((p,t))
                pairs+=sum(len(E)**2 for E in hist.values())
    assert pairs==sum(nrows.values())+other
    assert other and nrows[3] and nrows[5] and nrows[7] and not nrows[2] and not nrows[6]
    for (r,p,t,u,v),bs in reverse.items():
        N=(r-t)*u*v-(r-v)*p*t
        assert bs <= {a for a in ps if N%a==0}
    print('scaled compatible tuples, square count, off diagonal, max distinct p-primes',
          sum(nrows.values()),pairs,other,max(map(len,reverse.values())))

def orthogonal(r,p1,b):
    m=r*p1*b
    # Prime positions exceed all conductors and the modulus.
    qs=primes(m+1,8*m)
    allsum={}
    primitive={}
    for f in ds(m):
        freq=Counter(q%f for q in qs)
        allsum[f]=phi(f)*sum(n*n for n in freq.values())
        primitive[f]=allsum[f]-sum(primitive[t] for t in ds(f) if t<f)
        assert primitive[f]>=0
    H=phi(r*p1)
    big=Counter(q%m for q in qs)
    small=Counter(q%b for q in qs)
    units=[a for a in range(m) if gcd(a,m)==1]
    assert all(sum(big[a] for a in units if a%b==c)==small[c]
               for c in range(b) if gcd(c,b)==1)
    norm=sum((H*big[a]-small[a%b])**2 for a in units)
    # Parseval, after removing all conductors dividing b.
    assert phi(m)*norm==H**2*sum(n for f,n in primitive.items() if b%f)
    assert all(f>=min(r,p1) for f in ds(m) if b%f)
    print('modulus, occupied primes, unit classes, large projected norm',m,len(qs),len(units),F(norm,H**2))

def budget():
    # All exponents multiplied by 1000.
    assert 2*(60+380)>1000-380
    M=400+100+20
    assert M-(1000-400)==-80
    assert 20+(400-380)+max(-60,-80)==-20
    assert 2*400+100+2*49==998
    assert 2*400+100+2*50==1000
    assert 400+310+100+1000==1810
if __name__=='__main__':
    budget()
    collisions()
    for pair in ((7,11,6),(11,17,30),(13,19,42)):
        orthogonal(*pair)
