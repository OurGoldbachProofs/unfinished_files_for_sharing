"""Batch 19. Exact finite identities and a tiny trial table, not asymptotics."""
from itertools import product,combinations
from collections import Counter
from fractions import Fraction as Q
from math import gcd,lcm,isqrt,prod,log
from random import Random

def primes(n):
    a=bytearray(b'\1')*(n+1);a[:2]=b'\0\0'
    for j in range(2,isqrt(n)+1):
        if a[j]: a[j*j::j]=bytes((n-j*j)//j+1)
    return a

def walsh():
    def dot(u,v): return (u&v).bit_count()%2
    n=0
    for r in [1,2,3]:
        m=2**r;N=m*m
        for x,c in product(range(N),range(2)):
            SS=sum((-1)**(dot(j%m,j//m)+dot(j,x)+c) for j in range(N))
            assert SS==m*(-1)**(dot(x%m,x//m)+c)
            n+=1
    q=4; F={}
    for x in product(range(q),repeat=q):
        s=sum((-1)**(dot(j%2,j//2)+sum(dot(i^j,t) for i,t in enumerate(x))) for j in range(q))
        F[x]=1+s//2
    assert Counter(F.values())=={0:128,2:128}
    tests=0
    for k in [1,2]:
        for I in combinations(range(q),k):
            t=Counter()
            for x,f in F.items(): t[tuple(x[i] for i in range(q) if i not in I)]+=f
            if k==1: assert set(t.values())=={2,6}
            else: assert set(t.values())=={16}
            tests+=len(t)
    print("Walsh signs, indicator, marginals",n,len(F),tests)

def lines():
    T=Random(469093); rays=planes=cycles=0
    for q in [3,5,7,17,31,67]:
        u=Q(1,isqrt(isqrt(q)))
        Z={(a,b):T.randrange(q) for a,b in product(range(q),repeat=2)}
        bins={}
        for t in range(q):
            C=Counter(((b-t*a)%q,(z-t*t*a)%q) for (a,b),z in Z.items())
            B=sum(k*(k-1)//2 for k in C.values())
            assert sum((C[k]-1)**2 for k in product(range(q),repeat=2))==2*B
            rays+=1
            if q<=7:
                for a,b,c in product(range(q),repeat=3):
                    assert C[(b-t*a)%q,(c-t*t*a)%q]==sum(
                        (c+t*t*v)%q==Z[(a+v)%q,(b+t*v)%q] for v in range(q))
        ratios=[]
        for t,s in combinations(range(q),2):
            C=Counter((z-(s+t)*b+s*t*a)%q for (a,b),z in Z.items())
            ratios.append(Q(sum(abs(C[k]-q) for k in range(q)),2*q*q))
            planes+=1
            if q<=7:
                for c in range(q):
                    assert C[c]==sum((c+t*t*v+s*s*w)%q==Z[(v+w)%q,(t*v+s*w)%q]
                                     for v,w in product(range(q),repeat=2))
        if q==3:
            R=(u.denominator+1)*q
            for f in (0,q):
                H=(1+Q(f-1)/(1+u))/q
                assert (R*H).denominator==1
                for z in range(R):
                    assert sum((v+z)%R<R*H for v in range(R))==R*H
                    cycles+=1
        # Diagnostic only: small samples need not meet the limiting bound.
        print("seed sample q, min TV",q,min(ratios))
    print("lines, planes, mask checks",rays,planes,cycles)
    for q in [2,3,4]:
        a=0
        for z in product(range(q),repeat=q):
            a+=sum((z[i]==z[j]) for i,j in combinations(range(q),2))
        assert Q(a,q**q)==Q(q-1,2)
    from math import comb
    for q in [2,3,5,7,11,13]:
        mass=[comb(q*q,k)*(q-1)**(q*q-k) for k in range(q*q+1)]
        assert sum(abs(k-q)*b for k,b in enumerate(mass))==2*(q-1)*mass[q]
    print("binomial first absolute moment identities",6)

def local():
    S=primes(100)
    pp=[l for l in range(2,100) if S[l]]
    phi=lambda q:sum(gcd(i,q)==1 for i in range(q))
    n=0
    for m,r,h in product(range(1,19),range(1,19),[-6,-1,1,2]):
        y=lcm(m,r)
        for a in range(1,m+1):
            if gcd(a,m)>1:continue
            g=gcd(m,a-h);mp=m//g;b=gcd(mp,r)
            d=g*Q(mp,phi(mp))*phi(b)*prod(Q(l,l-1) for l in pp if r%l==0!=m%l)
            assert d*sum(gcd(t,m)==g and ((t-a+h)//g)%b==0 and gcd(t+h,r)==1
                         for t in range(y))==y
            assert Q(m*phi(r),phi(lcm(mp,r)))*prod(Q(l,l-1) for l in pp if r%l==0!=m%l)==d
            n+=1
    for l in pp[1:]:
        s=1-Q(1,(l-1)**2);h=Q(l-1,l-2);v=1+Q(1,(l-1)**3)
        assert s*(1+(h-1)/l)==1
        assert s*s*(1+(h*h-1)/l)==s*(1+(h-1)/(l-1))==v
        assert Q(l,l-1)*(1-Q(1,l-1))==s
    print("CRT classes and odd-prime prices",n,len(pp)-1)

def toy():
    X=9;P=Q(9,4);R=P**16
    assert log(X)<P # F = log(P)/log(log(X)) > 1.
    R0=int(R);R1=int(2*R)
    # Only p=3 on the first interval; all q odd, hence W=2 as 2<L<3.
    assert P<3<=2*P<5
    S=primes(3*R1*17+2)
    rr=[j for j in range(R0+1,R1+1) if S[j]]
    for q in range(11,18,2):
        t=[3*j*q+2 for j in rr if S[3*j*q+2]]
        print("q, candidates, hits, A, B",q,len(rr),len(t),sum(map(log,t))/len(rr),2)
if __name__=='__main__':
    walsh();lines();local();toy()