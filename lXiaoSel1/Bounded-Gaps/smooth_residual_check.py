"""Exact checks for smooth-residual.md; all cut sizes in this file are rational."""
from fractions import Fraction as F
from math import comb,isqrt
from collections import Counter
from functools import cache
assert __debug__
s,S,D=F('.4999'),F('.53992'),F('.515')
z,L,Y=F('.056'),F('.485'),F('.235')
U=F('.0565')
assert 18*z>1 and 3*L>1 and 1-2*L<Y and 2*(1-Y)-L>1
assert 2*U+z+3*S/2+D-s<1 and D-z<s
assert (S+D+1-z)/2<1
print('Type I and first Type II',2*U+z+3*S/2+D-s,(S+D+1-z)/2)
@cache
def primes(n):
    out=[]
    for p in range(2,isqrt(n)+1):
        while n%p==0:
            n//=p
            out.append(p)
    if n>1:out.append(n)
    return out
@cache
def dd(n):
    return [d for d in range(1,n+1) if n%d==0]
def mu(n):
    p=primes(n)
    return (-1)**len(p) if len(set(p))==len(p) else 0
@cache
def F0(j,n,z):
    if j==0:return Counter()
    if j==1:
        w=Counter()
        for d in dd(n):
            if d<=z:
                for p in primes(n//d):w[p]+=mu(d)
        return w
    w=Counter()
    for d in dd(n):
        if d>z:continue
        for u in dd(n//d):
            for p,e in F0(j-1,n//d//u,z).items():
                w[p]+=mu(d)*e
    return w
for n in range(2,1101):
    actual=Counter()
    for j in range(1,19):
        for p,e in F0(j,n,2).items():actual[p]+=(-1)**(j-1)*comb(18,j)*e
    want=Counter([primes(n)[0]]) if len(set(primes(n)))==1 else Counter()
    assert actual==want
print('HB18 exact log-vector identity n<=1100: PASS')