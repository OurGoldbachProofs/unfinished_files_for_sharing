"""Finite examples: direct subset sums, balanced corrections and injective k reconstruction."""
from fractions import Fraction as Q
from itertools import combinations,combinations_with_replacement
from functools import lru_cache
from math import prod,factorial,isqrt
assert __debug__
e=Q(1,5000)
lam=23*e/19
K=Q(17,4)
a=Q(45,100)
@lru_cache(None)
def c(A):
    z=1-sum(A)
    if not A:return 1
    if len(A)==1:return (1+z-lam)/(z*(z-lam))
    if len(A)==2:return 3+3*(z<=Q(1,2))
    assert len(A)==3
    if z>Q(1,2):return (5*z+1-3*lam-c(((1-z)/3,)))/(z*(z-lam))
    L=A+(z,)
    w=1/(6*prod(L)) if F(L) and max(L)<=Q(1,2) else 0
    return (18-w/K)/(1-4*lam)
def F(A):
    return len(A)==4 and min(A)>Q(".144") and sum(x>Q(".272") for x in A)==1
@lru_cache(None)
def terms(A):
    z=1-sum(A)
    base=sum(factorial(j)*prod(B)*c(B) for j in range(4) for B in combinations(A,j))
    left=skew=0
    marked=tuple(x for x in A if x>a)
    if len(marked)==1:
        p=marked[0]
        for B in combinations([x for x in A if x<=a],3):
            if sum(B)>1-p-a:continue
            left+=6*prod(B)*c(B)
            skew+=6*prod(B)*Q(3,2)*(Q(6,5)*20*(Q(1,2)-p)-20*sum(B))
        assert base-left/2-skew>=0
    return tuple((-1)**len(A)*K*z*(z-lam)*v for v in (base,left,skew,base if len(marked)==2 else 0))
def test(U):
    assert sum(U)==1 and min(U)>0
    if any(sum(B)==Q(1,2) for j in (1,2) for B in combinations(U,j)):return 0
    eligible=tuple(sorted(x for x in U if x<Q(1,2)))
    T,z,w,G=map(sum,zip(*(terms(A) for j in range(len(eligible)+1) for A in combinations(eligible,j))))
    target=K if len(U)==1 else int(F(U))
    assert T<=target and T-G-z/2<=target and T-G-z/2-w<=target
    if len(U)==7 and len([x for x in U if x>a])==2:
        assert T==0 and G<0 and w==0 and T-G-z/2==0 and T-G-z*Q(499,1000)>0
        return 2
    return 1
def parts(n,k,m=1):
    if k==1:
        if n>=m:yield (n,)
        return
    for x in range(m,n//k+1):
        for A in parts(n-x,k-1,x):yield (x,)+A
count=[0,0,0]
for p,q in combinations_with_replacement([91,92,93,94,95,96,97,98,99],2):
    for j in range(1,7):
        V=list(parts(200-p-q,j))
        for T in V[::max(1,len(V)//2)]:
            count[test(tuple(Q(i,200) for i in (p,q)+T))]+=1
for A in ((1,), (469,502,10,13,6),(471,429,21,43,36),(160,161,215,464),(481,500,19),(495,494,11),(496,487,17)):
    count[test(tuple(Q(i,sum(A)) for i in A))]+=1
# The one-small-part deletion has the opposite sign when 1-p-q < lambda.
test((Q(49999,100000),Q(49998,100000),Q(3,100000)))
assert count[2]>0
n=0
for u in range(6):
    for v in range(6):
        for T in parts(5+u+v,5):
            r=0
            for A in combinations(T,3):
                t=sum(A)-3
                for k in (u,v):
                    assert -30<=5*t-6*k<=25
                    r+=5*t-6*k
            assert r==0
            n+=1
assert Q(3,4)*K*Q(1,20)**4*2*Q(".8997")*Q(13,40)>Q(".0000116")
# Toy cutoff only. Reconstruct every modulus and its sign from k and a whole last interval.
def primes(n):
    return [x for x in range(2,n+1) if all(x%d for d in range(2,isqrt(x)+1))]
PP=primes(180)
lookup={}
for j in range(4):
    for L in combinations([p for p in PP if 5<p<30],j):
        for ell in (1,3,5,15):
            k=prod(L)*ell
            assert k not in lookup
            lookup[k]=L,ell
            for p in [p for p in PP if 40<p<=150]:
                d=p*prod(L)
                recell=prod(q for q in (3,5) if k%q==0)
                assert (d*ell,k//recell,recell)==(k*p,d//p,ell)
print('EC skipped-null/general/strict five-small obstruction',count,'CO',n,'PA k',len(lookup))
