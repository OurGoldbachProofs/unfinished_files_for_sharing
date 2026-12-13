"""Deterministic local examples for PFQ and CR. Not asymptotic evidence."""
from itertools import combinations, product
from fractions import Fraction as F
from decimal import Decimal as D, getcontext
from cmath import exp,pi
from math import gcd,comb,log
from random import Random
getcontext().prec=66

def signs():
    # Parseval on the whole 32-grid for every paired signing below 10.
    seen=0
    grid=[exp(2j*pi*t/32) for t in range(32)]
    for m in range(1,5):
        for labels in combinations(range(1,10),2*m):
            for eps in product((-1,1),repeat=m):
                s=[e for x in eps for e in (x,-x)]
                assert max(abs(sum(s[:i])) for i in range(2*m+1))==1
                vals=[sum(z**n*x for n,x in zip(labels,s)) for z in grid]
                assert abs(sum(abs(t)**2 for t in vals)/32-2*m)<1e-10
                seen+=1
    rs=[1];qs=[1]
    for j in range(10):
        # Coefficient-by-coefficient cancellation of autocorrelation.
        for k in range(len(rs)):
            v=sum(a*b+c*d for a,b,c,d in zip(rs,rs[k:],qs,qs[k:]))
            assert v==(2*len(rs) if not k else 0)
        rs,qs=rs+qs,rs+[-x for x in qs]
    for j in range(1,11):
        assert len({sum(3**i*b for i,b in enumerate(x))
                   for x in product((-1,0,1),repeat=j)})==3**j
    print('PFQ',seen,'RS',len(rs),'tri',3**10)

def conductor():
    # Check both possible k=3 marked and k=4 unmarked envelopes on 0.001 grid.
    seen=0
    for h in range(410):
        m=410-h;b=1000-2*m
        for k in range(3,6):
            if k*b>=1000:continue
            S=[0,0,0,F(3*m-1000,2),F(m-2*b),F(5*m-2000,3)][k]
            if S<=0:continue
            assert 1000-S-k*(F(205,2)+h)>410
            if k<5 and m>=350:assert 1000-S-k*(F(205,2)+h)-(F(205,2)-h)>410
            seen+=1
    # On the full conductor grid c=265..480, b=c..480.
    n=0
    for c in range(265,481):
        for b in range(c,481):
            assert 49*min(b-c,980-2*b)<=10*(1000-c)
            assert 1000*(b-c)<=320*(1000-c)
            n+=1
    assert F(515,1000)*F(32,100)-F(1,6)<F(-18,10000)
    print('conductor cells',seen,n)

def nonunit():
    # Direct finite check of projecting a nonunit by averaging its p-coordinate.
    runs=0
    for v in range(1,14):
        for p in (17,19,23):
            q=p*v
            for m in range(1,13):
                if gcd(m,v)>1:continue
                y=[b for b in range(q) if b%v==(p*m)%v and b%p]
                assert len(y)==p-1
                for a in range(1,min(q,12)):
                    if gcd(a,q)>1:continue
                    fake=sum(exp(2j*pi*a*b/q) for b in y)/(p-1)
                    actual=exp(2j*pi*a*m/v)
                    assert abs(actual-fake-p*actual/(p-1))<1e-11
                    runs+=1
    print('nonunit averages',runs)

def cube():
    # Forward differences on non-equally spaced cubes (strict log §3).
    runs=0
    X=10**6
    for k in range(1,9):
        for base in [11*X//10,17*X//10]:
            a,b=[D(0),D(0)]
            for j in range(2**k):
                u=(D(base+j*11)/X).ln()
                e=(-1)**(k-j.bit_count())
                a+=e*u;b+=e*u*u
            harmonic=sum(D(1)/i for i in range(1,k))
            assert a*((-1)**(k-1))>0
            assert 2*((D(base)/X).ln()-harmonic)<b/a
            assert b/a<2*((D(base+11*2**k)/X).ln()-harmonic)
            runs+=1
    print('cube slopes',runs)

def small_support():
    X=120000
    spf=list(range(2*X+1))
    for p in range(2,2*X):
        if spf[p]==p:
            for i in range(p*p,2*X+1,p):
                if spf[i]==i:spf[i]=p
    P={n for n in range(X+1,2*X+1) if spf[n]==n}
    for a,b in [(53,200),(1,3)]:
        Y={n for n in range(X+1,2*X+1) if spf[n]**b>X**a}
        starts=sorted(n for n in Y if n+2 in Y)
        assert all(n%6==5 for n in starts)
        isolated=sorted(Y-set(starts)-{n+2 for n in starts})
        # Four states, no claim of approximating the true probabilities here.
        m=min(len(starts)//3,int(1.32*X/log(X)**2))
        assert len(P)>=2*m and len(P)-2*m<=len(isolated)
        rng=Random(20261213)
        core=set(rng.sample(isolated,len(P)-2*m))
        A0=core|{n+(2 if i%2==0 else 0) for i,n in enumerate(starts[:2*m])}
        A1=core|{n+t for n in starts[:2*m:2] for t in [0,2]}
        assert len(A0)==len(A1)==len(P)
        assert A0^A1==set(starts[:2*m])
        count=lambda A:sum(n+2 in A for n in A)
        assert count(A0)==0 and count(A1)==m
        # Check the full affine calibration on this finite example.
        xs={n:D(n).ln() for n in A0|A1|P}
        T=sum(xs[n] for n in P);D0=sum(xs[n]**2 for n in P)
        s=len(P);v=D0/s-(T/s)**2
        for A in [A0,A1]:
            t=sum(xs[n] for n in A)/s;v1=sum((xs[n]-t)**2 for n in A)/s
            w=[T/s+(v/v1).sqrt()*(xs[n]-t) for n in A]
            assert min(w)>0 and abs(sum(w)-T)<D('1e-47')
            assert abs(sum(y*y for y in w)-D0)<D('1e-47')
        print('example X,a,sites,isolated,true-points,available-pairs,A0,A1',
              X,a/b,len(Y),len(isolated),s,len(starts),count(A0),count(A1))

def compensation():
    # Smaller design K for a finite polynomial test, not the asymptotic choice.
    K=400;j=40
    def T(x):
        a,b=F(1),x
        for _ in range(j):a,b=b,2*x*b-a
        return a
    den=T(1+F(2,K-1))
    g=lambda r:1-(T(1+F(2*(1-r),K-1))/den)**2
    vals=[g(r) for r in range(K+1)]
    assert vals[0]==0 and min(vals[1:])>F(99,100) and max(vals)<=1
    v=vals[:2*j+2];coeff=[]
    while v:coeff.append(v[0]);v=[y-x for x,y in zip(v,v[1:])]
    assert coeff[-1]==0
    for r,y in enumerate(vals):
        assert y==sum(t*comb(r,i) for i,t in enumerate(coeff) if i<=r)
    print('Chebyshev values',len(vals),'first vanished order',len(coeff)-1)

if __name__=='__main__':
    signs();conductor();nonunit();cube();small_support();compensation()
